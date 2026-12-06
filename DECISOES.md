# Registro de decisões — dados-sim-af-ocr

Cada entrada diz **o que** foi decidido, **por quê** e **onde** está no repositório.

### D01 — Parâmetros da Weald Clay de Yu (1998) e da London Clay só de Henkel (1956/1959)
- **Por quê:** usar a mesma argila dos ensaios de referência, sem calibração livre
- **Onde:** `literatura/parametros_argilas.md`

### D02 — HS com a mesma elasticidade do MCC e cap calibrado pelo oedômetro (α = 0,778; H = 2558 kPa)
- **Por quê:** comparação justa entre modelos: mesma rigidez e mesmo K0nc
- **Onde:** `calibra_hs.py`, README técnico

### D03 — Verificar o MCC contra a solução fechada no estado crítico antes de qualquer comparação
- **Por quê:** garantir que diferenças sejam de modelo, não de integração (erro < 0,001)
- **Onde:** `rodar.py`, docs/README_tecnico.md

### D04 — Af lido em três critérios (q máx, obliquidade máx e εa = 20 %)
- **Por quê:** no MCC pré-adensado o critério muda o resultado (zero em OCR 3,3 × 7)
- **Onde:** `rodar.py`; achado 2

### D05 — Validar no PLAXIS 3D SoilTest pela automação já validada do plaxis3d-automacao (cópia sem mudanças, commit d1b299f)
- **Por quê:** o artigo precisa bater com o software que o leitor usa; a tentativa pelo Input do 2D falhou
- **Onde:** `plaxis_soiltest/`; `plaxis/LEIA-ME_OBSOLETO.md`

### D06 — "Modo PLAXIS" no Python com σ'p vertical → pc/pp pelo K0nc (eq. 2-65 do manual: K0nc = 0,745 no MCC), γ0,7·2 e B = 0,987
- **Por quê:** explicar as diferenças Python × PLAXIS pelo manual, não por ajuste
- **Onde:** `modo_plaxis.py`, `ANALISE_PLAXIS.md`

### D07 — Achado "HSsmall = HS" retirado
- **Por quê:** refutado pelo SoilTest (dilatância contrátil de Li & Dafalias: Af ≈ 0,71)
- **Onde:** `ANALISE_PLAXIS.md` item 4

### D08 — Comparar com argilas reconstituídas (Henkel), não com argilas naturais estruturadas
- **Por quê:** os três modelos não representam estrutura; a comparação ficaria injusta
- **Onde:** ROADMAP, riscos

### D09 — A pasta `plaxis/` (Input 2D) ficou obsoleta mas foi mantida no repositório
- **Por quê:** histórico da tentativa
- **Onde:** `plaxis/LEIA-ME_OBSOLETO.md`

### D10 — Saídas brutas por ensaio do SoilTest (CSV/HTML de cada CIU) ficam só no PC; no GitHub vão os resumos de cada campanha
- **Por quê:** reduzir o repositório; os resumos têm os valores usados no artigo e as curvas são regeneráveis pelo SoilTest
- **Onde:** `plaxis_soiltest/soiltest_saida/campanha_*/` (campanha_resumo.csv, resultados_plaxis.csv, validacao_plaxis.md, log.txt)

### D11 — Estrutura padrão da série artigos-dados (README = introdução + rascunho do artigo; ROADMAP.md; DECISOES.md; docs/; figuras/; referencias/)
- **Por quê:** deixar todos os repositórios com a mesma cara e o artigo pronto para preencher no formato COBRAMSEG 2026
- **Onde:** raiz do repositório; regras em docs/COBRAMSEG2026.md

### D12 — O README técnico anterior foi preservado em docs/README_tecnico.md (links corrigidos)
- **Por quê:** o README da raiz passou a ser o texto do artigo; o manual de uso continua disponível
- **Onde:** docs/README_tecnico.md

### D13 — figuras/ guarda cópias numeradas na ordem do artigo; os scripts não foram alterados
- **Por quê:** organizar as imagens sem arriscar quebrar caminhos dos scripts já validados
- **Onde:** figuras/README.md (índice com legenda, origem e script) e organizar_figuras.py
