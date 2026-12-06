# Roadmap — dados-sim-af-ocr

## Etapas (visão geral)

| # | etapa | situação | onde está |
|---|---|---|---|
| 1 | Prova de conceito em Python (MCC, HS, HSsmall; 15 OCR; 3 critérios) | ✅ | `modelos.py`, `rodar.py`, `resultados_af_ocr.csv` |
| 2 | Verificação do MCC contra solução fechada; cap do HS pelo oedômetro | ✅ | `calibra_hs.py`; DECISOES D02–D03 |
| 3 | Validação no PLAXIS 3D SoilTest (piloto + 63 CIU, Weald) | ✅ | `plaxis_soiltest/soiltest_saida/campanha_20261205_*`; `ANALISE_PLAXIS.md` |
| 4 | "Modo PLAXIS" no Python (inicialização do manual) | ⚠️ resíduo 0,05 no HSsmall PA | `modo_plaxis.py`, `modo_plaxis_x_soiltest.csv` |
| 5 | Base experimental: Henkel (1956) Weald e London digitalizados | ✅ | `literatura/` |
| 6 | su/σ'c × OCR e SHANSEP | ✅ | `fig7_su_shansep.png` |
| 7 | London Clay no SoilTest | ⏳ MCC rodado em 06/12 (15 CIU, ΔAf ≤ 0,008 contra o Python); HS, HS small e HS ψ=4° pendentes | `5_soiltest_london.bat`; `plaxis_soiltest/soiltest_saida/campanha_20261206_110440` |
| 8 | Figura final e rascunho do artigo | ⏳ | `figuras/Fig01_af_ocr_final.png`; README |

## Próximos passos para fechar o artigo

- [ ] Completar a London Clay no SoilTest (HS, HS small e HS ψ=4°; o MCC já rodou em 06/12) e atualizar Fig. 4 e Tabela 2 com o PLAXIS no lugar do Python.
- [ ] Decidir o critério de ruptura oficial do artigo (sugestão: εa = 20 %/estado crítico; q máx e obliquidade como sensibilidade).
- [ ] Decidir se a figura principal usa OCR nominal, isotrópico ou os dois painéis (sugestão atual: os dois).
- [ ] Decidir se este artigo se junta ao de trajetórias (dados-sim-trajetorias-tensoes) ou fica separado.
- [ ] Escrever introdução, metodologia e conclusões no README e cortar para 8 páginas.
- [ ] Conferir as referências marcadas [conferir].

Legenda: ✅ feito · ⚠️ feito com pendência · ⏳ em andamento · ⬜ não iniciado

---

## Roadmap detalhado (histórico do projeto)


Pasta: `C:\Users\User\artigos-dados\dados-sim-af-ocr` · Repositório sugerido: `victortlacerda/dados-sim-af-ocr`

## Situação em 05/12/2026 (noite)
| frente | estado | evidência |
|---|---|---|
| Python (MCC, HS, HSsmall) | ✅ | reproduzido no PC (Δ ≤ 0,0003) |
| SoilTest — campanha completa | ✅ 63/63 CIU | `campanha_20261205_170409`; `ANALISE_PLAXIS.md` |
| MCC Python × PLAXIS | ✅ fechado | modo PLAXIS: Δ ≤ 0,011 (K0nc = 0,745 pela eq. 2–65 do manual) |
| HS ψ=0 Python × PLAXIS | ✅ fechado | modo PLAXIS: Δ ≤ 0,022; OCR ≥ 2 exato |
| HSsmall | ⚠️ resíduo | modo PLAXIS (γ0,7·2, Li & Dafalias do manual): Δ ≤ 0,023 até OCR 1,3; 0,051 no pré-adensado |
| HS ψ=4° | ⚠️ resíduo | Δ ≤ 0,041; Af depende de εa (su sem limite) |
| Dados experimentais (Henkel 1956) | ✅ | Weald (Figs. 5 e 7) e London (Figs. 6 e 8) digitalizadas |
| su/σ'c × SHANSEP | ✅ | `fig7_su_shansep.png`; HS/HSsmall −55 a −70% em OCR 10, MCC +30% |
| London Clay | ⏳ SoilTest | Python feito (`resultados_python_london.csv`); campanha pronta: `5_soiltest_london.bat` |
| Figura final Af × OCR | ✅ | `fig8_af_ocr_final.png` (OCR nominal e isotrópico) |

