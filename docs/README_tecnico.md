> Manual técnico original do repositório (antes era o README da raiz). O README da raiz agora traz a introdução e o rascunho do artigo.

# dados-sim-af-ocr — Af × OCR em ensaios CIU sintéticos (MCC × HS × HSsmall)

Ensaios triaxiais CU com adensamento isotrópico (CIU), OCR de 1 a 10, simulados em ponto material
com o Cam-Clay Modificado (MCC), o Hardening Soil (HS) e o HS small (HSsmall), comparados com as
faixas clássicas de Skempton (1954) e com o resultado de Henkel na Weald clay.

## Resultado principal (PLAXIS 3D SoilTest, 05/12/2026 — ver `ANALISE_PLAXIS.md` e `fig5_plaxis_af_ocr.png`)
| OCR | MCC | HS ψ=0 | HSsmall ψ=0 | HS ψ=4° |
|---|---|---|---|---|
| 1 | +1,06 | +0,69 | +0,85 | +0,54 |
| 2 | +0,40 | +0,33 | +0,71 | +0,09 |
| 4 | −0,07 | +0,33 | +0,71 | −0,07 |
| 10 | −0,42 | +0,33 | +0,71 | −0,07 |

Só o MCC segue Skempton/Henkel (Af zera em OCR ≈ 3,5). HS: Af = B/3 para OCR ≥ 2. HSsmall: Af ≈ 0,71 para
OCR ≥ 1,3 (contração de Li & Dafalias). B = 0,987 no Undrained A (MC dá 0,329).

Python × PLAXIS: com o "modo PLAXIS" (`python modo_plaxis.py`, inicialização do SoilTest pelo manual), a diferença
máxima de Af é 0,011 no MCC, 0,022 no HS, 0,051 no HSsmall pré-adensado e 0,041 no HS ψ=4° (`modo_plaxis_x_soiltest.csv`).

## Como rodar
```
pip install numpy scipy matplotlib
python calibra_hs.py   # calibra α e H do cap do HS pelo oedômetro (K0nc e Eoed)
python rodar.py        # 15 OCR × 5 variantes -> resultados_af_ocr.csv e curvas.json (~3 min)
python figuras.py      # fig1_af_ocr.png, fig2_trajetorias.png, fig3_faixa_mcc.png
```

## PLAXIS (validação) — clique duas vezes em `RODAR_TUDO.bat`
Usa o **SoilTest** pelo `soiltest_campanha.py` do repositório **victortlacerda/plaxis3d-automacao**
(validado no PLAXIS 3D 2024.2 real em 12/11/2026), copiado sem mudanças (commit d1b299f) para `plaxis_soiltest\`.

Ordem: Python (referência) → **piloto** no SoilTest (6 ensaios) → comparação → pergunta se segue →
campanha completa (63 CIU) → comparação final.

| arquivo | faz |
|---|---|
| `0_instalar.bat` | numpy, scipy, matplotlib no Python do sistema |
| `1_rodar_python.bat` | calibra_hs.py, rodar.py, figuras.py (log em `logs\1_python.txt`) |
| `2_soiltest_piloto.bat` | MC OCR 1; MCC OCR 1 e 4; HS OCR 1 e 4; HSsmall OCR 4 |
| `3_soiltest_completo.bat` | MC (OCR 1, 4, 10) + MCC, HS ψ=0, HSsmall ψ=0, HS ψ=4° × 15 OCR |
| `4_comparar.bat` | `resultados_plaxis.csv`, `validacao_plaxis.md` e `fig4_plaxis_x_python.png` na pasta da campanha |

Precisa do **PLAXIS 3D Input** (o SoilTest abre a partir dele). O `rodar_soiltest.py` pede a senha do servidor
uma vez (não grava), conecta na porta 10000 e, se o Input não estiver aberto, abre com o servidor e espera
você aceitar a licença; sem projeto aberto, cria um vazio. Os materiais vêm de `plaxis_soiltest\materiais_af_ocr.csv`
e os ensaios de `campanha_af_ocr.csv` (gerados por `gerar_campanha.py`). Saída em
`plaxis_soiltest\soiltest_saida\campanha_<data>\` (relatório HTML do próprio plaxis3d-automacao + CSV por ensaio).

Diferença de montagem em relação ao Python: no SoilTest o OCR entra como `PreconsolidationPressure = OCR × σ'v0`
(tensão vertical) e o PLAXIS converte em pc/pp pelo estado K0nc. Com K0nc = 0,609, o OCR isotrópico equivalente é
≈ 0,99·OCR no MCC e ≈ 0,89·OCR no HS (α = 0,78). c' = 0,1 kPa no PLAXIS. A pasta `plaxis\` (tentativa pelo Input
do 2D) ficou obsoleta e pode ser apagada.

## Ensaio simulado
- Adensamento isotrópico até p'máx = 828 kPa (120 lb/in², como em Henkel), descarregamento até p'máx/OCR.
- Cisalhamento não drenado: σ3 total constante, B = 1, volume constante, até εa = 20%.
- Af = Δu / Δ(σ1 − σ3) em três critérios: q máximo, obliquidade máxima (σ'1/σ'3) e εa = 20%.
- OCR: 1; 1,1; 1,2; 1,3; 1,5; 2; 2,5; 3; 4; 5; 6; 7; 8; 9; 10.

