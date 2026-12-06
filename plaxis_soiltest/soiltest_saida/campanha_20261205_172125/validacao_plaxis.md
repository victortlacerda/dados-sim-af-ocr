# Validação PLAXIS SoilTest × Python — Af × OCR

Campanha: `campanha_20261205_172125`

| material | OCR | Af PLAXIS (fim) | Af equilíbrio | εa fim % | variante Python | Af Python | ΔAf |
|---|---|---|---|---|---|---|---|
| HS_psi0 | 1 | +0.694 | +0.694 | 20.0 | HS (ψ=0) | +0.688 | +0.006 |
| HS_psi0 | 4 | +0.329 | +0.329 | 20.0 | HS (ψ=0) | +0.333 | -0.004 |
| HSsmall_psi0 | 4 | +0.713 | +0.713 | 20.0 | HSsmall (ψ=0, regra do HS) | +0.333 | +0.380 |
| HSsmall_psi0 | 4 | +0.713 | +0.713 | 20.0 | HSsmall (ψ=0, Li & Dafalias) | +0.860 | -0.147 |
| MCC_weald | 1 | +1.066 | +1.066 | 20.0 | MCC | +1.067 | -0.000 |
| MCC_weald | 4 | -0.069 | -0.069 | 20.0 | MCC | -0.108 | +0.039 |
| MC_ref | 1 | +0.329 | +0.329 | 20.0 | teoria (MC) | +0.333 | -0.004 |

Meta: |ΔAf| < 0,02. No HSsmall, a variante do Python que bater mostra qual regra de dilatância o PLAXIS usa.
No SoilTest o OCR vira PreconsolidationPressure = OCR × σ'v0 (vertical); o PLAXIS converte em pc/pp pelo
estado K0nc, então o OCR isotrópico equivalente pode diferir um pouco do nominal (MCC ≈ 0,99·OCR; HS ≈ 0,89·OCR
com α = 0,78). Se aparecer desvio sistemático só nos OCR baixos, é isso.