# Validação PLAXIS SoilTest × Python — Af × OCR

Campanha: `campanha_20261206_110440`

| material | OCR | Af PLAXIS (fim) | Af equilíbrio | εa fim % | Python (modo PLAXIS) | Af Python | ΔAf |
|---|---|---|---|---|---|---|---|
| MCC_london | 1 | +1.076 | +1.076 | 20.0 | london MCC | +1.067 | +0.008 |
| MCC_london | 1.1 | +1.008 | +1.008 | 20.0 | london MCC | +1.000 | +0.008 |
| MCC_london | 1.2 | +0.899 | +0.899 | 20.0 | london MCC | +0.892 | +0.007 |
| MCC_london | 1.3 | +0.805 | +0.805 | 20.0 | london MCC | +0.798 | +0.006 |
| MCC_london | 1.5 | +0.647 | +0.647 | 20.0 | london MCC | +0.642 | +0.005 |
| MCC_london | 2 | +0.369 | +0.369 | 20.0 | london MCC | +0.366 | +0.003 |
| MCC_london | 2.5 | +0.185 | +0.185 | 20.0 | london MCC | +0.183 | +0.002 |
| MCC_london | 3 | +0.052 | +0.052 | 20.0 | london MCC | +0.051 | +0.001 |
| MCC_london | 4 | -0.129 | -0.129 | 20.0 | london MCC | -0.128 | -0.001 |
| MCC_london | 5 | -0.249 | -0.249 | 20.0 | london MCC | -0.247 | -0.002 |
| MCC_london | 6 | -0.335 | -0.335 | 20.0 | london MCC | -0.333 | -0.002 |
| MCC_london | 7 | -0.401 | -0.401 | 20.0 | london MCC | -0.398 | -0.002 |
| MCC_london | 8 | -0.452 | -0.452 | 20.0 | london MCC | -0.450 | -0.003 |
| MCC_london | 9 | -0.494 | -0.494 | 20.0 | london MCC | -0.492 | -0.002 |
| MCC_london | 10 | -0.529 | -0.529 | 20.0 | london MCC | -0.527 | -0.002 |

Meta: |ΔAf| < 0,02 (Python em modo PLAXIS: σ'p no K0nc, γp pré-endurecido, γ0,7·2 no HSsmall, B = 0,987).
No SoilTest o OCR vira PreconsolidationPressure = OCR × σ'v0 (vertical); o PLAXIS converte em pc/pp pelo
estado K0nc, então o OCR isotrópico equivalente pode diferir um pouco do nominal (MCC ≈ 0,99·OCR; HS ≈ 0,89·OCR
com α = 0,78). Se aparecer desvio sistemático só nos OCR baixos, é isso.