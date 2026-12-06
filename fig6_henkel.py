"""Fig. 6: PLAXIS SoilTest × Henkel (1956), Weald Clay — (a) Af × OCR; (b) (σ1−σ3)f/σ'c × OCR."""
import csv, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e6e6e6", "grid.linewidth": 0.6})
H = [r for r in csv.DictReader(l for l in open("literatura/henkel1956_weald.csv", encoding="utf-8") if not l.startswith("#"))]
P = [r for r in csv.DictReader(open("resultados_plaxis_20261205.csv", encoding="utf-8")) if r["material"] != "MC_ref"]
SER = [("MCC_weald", "MCC", "#1566d1", "-", "o"), ("HS_psi0", "HS (ψ = 0)", "#f47230", "-", "s"),
       ("HSsmall_psi0", "HSsmall (ψ = 0)", "#00b894", "--", "^"), ("HS_psi4", "HS (ψ = 4°)", "#ee7fac", ":", "v")]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 5.2))
for ax, gr, col, ylab in [(a1, "Af", "Af_20", "Af = Δu / Δ(σ1 − σ3) na ruptura"),
                         (a2, "qf_s3c", None, "(σ1 − σ3)f / σ'c")]:
    if gr == "Af":
        for nome, v0, v1, x0, x1 in [("NA (Skempton)", 0.5, 1.0, 1.0, 1.3), ("lev. pré-adensada", 0.0, 0.5, 1.3, 4.0),
                                     ("fort. pré-adensada", -0.5, 0.0, 4.0, 30.0)]:
            ax.add_patch(plt.Rectangle((x0, v0), x1 - x0, v1 - v0, color="#9c9c9c", alpha=0.15, lw=0))
            ax.text(np.sqrt(x0 * x1), (v1 - 0.03) if nome.startswith("NA") else (v0 + 0.03), nome, ha="center", va="top" if nome.startswith("NA") else "bottom", fontsize=8, color="#555")
        ax.axhline(0, color="#444", lw=0.8)
    pts = [r for r in H if r["grandeza"] == gr and r["tipo"] == "ponto"]
    if pts:
        ax.plot([float(r["OCR"]) for r in pts], [float(r["valor"]) for r in pts], "o", ms=6, color="#222",
                mfc="#222", label="Henkel (1956), ensaios")
    cv = [r for r in H if r["grandeza"] == gr and r["tipo"] == "curva"]
    ax.plot([float(r["OCR"]) for r in cv], [float(r["valor"]) for r in cv], color="#222", lw=2.4,
            label="Henkel (1956), curva média")
    for mat, rot, cor, ls, mk in SER:
        xs = sorted([r for r in P if r["material"] == mat], key=lambda r: float(r["OCR"]))
        y = [float(r[col]) if col else float(r["q_fim"]) / float(r["p0"]) for r in xs]
        ax.plot([float(r["OCR"]) for r in xs], y, ls=ls, marker=mk, ms=4.5, lw=2, color=cor, label="PLAXIS " + rot)
    ax.set_xscale("log"); ax.set_xticks([1, 1.5, 2, 3, 4, 6, 10, 15, 24])
    ax.set_xticklabels(["1", "1,5", "2", "3", "4", "6", "10", "15", "24"]); ax.set_xlim(0.95, 27)
    ax.set_xlabel("OCR (adensamento isotrópico)"); ax.set_ylabel(ylab)
a1.set_ylim(-0.6, 1.15); a1.set_title("(a) Af × OCR — Weald Clay", loc="left", fontsize=11)
a2.set_title("(b) Resistência não drenada normalizada", loc="left", fontsize=11)
a1.legend(fontsize=7.5, loc="lower left", frameon=False)
fig.text(0.01, 0.005, "PLAXIS 3D SoilTest, CIU, εa = 20%, OCR nominal (σ'p = OCR·σ'c). Henkel: digitalização manual das Figs. 5 e 7.",
         fontsize=7.5, color="#666")
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig("fig6_plaxis_x_henkel.png", dpi=200)
print("ok")
