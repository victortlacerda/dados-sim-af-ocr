"""Fig. 5: Af × OCR do PLAXIS SoilTest (campanha 05/12/2026) contra Skempton e Henkel."""
import csv, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e6e6e6", "grid.linewidth": 0.6})
rows = [r for r in csv.DictReader(open("resultados_plaxis_20261205.csv", encoding="utf-8")) if r["material"] != "MC_ref"]
SER = [("MCC_weald", "MCC", "#1566d1", "-", "o"), ("HS_psi0", "HS (ψ = 0)", "#f47230", "-", "s"),
       ("HSsmall_psi0", "HSsmall (ψ = 0)", "#00b894", "--", "^"), ("HS_psi4", "HS (ψ = 4°)", "#ee7fac", ":", "v")]
fig, ax = plt.subplots(figsize=(8.2, 5.4))
for nome, a0, a1, x0, x1 in [("NA (Skempton)", 0.5, 1.0, 1.0, 1.3), ("lev. pré-adensada", 0.0, 0.5, 1.3, 4.0),
                             ("fort. pré-adensada", -0.5, 0.0, 4.0, 10.0)]:
    ax.add_patch(plt.Rectangle((x0, a0), x1 - x0, a1 - a0, color="#9c9c9c", alpha=0.18, lw=0))
    ax.text(np.sqrt(x0 * x1), a0 + 0.03, nome, ha="center", va="bottom", fontsize=8, color="#555")
ax.axvspan(3, 4, color="#1566d1", alpha=0.07, lw=0)
ax.text(3.46, -0.62, "Af ≈ 0\n(Weald clay,\nHenkel)", ha="center", fontsize=8, color="#1566d1")
ax.axhline(0.32887, color="#9c9c9c", lw=0.8, ls=(0, (2, 2)))
ax.text(9.9, 0.345, "MC: Af = 0,329 (= B/3, B = 0,987)", ha="right", fontsize=8, color="#666")
for mat, rot, cor, ls, mk in SER:
    xs = sorted([r for r in rows if r["material"] == mat], key=lambda r: float(r["OCR"]))
    ax.plot([float(r["OCR"]) for r in xs], [float(r["Af_20"]) for r in xs], ls=ls, marker=mk, ms=5, lw=2,
            color=cor, label=rot)
ax.axhline(0, color="#444", lw=0.8)
ax.set_xscale("log"); ax.set_xticks([1, 1.5, 2, 3, 4, 5, 7, 10]); ax.set_xticklabels(["1", "1,5", "2", "3", "4", "5", "7", "10"])
ax.set_xlim(0.95, 10.5); ax.set_ylim(-0.7, 1.15)
ax.set_xlabel("OCR nominal (σ'p = OCR·σ'c no SoilTest; adensamento isotrópico)")
ax.set_ylabel("Af = Δu / Δ(σ1 − σ3) em εa = 20%")
ax.set_title("PLAXIS 3D SoilTest, CIU — Af × OCR (Weald clay)", loc="left", fontsize=11)
ax.legend(fontsize=8, loc="lower left", frameon=False)
fig.tight_layout(); fig.savefig("fig5_plaxis_af_ocr.png", dpi=200)
print("ok")
