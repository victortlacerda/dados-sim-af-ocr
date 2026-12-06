# Análise — campanha PLAXIS 3D SoilTest × Python (05/12/2026)

Campanha: `plaxis_soiltest\soiltest_saida\campanha_20261205_170409` — 63 CIU, todos convergiram até εa = 20%.
Cópia do resumo: `resultados_plaxis_20261205.csv`; figura: `fig5_plaxis_af_ocr.png`.

## Tabela (Af em εa = 20%)
| OCR | MCC | HS ψ=0 | HSsmall ψ=0 | HS ψ=4° |
|---|---|---|---|---|
| 1 | +1,063 | +0,694 | +0,845 | +0,538 |
| 1,1 | +1,037 | +0,694 | +0,845 | +0,538 |
| 1,2 | +0,926 | +0,628 | +0,772 | +0,479 |
| 1,3 | +0,829 | +0,554 | +0,708 | +0,412 |
| 1,5 | +0,669 | +0,428 | +0,708 | +0,296 |
| 2 | +0,395 | +0,329 | +0,708 | +0,087 |
| 2,5 | +0,219 | +0,329 | +0,708 | −0,048 |
| 3 | +0,095 | +0,329 | +0,708 | −0,066 |
| 4 | −0,070 | +0,329 | +0,708 | −0,066 |
| 6 | −0,251 | +0,329 | +0,708 | −0,066 |
| 10 | −0,415 | +0,329 | +0,708 | −0,066 |

