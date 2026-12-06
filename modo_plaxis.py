"""Reproduz a campanha do SoilTest em Python ("modo PLAXIS") e compara com resultados_plaxis_20261205.csv.
Modo PLAXIS = (1) σ'p = OCR·σ'c vertical convertido em pc/pp pelo K0nc (MCC: K0nc de M, eq. 2–65);
(2) superfície de cisalhamento do HS pré-endurecida até o estado K0nc; (3) HSsmall com γ0,7·2 (Masing, eq. 7–11)
e dilatância de Li & Dafalias (eqs. 7–19 a 7–23); (4) B = 0,987 do Undrained A aplicado ao Af."""
import csv, sys, numpy as np
import modelos as Mo
from rodar import HSB, G0REF, G07, LAM, KAP, M, NU, N, PMAX, extrair, OCRS

B = 0.32887 * 3          # medido no MC do SoilTest
MATS = {
    "MCC_weald": lambda: Mo.MCC(LAM, KAP, M, NU, N),
    "HS_psi0": lambda: Mo.HS(psi=0.0, **HSB),
    "HSsmall_psi0": lambda: Mo.HS(psi=0.0, **HSB, small=True, G0ref=G0REF, g07=G07, regra_psi="li_dafalias", masing=2.0),
    "HS_psi4": lambda: Mo.HS(psi=4.0, **HSB),
}
px = {(r["material"], float(r["OCR"])): float(r["Af_20"])
      for r in csv.DictReader(open("resultados_plaxis_20261205.csv", encoding="utf-8"))}
sel = sys.argv[1:] or list(MATS)
linhas = []
for mat in sel:
    for o in OCRS:
        mod = MATS[mat]()
        p0 = PMAX / o
        s, st = Mo.estado_plaxis(mod, p0, PMAX)
        out, _, _ = Mo.triaxial_nd(mod, s, st, 0.20)
        a = B * extrair(out)["Af_20"]
        b = px.get((mat, float(o)))
        linhas.append((mat, o, a, b))
        print(f"{mat:14s} OCR {o:5.1f}  Python(modo PLAXIS) {a:+.3f}  PLAXIS {b:+.3f}  Δ {a - b:+.3f}", flush=True)
with open("modo_plaxis_x_soiltest.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["material", "OCR", "Af_python_modo_plaxis", "Af_soiltest", "delta"])
    for m, o, a, b in linhas:
        w.writerow([m, o, round(a, 4), b, round(a - b, 4)])
