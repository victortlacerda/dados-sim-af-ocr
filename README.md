# dados-sim-af-ocr — Af × OCR em ensaios CIU sintéticos (MCC × HS × HSsmall × Henkel)

> Série **artigos-dados** · pasta local `C:\Users\User\artigos-dados\dados-sim-af-ocr` · situação em 06/12/2026: **Python e PLAXIS SoilTest (Weald Clay) concluídos; London Clay no SoilTest em andamento (MCC feito em 06/12)**

## Tema

O parâmetro de poropressão de Skempton na ruptura, **Af**, cai de cerca de 1 na argila normalmente adensada
para valores negativos na argila fortemente pré-adensada (Skempton, 1954; Henkel, 1956). Esse comportamento
controla a resistência não drenada e é exatamente o que os modelos constitutivos usados no dia a dia
(Hardening Soil, HS small) precisam reproduzir em análises não drenadas. O estudo simula ensaios CIU com OCR
de 1 a 10 em três modelos — **Cam-Clay Modificado (MCC)**, **Hardening Soil (HS)** e **HS small** — em Python e
no **PLAXIS 3D SoilTest**, e compara com os ensaios de Henkel (1956) na **Weald Clay** e na **London Clay**.

## Objetivos

- Medir Af × OCR e su/σ'c × OCR nos três modelos, com os mesmos parâmetros de base (Weald e London Clay).
- Verificar a implementação em Python contra a solução fechada do MCC e contra o PLAXIS SoilTest (meta |ΔAf| < 0,02).
- Comparar com as faixas de Skempton (1954) e com os ensaios de Henkel (1956), e com a relação SHANSEP.
- Mostrar quando o HS/HS small não drenado (Undrained A) erra o su de argilas pré-adensadas e por quê.

## Procedimento

1. Modelos de ponto material em Python (`modelos.py`): MCC, HS (cap calibrado pelo oedômetro: α = 0,778, H = 2558 kPa) e HS small (com e sem a dilatância de Li & Dafalias).
2. CIU: adensamento isotrópico até 828 kPa (como Henkel), descarga até p'máx/OCR (15 valores de OCR de 1 a 10), cisalhamento não drenado até εa = 20 %.
3. Af lido em três critérios (q máximo, obliquidade máxima e εa = 20 %); `rodar.py`, `figuras.py`.
4. Validação no PLAXIS 3D SoilTest pela automação do repositório plaxis3d-automacao (`plaxis_soiltest/`): piloto, campanha completa (63 CIU) e comparação.
5. "Modo PLAXIS" no Python (`modo_plaxis.py`): σ'p vertical → pc/pp pelo K0nc, γ0,7·2, Li & Dafalias do manual e B = 0,987.
6. Digitalização de Henkel (1956) para Weald e London Clay (`literatura/`) e ajuste SHANSEP (`fig7_8_final.py`).

## Principais resultados até agora

- PLAXIS SoilTest (Weald, εa = 20 %): MCC Af = +1,06 (OCR 1) → zero em OCR ≈ 3,5 → −0,42 (OCR 10), como Henkel (zero em 3–4).
- HS ψ = 0: Af = B/3 = 0,329 para qualquer OCR ≥ 2; HS small: Af ≈ 0,71 para OCR ≥ 1,3 (dilatância contrátil de Li & Dafalias).
- su em OCR 10: HS −58 % e HS small −69 % em relação a Henkel (Weald); MCC +30 %. O padrão se repete na London Clay (Python).
- Python × PLAXIS em modo PLAXIS: ΔAf ≤ 0,011 (MCC), ≤ 0,022 (HS), ≤ 0,051 (HS small pré-adensado).
- O Undrained A do PLAXIS (νu = 0,495) equivale a B = 0,987: o MC dá Af = 0,329, não 1/3.

## Organização do repositório