**Próximo passo:** rodar `5_soiltest_london.bat` (60 CIU da London Clay no SoilTest, PLAXIS 3D Input aberto) e,
com isso, fechar as duas argilas; depois, o rascunho do artigo.

## Fase 0 — Prova de conceito ✅ (04/12/2026)
- [x] MCC, HS e HSsmall em ponto material (Python), integração explícita multissuperfície
- [x] Cap do HS calibrado pelo oedômetro (α = 0,778; H = 2558 kPa)
- [x] MCC verificado contra a solução fechada no estado crítico
- [x] CIU com 15 OCR (1–10), 5 variantes, 3 critérios de ruptura; figuras e CSV
- [x] Reprodução no PC (05/12): mesmos Af (Δ ≤ 0,0003)

## Fase 1 — Validação no PLAXIS (prioridade máxima, 1–2 semanas)
O artigo não se sustenta sem isso: as curvas precisam bater com o software que o leitor usa.
- [x] ~~Elemento no Input do PLAXIS 2D~~ (falhou; abandonado)
- [x] Campanha no SoilTest pelo `soiltest_campanha.py` validado do plaxis3d-automacao (`plaxis_soiltest\`, `RODAR_TUDO.bat`)
- [x] Piloto e campanha completa no SoilTest (05/12): 63/63 CIU, `ANALISE_PLAXIS.md`, `fig5_plaxis_af_ocr.png`
- [x] B do Undrained A medido no MC: 0,987 (Af = 0,329)
- [x] Conversão σ'p → pc/pp: MCC ≈ 0,92–0,94·OCR (K0NC do MCC é somente leitura); HS ≈ 0,89·OCR
- [x] Regra de dilatância do HSsmall: **contrátil** (Li & Dafalias) — refuta "HSsmall = HS"
- [x] "Modo PLAXIS" no Python (`modo_plaxis.py`, `modelos.estado_plaxis`): σ'p no K0nc, γp pré-endurecido, B = 0,987
- [x] Regra Li & Dafalias conferida no Material Models Manual 2025.1 (eqs. 7–19 a 7–23) + γ0,7·2 (eq. 7–11)
- [x] K0nc interno do MCC: eq. 2–65 (de M, ν, λ/κ) → 0,745; pc = 0,927·σ'p
- [ ] (opcional) Resíduo do HSsmall pré-adensado (0,05): como o SoilTest inicializa γp
- [ ] Decidir a figura do artigo: OCR nominal do SoilTest (como o usuário do PLAXIS faz) ou OCR isotrópico
      (σ'p ajustado por material: MCC σ'p = OCR·p0/0,927; HS σ'p = OCR·p0/0,894) — sugestão: os dois
- [x] su/σ'c × OCR do SoilTest × Henkel × SHANSEP (Weald) — 06/12
- [ ] Rodar no PLAXIS 2D os mesmos CIU (OCR 1, 1,5, 2, 4, 10) com MCC, HS e HSsmall e os parâmetros do README
- [ ] Conferir α e H que o PLAXIS calcula para K0nc = 0,609 e Eoedref = 1720 kPa × os meus (0,778; 2558) — a boa
      concordância do HS (|Δ| ≤ 0,015) sugere que estão próximos
- [x] **Regra de dilatância do HSsmall** conferida: o PLAXIS contrai (Af 0,71 no pré-adensado); a variante Li & Dafalias fica
- [ ] Conferir como o PLAXIS trata OCR/POP no SoilTest (isotrópico × K0) e se o Undrained A (νu = 0,495) muda Af
- [ ] Tolerância-alvo: |ΔAf| < 0,02 entre Python e PLAXIS; registrar diferenças em `validacao_plaxis.md`
- [x] SoilTest automatizado pela API (plaxis3d-automacao)

## Fase 2 — Base experimental (paralela à Fase 1)
- [x] Digitalizar Af × OCR e (σ1−σ3)f/σ'c × OCR da Weald Clay (Henkel 1956, Figs. 7 e 5) — 06/12
- [x] London Clay (Henkel 1956, Figs. 6 e 8) digitalizada; parâmetros de Henkel (1959, Fig. 2) — 06/12
- [ ] Rodar a campanha da London Clay no SoilTest (`5_soiltest_london.bat`) e comparar
- [x] Henkel (1959): ruptura em (σ1 − σ3) máx., adensamento isotrópico
- [x] Bishop & Henkel (1962): ruptura em (σ1 − σ3) máx. (padrão do livro); não há Af × OCR em CK0U
- [ ] CK0U: procurar dados de Af × OCR em argila adensada em K0 (Ladd e colaboradores, MIT)
- [ ] Sensibilidade do HS ao K0nc: 0,61 (1 − sen φ') × 0,70 (medido, Bishop & Henkel 1962, Tab. 11)
- [ ] Buscar compilações com Af × OCR de outras argilas (ex.: "Simple Clay" do MIT, Ladd; Boston Blue Clay; argilas brasileiras — Sarapuí, Santos, Recife)
- [ ] Planilha `dados_experimentais.csv`: argila, IP, tipo de adensamento (CIU/CK0U), critério de ruptura, OCR, Af, fonte
- [ ] Tabela de Skempton (1954) com a fonte primária conferida (já temos os intervalos)

## Fase 3 — Banco sintético ampliado (2–3 semanas)
- [ ] CK0U: adensamento K0 (K0nc = 1 − sin φ'; K0 pré-adensado por Mayne & Kulhawy) — é o caso de campo
- [ ] Extensão triaxial (CIUE/CK0UE)
- [ ] Varredura de parâmetros: Λ 0,5–0,9; M 0,7–1,3; HS m 0,5–1, c' 0–20 kPa, ψ 0–6°, Rf 0,8–0,95, E50/Eoed 1–3, K0nc
- [ ] Saídas por ensaio: Af nos 3 critérios, su/σ'0 (comparar com SHANSEP, S e m de Ladd), εa na ruptura, trajetória
- [ ] Mostrar que com m < 1 ou c' > 0 o HS deixa de ser autossemelhante e Af varia um pouco com OCR (quanto?)
- [ ] Rodar o lote no PC (paralelo, como no dados-sim-curvas-py) e versionar o CSV

## Fase 4 — Outros modelos e correções (opcional, enriquece o artigo)
- [ ] Mohr-Coulomb (Af = 1/3 sempre — linha de base) e Soft Soil do PLAXIS
- [ ] MCC com superfície de Hvorslev (corta o pico do lado seco) e verificar se o Af no q máx se aproxima de Henkel
- [ ] Um modelo com dilatância dependente do estado (ex.: CASM, Yu 1998, que já foi calibrado para a Weald clay)

## Fase 5 — Análise e figuras do artigo
- [ ] Fig.: Af × OCR (modelos × Skempton × pontos experimentais), com o critério de ruptura explícito
- [ ] Fig.: trajetórias normalizadas p'/p'máx × q/p'máx por modelo
- [ ] Fig.: su/σ'0 × OCR (modelos × SHANSEP)
- [ ] Fig.: erro de Af e de su do HS/HSsmall em função do OCR — "quando o HS não drenado é contra a segurança?"
- [ ] Caso de aplicação: aterro sobre argila levemente pré-adensada ou escavação em argila rija (PLAXIS 2D, Undrained A × B × C)

## Fase 6 — Redação e submissão
- [ ] Título provisório: "Pore-pressure parameter Af versus OCR in Modified Cam-Clay and Hardening Soil models: a synthetic CIU study against Skempton and Henkel"
- [ ] Estrutura: introdução (Skempton/Henkel) → modelos e calibração equivalente → verificação (solução fechada, PLAXIS) → resultados → implicações para análises não drenadas → conclusões
- [ ] Alvo: Soils and Rocks (ABMS) ou congresso (COBRAMSEG / conferências da ISSMGE); versão curta em português para o LinkedIn
- [ ] Repositório público com código, CSV e notebook reproduzindo todas as figuras

## Fase 7 — Portfólio
- [ ] App/calculadora: escolhe o modelo e os parâmetros, devolve trajetória e Af × OCR (cor de destaque azul)
- [ ] Post no LinkedIn com a Fig. 1 e o PDF de apresentação

## Riscos e decisões em aberto
- Regra de dilatância do HSsmall: física confirmada no SoilTest (contrai); constantes da reconstrução em Python ainda a acertar.
- Critério de ruptura: decidir qual é o "oficial" do artigo (sugestão: estado crítico/εa 20% como principal, q máx e obliquidade como sensibilidade).
- Comparar com dados de laboratório de argilas reconstituídas (Henkel) e não com argilas naturais estruturadas, que fogem dos três modelos.

