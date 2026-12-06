"""Lê a saída da campanha do SoilTest, calcula Af e compara com o Python.
Uso (Python do sistema): python plaxis_soiltest/extrair_af.py [pasta_campanha]
Sem argumento: a campanha mais recente em plaxis_soiltest/soiltest_saida/.
Grava na pasta da campanha: resultados_plaxis.csv, validacao_plaxis.md e fig4_plaxis_x_python.png."""
import csv, glob, json, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
# material do SoilTest -> (argila, modelo) do Python em "modo PLAXIS" (resultados_python_<argila>.csv)
PAR = {"MCC_weald": ("weald", "MCC"), "HS_psi0": ("weald", "HS_psi0"), "HSsmall_psi0": ("weald", "HSsmall_psi0"),
       "HS_psi4": ("weald", "HS_psi4"), "MCC_london": ("london", "MCC"), "HS_london_psi0": ("london", "HS_psi0"),
       "HSsmall_london_psi0": ("london", "HSsmall_psi0"), "HS_london_psi4": ("london", "HS_psi4")}
COR = {"MC_ref": "#9c9c9c", "MCC_weald": "#1566d1", "HS_psi0": "#f47230", "HSsmall_psi0": "#00b894", "HS_psi4": "#ee7fac",
       "MCC_london": "#1566d1", "HS_london_psi0": "#f47230", "HSsmall_london_psi0": "#00b894", "HS_london_psi4": "#ee7fac"}


def ler_curva(cam):
    with open(cam, encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter=";"))
    return {k: [float(r[k]) for r in rows] for k in rows[0] if k != "passo"}


def af(d):
    ea, q, du, sr, sa = d["eps_a_pct"], d["q_kPa"], d["du_kPa"], d["sig_r_kPa"], d["sig_a_kPa"]
    ok = [i for i in range(len(q)) if ea[i] > 1e-3 and q[i] > 1e-6]
    if not ok:
        return {}
    du_eq = [sr[0] - x for x in sr]                          # equilíbrio: σr total constante
    i = max(ok, key=lambda j: q[j])
    k = max(ok, key=lambda j: sa[j] / max(sr[j], 1e-9))
    f = ok[-1]
    return {"Af_qmax": du[i] / q[i], "ea_qmax_pct": ea[i], "qmax": q[i], "Af_obl": du[k] / q[k], "ea_obl_pct": ea[k],
            "Af_20": du[f] / q[f], "Af_20_equilibrio": du_eq[f] / q[f], "ea_fim_pct": ea[f], "q_fim": q[f],
            "p_fim": d["p_kPa"][f], "p0": d["p_kPa"][0]}