| caminho | conteúdo |
|---|---|
| `README.md` | introdução e rascunho do artigo (COBRAMSEG 2026) |
| `ROADMAP.md` | etapas, situação e próximos passos |
| `DECISOES.md` | decisões de modelagem e de organização |
| `modelos.py, argila.py, calibra_hs.py` | modelos MCC/HS/HSsmall em ponto material e calibração do cap |
| `rodar.py, rodar_argila.py, modo_plaxis.py` | campanhas em Python (padrão e "modo PLAXIS") |
| `figuras.py, fig5_plaxis.py, fig6_henkel.py, fig7_8_final.py` | geração das figuras |
| `plaxis_soiltest/` | campanha no PLAXIS 3D SoilTest (automação do plaxis3d-automacao) e resumos das campanhas |
| `plaxis/` | tentativa antiga pelo Input do PLAXIS 2D (obsoleta, mantida como histórico) |
| `literatura/` | Henkel (1956) digitalizado e parâmetros das argilas |
| `resultados_*.csv, curvas.json, modo_plaxis_x_soiltest.csv` | resultados numéricos |
| `ANALISE_PLAXIS.md` | análise completa Python × PLAXIS × Henkel |
| `figuras/` | figuras do artigo numeradas |
| `referencias/REFERENCIAS.md` | referências em ABNT |
| `docs/` | manual técnico anterior e regras do COBRAMSEG 2026 |
| `*.bat` | atalhos Windows: 0_instalar … 5_soiltest_london, RODAR_TUDO |

## Relação com outros repositórios

