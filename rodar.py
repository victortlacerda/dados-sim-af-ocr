"""Ensaios CIU sintéticos, OCR 1–10: MCC × HS × HSsmall; Af na ruptura."""
import numpy as np, json, time, csv
from modelos import *

LAM, KAP, M, NU = 0.093, 0.025, 0.9, 0.2           # Weald clay (Yu 1998), ν = 0,2
N = 2.06 + (LAM - KAP) * np.log(2)
SPHI = 3 * M / (6 + M); PHI = np.degrees(np.arcsin(SPHI))
V = 1.6; PMAX = 828.0                                # Henkel: 120 lb/in² ≈ 828 kPa
HSB = dict(phi=PHI, E50ref=V*100/LAM, Eoedref=V*100/LAM, Eurref=1.8*V*100/KAP,
           nur=0.2, m=1.0, pref=100.0, Rf=0.9, alpha=0.778, Hc=2558.0)
G0REF, G07 = 3 * HSB["Eurref"] / 2.4, 2e-4
OCRS = [1, 1.1, 1.2, 1.3, 1.5, 2, 2.5, 3, 4, 5, 6, 7, 8, 9, 10]

MODELOS = {
    "MCC": lambda: MCC(LAM, KAP, M, NU, N),
    "HS (ψ=0)": lambda: HS(psi=0.0, **HSB),
    "HSsmall (ψ=0, regra do HS)": lambda: HS(psi=0.0, **HSB, small=True, G0ref=G0REF, g07=G07),
    "HSsmall (ψ=0, Li & Dafalias)": lambda: HS(psi=0.0, **HSB, small=True, G0ref=G0REF, g07=G07, regra_psi="li_dafalias"),
    "HS (ψ=4°)": lambda: HS(psi=4.0, **HSB),
}

def ensaio(mod, OCR, ea_max=0.20):
    s, st = mod.estado_inicial(50.0)
    s, st = carregar_isotropico(mod, s, st, PMAX, 2000)
    if OCR > 1:
        s, st = carregar_isotropico(mod, s, st, PMAX / OCR, 2000)
    if hasattr(mod, "zerar_historia"):
        st = mod.zerar_historia(st)
    out, _, _ = triaxial_nd(mod, s, st, ea_max)
    return out

def extrair(out):
    q, du, p, ea = out["q"], out["du"], out["p"], out["ea"]
    s3 = out["s3_0"] - du; s1 = s3 + q
    i = int(np.argmax(q)); k = int(np.argmax(np.where(ea > 1e-4, s1 / s3, 0)))
    return dict(Af_qmax=du[i]/q[i], ea_qmax=ea[i], qmax=q[i],
                Af_obl=du[k]/q[k], ea_obl=ea[k],
                Af_20=du[-1]/q[-1], q20=q[-1], p20=p[-1])

if __name__ == "__main__":
    linhas, curvas = [], {}
    for nome, fab in MODELOS.items():
        for OCR in OCRS:
            t = time.time()
            out = ensaio(fab(), OCR)
            r = extrair(out); r.update(modelo=nome, OCR=OCR, p0=PMAX/OCR)
            linhas.append(r)
            curvas[f"{nome}|{OCR}"] = {k: out[k][::5].tolist() for k in ("ea", "p", "q", "du")}
            print(f"{nome:32s} OCR={OCR:5.1f}  Af(qmax)={r['Af_qmax']:+.3f}  Af(obl)={r['Af_obl']:+.3f}  Af(20%)={r['Af_20']:+.3f}  {time.time()-t:.1f}s", flush=True)
    with open("resultados_af_ocr.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["modelo","OCR","p0","Af_qmax","ea_qmax","qmax","Af_obl","ea_obl","Af_20","q20","p20"])
        w.writeheader(); [w.writerow({k: (round(v,5) if isinstance(v,float) else v) for k,v in r.items()}) for r in linhas]
    json.dump(curvas, open("curvas.json", "w"))
