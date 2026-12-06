"""Gera as planilhas da campanha SoilTest (mesmos parâmetros do Python, ver README da pasta-mãe).
Saída: materiais_af_ocr.csv, campanha_af_ocr.csv (5 materiais × 15 OCR) e campanha_piloto.csv."""
import math, os
AQUI = os.path.dirname(os.path.abspath(__file__))

LAM, KAP, M = 0.093, 0.025, 0.9
SPHI = 3 * M / (6 + M); PHI = math.degrees(math.asin(SPHI)); K0NC = 1 - SPHI
V = 1.6; PMAX = 828.0
OCRS = [1, 1.1, 1.2, 1.3, 1.5, 2, 2.5, 3, 4, 5, 6, 7, 8, 9, 10]
E50 = V * 100 / LAM; EUR = 1.8 * V * 100 / KAP; G0 = 3 * EUR / 2.4
f = lambda x: ("{:.6g}".format(x))  # noqa: E731

COLS = ["nome", "modelo", "drenagem", "conferir", "gammaUnsat", "gammaSat", "ERef", "nu", "cRef", "phi", "psi",
        "E50ref", "Eoedref", "Eurref", "m", "nuur", "pref", "cref", "K0nc", "Rf", "G0ref", "gamma07",
        "lambda", "kappa", "M", "eInit", "PhiInter", "K0NC"]
hs = dict(gammaUnsat=18, gammaSat=18, E50ref=f(E50), Eoedref=f(E50), Eurref=f(EUR), m=1, nuur=0.2, pref=100,
          cref=0.1, phi=f(PHI), K0nc=f(K0NC), Rf=0.9)
MATS = [
    dict(nome="MC_ref", modelo="MC", drenagem="UA", conferir="n", gammaUnsat=18, gammaSat=18, ERef=10000, nu=0.2,
         cRef=0.1, phi=f(PHI), psi=0),
    # MCC: K0NC explícito (= 1 − sen φcs) para o σ'p virar pc do mesmo jeito que no HS; PhiInter > 0 é exigido
    dict(nome="MCC_weald", modelo="MCC", drenagem="UA", conferir="n", gammaUnsat=18, gammaSat=18, nuur=0.2,
         **{"lambda": LAM, "kappa": KAP, "M": M, "eInit": 0.5, "PhiInter": f(PHI), "K0NC": f(K0NC)}),
    dict(nome="HS_psi0", modelo="HS", drenagem="UA", conferir="n", psi=0, **hs),
    dict(nome="HSsmall_psi0", modelo="HSsmall", drenagem="UA", conferir="n", psi=0, G0ref=f(G0), gamma07=2e-4, **hs),
    dict(nome="HS_psi4", modelo="HS", drenagem="UA", conferir="n", psi=4, **hs),
]

CAB = ["material", "ensaio", "comportamento", "pressoes_kPa", "deformacao_max_pct", "passos", "consolidacao", "K0",
       "preadensamento", "valor_pre", "controle", "amplitude", "ciclos", "tensao_max_kPa", "descarga_kPa", "obs"]


def linha(mat, ocr, passos=400):
    p0 = round(PMAX / ocr, 3)
    pre, val = ("nenhum", "") if ocr == 1 else ("OCR", "{:g}".format(ocr))
    return [mat, "triaxial", "U", "{:g}".format(p0), "20", str(passos), "iso", "", pre, val, "", "", "", "", "",
            "CIU OCR {:g}".format(ocr)]


def gravar(nome, linhas):
    with open(os.path.join(AQUI, nome), "w", encoding="utf-8") as fh:
        fh.write(";".join(CAB) + "\n")
        for l in linhas:
            fh.write(";".join(l) + "\n")


if __name__ == "__main__":
    with open(os.path.join(AQUI, "materiais_af_ocr.csv"), "w", encoding="utf-8") as fh:
        fh.write(";".join(COLS) + "\n")
        for m in MATS:
            fh.write(";".join(str(m.get(c, "")) for c in COLS) + "\n")
    gravar("campanha_af_ocr.csv", [linha(m["nome"], o) for m in MATS for o in (OCRS if m["modelo"] != "MC" else (1, 4, 10))])
    gravar("campanha_piloto.csv", [linha("MC_ref", 1, 100), linha("MCC_weald", 1, 100), linha("MCC_weald", 4, 100),
                                   linha("HS_psi0", 1, 100), linha("HS_psi0", 4, 100), linha("HSsmall_psi0", 4, 100)])
    print("ok: materiais_af_ocr.csv, campanha_af_ocr.csv ({} ensaios), campanha_piloto.csv".format(4 * len(OCRS) + 3))
