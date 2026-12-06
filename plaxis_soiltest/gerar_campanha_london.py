"""Campanha SoilTest da London Clay (Henkel 1956/1959): mesmos ensaios da Weald, parâmetros de
../literatura/parametros_argilas.md. Saída: materiais_af_ocr_london.csv, campanha_af_ocr_london.csv."""
import math, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
from argila import parametros                      # noqa: E402
from gerar_campanha import COLS, CAB, linha, OCRS  # noqa: E402

a = parametros("london")
f = lambda x: "{:.6g}".format(x)  # noqa: E731
hs = dict(gammaUnsat=18, gammaSat=18, E50ref=f(a["HSB"]["E50ref"]), Eoedref=f(a["HSB"]["Eoedref"]),
          Eurref=f(a["HSB"]["Eurref"]), m=1, nuur=0.2, pref=100, cref=0.1, phi=f(a["phi"]), K0nc=f(a["K0nc"]), Rf=0.9)
MATS = [
    dict(nome="MCC_london", modelo="MCC", drenagem="UA", conferir="n", gammaUnsat=18, gammaSat=18, nuur=0.2,
         **{"lambda": a["lam"], "kappa": a["kap"], "M": a["M"], "eInit": 0.77, "PhiInter": f(a["phi"])}),
    dict(nome="HS_london_psi0", modelo="HS", drenagem="UA", conferir="n", psi=0, **hs),
    dict(nome="HSsmall_london_psi0", modelo="HSsmall", drenagem="UA", conferir="n", psi=0, G0ref=f(a["G0ref"]),
         gamma07=a["g07"], **hs),
    dict(nome="HS_london_psi4", modelo="HS", drenagem="UA", conferir="n", psi=4, **hs),
]
with open(os.path.join(AQUI, "materiais_af_ocr_london.csv"), "w", encoding="utf-8") as fh:
    fh.write(";".join(COLS) + "\n")
    for m in MATS:
        fh.write(";".join(str(m.get(c, "")) for c in COLS) + "\n")
with open(os.path.join(AQUI, "campanha_af_ocr_london.csv"), "w", encoding="utf-8") as fh:
    fh.write(";".join(CAB) + "\n")
    for m in MATS:
        for o in OCRS:
            fh.write(";".join(linha(m["nome"], o)) + "\n")
print("ok: materiais_af_ocr_london.csv, campanha_af_ocr_london.csv ({} ensaios)".format(len(MATS) * len(OCRS)))
