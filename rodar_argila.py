"""CIU em Python para uma argila (weald | london), nos dois modos:
iso   = caminho isotrópico real (carrega a p'máx e descarrega a p'máx/OCR), B = 1;
plaxis = inicialização do SoilTest (σ'p = OCR·σ'c vertical no K0nc; γp pré-endurecido; HSsmall com γ0,7·2) e B = 0,987.
Uso: python rodar_argila.py london   ->  resultados_python_<argila>.csv"""
import csv, sys, time, numpy as np
import modelos as Mo
from argila import parametros

PMAX = 828.0
B = 0.32887 * 3
OCRS = [1, 1.1, 1.2, 1.3, 1.5, 2, 2.5, 3, 4, 5, 6, 7, 8, 9, 10]


def fabricas(a):
    HSB = a["HSB"]
    return {
        "MCC": lambda: Mo.MCC(a["lam"], a["kap"], a["M"], 0.2, a["N"]),
        "HS_psi0": lambda: Mo.HS(psi=0.0, **HSB),
        "HSsmall_psi0": lambda: Mo.HS(psi=0.0, **HSB, small=True, G0ref=a["G0ref"], g07=a["g07"],
                                      regra_psi="li_dafalias", masing=2.0),
        "HS_psi4": lambda: Mo.HS(psi=4.0, **HSB),
    }


def resumo(out):
    q, du = out["q"], out["du"]
    i = int(np.argmax(q))
    return dict(Af_20=du[-1] / q[-1], Af_qmax=du[i] / q[i], q20=q[-1], qmax=q[i], p20=out["p"][-1])


def ensaio(mod, ocr, modo):
    p0 = PMAX / ocr
    if modo == "plaxis":
        s, st = Mo.estado_plaxis(mod, p0, PMAX)
    else:
        s, st = mod.estado_inicial(50.0)
        s, st = Mo.carregar_isotropico(mod, s, st, PMAX, 2000)
        if ocr > 1:
            s, st = Mo.carregar_isotropico(mod, s, st, p0, 2000)
        if hasattr(mod, "zerar_historia"):
            st = mod.zerar_historia(st)
    out, _, _ = Mo.triaxial_nd(mod, s, st, 0.20)
    r = resumo(out)
    if modo == "plaxis":
        r["Af_20"] *= B; r["Af_qmax"] *= B
    r.update(q20_p0=r["q20"] / p0, qmax_p0=r["qmax"] / p0)
    return r


if __name__ == "__main__":
    nome = sys.argv[1] if len(sys.argv) > 1 else "london"
    modos = sys.argv[2].split(",") if len(sys.argv) > 2 else ["iso", "plaxis"]
    a = parametros(nome)
    fab = fabricas(a)
    arq = f"resultados_python_{nome}.csv"
    with open(arq, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["argila", "modo", "modelo", "OCR", "Af_20", "Af_qmax", "q20_p0", "qmax_p0"])
        for modo in modos:
            for m, F in fab.items():
                for o in OCRS:
                    t = time.time()
                    r = ensaio(F(), o, modo)
                    w.writerow([nome, modo, m, o, round(r["Af_20"], 4), round(r["Af_qmax"], 4),
                                round(r["q20_p0"], 4), round(r["qmax_p0"], 4)])
                    f.flush()
                    print(f"{nome} {modo:6s} {m:13s} OCR {o:4g}  Af {r['Af_20']:+.3f}  q/p0 {r['q20_p0']:.3f}  "
                          f"{time.time() - t:.0f}s", flush=True)
    print("ok", arq)
