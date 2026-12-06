"""
Modelos constitutivos em ponto material (tensões principais, compressão positiva)
para simular ensaios triaxiais: Cam-Clay Modificado (MCC), Hardening Soil (HS)
e HS small (HSsmall), na formulação do manual de modelos do PLAXIS.

Integração explícita com subpassos pequenos, múltiplas superfícies (conjunto
ativo resolvido pela consistência linearizada) e correção de deriva.
Vetores de tensão/deformação: (σ1, σ2, σ3) = (axial, radial, radial).
"""
import numpy as np

I3 = np.ones(3)


def D_iso(K, G):
    D = np.full((3, 3), K - 2.0 * G / 3.0)
    D[np.diag_indices(3)] += 2.0 * G
    return D


def p_q(s):
    p = s.sum() / 3.0
    q = s[0] - 0.5 * (s[1] + s[2])
    return p, q


def grad(f, s, st, h=None):
    g = np.zeros(3)
    for i in range(3):
        d = h if h else 1e-7 * max(1.0, abs(s[i]))
        sp, sm = s.copy(), s.copy()
        sp[i] += d
        sm[i] -= d
        g[i] = (f(sp, st) - f(sm, st)) / (2 * d)
    return g


class Modelo:
    """Interface: elastic(s, st) -> D; superficies -> lista de (f, b, nome);
    endurecer(st, s, dlam) -> novo estado."""

    def hard_matrix(self, s, st, ativos):
        n = len(ativos)
        H = np.zeros((n, n))
        eps = 1e-9
        for j, kj in enumerate(ativos):
            dl = np.zeros(len(self.superficies))
            dl[kj] = eps
            st2 = self.endurecer(st, s, dl)
            for i, ki in enumerate(ativos):
                f = self.superficies[ki][0]
                H[i, j] = -(f(s, st2) - f(s, st)) / eps
        return H

    def _resolver(self, s, st, D, deps, cand):
        """Resolve multiplicadores para o conjunto candidato; remove negativos."""
        ativos = list(cand)
        while ativos:
            a = [grad(self.superficies[k][0], s, st) for k in ativos]
            b = [self.superficies[k][1](s, st) for k in ativos]
            H = self.hard_matrix(s, st, ativos)
            A = np.array([[a[i] @ D @ b[j] for j in range(len(ativos))]
                          for i in range(len(ativos))]) + H
            r = np.array([a[i] @ D @ deps for i in range(len(ativos))])
            try:
                dl = np.linalg.solve(A, r)
            except np.linalg.LinAlgError:
                dl = np.linalg.lstsq(A, r, rcond=None)[0]
            if np.all(dl >= -1e-14):
                return ativos, np.maximum(dl, 0.0), a, b, A
            ativos.pop(int(np.argmin(dl)))
        return [], np.array([]), [], [], None

    def candidatos(self, s, st, D, deps, tol=1e-6):
        cand = []
        for k, (f, bf, nome) in enumerate(self.superficies):
            fv = f(s, st)
            esc = self.escala(s, st, k)
            if fv >= -tol * esc:
                a = grad(f, s, st)
                if a @ D @ deps > 0:
                    cand.append(k)
        return cand

    def passo(self, s, st, deps):
        D = self.elastic(s, st)
        cand = self.candidatos(s, st, D, deps)
        ativos, dl, a, b, _ = self._resolver(s, st, D, deps, cand)
        dep = np.zeros(3)
        dlam = np.zeros(len(self.superficies))
        for j, k in enumerate(ativos):
            dep += dl[j] * b[j]
            dlam[k] = dl[j]
        s2 = s + D @ (deps - dep)
        st2 = self.endurecer(st, s, dlam)
        st2 = self.pos_passo(st2, s, s2, deps, dep)
        s2, st2 = self.deriva(s2, st2)
        return s2, st2

    def deriva(self, s, st):
        for _ in range(3):
            pior = None
            for k, (f, bf, nome) in enumerate(self.superficies):
                fv = f(s, st)
                if fv > 1e-9 * self.escala(s, st, k):
                    pior = k
                    break
            if pior is None:
                return s, st
            f, bf, _ = self.superficies[pior]
            D = self.elastic(s, st)
            a = grad(f, s, st)
            b = bf(s, st)
            H = self.hard_matrix(s, st, [pior])[0, 0]
            dl = f(s, st) / (a @ D @ b + H)
            s = s - dl * (D @ b)
            dlam = np.zeros(len(self.superficies))
            dlam[pior] = dl
            st = self.endurecer(st, s, dlam)
        return s, st

    def tangente(self, s, st, deps_dir):
        D = self.elastic(s, st)
        cand = self.candidatos(s, st, D, deps_dir)
        ativos, dl, a, b, A = self._resolver(s, st, D, deps_dir, cand)
        if not ativos:
            return D
        Db = np.array([D @ bj for bj in b])       # n x 3
        aD = np.array([ai @ D for ai in a])       # n x 3
        return D - Db.T @ np.linalg.solve(A, aD)

    def pos_passo(self, st, s0, s1, deps, dep):
        return st

    def escala(self, s, st, k):
        return 1.0


