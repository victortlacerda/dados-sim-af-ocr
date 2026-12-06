"""Fig. 7: su/σ'c × OCR (SHANSEP) — Weald (PLAXIS) e London (Python modo PLAXIS).
Fig. 8: Af × OCR final — (a) OCR nominal do SoilTest; (b) OCR isotrópico equivalente."""
import csv, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e6e6e6", "grid.linewidth": 0.6})
COR = {"MCC": "#1566d1", "HS_psi0": "#f47230", "HSsmall_psi0": "#00b894", "HS_psi4": "#ee7fac"}
ROT = {"MCC": "MCC", "HS_psi0": "HS (ψ = 0)", "HSsmall_psi0": "HSsmall (ψ = 0)", "HS_psi4": "HS (ψ = 4°)"}
MK = {"MCC": "o", "HS_psi0": "s", "HSsmall_psi0": "^", "HS_psi4": "v"}
PXMAT = {"MCC": "MCC_weald", "HS_psi0": "HS_psi0", "HSsmall_psi0": "HSsmall_psi0", "HS_psi4": "HS_psi4"}
FISO = {"MCC": 0.927, "HS_psi0": 0.894, "HSsmall_psi0": 0.894, "HS_psi4": 0.894}   # pc/σ'p e pp/σ'p (manual 2–64/65)
ISO_PY = {"MCC": "MCC", "HS_psi0": "HS (ψ=0)", "HSsmall_psi0": "HSsmall (ψ=0, Li & Dafalias)", "HS_psi4": "HS (ψ=4°)"}

def ler(arq):
    return [r for r in csv.DictReader(l for l in open(arq, encoding="utf-8") if not l.startswith("#"))]
HW, HL = ler("literatura/henkel1956_weald.csv"), ler("literatura/henkel1956_london.csv")
PX = ler("resultados_plaxis_20261205.csv")
PYW, PYL = ler("resultados_python_weald.csv"), ler("resultados_python_london.csv")
PYISO = ler("resultados_af_ocr.csv")

def henkel(ax, H, gr, fator=1.0, pts=True):
    p = [r for r in H if r["grandeza"] == gr and r["tipo"] == "ponto"]
    if pts and p:
        ax.plot([float(r["OCR"]) for r in p], [float(r["valor"]) * fator for r in p], "o", ms=5.5, color="#222",
                label="Henkel (1956), ensaios")
    c = [r for r in H if r["grandeza"] == gr and r["tipo"] == "curva"]
    ax.plot([float(r["OCR"]) for r in c], [float(r["valor"]) * fator for r in c], color="#222", lw=2.4,
            label="Henkel (1956), curva média")

def eixo(ax, xmax=12):
    ax.set_xscale("log"); t = [1, 1.5, 2, 3, 4, 6, 10]
    ax.set_xticks(t); ax.set_xticklabels([str(x).replace(".", ",") for x in t]); ax.set_xlim(0.95, xmax)

def bandas(ax):
    for nome, v0, v1, x0, x1 in [("NA (Skempton)", 0.5, 1.0, 1.0, 1.3), ("lev. pré-adensada", 0.0, 0.5, 1.3, 4.0),
                                 ("fort. pré-adensada", -0.5, 0.0, 4.0, 12.0)]:
        ax.add_patch(plt.Rectangle((x0, v0), x1 - x0, v1 - v0, color="#9c9c9c", alpha=0.15, lw=0))
        na = nome.startswith("NA")
        ax.text(np.sqrt(x0 * x1), v1 - 0.03 if na else v0 + 0.03, nome, ha="center", va="top" if na else "bottom",
                fontsize=8, color="#555")
    ax.axhline(0, color="#444", lw=0.8)

