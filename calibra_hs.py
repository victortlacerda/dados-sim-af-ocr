import numpy as np, time
from scipy.optimize import least_squares
from modelos import *

def oed_resposta(base, alpha, Hc):
    mod = HS(**base, alpha=alpha, Hc=Hc)
    K0 = mod.K0nc
    sv0 = 20.0
    s = np.array([sv0, K0*sv0, K0*sv0])
    p = s.sum()/3; qt = s[0]-s[2]
    st = {"gp": 0.0, "pp": np.sqrt(qt**2/alpha**2 + p**2), "gam":0.0,"gam_eps":0.0}
    # γp inicial coerente com f_cis = 0
    st["gp"] = mod.f_cis(s, st) + st["gp"]
    ea = 0.0; dea = 5e-5
    sv_hist=[s[0]]; ea_hist=[0.0]; K_hist=[s[1]/s[0]]
    while s[0] < 400.0:
        s, st = mod.passo(s, st, np.array([dea, 0, 0])); ea += dea
        sv_hist.append(s[0]); ea_hist.append(ea); K_hist.append(s[1]/s[0])
    sv=np.array(sv_hist); ea=np.array(ea_hist)
    # tangente em sv=pref (m=1: Eoed/sv constante na fase NC)
    # m = 1: na fase NC, εa = (pref/Eoedref)·ln σv + cte -> regressão em 100–400 kPa
    k = (sv >= 100) & (sv <= 400)
    incl = np.polyfit(np.log(sv[k]), ea[k], 1)[0]
    Eoed_ref = base['pref'] / incl
    return Eoed_ref, K_hist[-1]

def calibrar(base, x0=(0.8, 2700.0)):
    alvoE, alvoK = base['Eoedref'], (1-np.sin(np.radians(base['phi'])) if base.get('K0nc') is None else base['K0nc'])
    def res(x):
        E,K = oed_resposta(base, x[0], x[1])
        return [E/alvoE-1, (K-alvoK)/alvoK]
    r = least_squares(res, x0, bounds=([0.1, 1.0],[5.0, 1e6]), x_scale=[0.3, 1000], diff_step=1e-3)
    return r.x, res(r.x)

if __name__ == "__main__":
    lam,kap,M=0.093,0.025,0.9
    sphi=3*M/(6+M); phi=np.degrees(np.arcsin(sphi)); v=1.6
    base=dict(phi=phi, psi=0.0, E50ref=v*100/lam, Eoedref=v*100/lam, Eurref=1.8*v*100/kap, nur=0.2, m=1.0, pref=100.0, Rf=0.9)
    print('phi',phi, base)
    t=time.time()
    x, r = calibrar(base)
    print('alpha,Hc',x,'res',r, time.time()-t)