# --------------------------------------------------------------------------
class MCC(Modelo):
    def __init__(self, lam, kap, M, nu, N):
        self.lam, self.kap, self.M, self.nu, self.N = lam, kap, M, nu, N
        self.superficies = [(self.f, self.b, "MCC")]

    def f(self, s, st):
        p, q = p_q(s)
        return q * q + self.M ** 2 * p * (p - st["pc"])

    def b(self, s, st):
        return grad(self.f, s, st)

    def escala(self, s, st, k):
        return st["pc"] ** 2

    def elastic(self, s, st):
        p = max(s.sum() / 3.0, 1e-3)
        K = st["v"] * p / self.kap
        G = 3 * K * (1 - 2 * self.nu) / (2 * (1 + self.nu))
        return D_iso(K, G)

    def endurecer(self, st, s, dlam):
        st2 = dict(st)
        if dlam[0] != 0:
            devp = dlam[0] * self.b(s, st).sum()
            st2["pc"] = st["pc"] * np.exp(st["v"] / (self.lam - self.kap) * devp)
        return st2

    def pos_passo(self, st, s0, s1, deps, dep):
        st = dict(st)
        st["v"] = st["v"] * np.exp(-deps.sum())
        return st

    def estado_inicial(self, p0):
        v = self.N - self.lam * np.log(p0)
        return np.full(3, p0), {"pc": p0, "v": v}