- **dados-sim-trajetorias-tensoes** e **dados-sim-skempton** (pasta 03-plaxis-soiltest) também medem Af × OCR no SoilTest com outra argila (φ' = 25°). As ideias do projeto já sugerem juntar Af × OCR e trajetórias num único artigo ("História de tensões, Δu e trajetórias em cinco modelos"). Decidir antes de submeter: um artigo combinado ou dois artigos com recortes distintos (este com Henkel/argilas reais; o outro com trajetórias MIT/Cambridge e CK0U).
- **dados-sim-skempton** (estudo do B): explica o B = 0,987 do Undrained A que aparece aqui.
- Automação do SoilTest: `victortlacerda/plaxis3d-automacao` (cópia sem mudanças em `plaxis_soiltest/`).

---

# Rascunho do artigo — formato COBRAMSEG 2026

> Regras em [`docs/COBRAMSEG2026.md`](docs/COBRAMSEG2026.md): **4 a 8 páginas**, template oficial, sem divulgação comercial, resumo + abstract, referências ABNT. Texto entre **[colchetes]** indica o que falta escrever; o restante já é texto de rascunho a partir dos resultados do repositório.

**Tema do congresso sugerido:** Propriedades e comportamento de solos / modelagem numérica

**Título:** Parâmetro de poropressão Af × OCR em três modelos constitutivos: Cam-Clay Modificado, Hardening Soil e HS small comparados com Skempton e Henkel

**Title:** Pore-pressure parameter Af versus OCR in Modified Cam-Clay, Hardening Soil and HS small models compared with Skempton and Henkel

**Autores:** [AUTORES — nome completo, filiação (instituição/empresa), cidade, e-mail; coautores, se houver]

## RESUMO

[RESUMO — um parágrafo com contexto, objetivo, método, principais números e conclusão; mesmo conteúdo do abstract; conferir o limite de palavras no template (sugestão: até 200 palavras)]

[Rascunho] O parâmetro de poropressão na ruptura, Af, diminui com a razão de pré-adensamento (OCR) e chega a
valores negativos em argilas fortemente pré-adensadas. Este trabalho avalia se três modelos constitutivos de uso
corrente reproduzem essa tendência. Ensaios triaxiais CIU com OCR de 1 a 10 foram simulados com o Cam-Clay
Modificado (MCC), o Hardening Soil (HS) e o HS small, em implementação própria e no PLAXIS SoilTest, com
parâmetros da Weald Clay e da London Clay, e comparados com os ensaios de Henkel (1956). Apenas o MCC reproduz a
queda de Af com o OCR (Af = 1,06 na argila normalmente adensada e zero em OCR ≈ 3,5). Com dilatância nula, o HS
fornece Af = B/3 para OCR ≥ 2 e o HS small, Af ≈ 0,71, o que leva a subestimar a resistência não drenada em 58 % e
69 % em OCR 10. [completar com a London Clay no PLAXIS e a frase de implicação prática]

**PALAVRAS-CHAVE:** Parâmetros de Skempton; pré-adensamento; Hardening Soil; Cam-Clay; resistência não drenada.

## ABSTRACT

[ABSTRACT — tradução fiel do resumo para o inglês, depois que o resumo estiver fechado]

**KEYWORDS:** Skempton parameters; overconsolidation; Hardening Soil; Cam-Clay; undrained strength.

## 1 INTRODUÇÃO

[INTRODUÇÃO — o que colocar: contexto (análises não drenadas com Undrained A no PLAXIS), o comportamento clássico de Af × OCR (Skempton, 1954; Henkel, 1956), a lacuna (pouca verificação dos modelos HS/HSsmall nesse aspecto) e o objetivo do artigo; 0,6 página]

Em projetos de aterros sobre argila mole, escavações e fundações, a resistência não drenada é cada vez mais
obtida diretamente do modelo constitutivo, em análises não drenadas em tensões efetivas. Nesse caso, o su deixa
de ser dado de entrada e passa a depender da poropressão que o modelo gera no cisalhamento. Skempton (1954) e
Henkel (1956) mostraram que essa poropressão, expressa por Af, cai de cerca de 1 na argila normalmente adensada
para valores negativos na fortemente pré-adensada. [completar: por que isso importa no projeto; que modelos são
usados na prática; objetivo e organização do artigo]

## 2 FUNDAMENTAÇÃO TEÓRICA

[FUNDAMENTAÇÃO — o que colocar: definição de A e B; faixas de Skempton; resultados de Henkel; como cada modelo gera Δu no cisalhamento (cap, dilatância, estado crítico); solução fechada do MCC; 1 página]

### 2.1 Parâmetros de Skempton e o efeito do OCR

Δu = B[Δσ3 + A(Δσ1 − Δσ3)]. Faixas de Af (Skempton, 1954): argilas muito sensíveis 0,75 a 1,5; normalmente adensadas 0,5 a 1; levemente pré-adensadas 0 a 0,5; fortemente pré-adensadas −0,5 a 0. [completar com Henkel 1956 e a Tabela 1 com os parâmetros das argilas]

### 2.2 Os três modelos

MCC (Roscoe e Burland, 1968): superfície elíptica, endurecimento pela deformação volumétrica plástica, estado crítico. HS (Schanz et al., 1999): hipérbole no cisalhamento com regra de dilatância de Rowe e cap. HS small (Benz, 2007): rigidez a pequenas deformações e, no PLAXIS, dilatância de Li & Dafalias modificada abaixo de φcv. [completar com a solução fechada do MCC: Af = 1/3 + [1 − (OCR/2)^Λ]/[M(OCR/2)^Λ]]

## 3 METODOLOGIA

[METODOLOGIA — o que colocar: ensaio simulado, parâmetros (Tabela 1), calibração equivalente HS ↔ MCC, implementação em Python, campanha no SoilTest, como o SoilTest aplica o OCR, critério de ruptura; 1,5 página]

### 3.1 Ensaio simulado

Adensamento isotrópico até p'máx = 828 kPa (120 lb/in², como em Henkel), descarregamento até p'máx/OCR e cisalhamento não drenado com σ3 constante até εa = 20 %. OCR = 1; 1,1; 1,2; 1,3; 1,5; 2; 2,5; 3; 4; 5; 6; 7; 8; 9; 10.

### 3.2 Parâmetros

Weald Clay (Yu, 1998): λ = 0,093; κ = 0,025; M = 0,9 (φ' = 23°); ν = 0,2. HS com a mesma elasticidade do MCC: E50ref = Eoedref = 1720 kPa; Eurref = 11 520 kPa; m = 1; pref = 100 kPa; Rf = 0,9; K0nc = 0,609; cap α = 0,778 e H = 2558 kPa. HS small: G0ref = 14 400 kPa; γ0,7 = 2×10⁻⁴. London Clay: λ = 0,148; κ = 0,057; M = 0,71 (Henkel, 1956; 1959). [Tabela 1]

### 3.3 Implementação e verificação

Modelos de ponto material em Python com integração explícita multissuperfície; o MCC foi verificado contra a solução fechada (erro < 0,001). Os 63 ensaios da Weald Clay foram repetidos no PLAXIS 3D SoilTest por script. No SoilTest o OCR entra como pressão de pré-adensamento vertical σ'p e o programa a converte em pc (MCC) ou pp (HS) pelo estado K0nc; no MCC o K0nc interno é 0,745 (pc = 0,927σ'p). [completar: "modo PLAXIS" e diferença máxima de Af]

### 3.4 Critério de ruptura

[decidir e justificar (sugestão: εa = 20 %, próximo do estado crítico; Henkel usou (σ1 − σ3) máximo)]

## 4 RESULTADOS E DISCUSSÃO

[RESULTADOS — o que colocar: Af × OCR (Fig. 1), trajetórias (Fig. 2), comparação com Henkel (Fig. 3) e su/SHANSEP (Fig. 4); tabela-resumo; discussão das implicações; 3 páginas]

### 4.1 Af × OCR

![Fig. 1](figuras/Fig01_af_ocr_final.png)

**Figura 1.** Af × OCR: PLAXIS SoilTest, Python e Henkel (1956), com as faixas de Skempton (1954).

| OCR | Henkel (Weald) | MCC | HS ψ=0 | HS small ψ=0 | HS ψ=4° |
|---|---|---|---|---|---|
| 1 | +0,94 | +1,06 | +0,69 | +0,85 | +0,54 |
| 2 | +0,33 | +0,40 | +0,33 | +0,71 | +0,09 |
| 4 | 0,00 | −0,07 | +0,33 | +0,71 | −0,07 |
| 6 | −0,16 | −0,25 | +0,33 | +0,71 | −0,07 |
| 10 | −0,27 | −0,41 | +0,33 | +0,71 | −0,07 |

**Tabela 2.** Af na ruptura (PLAXIS SoilTest, εa = 20 %, OCR nominal) × Henkel (1956).

Só o MCC acompanha a tendência: Af zera em OCR ≈ 3,5 (Henkel: cerca de 4) e exagera a dilatância acima de OCR 4.
No HS com ψ = 0, fora do alcance do cap a trajetória é vertical e Af = B/3 para qualquer OCR ≥ 2; com m = 1 e c' = 0
a resposta é autossemelhante e o modelo "não enxerga" o OCR. O HS small contrai pela dilatância de Li & Dafalias
e mantém Af ≈ 0,71. [completar]

![Fig. 3](figuras/Fig03_plaxis_x_henkel.png)

**Figura 3.** Af e q/σ'c × OCR: PLAXIS SoilTest × Henkel (1956), Weald Clay.

### 4.2 Trajetórias de tensões

![Fig. 2](figuras/Fig02_trajetorias.png)

**Figura 2.** Trajetórias normalizadas. [comentar NA contrai × PA dilata no MCC; HS vertical]

### 4.3 Resistência não drenada e SHANSEP

![Fig. 4](figuras/Fig04_su_shansep.png)

**Figura 4.** su/σ'c × OCR: modelos, Henkel (1956) e ajuste SHANSEP.

SHANSEP ajustado a Henkel: Weald su/σ'c = 0,295·OCR^0,57; London su/σ'c = 0,252·OCR^0,50. Em OCR 10, o HS e o
HS small subestimam o su em 58 % e 69 % (Weald) e o MCC superestima em 30 %. [completar com a London Clay no SoilTest]

### 4.4 Implicações para projeto

[quando a análise Undrained A com HS/HS small fica contra ou a favor da segurança (crosta pré-adensada, escavação em argila rija); o papel do B = 0,987 do Undrained A]

## 5 CONCLUSÕES

[CONCLUSÕES — o que colocar: 3 a 5 conclusões numeradas e curtas, com números; limitação (argilas reconstituídas, compressão isotrópica); próximos passos (CK0U, extensão); 0,4 página]

[Rascunho] (1) O MCC é o único dos três modelos que reproduz a queda de Af com o OCR observada por Henkel.
(2) Com dilatância nula, o HS não distingue o OCR acima de 2 (Af = B/3) e o HS small mantém Af ≈ 0,7; ambos
subestimam o su de argilas fortemente pré-adensadas. (3) Detalhes de montagem do SoilTest (B do Undrained A,
σ'p vertical convertido pelo K0nc) mudam o número e precisam ser informados. [completar]

## AGRADECIMENTOS

[AGRADECIMENTOS — opcional; instituições, licenças de software, quem cedeu dados]

## REFERÊNCIAS BIBLIOGRÁFICAS

[REFERÊNCIAS — ABNT NBR 6023, ordem alfabética; só o que for citado no texto. Lista de trabalho em [`referencias/REFERENCIAS.md`](referencias/REFERENCIAS.md)]

## Orçamento de páginas (meta: 8 páginas no template)

| parte | páginas | figuras/tabelas |
|---|---|---|
| Título, resumo, abstract | 0,6 | — |
| 1 Introdução | 0,6 | — |
| 2 Fundamentação | 1,0 | eq. da solução fechada |
| 3 Metodologia | 1,5 | Tabela 1 |
| 4 Resultados | 3,0 | Figs. 1–4, Tabela 2 |
| 5 Conclusões | 0,4 | — |
| Referências | 0,9 | — |