MC (controle, σ'c = 828, 207 e 82,8 kPa): Af = 0,329 nos três.

## O que a campanha mostra
1. **B do Undrained A**: o MC dá 0,329 e não 1/3 → B = 0,987 (água com νu = 0,495). Todo Af do PLAXIS sai
   ~1,3% menor que o do Python (que usa B = 1). Liga direto com o estudo do B (dados-sim-skempton).
2. **MCC confirmado**: NA 1,063 (Python 1,067). Af zera em OCR ≈ 3,5 (Henkel: 3–4) e chega a −0,42 em OCR 10.
   O desvio de +0,02 a +0,09 em relação ao Python some ao trocar o OCR nominal pelo equivalente isotrópico:
   invertendo a solução fechada (com B), o PLAXIS se comporta como OCR_iso ≈ 0,92–0,94·OCR. No SoilTest o OCR
   entra como σ'p vertical e o PLAXIS converte em pc pelo seu estado K0nc; no MCC o K0NC é **somente leitura**
   (o script não conseguiu fixar 0,609), então o K0nc interno é outro.
3. **HS ψ = 0 confirmado**: NA 0,694 (Python 0,688); OCR ≥ 2 → 0,329 = B/3 exato. A transição fica deslocada
   (OCR 1,1 ainda se comporta como NA) porque pp = 0,89·σ'p no estado K0nc (α = 0,78). Com essa inicialização
   no Python ("modo PLAXIS": pp e γp tirados do estado K0nc em σ'p), o Python dá 0,690 / 0,617 / 0,414 / 0,333
   em OCR 1 / 1,2 / 1,5 / 4, contra 0,694 / 0,628 / 0,428 / 0,329 no PLAXIS (|Δ| ≤ 0,015).
4. **HSsmall NÃO é igual ao HS — achado principal**: o PLAXIS dá 0,845 na NA e **0,708 constante a partir de
   OCR 1,3**. É contração por dilatância mobilizada (Li & Dafalias modificada) abaixo de φcv, que o HS não tem.
   O "achado 4" do Python (HSsmall = HS) estava errado; a variante Li & Dafalias reconstruída, com a
   inicialização do PLAXIS, dá 0,880 / 0,797 / 0,666 / 0,666 (|Δ| ≤ 0,04) — mesma física, constantes ainda a
   acertar. Consequência: em argila pré-adensada o HSsmall erra mais que o HS (Af ≈ 0,7 em vez de negativo).
5. **HS ψ = 4°**: Af negativo a partir de OCR 2,5 (−0,066, constante para OCR ≥ 3), mas q não estabiliza
   (o próprio script avisa: resistência não drenada sem limite) e o valor depende da deformação de leitura.
   A diferença para o Python antigo (+0,085) vem da inicialização: no PLAXIS o σ'p já "abre" a superfície de
   cisalhamento, o ensaio fica elástico até o MC e toda a deformação restante dilata. No "modo PLAXIS" o Python
   vai para −0,025 em OCR 4.
6. **Autossemelhança**: com m = 1 e c' ≈ 0, todos os HS ficam constantes depois que o cap sai do caminho
   (OCR ≥ 1,3–3). Só o MCC reproduz a tendência de Skempton/Henkel com o OCR.

## Conclusão para o artigo
- MCC: reproduz Af × OCR clássico (dentro das faixas de Skempton; zero em 3,5).
- HS (ψ = 0): Af = B/3 para qualquer OCR ≥ 2 → subestima o su de argilas pré-adensadas (não dilata).
- HSsmall (ψ = 0): Af ≈ 0,71 para qualquer OCR ≥ 1,3 → o pior dos três no pré-adensado.
- HS (ψ > 0): consegue Af < 0, mas sem tendência com OCR e com su ilimitado.
- Detalhes de montagem que mudam o número (e precisam ir no artigo): B do Undrained A; σ'p vertical → pc/pp
  pelo K0nc; pré-endurecimento da superfície de cisalhamento.

## "Modo PLAXIS" no Python — fechamento (05/12, com o Material Models Manual 2025.1)
Três detalhes do manual explicam as diferenças:
- **eq. 2–64 a 2–66**: σ'p vertical vira estado K0nc (σ'p; K0nc·σ'p) e daí pc/pp. No **MCC** o K0nc vem de M
  pela **eq. 2–65** (Brinkgreve 1994): K0nc = 0,745 → pc = 0,927·σ'p (o fator 0,92–0,94 inferido antes).
- **eq. 7–11**: no HSsmall o γ0,7 é multiplicado por 2 em todo o carregamento (regra de Masing).
- **eqs. 7–19 a 7–23**: a dilatância de Li & Dafalias do HSsmall (igual à reconstruída) vale sempre que o
  Rowe dá ψm < 0; limite inferior sen φm ≥ sen φ / (2 − sen φ).

`modo_plaxis.py` aplica isso + superfície de cisalhamento pré-endurecida + B = 0,987 (resultado em
`modo_plaxis_x_soiltest.csv`). Diferença máxima Python × SoilTest (60 ensaios):

| material | máx. diferença de Af | onde |
|---|---|---|
| MCC | 0,011 | NA (OCR ≥ 2: ≤ 0,004) |
| HS ψ=0 | 0,022 | OCR 1,3 (OCR ≥ 2: 0,000) |
| HSsmall ψ=0 | 0,051 | OCR ≥ 1,5 (Python 0,657 × PLAXIS 0,708); NA 0,023 |
| HS ψ=4° | 0,041 | OCR ≥ 3 (−0,025 × −0,066; depende de εa, su sem limite) |

MCC e HS fechados (meta de 0,02 atingida, salvo HS em OCR 1,3 com 0,022). Resíduo no HSsmall pré-adensado e no
HS com ψ > 0: provavelmente o pré-endurecimento da superfície de cisalhamento (o manual não detalha como o
SoilTest inicializa γp). Não muda nenhuma conclusão: o HSsmall fica em Af ≈ 0,66–0,71 em qualquer OCR ≥ 1,5.

## Comparação com Henkel (1956) — Weald Clay (06/12)
Digitalização manual das Figs. 5 e 7 de Henkel (1956), Géotechnique 6(4) (`literatura/henkel1956_weald.csv`,
incerteza ~±0,01 em Af). Mesma argila dos parâmetros (Yu 1998), adensamento isotrópico, σ'max 30–120 lb/in².
Figura: `fig6_plaxis_x_henkel.png`. Valores no PLAXIS em εa = 20%, OCR nominal.

| OCR | Af Henkel | MCC | HS ψ=0 | HSsmall | HS ψ=4° | q/σ'c Henkel | MCC | HS ψ=0 | HSsmall | HS ψ=4° |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | +0,94 | +1,06 | +0,69 | +0,85 | +0,54 | 0,57 | 0,54 | 0,66 | 0,60 | 0,74 |
| 2 | +0,33 | +0,40 | +0,33 | +0,71 | +0,09 | 0,90 | 0,85 | 0,88 | 0,66 | 1,11 |
| 4 | 0,00 | −0,07 | +0,33 | +0,71 | −0,07 | 1,32 | 1,41 | 0,88 | 0,66 | 1,34 |
| 6 | −0,16 | −0,25 | +0,33 | +0,71 | −0,07 | 1,67 | 1,90 | 0,88 | 0,66 | 1,34 |
| 10 | −0,27 | −0,41 | +0,33 | +0,71 | −0,07 | 2,11 | 2,75 | 0,88 | 0,66 | 1,34 |

- **MCC acompanha Henkel** em Af até OCR ≈ 4 (zero em 3,5 × 4 medido) e depois exagera a dilatância
  (−0,41 × −0,27 em OCR 10). Em q/σ'c acerta até OCR 4 e superestima acima (+30% em OCR 10): é o lado seco sem
  superfície de Hvorslev.
- **HS e HSsmall não ganham resistência relativa com o OCR**: q/σ'c fica em 0,88 (HS) e 0,66 (HSsmall) a partir
  de OCR 2, contra 2,11 medido em OCR 10 → su subestimado em 58% (HS) e 69% (HSsmall). É a consequência prática
  de Af = 1/3 e 0,71.
- **HS ψ = 4°** acerta Af e q/σ'c em torno de OCR 2–4 por coincidência, mas fica constante depois (q/σ'c 1,34).
- Henkel na NA: Af = 0,94 e q/σ'c = 0,57; o MCC com os parâmetros de Yu (1998) dá 1,06 e 0,54 — os parâmetros são
  coerentes com a argila do ensaio.

## su/σ'c × OCR e SHANSEP (06/12) — `fig7_su_shansep.png`
SHANSEP ajustado a Henkel (1956), OCR 1–10 (su = (σ1 − σ3)f/2, σ'c = pressão de adensamento atual):
Weald su/σ'c = 0,295·OCR^0,57; London su/σ'c = 0,252·OCR^0,50. No MCC a teoria dá m = Λ (0,73 Weald; 0,61 London),
maior que o medido → superestima o su em OCR alto.

Erro do su em relação a Henkel (Weald: PLAXIS SoilTest; London: Python em modo PLAXIS, SoilTest pendente):

| OCR | Weald MCC | HS ψ=0 | HSsmall | HS ψ=4° | London MCC | HS ψ=0 | HSsmall | HS ψ=4° |
|---|---|---|---|---|---|---|---|---|
| 1 | −5% | +16% | +6% | +29% | −3% | +12% | +7% | +24% |
| 2 | −5% | −3% | −27% | +23% | −7% | −10% | −19% | +15% |
| 4 | +7% | −33% | −50% | +2% | 0% | −36% | −43% | −19% |
| 6 | +14% | −47% | −61% | −20% | +11% | −45% | −51% | −31% |
| 10 | +30% | −58% | −69% | −36% | +28% | −54% | −59% | −41% |

O padrão se repete nas duas argilas: o HS e o HSsmall subestimam o su a partir de OCR ≈ 2–3 (−55 a −70% em OCR 10),
e o MCC superestima acima de OCR ≈ 4 (+30% em OCR 10).

## London Clay (06/12) — Python; campanha do SoilTest pronta (`5_soiltest_london.bat`)
Parâmetros tirados só de Henkel (1956/1959), ver `literatura/parametros_argilas.md`: λ = 0,148, κ = 0,057, M = 0,71
(φ' = 18,4°); cap do HS calibrado (α = 0,617; H = 2253 kPa). Henkel: Af = 0,97 (NA) → 0 em OCR ≈ 5 → −0,13 em OCR 10.

| OCR | Henkel | MCC | HS ψ=0 | HSsmall | HS ψ=4° | (Python, modo PLAXIS) |
|---|---|---|---|---|---|---|
| 1 | +0,97 | +1,07 | +0,68 | +0,78 | +0,51 | |
| 2 | +0,37 | +0,37 | +0,33 | +0,50 | +0,01 | |
| 4 | +0,04 | −0,13 | +0,33 | +0,50 | +0,01 | |
| 10 | −0,13 | −0,53 | +0,33 | +0,50 | +0,01 | |

A London Clay dilata menos que a Weald, e o MCC exagera mais a dilatância (−0,53 × −0,13 em OCR 10).

## Fig. 8 — figura final de Af × OCR (`fig8_af_ocr_final.png`)
(a) OCR nominal do SoilTest: pontos do PLAXIS + Python em modo PLAXIS + Henkel + faixas de Skempton.
(b) OCR isotrópico equivalente (PLAXIS convertido por pc = 0,927·σ'p no MCC e pp = 0,894·σ'p no HS) + Python com o
caminho isotrópico real (carga e descarga, como no ensaio de Henkel). No HSsmall a diferença entre (a) e (b) não é só
de escala: o caminho real não pré-endurece a superfície de cisalhamento e dá Af maior (0,86 × 0,71).

## Critério de ruptura e CK0U nas fontes
- **Henkel (1959, p. 123)**: ruptura no máximo de (σ1 − σ3); adensamento isotrópico (σ'max 30, 60 e 120 lb/in²).
- **Bishop & Henkel (1962, p. 11–13 e 18)**, livro escaneado (OCR): o critério padrão do livro também é o máximo da
  tensão desviadora; o máximo da razão σ'1/σ'3 fica como alternativa, com diferença pequena em c' e φ'. Alertam que,
  em argila remoldada que escoa a tensão constante, parar o ensaio em 10% ou 20% de εa pode subestimar a resistência.
  Na p. 18 repetem o resultado de Henkel: Af cai de ~1 na NA para negativo com o OCR, e isso explica o su alto do
  pré-adensado.
- **CK0U**: o livro descreve o ensaio com deformação lateral nula (Ko-test, p. 140–143) e o adensamento anisotrópico
  (p. 156–160), mas **não traz Af × OCR de argila adensada em K0** — a comparação CK0U terá de vir de outras fontes
  (ex.: Ladd e colaboradores, MIT).
- **Dado útil**: na Tabela 11 (p. 143), "clay, remoulded", com 40% de fração argila e atividade 0,60 (os números da
  Weald Clay em Henkel 1959), tem **K0 = 0,70** medido em ensaio drenado. O 1 − sen φ' usado no HS dá 0,61, e o MCC do
  PLAXIS deduz 0,745 de M. Isso vale um teste de sensibilidade ao K0nc no HS.
- **No PLAXIS** a leitura foi em εa = 20%. No MCC e no HS ψ=0, q quase não sobe mais nesse ponto, então o critério é
  compatível com o de Henkel. No HS ψ=4° não há máximo (su sem limite).