# --------------------------------------------------------------------------
class HS(Modelo):
    """Hardening Soil (PLAXIS), c' = 0 permitido. small=True ativa o HSsmall."""

    def __init__(self, phi, psi, E50ref, Eoedref, Eurref, nur=0.2, m=1.0, pref=100.0,
                 Rf=0.9, c=0.0, K0nc=None, alpha=None, Hc=None,
                 small=False, G0ref=None, g07=None, regra_psi="plaxis", masing=1.0):
        self.sphi = np.sin(np.radians(phi))
        self.cphi = np.cos(np.radians(phi))
        self.spsi = np.sin(np.radians(psi))
        self.phi, self.psi = phi, psi
        self.c = c
        self.E50ref, self.Eoedref, self.Eurref = E50ref, Eoedref, Eurref
        self.nur, self.m, self.pref, self.Rf = nur, m, pref, Rf
        self.K0nc = 1 - self.sphi if K0nc is None else K0nc
        self.alpha, self.Hc = alpha, Hc
        self.small, self.G0ref, self.g07 = small, G0ref, g07
        self.masing = masing      # PLAXIS: γ0,7 multiplicado por 2 em todo o carregamento (eq. 7–11)
        self.delta = (3 + self.sphi) / (3 - self.sphi)
        self.spcv = (self.sphi - self.spsi) / (1 - self.sphi * self.spsi)
        self.regra_psi = regra_psi
        self.ccot = c * self.cphi / self.sphi if self.sphi > 0 else 0.0
        self.superficies = [(self.f_cis, self.b_cis, "cisalhamento"),
                            (self.f_cap, self.b_cap, "cap"),
                            (self.f_mc, self.b_mc, "Mohr-Coulomb")]

    # utilitários
    def _s3(self, s):
        return 0.5 * (s[1] + s[2])

    def _fator(self, sig):
        num = self.c * self.cphi + sig * self.sphi
        den = self.c * self.cphi + self.pref * self.sphi
        return max(num / den, 1e-4) ** self.m

    def Eur(self, s):
        return self.Eurref * self._fator(self._s3(s))

    def qf(self, s):
        return (self.ccot + self._s3(s)) * 2 * self.sphi / (1 - self.sphi)

    # superfície de cisalhamento (endurecimento por γp)
    def f_cis(self, s, st):
        s3 = self._s3(s)
        q = s[0] - s3
        if q <= 0:
            return -st["gp"] - 1e-12
        E50 = self.E50ref * self._fator(s3)
        Ei = 2 * E50 / (2 - self.Rf)
        qa = self.qf(s) / self.Rf
        qq = min(q, 0.999999 * qa)
        return (2 / Ei) * qq / (1 - qq / qa) - 2 * q / self.Eur(s) - st["gp"]

    def sin_psi_m(self, s):
        s3 = self._s3(s)
        sm = (s[0] - s3) / (s[0] + s3 + 2 * self.ccot)
        if self.regra_psi == "li_dafalias":
            # HSsmall do PLAXIS: Li & Dafalias (2000) modificada, com corte em φm,min
            scv = self.spcv
            smn = scv / (2 - scv)
            se = min(max(sm, smn), 0.999)
            Mc = 6 * scv / (3 - scv)
            Md = 6 * se / (3 - se)
            qqa = (1 - scv) * se / (scv * (1 - se))
            return 0.1 * (-Mc * np.exp(np.log(Mc / Md * qqa) / 15.0) + Md)
        if self.regra_psi == "rowe_pura":
            return (sm - self.spcv) / (1 - sm * self.spcv)
        if self.phi == 0 or sm < 0.75 * self.sphi:
            return 0.0
        if self.psi > 0:
            return max((sm - self.spcv) / (1 - sm * self.spcv), 0.0)
        return self.spsi

    def b_cis(self, s, st):
        sp = self.sin_psi_m(s)
        return np.array([(1 - sp) / 2, -(1 + sp) / 4, -(1 + sp) / 4])

    # cap
    def f_cap(self, s, st):
        p = s.sum() / 3.0
        qt = s[0] + (self.delta - 1) * s[1] - self.delta * s[2] if s[1] >= s[2] else \
            s[0] + (self.delta - 1) * s[2] - self.delta * s[1]
        return qt * qt / self.alpha ** 2 + (p + self.ccot) ** 2 - (st["pp"] + self.ccot) ** 2

    def b_cap(self, s, st):
        return grad(self.f_cap, s, st)

    # Mohr-Coulomb (perfeitamente plástico)
    def f_mc(self, s, st):
        s3 = self._s3(s)
        return 0.5 * (s[0] - s3) - 0.5 * (s[0] + s3) * self.sphi - self.c * self.cphi

    def b_mc(self, s, st):
        sp = self.spsi
        return np.array([(1 - sp) / 2, -(1 + sp) / 4, -(1 + sp) / 4])

    def escala(self, s, st, k):
        if k == 1:
            return st["pp"] ** 2
        if k == 0:
            return 1e-3
        return max(s.sum() / 3.0, 1.0)

    def elastic(self, s, st):
        Eur = self.Eur(s)
        Gur = Eur / (2 * (1 + self.nur))
        G = Gur
        if self.small:
            G0 = self.G0ref * self._fator(self._s3(s))
            gam = st.get("gam", 0.0)
            g07 = self.g07 * self.masing
            Gt = G0 * (g07 / (g07 + 0.385 * gam)) ** 2
            G = max(Gt, Gur)
        E = 2 * G * (1 + self.nur)
        K = E / (3 * (1 - 2 * self.nur))
        return D_iso(K, G)

    def endurecer(self, st, s, dlam):
        st2 = dict(st)
        st2["gp"] = st["gp"] + dlam[0]
        if dlam[1] != 0:
            devpc = dlam[1] * self.b_cap(s, st).sum()
            st2["pp"] = st["pp"] + self.Hc * (max(st["pp"], 1e-3) / self.pref) ** self.m * devpc
        return st2

    def pos_passo(self, st, s0, s1, deps, dep):
        if self.small:
            st = dict(st)
            st["gam"] = abs(st.get("gam_eps", 0.0) + (deps[0] - 0.5 * (deps[1] + deps[2])))
            st["gam_eps"] = st.get("gam_eps", 0.0) + (deps[0] - 0.5 * (deps[1] + deps[2]))
        return st

    def zerar_historia(self, st):
        st = dict(st)
        st["gam"] = 0.0
        st["gam_eps"] = 0.0
        return st

    def estado_inicial(self, p0):
        return np.full(3, p0), {"gp": 0.0, "pp": p0, "gam": 0.0, "gam_eps": 0.0}