# ---------------- Fig. 7: su/σ'c
fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 5.2), sharey=True)
for ax, H, PY, nome, S, m in [(a1, HW, PYW, "Weald Clay", 0.295, 0.574), (a2, HL, PYL, "London Clay", 0.252, 0.499)]:
    henkel(ax, H, "qf_s3c", 0.5, pts=False)
    o = np.geomspace(1, 10, 50)
    ax.plot(o, S * o ** m, color="#222", ls=(0, (4, 2)), lw=1.4, label=f"SHANSEP ajustado: su/σ'c = {S:.2f}·OCR^{m:.2f}".replace(".", ","))
    for mod in COR:
        if nome == "Weald Clay":
            xs = sorted([r for r in PX if r["material"] == PXMAT[mod]], key=lambda r: float(r["OCR"]))
            ax.plot([float(r["OCR"]) for r in xs], [float(r["q_fim"]) / (2 * float(r["p0"])) for r in xs], ls="-",
                    marker=MK[mod], ms=4.5, lw=2, color=COR[mod], label="PLAXIS " + ROT[mod])
        else:
            xs = sorted([r for r in PY if r["modo"] == "plaxis" and r["modelo"] == mod], key=lambda r: float(r["OCR"]))
            ax.plot([float(r["OCR"]) for r in xs], [float(r["q20_p0"]) / 2 for r in xs], ls="--", lw=2,
                    color=COR[mod], label="Python (modo PLAXIS) " + ROT[mod])
    eixo(ax, 10.5); ax.set_xlabel("OCR"); ax.set_ylim(0.2, 1.5)
    ax.set_title(f"({'a' if ax is a1 else 'b'}) {nome}", loc="left", fontsize=11)
    ax.legend(fontsize=7.5, loc="upper left", frameon=False)
a1.set_ylabel("su / σ'c = (σ1 − σ3)f / 2σ'c")
fig.text(0.01, 0.005, "εa = 20%; OCR nominal do SoilTest. London Clay: Python em modo PLAXIS (campanha do SoilTest pendente).",
         fontsize=7.5, color="#666")
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig("fig7_su_shansep.png", dpi=200)

# ---------------- Fig. 8: Af final
fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 5.4), sharey=True)
for ax in (a1, a2):
    bandas(ax); henkel(ax, HW, "Af")
for mod in COR:
    xs = sorted([r for r in PX if r["material"] == PXMAT[mod]], key=lambda r: float(r["OCR"]))
    o = np.array([float(r["OCR"]) for r in xs]); af = [float(r["Af_20"]) for r in xs]
    a1.plot(o, af, marker=MK[mod], ls="none", ms=6, mfc="white", mew=1.8, color=COR[mod], label="PLAXIS " + ROT[mod])
    py = sorted([r for r in PYW if r["modo"] == "plaxis" and r["modelo"] == mod], key=lambda r: float(r["OCR"]))
    a1.plot([float(r["OCR"]) for r in py], [float(r["Af_20"]) for r in py], "-", lw=1.8, color=COR[mod],
            label="Python (modo PLAXIS) " + ROT[mod])
    a2.plot(np.maximum(o * FISO[mod], 1.0), af, marker=MK[mod], ls="none", ms=6, mfc="white", mew=1.8, color=COR[mod])
    pi = sorted([r for r in PYISO if r["modelo"] == ISO_PY[mod]], key=lambda r: float(r["OCR"]))
    a2.plot([float(r["OCR"]) for r in pi], [float(r["Af_20"]) for r in pi], "-", lw=1.8, color=COR[mod],
            label="Python (caminho isotrópico real) " + ROT[mod])
for ax, t, xl in [(a1, "(a) OCR nominal do SoilTest (σ'p = OCR·σ'c, vertical)", "OCR nominal"),
                  (a2, "(b) OCR isotrópico equivalente (pc/σ'c ou pp/σ'c)", "OCR isotrópico")]:
    eixo(ax); ax.set_xlabel(xl); ax.set_title(t, loc="left", fontsize=10.5)
a1.set_ylabel("Af = Δu / Δ(σ1 − σ3) na ruptura"); a1.set_ylim(-0.6, 1.15)
a1.legend(fontsize=7, loc="lower left", frameon=False, ncol=1)
h, l = a2.get_legend_handles_labels(); a2.legend(h[2:], l[2:], fontsize=7, loc="lower left", frameon=False)
fig.text(0.01, 0.005, "Weald Clay. Pontos: PLAXIS 3D SoilTest (CIU, εa = 20%). Em (b) o OCR do PLAXIS foi convertido por "
         "pc = 0,927·σ'p (MCC, eq. 2–65) e pp = 0,894·σ'p (HS, α = 0,78).", fontsize=7.5, color="#666")
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig("fig8_af_ocr_final.png", dpi=200)
print("ok")
