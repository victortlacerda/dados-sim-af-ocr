import json, csv, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#888", "axes.grid": True, "grid.color": "#e6e6e6", "grid.linewidth": 0.6})
COR = {"MCC": "#1566d1", "HS (ψ=0)": "#f47230", "HSsmall (ψ=0, regra do HS)": "#00b894",
       "HSsmall (ψ=0, Li & Dafalias)": "#f2a600", "HS (ψ=4°)": "#ee7fac"}
EST = {"MCC": ("-", "o"), "HS (ψ=0)": ("-", "s"), "HSsmall (ψ=0, regra do HS)": ("--", "^"),
       "HSsmall (ψ=0, Li & Dafalias)": ("-.", "D"), "HS (ψ=4°)": (":", "v")}
rows = list(csv.DictReader(open("resultados_af_ocr.csv", encoding="utf-8")))
def serie(mod, col):
    r = [x for x in rows if x["modelo"] == mod]
    return np.array([float(x["OCR"]) for x in r]), np.array([float(x[col]) for x in r])

# ---- Fig 1: Af × OCR com faixas de Skempton
fig, ax = plt.subplots(figsize=(8.2, 5.4))
faixas = [("NA (Skempton)", 0.5, 1.0, 1.0, 1.3), ("lev. pré-adensada", 0.0, 0.5, 1.3, 4.0),
          ("fort. pré-adensada", -0.5, 0.0, 4.0, 10.0)]
for nome, a0, a1, x0, x1 in faixas:
    ax.add_patch(plt.Rectangle((x0, a0), x1 - x0, a1 - a0, color="#9c9c9c", alpha=0.18, lw=0))
    ax.text(np.sqrt(x0 * x1), a0 + 0.03, nome, ha="center", va="bottom", fontsize=8, color="#555")
ax.axvspan(3, 4, color="#1566d1", alpha=0.07, lw=0)
ax.text(3.46, -0.62, "Af ≈ 0\n(Weald clay,\nHenkel)", ha="center", fontsize=8, color="#1566d1")
ax.axhline(1/3, color="#9c9c9c", lw=0.8, ls=(0, (2, 2)))
ax.text(9.9, 1/3 + 0.02, "Af = 1/3 (elástico isótropo)", ha="right", fontsize=8, color="#666")
for mod in COR:
    x, y = serie(mod, "Af_20")
    ax.plot(x, y, ls=EST[mod][0], marker=EST[mod][1], ms=5, lw=2, color=COR[mod],
            label=mod + (" — εa = 20% (≈ estado crítico)" if mod == "MCC" else " — εa = 20%"))
x, y = serie("MCC", "Af_qmax")
ax.plot(x, y, ls=(0, (1, 1.5)), marker="o", mfc="white", ms=5, lw=1.5, color="#1566d1", label="MCC — no q máx (pico no lado seco)")
ax.axhline(0, color="#444", lw=0.8)
ax.set_xscale("log"); ax.set_xticks([1, 1.5, 2, 3, 4, 5, 7, 10]); ax.set_xticklabels(["1", "1,5", "2", "3", "4", "5", "7", "10"])
ax.set_xlim(0.95, 10.5); ax.set_ylim(-0.7, 1.15)
ax.set_xlabel("OCR (adensamento isotrópico, p'máx = 828 kPa)"); ax.set_ylabel("Af = Δu / Δ(σ1 − σ3) na ruptura")
ax.set_title("Af × OCR em ensaios CIU sintéticos — parâmetros da Weald clay", loc="left", fontsize=11)
ax.legend(fontsize=7.5, loc="lower left", frameon=False)
fig.tight_layout(); fig.savefig("fig1_af_ocr.png", dpi=200)

# ---- Fig 2: trajetórias normalizadas
cur = json.load(open("curvas.json"))
mods = ["MCC", "HS (ψ=0)", "HSsmall (ψ=0, Li & Dafalias)", "HS (ψ=4°)"]
fig, axs = plt.subplots(1, 4, figsize=(14, 3.8), sharey=True)
tons = {1: "#0e3d7e", 2: "#1b64be", 4: "#519ced", 10: "#9dc8f7"}
for ax, mod in zip(axs, mods):
    for o in [1, 2, 4, 10]:
        c = cur[f"{mod}|{o}"] if f"{mod}|{o}" in cur else cur[f"{mod}|{float(o)}"]
        ax.plot(np.array(c["p"]) / 828, np.array(c["q"]) / 828, lw=2, color=tons[o], label=f"OCR {o}")
    pp = np.linspace(0, 1.1, 50); ax.plot(pp, 0.9 * pp, color="#444", lw=0.8, ls="--")
    ax.set_title(mod, fontsize=9.5, loc="left"); ax.set_xlabel("p' / p'máx"); ax.set_xlim(0, 1.05)
axs[0].set_ylabel("q / p'máx"); axs[0].legend(fontsize=8, frameon=False)
fig.tight_layout(); fig.savefig("fig2_trajetorias.png", dpi=200)

# ---- Fig 3: faixa do MCC (solução fechada no estado crítico)
fig, ax = plt.subplots(figsize=(7, 4.4))
o = np.geomspace(1, 10, 100)
def af(o, L, M): x = (o / 2) ** L; return 1/3 + (1 - x) / (M * x)
lo = np.min([af(o, L, M) for L in (0.6, 0.9) for M in (0.8, 1.2)], axis=0)
hi = np.max([af(o, L, M) for L in (0.6, 0.9) for M in (0.8, 1.2)], axis=0)
ax.fill_between(o, lo, hi, color="#1566d1", alpha=0.15, lw=0, label="Λ 0,6–0,9 e M 0,8–1,2")
ax.plot(o, af(o, 0.731, 0.9), color="#1566d1", lw=2, label="Weald clay (Λ = 0,73; M = 0,9)")
ax.axhline(0, color="#444", lw=0.8); ax.axvspan(3, 4, color="#9c9c9c", alpha=0.15, lw=0)
ax.set_xscale("log"); ax.set_xticks([1, 2, 3, 4, 5, 7, 10]); ax.set_xticklabels(["1", "2", "3", "4", "5", "7", "10"])
ax.set_xlabel("OCR"); ax.set_ylabel("Af no estado crítico")
ax.set_title("MCC: Af = 1/3 + [1 − (OCR/2)^Λ] / [M (OCR/2)^Λ]", loc="left", fontsize=10)
ax.legend(frameon=False, fontsize=8.5); fig.tight_layout(); fig.savefig("fig3_faixa_mcc.png", dpi=200)
print("ok")