# --------------------------------------------------------------------------
# estado inicial "modo PLAXIS" (SoilTest): σ'p vertical -> pc/pp pelo estado K0nc (manual, eqs. 2–64 a 2–66)
def k0nc_mcc(M, nu, lam, kap):
    """K0nc que o PLAXIS deduz de M no MCC (eq. 2–65, Brinkgreve 1994); o K0NC do MCC é somente leitura."""
    import math
    from scipy.optimize import brentq
    r = lam / kap
    f = lambda K: 3 * math.sqrt((1 - K) ** 2 / (1 + 2 * K) ** 2 + (1 - K) * (1 - 2 * nu) * (r - 1)
                                / ((1 + 2 * K) * (1 - 2 * nu) * r - (1 - K) * (1 + nu))) - M  # noqa: E731
    return brentq(f, 0.05, 0.999)


def estado_plaxis(mod, p0, sigp):
    """Corpo de prova isotrópico em p0 com histórico σ'p (vertical) no estado K0nc, como o SoilTest inicializa."""
    s = np.full(3, p0)
    if isinstance(mod, MCC):
        K = k0nc_mcc(mod.M, mod.nu, mod.lam, mod.kap)
        sK = np.array([sigp, K * sigp, K * sigp])
        p, q = p_q(sK)
        pc = max(p + q * q / (mod.M ** 2 * p), p0)
        return s, {"pc": pc, "v": mod.N - mod.lam * np.log(pc) + mod.kap * np.log(pc / p0)}
    K = mod.K0nc
    sK = np.array([sigp, K * sigp, K * sigp])
    st = {"gp": 0.0, "pp": p0, "gam": 0.0, "gam_eps": 0.0}
    pK, qK = p_q(sK)
    st["pp"] = max(np.sqrt(qK ** 2 / mod.alpha ** 2 + pK ** 2), p0)
    st["gp"] = mod.f_cis(sK, st) + st["gp"]          # superfície de cisalhamento já aberta até o estado K0nc
    return s, st


# --------------------------------------------------------------------------
# trajetórias
def carregar_isotropico(mod, s, st, p_alvo, n=4000):
    """Caminho isotrópico controlado por tensão (p de s até p_alvo, em escala log)."""
    p_ini = s.sum() / 3.0
    ps = np.geomspace(p_ini, p_alvo, n + 1)
    for p_novo in ps[1:]:
        ds = np.full(3, p_novo - s.sum() / 3.0)
        Dt = mod.tangente(s, st, np.sign(ds[0]) * I3)
        deps = np.linalg.solve(Dt, ds)
        s, st = mod.passo(s, st, deps)
    return s, st


def oedometro(mod, s, st, sv_alvo, deps=-1e-5 * 0 + 2e-5):
    hist = [(s.copy(), 0.0)]
    ea = 0.0
    while s[0] < sv_alvo:
        s, st = mod.passo(s, st, np.array([deps, 0.0, 0.0]))
        ea += deps
        hist.append((s.copy(), ea))
    return s, st, hist


def triaxial_nd(mod, s, st, ea_max=0.20, dea=2e-5):
    """CU (CIU) com σ3 total constante, B = 1, volume constante."""
    s0 = s.copy()
    sr0 = s0[1]
    out = {"ea": [0.0], "p": [s.sum() / 3], "q": [0.0], "du": [0.0]}
    ea = 0.0
    nst = int(round(ea_max / dea))
    for i in range(nst):
        s, st = mod.passo(s, st, np.array([dea, -dea / 2, -dea / 2]))
        ea += dea
        if i % 10 == 9 or i == nst - 1:
            p, q = p_q(s)
            out["ea"].append(ea)
            out["p"].append(p)
            out["q"].append(q)
            out["du"].append(sr0 - 0.5 * (s[1] + s[2]))
    for k in out:
        out[k] = np.array(out[k])
    out["s3_0"] = sr0
    return out, s, st