## Parâmetros (Weald clay, Yu 1998, salvo ν)
| | valor |
|---|---|
| λ, κ, M | 0,093; 0,025; 0,9 (φ' = 23,0°) |
| Γ (v no CSL a 1 kPa) | 2,06 |
| ν (MCC) e νur (HS) | 0,2 |
| HS: E50ref = Eoedref | v·pref/λ = 1720 kPa (v = 1,6) |
| HS: Eurref | 1,8·v·pref/κ = 11 520 kPa (mesma elasticidade do MCC) |
| HS: m, pref, Rf, c', K0nc | 1,0; 100 kPa; 0,9; 0; 1 − sin φ' = 0,609 |
| HS: cap (calibrado) | α = 0,778; H = 2558 kPa (resíduo < 0,05% em Eoed e K0nc) |
| HSsmall: G0ref, γ0,7 | 3·Gurref = 14 400 kPa; 2×10⁻⁴ |

## Verificação
- MCC × solução fechada no estado crítico, Af = 1/3 + [1 − (OCR/2)^Λ] / [M (OCR/2)^Λ], Λ = (λ − κ)/λ:
  erro < 0,001 em todos os OCR (εa = 20% já está no estado crítico).
- HS: cap reproduz K0nc = 0,609 e Eoed = Eoedref no oedômetro.

## Resultados (Af)
| OCR | MCC (εa 20% ≈ estado crítico) | MCC (q máx) | HS ψ=0 | HSsmall ψ=0 (regra HS) | HSsmall ψ=0 (Li & Dafalias)* | HS ψ=4° (εa 20%) |
|---|---|---|---|---|---|---|
| 1 | +1,07 | +1,07 | +0,69 | +0,69 | +0,94 | +0,58 |
| 1,5 | +0,59 | +0,59 | +0,33 | +0,33 | +0,86 | +0,23 |
| 2 | +0,33 | +0,33 | +0,33 | +0,33 | +0,86 | +0,09 |
| 3 | +0,05 | +0,33 | +0,33 | +0,33 | +0,86 | +0,09 |
| 4 | −0,11 | +0,22 | +0,33 | +0,33 | +0,86 | +0,09 |
| 7 | −0,33 | 0,00 | +0,33 | +0,33 | +0,86 | +0,09 |
| 10 | −0,44 | −0,10 | +0,33 | +0,33 | +0,86 | +0,09 |

\* Regra de dilatância do HSsmall do PLAXIS (Li & Dafalias modificada) reconstruída a partir da equação
publicada por terceiros. O SoilTest confirmou a contração (Af ≈ 0,71), mas as constantes da reconstrução ainda
diferem (ver `ANALISE_PLAXIS.md`).

Referências clássicas: Skempton (1954) — muito sensível 0,75–1,5; NA 0,5–1; levemente pré-adensada 0–0,5;
fortemente pré-adensada −0,5–0. Henkel (Weald clay): Af ≈ 0 por volta de OCR 3–4, negativo acima.

## Achados
1. **MCC reproduz a tendência clássica**: Af = 1,07 na NA, zero em OCR ≈ 3,3 (Henkel: 3–4) e −0,44 em OCR 10,
   dentro das faixas de Skempton em todo o intervalo. O valor da NA fica um pouco acima de 1 (faixa 0,5–1).
2. **O critério de ruptura muda tudo no MCC pré-adensado**: o q máximo ocorre no pico do lado seco (artefato
   do modelo), e aí Af só zera em OCR ≈ 7. No estado crítico zera em 3,3. A obliquidade máxima dá 1/3 sempre.
3. **HS e HSsmall com ψ = 0 não geram Af negativo**: fora do alcance do cap (OCR ≥ 1,5) a trajetória é vertical
   (Δp' = 0) e Af = 1/3 exatamente, qualquer que seja o OCR. Com m = 1 e c' = 0 a resposta é autossemelhante em p0,
   então o HS "não sabe" o OCR fora do cap. Na NA, Af = 0,69 (dentro de Skempton, abaixo do MCC).
4. ~~HSsmall = HS em Af~~ — **refutado pelo PLAXIS** (05/12): o HSsmall do PLAXIS tem dilatância mobilizada
   contrátil (Li & Dafalias) e dá Af ≈ 0,71 no pré-adensado. Vale só para a variante "regra do HS" do Python.
5. **ψ > 0 baixa o Af mas não cria tendência com OCR**: com ψ = 4°, Af = 0,09 de OCR 2 a 10, e o valor depende da
   deformação em que se lê (a dilatância não tem fim em ensaio não drenado).
6. **HSsmall com Li & Dafalias — confirmado pelo PLAXIS** (0,71 no SoilTest; 0,67–0,86 no Python conforme a
   inicialização): contrai até φcv = φ' e mantém Af alto em qualquer OCR, o contrário do observado.

Implicação prática: análises não drenadas (Undrained A) com HS/HSsmall em argilas pré-adensadas superestimam
a poropressão de ruptura em relação ao comportamento real (Af = 1/3 em vez de negativo) e, portanto,
subestimam su; o MCC acerta a tendência de Af mas superestima a resistência de pico no lado seco.