def main():
    if len(sys.argv) > 1:
        pasta = sys.argv[1]
    else:
        cands = sorted(glob.glob(os.path.join(AQUI, "soiltest_saida", "campanha_*")))
        if not cands:
            print("Nenhuma campanha em plaxis_soiltest/soiltest_saida/.")
            return 1
        pasta = cands[-1]
    res = []
    for rj in sorted(glob.glob(os.path.join(pasta, "*", "*_triaxial", "resumo.json"))):
        r = json.load(open(rj, encoding="utf-8"))
        pre = r.get("preadensamento") or {}
        ocr = float(pre.get("valor") or 1) if pre.get("modo") == "OCR" else 1.0
        for cam in glob.glob(os.path.join(os.path.dirname(rj), "triaxial_CU_*.csv")):
            a = af(ler_curva(cam))
            if a:
                ext = (r.get("triaxial") or {}).get(os.path.basename(cam)[9:-4], {})
                res.append(dict(material=r["material"], OCR=ocr, OCR_aplicado=ext.get("OCR_aplicado"),
                                pc_kPa=ext.get("pc_kPa"), **a))
    if not res:
        print("Nenhum triaxial CU encontrado em", pasta)
        return 1
    res.sort(key=lambda x: (x["material"], x["OCR"]))
    cols = list(res[0])
    with open(os.path.join(pasta, "resultados_plaxis.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for x in res:
            w.writerow({k: (round(v, 5) if isinstance(v, float) else v) for k, v in x.items()})

    py = {}
    for arg in ("weald", "london"):
        cam_py = os.path.join(RAIZ, "resultados_python_{}.csv".format(arg))
        if os.path.isfile(cam_py):
            for r in csv.DictReader(open(cam_py, encoding="utf-8")):
                if r["modo"] == "plaxis":
                    py[(arg, r["modelo"], float(r["OCR"]))] = float(r["Af_20"])
    md = ["# Validação PLAXIS SoilTest × Python — Af × OCR", "", "Campanha: `{}`".format(os.path.basename(pasta)), "",
          "| material | OCR | Af PLAXIS (fim) | Af equilíbrio | εa fim % | Python (modo PLAXIS) | Af Python | ΔAf |",
          "|---|---|---|---|---|---|---|---|"]
    for x in res:
        if x["material"] == "MC_ref":
            alvo = [("teoria (MC, B = 0,987)", 0.32887)]
        elif x["material"] in PAR:
            arg, mod = PAR[x["material"]]
            alvo = [("{} {}".format(arg, mod), py.get((arg, mod, x["OCR"])))]
        else:
            alvo = [("—", None)]
        for nome, b in alvo:
            b_txt = "{:+.3f}".format(b) if b is not None else "—"
            d_txt = "{:+.3f}".format(x["Af_20"] - b) if b is not None else "—"
            md.append("| {} | {:g} | {:+.3f} | {:+.3f} | {:.1f} | {} | {} | {} |".format(
                x["material"], x["OCR"], x["Af_20"], x["Af_20_equilibrio"], x["ea_fim_pct"], nome, b_txt, d_txt))
    md += ["", "Meta: |ΔAf| < 0,02 (Python em modo PLAXIS: σ'p no K0nc, γp pré-endurecido, γ0,7·2 no HSsmall, B = 0,987).",
           "No SoilTest o OCR vira PreconsolidationPressure = OCR × σ'v0 (vertical); o PLAXIS converte em pc/pp pelo",
           "estado K0nc, então o OCR isotrópico equivalente pode diferir um pouco do nominal (MCC ≈ 0,99·OCR; HS ≈ 0,89·OCR",
           "com α = 0,78). Se aparecer desvio sistemático só nos OCR baixos, é isso."]
    open(os.path.join(pasta, "validacao_plaxis.md"), "w", encoding="utf-8").write("\n".join(md))
    print("\n".join(md))

    fig, ax = plt.subplots(figsize=(8.2, 5.2))
    for m in sorted({x["material"] for x in res}):
        xs = [x for x in res if x["material"] == m]
        ax.plot([x["OCR"] for x in xs], [x["Af_20"] for x in xs], "o", ms=8, mfc="white", mew=2,
                color=COR.get(m, "#444"), label="PLAXIS " + m)
        if m in PAR:
            arg, mod = PAR[m]
            ob = sorted(o for aa, mm, o in py if aa == arg and mm == mod)
            ax.plot(ob, [py[(arg, mod, o)] for o in ob], "-", lw=1.8, color=COR.get(m, "#444"),
                    label="Python modo PLAXIS " + m)
    ax.axhline(0, color="#444", lw=0.8)
    ax.axhline(1 / 3, color="#9c9c9c", lw=0.8, ls=(0, (2, 2)))
    ax.set_xscale("log"); ax.set_xticks([1, 1.5, 2, 3, 4, 5, 7, 10]); ax.set_xticklabels(["1", "1,5", "2", "3", "4", "5", "7", "10"])
    ax.set_xlabel("OCR"); ax.set_ylabel("Af (fim do ensaio, εa = 20%)")
    ax.set_title("PLAXIS SoilTest (pontos) × implementação em Python (linhas)", loc="left", fontsize=11)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(color="#e6e6e6", lw=0.6)
    ax.legend(fontsize=7.5, frameon=False, ncol=2)
    fig.tight_layout()
    fig.savefig(os.path.join(pasta, "fig4_plaxis_x_python.png"), dpi=200)
    print("Figura e tabelas em", pasta)
    return 0


if __name__ == "__main__":
    sys.exit(main())
