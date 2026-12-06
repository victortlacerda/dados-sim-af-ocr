"""Parâmetros por argila (Weald e London) para o Python e para a campanha do SoilTest."""
import numpy as np

ARGILAS = {
    "weald": dict(lam=0.093, kap=0.025, M=0.90, v=1.6, N=2.06 + (0.093 - 0.025) * np.log(2), g07=2e-4,
                  alpha=0.778, Hc=2558.0),
    "london": dict(lam=0.148, kap=0.057, M=0.71, v=1.85, N=1.77 + 0.148 * np.log(828.0), g07=3e-4,
                   alpha=0.617, Hc=2253.0),
}


def parametros(nome):
    a = dict(ARGILAS[nome])
    sphi = 3 * a["M"] / (6 + a["M"])
    a["phi"] = float(np.degrees(np.arcsin(sphi)))
    a["K0nc"] = 1 - sphi
    v = a["v"]
    a["HSB"] = dict(phi=a["phi"], E50ref=v * 100 / a["lam"], Eoedref=v * 100 / a["lam"],
                    Eurref=1.8 * v * 100 / a["kap"], nur=0.2, m=1.0, pref=100.0, Rf=0.9,
                    alpha=a["alpha"], Hc=a["Hc"])
    a["G0ref"] = 3 * a["HSB"]["Eurref"] / 2.4
    return a
