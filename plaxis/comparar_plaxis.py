"""Compara o Af do PLAXIS com o do Python (resultados_af_ocr.csv) e gera fig4 + validacao_plaxis.md.
Uso: python plaxis/comparar_plaxis.py [pasta_resultados]   (padrão: plaxis/resultados)"""
import csv, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
pasta = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, "resultados")

PAR = {  # PLAXIS -> variantes do Python que ele deve reproduzir
    "MC": [],
    "MCC": ["MCC"],
    "HS_psi0": ["HS (ψ=0)"],
    "HSsmall_psi0": ["HSsmall (ψ=0, regra do HS)", "HSsmall (ψ=0, Li & Dafalias)"],
    "HS_psi4": ["HS (ψ=4°)"],
}
COR = {"MC": "#9c9c9c", "MCC": "#1566d1", "HS_psi0": "#f47230", "HSsmall_psi0": "#00b894", "HS_psi4": "#ee7fac"}

py = {}
for r in csv.DictReader(open(os.path.join(RAIZ, "resultados_af_ocr.csv"), encoding="utf-8")):
    py[(r["modelo"], float(r["OCR"]))] = r
px = {}
for r in csv.DictReader(open(os.path.join(pasta, "resultados_plaxis.csv"), encoding="utf-8")):
    if r.get("Af_20"):
        px[(r["modelo"], float(r["OCR"]))] = r          # a última linha vale (reexecuções)

linhas, md = [], ["# Validação PLAXIS × Python — Af × OCR", "",
                  "| modelo PLAXIS | OCR | Af PLAXIS (εa fim) | εa fim | variante Python | Af Python (20%) | ΔAf |",
                  "|---|---|---|---|---|---|---|"]
for (m, o), r in sorted(px.items()):
    a = float(r["Af_20"])
    if m == "MC":
        md.append(f"| MC | {o:g} | {a:+.3f} | {float(r['ea_fim']):.3f} | teoria (1/3) | +0.333 | {a - 1/3:+.3f} |")
    for var in PAR.get(m, []):
        b = py.get((var, o))
        if b:
            d = a - float(b["Af_20"])
            linhas.append((m, o, var, a, float(b["Af_20"]), d))
            md.append(f"| {m} | {o:g} | {a:+.3f} | {float(r['ea_fim']):.3f} | {var} | {float(b['Af_20']):+.3f} | {d:+.3f} |")

md += ["", "Meta: |ΔAf| < 0,02. No HSsmall, a variante do Python que bater indica qual regra de dilatância o PLAXIS usa."]
open(os.path.join(pasta, "validacao_plaxis.md"), "w", encoding="utf-8").write("\n".join(md))
print("\n".join(md))

fig, ax = plt.subplots(figsize=(8.2, 5.2))
mods = sorted({m for m, _ in px})
for m in mods:
    os_ = sorted(o for mm, o in px if mm == m)
    ax.plot(os_, [float(px[(m, o)]["Af_20"]) for o in os_], "o", ms=8, mfc="white", mew=2,
            color=COR.get(m, "#444"), label=f"PLAXIS {m}")
    for var in PAR.get(m, []):
        ob = sorted(o for vv, o in py if vv == var)
        ax.plot(ob, [float(py[(var, o)]["Af_20"]) for o in ob], "-" if "Li" not in var else "--",
                lw=1.8, color=COR.get(m, "#444"), label=f"Python {var}")
ax.axhline(0, color="#444", lw=0.8)
ax.set_xscale("log"); ax.set_xticks([1, 1.5, 2, 3, 4, 5, 7, 10]); ax.set_xticklabels(["1", "1,5", "2", "3", "4", "5", "7", "10"])
ax.set_xlabel("OCR"); ax.set_ylabel("Af (εa = 20%)")
ax.set_title("PLAXIS 2D (pontos) × implementação em Python (linhas)", loc="left", fontsize=11)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(color="#e6e6e6", lw=0.6)
ax.legend(fontsize=7.5, frameon=False, ncol=2)
fig.tight_layout(); fig.savefig(os.path.join(pasta, "fig4_plaxis_x_python.png"), dpi=200)
print("figura:", os.path.join(pasta, "fig4_plaxis_x_python.png"))
