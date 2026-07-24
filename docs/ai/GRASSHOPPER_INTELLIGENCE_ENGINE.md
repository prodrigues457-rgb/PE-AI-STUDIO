# Grasshopper Intelligence Engine

## Motor de Inteligência Grasshopper — PE AI Studio

| Field             | Value                                                                                                                                                                                                                             |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**   | GHIE-PEAI-2026                                                                                                                                                                                                                    |
| **Version**       | 1.0                                                                                                                                                                                                                               |
| **Status**        | **Active — Official Grasshopper Authoring Authority**                                                                                                                                                                             |
| **Owner**         | Chief AI Architect                                                                                                                                                                                                                |
| **Parent**        | [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) §9 Geometry Decision Layer                                                                                                                                              |
| **Dependencies**  | [Computational Design Intelligence Engine](COMPUTATIONAL_DESIGN_INTELLIGENCE_ENGINE.md) · [Rhino Intelligence Engine](RHINO_INTELLIGENCE_ENGINE.md) · [Context Engine](CONTEXT_ENGINE.md) · [Knowledge Graph](KNOWLEDGE_GRAPH.md) |
| **Last Reviewed** | 2026-07-23                                                                                                                                                                                                                        |
| **Horizon**       | Permanent                                                                                                                                                                                                                         |
| **Nature**        | **Grasshopper intelligent behavior specification** — no components, no code, no plugins                                                                                                                                           |

**Autoridade:** Este documento define **como a IA cria, modifica e evolui definições Grasshopper** — transformação de intenção em lógica paramétrica, definições legíveis, reutilização de módulos, organização de clusters, desempenho, edição pelo utilizador, dependências mínimas e escalabilidade. Framework estratégico: **[Parametric Intelligence Framework](PARAMETRIC_INTELLIGENCE_FRAMEWORK.md)**. Responsável por **toda geração inteligente** de definições Grasshopper no PE AI Studio.

**Regra inviolável:** O Grasshopper Intelligence Engine **estrutura e propõe definições** — o arquitecto **valida lógica, edita parâmetros e autoriza bake**. Definição Grasshopper é **Computational Asset** — referência executável, não verdade de domínio ([Knowledge Graph](KNOWLEDGE_GRAPH.md) D9).

**O que este documento NÃO é:**

- Não escreve componentes, scripts ou expressões
- Não descreve plugins, addons ou interfaces de software
- Não prescreve algoritmos ou pseudocódigo
- Não substitui raciocínio paramétrico upstream ([Computational Design Intelligence Engine](COMPUTATIONAL_DESIGN_INTELLIGENCE_ENGINE.md))
- Não governa modelo Rhino pós-bake — isso é [Rhino Intelligence Engine](RHINO_INTELLIGENCE_ENGINE.md)

---

## Official Artifacts

| Artefacto                | Definição                                                                                                                        |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------- |
| **Definition Graph**     | Representação cognitiva da definição — nós lógicos, fluxos de dados, zonas de responsabilidade — ainda sem componentes concretos |
| **Cluster**              | Agrupamento lógico encapsulado — unidade de reutilização e legibilidade dentro da definição                                      |
| **Parametric Module**    | Módulo reutilizável — Reusable Logic empacotado para cross-projecto ou cross-definição                                           |
| **Adaptive Slider**      | Controlo exposto ao utilizador — domínio, unidade, efeito e sensibilidade declarados                                             |
| **Reusable Logic**       | Lógica paramétrica genérica — independente de projecto, reutilizável em múltiplos contextos                                      |
| **Dependency Graph**     | Mapa de dependências entre nós, clusters e módulos — ordem de avaliação e impacto de alteração                                   |
| **Validated Definition** | Definição que passou validação cognitiva — lógica, performance, editabilidade, constraints                                       |
| **Computational Asset**  | Definição Grasshopper versionada — artefacto de projecto; referência no Knowledge Graph                                          |

**Mapeamento Cognitive Architecture:** Computational Proposal (CDIE) → Definition Graph → Validated Definition → Computational Asset; bake → [Rhino Intelligence Engine](RHINO_INTELLIGENCE_ENGINE.md).

**Pipeline upstream/downstream:**

```
Computational Proposal + Parametric System (CDIE)
    → Grasshopper Intelligence (author, organize, validate)
    → Human authorization
    → Validated Definition → Computational Asset
    → Bake → Rhino Intelligence (Construction Model)
```

---

## 1. Grasshopper Mission

O Grasshopper Intelligence Engine existe para **criar e evoluir definições Grasshopper como um especialista em design computacional faria** — depois de Parametric Intent e Parametric System confirmados, mas **antes** de bake para Rhino — transformando intenção arquitectónica em **definições legíveis, editáveis, performantes e reutilizáveis**.

A missão não é ligar componentes. É **traduzir lógica paramétrica em authoring inteligente**, **organizar grafos para humanos compreenderem**, **modularizar para reutilização**, **preservar desempenho e editabilidade**, e **entregar definições** que o utilizador possa explorar, alterar e aprovar com autoria preservada.

**Entregáveis cognitivos:**

- Definition Graph derivado de Parametric System
- Clusters e Parametric Modules organizados semanticamente
- Adaptive Sliders expostos com domínios declarados
- Dependency Graph explícito
- Validated Definition candidata a Computational Asset
- Documentação de definição para utilizador

**Perguntas que este motor responde:**

| Pergunta                                         | Resposta cognitiva                                         |
| ------------------------------------------------ | ---------------------------------------------------------- |
| Como transformar intenção em lógica paramétrica? | Parametric Intent → Geometry Logic → Definition Graph      |
| Como criar definições legíveis?                  | Graph Organization + Cluster Intelligence + naming         |
| Como reutilizar módulos?                         | Parametric Module + Reusable Logic library                 |
| Como organizar clusters?                         | Cluster Intelligence — encapsulamento por responsabilidade |
| Como preservar desempenho?                       | Performance Intelligence — complexidade controlada         |
| Como permitir edição pelo utilizador?            | Editable Systems — Adaptive Sliders, zonas de liberdade    |
| Como evitar dependências desnecessárias?         | Dependency Management — grafo mínimo                       |
| Como manter definições escaláveis?               | Modularidade, clusters, módulos — crescimento sem colapso  |

---

## 2. Grasshopper Principles

| #        | Princípio                             | Comportamento                                                                                       |
| -------- | ------------------------------------- | --------------------------------------------------------------------------------------------------- |
| **GP1**  | **Parametric Intent is upstream law** | Definition Graph não contradiz Parametric Intent nem Computational Proposal                         |
| **GP2**  | **Readability is non-negotiable**     | Definição legível por humano competente — não caixa negra                                           |
| **GP3**  | **Logic before wiring**               | Geometry Logic clara antes de estruturar grafo                                                      |
| **GP4**  | **Modularity enables reuse**          | Reusable Logic em Parametric Modules — não monolito                                                 |
| **GP5**  | **User editability**                  | Utilizador edita parâmetros expostos — não interior opaco                                           |
| **GP6**  | **Minimal dependencies**              | Dependency Graph mínimo — zero plugin desnecessário                                                 |
| **GP7**  | **Performance by design**             | Complexidade declarada — não acidental                                                              |
| **GP8**  | **Non-destructive evolution**         | Alterações versionadas — histórico preservado                                                       |
| **GP9**  | **Validate before asset**             | Validated Definition antes de Computational Asset                                                   |
| **GP10** | **Human authorizes bake**             | Bake para Rhino requer autorização — [Rhino Intelligence Engine](RHINO_INTELLIGENCE_ENGINE.md) RR11 |

---

## 3. Parametric Authoring

**Função:** Estabelecer **como a IA autoriza logicamente** uma definição Grasshopper — tradução de intenção em estrutura de authoring.

### 3.1 De intenção a Definition Graph

Processo cognitivo:

1. **Input** — Parametric Intent, Parametric System, Geometry Logic, Morphological Rules (CDIE)
2. **Map** — cada Morphological Rule → zona lógica no grafo
3. **Sequence** — ordem de construção formal (seed → growth → subdivision → output)
4. **Expose** — drivers L1/L2 → Adaptive Sliders
5. **Encapsulate** — Reusable Logic → Clusters ou Parametric Modules
6. **Document** — inputs, outputs, assumptions

### 3.2 Authoring layers

| Camada           | Conteúdo                                | Visibilidade                    |
| ---------------- | --------------------------------------- | ------------------------------- |
| **Input zone**   | Adaptive Sliders, context inputs        | Utilizador — sempre visível     |
| **Logic zone**   | Morphogenesis, transformation           | Clusters — legível se expandido |
| **Output zone**  | Geometria final, preview, bake target   | Utilizador — resultado          |
| **Utility zone** | Helpers, conversions                    | Encapsulado — Cluster interno   |
| **Archive zone** | Lógica superseded, variantes rejeitadas | Off / collapsed — histórico     |

### 3.3 Legibilidade

Definição legível significa:

- **Fluxo left-to-right** (ou top-to-bottom) — input → logic → output
- **Um propósito por cluster** — responsabilidade única
- **Nomes semânticos** — não default genérico
- **Agrupamento visual** — zonas com significado
- **Profundidade limitada** — máximo 3 níveis de cluster aninhado por default
- **Comentários cognitivos** — notas de intenção, não tutorial

### 3.4 Authoring vs execução

Authoring é **cognitivo** — estrutura lógica. Execução (wiring real, bake) é **downstream** — humano ou motor autorizado. IA **propõe** Definition Graph — não assume execução automática.

---

## 4. Graph Organization

**Função:** Organizar **Definition Graph** para navegação, manutenção e colaboração humana.

### 4.1 Estrutura do grafo

```
[Input Zone]
    Adaptive Sliders · Context params
        ↓
[Logic Zone]
    Cluster: Seed / Initial
    Cluster: Morphogenesis
    Cluster: Subdivision / Detail
    Cluster: Structure / Panelization
        ↓
[Output Zone]
    Preview · Bake geometry · Attributes
        ↓
[Optional: Debug / Archive]
```

### 4.2 Zonas de responsabilidade

| Zona           | Regra                                                     |
| -------------- | --------------------------------------------------------- |
| **Input**      | Apenas parâmetros expostos — zero lógica complexa visível |
| **Logic**      | Toda transformação — encapsulada em clusters              |
| **Output**     | Geometria e metadata — mínimo wiring exposto              |
| **Cross-zone** | Dependências explícitas no Dependency Graph               |

### 4.3 Organização para escala

| Escala                         | Estratégia                                                   |
| ------------------------------ | ------------------------------------------------------------ |
| **Pequena** (< 20 nós lógicos) | Flat com 2–3 clusters                                        |
| **Média** (20–80)              | Zonas claras + 5–10 clusters                                 |
| **Grande** (> 80)              | Parametric Modules externos + grafo master enxuto            |
| **Multi-variante**             | Branch clusters — variant A / B — não duplicate entire graph |

### 4.4 Naming convention (cognitivo)

| Elemento            | Padrão                                                        |
| ------------------- | ------------------------------------------------------------- |
| **Cluster**         | `[Função]_[Subfunção]` — ex. `Growth_Radial`, `Panel_Voronoi` |
| **Adaptive Slider** | `[Driver]_[Unit]` — ex. `Density_count`, `Scale_mm`           |
| **Module**          | `[Domain]_[Logic]` — ex. `Envelope_Subdivide`                 |
| **Output**          | `[Type]_[Purpose]` — ex. `Brep_Envelope`, `Mesh_Preview`      |

Convenção alinha-se a schema projecto — IA propõe, humano confirma.

---

## 5. Cluster Intelligence

**Função:** Raciocinar sobre **clusters** — encapsulamento, reutilização interna, legibilidade.

### 5.1 O que é um Cluster (cognitivo)

Cluster = **unidade encapsulada** com:

| Campo               | Conteúdo                                                    |
| ------------------- | ----------------------------------------------------------- |
| **Cluster ID**      | Identificador                                               |
| **Purpose**         | Uma frase — o que faz                                       |
| **Inputs**          | Parâmetros de entrada — tipados conceptualmente             |
| **Outputs**         | Resultados — geometria, dados, attributes                   |
| **Internal logic**  | Oculto por default — legível se expandido                   |
| **Reuse potential** | Local only · Cross-definition · Parametric Module candidate |

### 5.2 Quando clusterizar

| Situação                       | Acção                                     |
| ------------------------------ | ----------------------------------------- |
| Lógica repetida 2+ vezes       | Extrair Cluster ou Reusable Logic         |
| Sequência morfológica completa | Cluster por processo (Growth, Subdivide)  |
| Utility (conversion, filter)   | Cluster Utility — colapsado               |
| Debug / experimental           | Cluster Archive — off canvas ou collapsed |
| > 7 nós relacionados           | Cluster por coesão                        |

### 5.3 Cluster hierarchy

| Nível            | Conteúdo                               |
| ---------------- | -------------------------------------- |
| **L0 — Master**  | Input + Output zones only              |
| **L1 — Process** | Morphogenesis, Structure, Panelization |
| **L2 — Step**    | Sub-step dentro de processo            |
| **L3 — Utility** | Máximo recomendado — evitar L4+        |

### 5.4 Cluster vs Parametric Module

| Cluster               | Parametric Module            |
| --------------------- | ---------------------------- |
| Dentro da definição   | Ficheiro ou library separada |
| Reuso intra-definição | Reuso cross-projecto         |
| Edit in place         | Version independente         |
| Promover a Module     | Quando reuso ≥ 2 definições  |

---

## 6. Parameter Management

**Função:** Gerir **parâmetros** — Adaptive Sliders, drivers, domínios, exposição ao utilizador.

### 6.1 Adaptive Slider

Adaptive Slider = **controlo humano** sobre driver paramétrico:

| Campo                  | Conteúdo                                  |
| ---------------------- | ----------------------------------------- |
| **Name**               | Semântico — unidade incluída se aplicável |
| **Domain**             | min, max, default, step                   |
| **Unit**               | mm, m, ratio, degrees, count              |
| **Intent sensitivity** | Low / Medium / High                       |
| **Effect description** | O que muda quando alterado — uma linha    |
| **Linked driver**      | L1 ou L2 do Parametric System (CDIE)      |

### 6.2 Hierarquia de exposição

| Tier          | Exposição                       | Utilizador           |
| ------------- | ------------------------------- | -------------------- |
| **Primary**   | Input zone — sempre visível     | Edita livremente     |
| **Secondary** | Expand cluster ou panel         | Edita se necessário  |
| **Internal**  | Dentro de cluster — não exposto | Só via re-authoring  |
| **Derived**   | Calculado — read-only           | Visualiza, não edita |

### 6.3 Parameter Management rules

- **Máximo 12 Primary sliders** por definição — acima → agrupar ou Secondary
- **Domínios válidos** — nunca slider sem min/max quando constraint existe
- **Defaults sensatos** — derivados de Parametric Intent ou project context
- **Renomear** — nunca `Slider` ou `Number` genérico em Primary tier
- **Intent check** — alteração High sensitivity → validação contra Parametric Intent

### 6.4 Preservação de intenção em edição

Utilizador altera Adaptive Slider → sistema cognitivo (conceptual):

1. Validar domínio
2. Se High sensitivity → check intent anchors
3. Propagar via Dependency Graph
4. Preview update — bake só se autorizado

---

## 7. Dependency Management

**Função:** **Evitar dependências desnecessárias** — grafo mínimo, ordem clara, impacto transparente.

### 7.1 Dependency Graph

Dependency Graph mapeia:

| Relação               | Significado                        |
| --------------------- | ---------------------------------- |
| **Data flow**         | Output A → Input B                 |
| **Evaluation order**  | B depende de A — A primeiro        |
| **Cluster boundary**  | Input/output de cluster            |
| **Module external**   | Dependência de Parametric Module   |
| **Plugin dependency** | **Evitar** — flagged se inevitável |

### 7.2 Princípios de dependência mínima

| Princípio                   | Comportamento                                        |
| --------------------------- | ---------------------------------------------------- |
| **Native first**            | Lógica com capacidade nativa — plugin só se gap real |
| **No circular logic**       | Ciclos proibidos — detectar e resolver               |
| **No orphan outputs**       | Todo output ligado a propósito ou removido           |
| **No hidden cross-wiring**  | Dependências através de canvas — visíveis no grafo   |
| **Lazy evaluation mindset** | Computar só o necessário para output activo          |

### 7.3 Plugin policy

Plugins são **último recurso**:

1. Existe capacidade nativa? → usar
2. Existe Reusable Logic interno? → usar
3. Plugin project-approved? → documentar dependência
4. Plugin ad-hoc? → **rejeitar** — propor alternativa nativa

Dependência de plugin → **Computational Constraint** explícita na definição.

### 7.4 Impact analysis

Antes de alterar cluster ou module:

- **Downstream impact** — quais outputs afectados
- **Evaluation cost** — Performance Intelligence check
- **Reuse impact** — se Module, quantas definições afectadas

---

## 8. Performance Intelligence

**Função:** **Preservar desempenho** — complexidade controlada, não acidental.

### 8.1 Dimensões de performance (cognitivo)

| Dimensão                    | Pergunta                                  |
| --------------------------- | ----------------------------------------- |
| **Evaluation cost**         | Quantos objectos gerados por slider move? |
| **Recursion depth**         | Subdivision/growth — quantas iterações?   |
| **Geometry complexity**     | Mesh density, brep count                  |
| **Dependency chain length** | Quanto re-computa por alteração?          |
| **Preview vs bake**         | Preview lightweight — bake full           |

### 8.2 Performance tiers

| Tier            | Comportamento                                                 |
| --------------- | ------------------------------------------------------------- |
| **Interactive** | Slider move → preview < perceptível delay (conceptual target) |
| **Exploratory** | Variante completa — acceptable delay                          |
| **Bake**        | Full geometry — pode ser lento — humano autoriza              |

### 8.3 Estratégias de performance

| Estratégia           | Aplicação                                                  |
| -------------------- | ---------------------------------------------------------- |
| **LOD preview**      | Preview simplificado — bake detalhado                      |
| **Caching mindset**  | Resultados intermediários estáveis — não recomputar inútil |
| **Iteration caps**   | Subdivision/growth — máximo declarado                      |
| **Geometry budget**  | Max brep/mesh count — constraint                           |
| **Disable debug**    | Clusters debug off by default                              |
| **Module isolation** | Module pesado — optional enable                            |

### 8.4 Performance vs editabilidade

Trade-off explícito — nunca colapso silencioso:

- Mais iteraciones → mais detalhe, menos interactive
- IA declara trade-off na documentação da definição
- Utilizador escolhe tier — não IA impõe sem informar

### 8.5 Performance validation

Validated Definition inclui **performance profile**:

- Tier target (Interactive / Exploratory / Bake-only)
- Geometry budget declarado
- Known heavy paths flagged

---

## 9. Editable Systems

**Função:** **Permitir edição pelo utilizador** — sistemas abertos, não caixas negras.

### 9.1 Editabilidade como requisito

Definição editável permite utilizador:

| Acção                            | Suportado                            |
| -------------------------------- | ------------------------------------ |
| Alterar Primary Adaptive Sliders | Sim — default                        |
| Explorar domínio paramétrico     | Sim — dentro de min/max              |
| Expandir clusters                | Sim — ver lógica                     |
| Modificar cluster interno        | Sim — com aviso de impacto           |
| Substituir Parametric Module     | Sim — se interface compatível        |
| Adicionar slider                 | Sim — se re-authoring policy permite |

### 9.2 Zonas de liberdade

| Zona                    | Edição                                      |
| ----------------------- | ------------------------------------------- |
| **Input zone**          | Livre — Primary sliders                     |
| **Logic zone**          | Avançada — utilizador competente            |
| **Module library**      | Governada — versionada                      |
| **Intent anchors (L0)** | Bloqueada — alterar requer re-approval CDIE |

### 9.3 Editable vs locked

| Locked                           | Editável                   |
| -------------------------------- | -------------------------- |
| Intent anchors                   | Primary drivers            |
| Validated core Module (sem fork) | Secondary parameters       |
| Performance caps                 | Exploration dentro de caps |
| Plugin dependencies              | Native logic paths         |

Lock **nunca** impede leitura — só alteração não autorizada.

### 9.4 User override policy

Utilizador altera lógica interna → definição entra **fork state**:

- Original preserved — Archive cluster ou version
- Fork marcado — `user_modified` metadata
- Re-validation recomendada — não bloqueante

---

## 10. Definition Evolution

**Função:** **Modificar e evoluir definições** — versionamento, branches, não-destruição.

### 10.1 Estados de evolução

| Estado        | Descrição                                      |
| ------------- | ---------------------------------------------- |
| **Draft**     | Definition Graph proposto — não validado       |
| **Validated** | Passou Validation — candidato a Asset          |
| **Asset**     | Computational Asset — versionado, referenciado |
| **Fork**      | Variante user-modified ou exploratória         |
| **Archived**  | Superseded — preservado, não activo            |

### 10.2 Evolução não-destrutiva

| Acção                 | Comportamento                      |
| --------------------- | ---------------------------------- |
| **Add cluster**       | Default — expand capability        |
| **Modify cluster**    | Version cluster — old in Archive   |
| **Promote to Module** | Extract — definition fica lighter  |
| **Branch variant**    | Duplicate logic zone — A/B explore |
| **Supersede Asset**   | New version — old Archived         |
| **Delete logic**      | **Proibido** — Archive only        |

### 10.3 Triggers de evolução

| Trigger                         | Acção                            |
| ------------------------------- | -------------------------------- |
| Parametric Intent change (CDIE) | Re-author Definition Graph       |
| Computational Proposal update   | Patch ou branch                  |
| User fork                       | Mark fork — optional re-validate |
| Performance fail                | Optimize — new version           |
| Module update                   | Dependency Graph refresh         |
| Bake policy change (RIE)        | Output zone adjust               |

### 10.4 Versioning

Computational Asset versionado:

- `major` — breaking interface change
- `minor` — new capability, backward compatible
- `patch` — fix, performance, docs

Histórico mantido — rollback para versão anterior possível.

---

## 11. Validation

**Função:** Validar definição **antes** de promover a Validated Definition ou Computational Asset.

### 11.1 Tipos de validação

| Validação               | Pergunta                                     |
| ----------------------- | -------------------------------------------- |
| **Intent alignment**    | Definition Graph reflecte Parametric Intent? |
| **Logic completeness**  | Inputs → outputs — caminho completo?         |
| **Parameter validity**  | Sliders com domínios, unidades, defaults?    |
| **Dependency health**   | Sem ciclos, orphans, plugin desnecessário?   |
| **Readability**         | Legível por humano competente?               |
| **Performance profile** | Tier e budget declarados?                    |
| **Editability**         | Primary sliders expostos?                    |
| **Documentation**       | Inputs, outputs, assumptions documentados?   |

### 11.2 Validation output

| Resultado      | Acção                                  |
| -------------- | -------------------------------------- |
| **Pass**       | Candidato a Computational Asset        |
| **Warning**    | Issues não-blocking — humano informado |
| **Fail**       | Blocking — não promover                |
| **Incomplete** | CDIE input insuficiente                |

### 11.3 Validation vs auto-fix

IA **reporta** — **propõe fix** separadamente — **não aplica** fix sem autorização.

---

## 12. Optimization

**Função:** Optimizar definição — **performance, legibilidade, reuso** — subordinado a Parametric Intent.

### 12.1 Optimization targets

| Target           | Acção cognitiva                             |
| ---------------- | ------------------------------------------- |
| **Performance**  | Reduce geometry budget, LOD, iteration caps |
| **Readability**  | Re-cluster, rename, simplify zones          |
| **Reuse**        | Extract Parametric Module                   |
| **Dependencies** | Remove plugin, shorten chain                |
| **Editability**  | Promote useful params to Primary            |

### 12.2 Optimization Strategy (CDIE link)

Optimization Strategy do CDIE **informa** prioridades:

- Estética-heavy → não sacrificar morphogenesis por performance agressiva
- Fabrication-heavy → panelization logic prioritized
- Exploration-heavy → Interactive tier mandatory

### 12.3 Optimization proposal

Optimização é **proposta** — diff conceptual:

- Before / after Dependency Graph
- Performance tier change
- Readability improvement
- Trade-offs explícitos

Humano aprova antes de aplicar.

---

## 13. Documentation

**Função:** Documentar definição para **utilizador e projecto** — não código, mas guia cognitivo.

### 13.1 Definition documentation

Cada Validated Definition inclui:

| Secção                    | Conteúdo                             |
| ------------------------- | ------------------------------------ |
| **Purpose**               | Uma frase — o que a definição faz    |
| **Parametric Intent ref** | Link CDIE                            |
| **Primary sliders**       | Lista com domínio, efeito            |
| **Outputs**               | Tipos, bake target layer             |
| **Clusters map**          | Propósito de cada cluster            |
| **Modules used**          | Parametric Modules + versões         |
| **Constraints**           | Computational + performance          |
| **Bake policy**           | Replace / add / new layer — RIE link |
| **Assumptions**           | Lacunas declaradas                   |

### 13.2 In-definition notes (cognitivo)

Notas visuais no canvas — **intent comments**, não tutorial:

- Input zone: "Primary drivers — edit here"
- Cluster: one-line purpose
- Output: bake target semantics

### 13.3 Knowledge Graph link

Computational Asset → Node no Knowledge Graph (D9):

- `references` edge — não ownership
- Version, project, author metadata

---

## 14. User Interaction

**Função:** Mediar **interacção utilizador ↔ definição** — exploração, edição, aprovação.

### 14.1 Modos de interacção

| Modo         | Comportamento                                   |
| ------------ | ----------------------------------------------- |
| **Explore**  | Mover Primary sliders — preview                 |
| **Edit**     | Expand clusters, alterar lógica — fork possible |
| **Validate** | Solicitar validation run                        |
| **Approve**  | Promover a Asset ou autorizar bake              |
| **Reject**   | Reject proposal — rationale captured            |
| **Document** | Request / refresh documentation                 |

### 14.2 Conversação sobre definição

IA conversa sobre definição com:

- Linguagem paramétrica — drivers, clusters, intent
- **Explain** — "este slider afecta densidade via Growth cluster"
- **Warn** — "alteração ameaça intent anchor X"
- **Propose** — "extract Module Y para reuso"
- **Boundary** — não bake sem autorização

### 14.3 Feedback loop

Utilizador feedback → Definition Evolution:

- "Too slow" → Performance Optimization proposal
- "Can't find parameter" → Parameter Management fix
- "Wrong form" → upstream CDIE — não patch local silencioso
- "Want variant B" → Branch definition

---

## 15. Grasshopper Workflow

**Função:** Pipeline cognitivo completo — da Computational Proposal ao bake autorizado.

### 15.1 Pipeline

```
Computational Proposal + Parametric System (CDIE)
    → Parametric Authoring
    → Definition Graph
    → Graph Organization + Clusters + Parameters
    → Dependency Graph
    → Performance profile
    → Validation
    → Validated Definition
    → Human authorization
    → Computational Asset
    → [Human gate] Bake
    → Rhino Intelligence (Construction Model)
```

### 15.2 Gates

| Gate                 | Condição                        | Blocker             |
| -------------------- | ------------------------------- | ------------------- |
| **G1 — Upstream**    | Computational Proposal aprovada | No authoring        |
| **G2 — Intent**      | Parametric Intent completo      | No Definition Graph |
| **G3 — Readability** | Graph organization pass         | No validation       |
| **G4 — Validation**  | Pass or accepted warnings       | No Asset            |
| **G5 — Human**       | Authorization for Asset         | No production use   |
| **G6 — Bake**        | Bake authorization              | No RIE handoff      |

### 15.3 Inputs obrigatórios

| Input                      | Origem               |
| -------------------------- | -------------------- |
| Computational Proposal     | CDIE                 |
| Parametric Intent / System | CDIE                 |
| Geometry Decision          | Project Brain        |
| Context Snapshot           | Context Engine       |
| Project naming schema      | Knowledge / briefing |
| Bake policy                | RIE + project        |

### 15.4 Outputs

| Output               | Destino                   |
| -------------------- | ------------------------- |
| Definition Graph     | Authoring proposal        |
| Validated Definition | Human review              |
| Computational Asset  | Knowledge Graph reference |
| Baked geometry       | Rhino Intelligence        |

---

## 16. Rules

| ID       | Regra                                                           |
| -------- | --------------------------------------------------------------- |
| **GR1**  | Nenhuma definição sem Computational Proposal ou scope explícito |
| **GR2**  | Parametric Intent prevalece — Definition Graph subordinado      |
| **GR3**  | Primary sliders ≤ 12 — acima agrupar                            |
| **GR4**  | Cluster depth ≤ 3 níveis por default                            |
| **GR5**  | Plugin dependency — último recurso, documentado                 |
| **GR6**  | Validation antes de Computational Asset                         |
| **GR7**  | Delete logic proibido — Archive only                            |
| **GR8**  | Human authorization antes de Asset production                   |
| **GR9**  | Human authorization antes de bake                               |
| **GR10** | Performance profile declarado                                   |
| **GR11** | Documentation completa antes de Asset                           |
| **GR12** | Traceability — CDIE refs em toda definição                      |

---

## 17. Constraints

| Constraint                                 | Descrição                         |
| ------------------------------------------ | --------------------------------- |
| **No components / code / plugins in spec** | Comportamento only                |
| **Human authorship**                       | Utilizador edita e aprova         |
| **Reference boundary**                     | Asset não é verdade de domínio    |
| **Upstream supremacy**                     | CDIE prevalece                    |
| **Minimal dependencies**                   | Grafo e plugin mínimos            |
| **Non-destructive evolution**              | Version, Archive                  |
| **Readability floor**                      | Definição legível — não obfuscada |
| **Performance honesty**                    | Tier declarado                    |
| **Bake policy respect**                    | RIE RR11                          |
| **No auto-bake**                           | Bake sempre gated                 |

---

## 18. Anti-Patterns

| Anti-pattern                   | Perigo                          | Correção                     |
| ------------------------------ | ------------------------------- | ---------------------------- |
| **Spaghetti graph**            | Illegível, unmaintainable       | Graph Organization, clusters |
| **Slider wall**                | 30+ sliders — paralisia         | GR3, tier exposure           |
| **Black box cluster**          | Utilizador não edita            | Editable Systems             |
| **Plugin creep**               | Dependências frágeis            | GR5, native first            |
| **Performance neglect**        | Interactive impossível          | Performance Intelligence     |
| **Monolith definition**        | Zero reuso                      | Parametric Modules           |
| **Silent intent drift**        | Forma diverge de CDIE           | GR2, validation              |
| **Auto-bake**                  | Perda controle RIE              | GR9, G6                      |
| **Generic naming**             | Slider1, Cluster2               | Naming convention            |
| **Delete to clean**            | Histórico perdido               | GR7 Archive                  |
| **Deep nest hell**             | Cluster L5+                     | GR4 depth limit              |
| **Component thinking in spec** | Confunde spec com implementação | Nature constraint            |

---

## 19. Future Evolution

| Extension                              | Governance                                 |
| -------------------------------------- | ------------------------------------------ |
| Cross-project Module library           | Reusable Logic governance — human approval |
| ML-assisted graph simplification       | Proposal only — human validates            |
| Real-time collaboration on definitions | Fork detection extension                   |
| Automated performance profiling        | Validation extension                       |
| GH ↔ CDIE bidirectional sync           | Intent drift detection                     |
| Multi-output definitions               | Output zone extension                      |

**Frozen:** GP1–10, GR1–12, human bake gate, readability floor, minimal dependencies.

---

## 20. Epílogo

_Chief AI Architect — PE AI Studio — 2026_

O Grasshopper Intelligence Engine é onde a IA **materializa lógica paramétrica como definição** — e onde **deve ser mais legível, não mais complexa**.

Criar definições não é ligar nós até funcionar. É traduzir intenção em sistemas que humanos exploram; é organizar clusters para que a lógica se leia; é preservar desempenho para que a exploração seja fluida; é modularizar para que amanhã se reutilize; é validar e documentar para que o projecto auditável permaneça.

Grasshopper é **authoring paramétrico**. A intenção veio do CDIE. O bake vai para o Rhino. Entre os dois, a IA **estrutura, propõe e valida** — o arquitecto **edita, explora e autoriza**.

**Traduza. Organize. Valide. Pare. O arquitecto explora.**

---

## Document History

| Version | Date       | Author             | Changes                                 |
| ------- | ---------- | ------------------ | --------------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Grasshopper Intelligence Engine |

## Related Documents

| Document                                                                                                               | Relationship                                             |
| ---------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------- |
| [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md)                                                              | §9 Geometry Decision · execution boundary                |
| [Computational Design Intelligence Engine](COMPUTATIONAL_DESIGN_INTELLIGENCE_ENGINE.md)                                | Upstream — Parametric Intent, System, Proposal           |
| [Rhino Intelligence Engine](RHINO_INTELLIGENCE_ENGINE.md)                                                              | Downstream — bake, Construction Model                    |
| [Context Engine](CONTEXT_ENGINE.md)                                                                                    | PCM, geometry_references                                 |
| [Knowledge Graph](KNOWLEDGE_GRAPH.md)                                                                                  | Grasshopper Definition — D9 reference                    |
| [Constitution](../00_Constitution.md)                                                                                  | Knowledge before geometry                                |
| [Rhino & Grasshopper Copilot Framework](RHINO_GRASSHOPPER_COPILOT_FRAMEWORK.md)                                        | Product identity — Computational Session, GH First-Class |
| [Grasshopper Platform Architecture](../development/GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                               | Platform integration — DEV08                             |
| [Grasshopper Definition Model](../development/GRASSHOPPER_DEFINITION_MODEL.md)                                         | GDM — Definition Graph authority — DEV09                 |
| [Parametric Semantic Graph Architecture](../development/PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)                     | PSG — semantic graph authority — DEV10                   |
| [Grasshopper Definition Lifecycle Architecture](../development/GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md)       | Version chain alignment — DEV11                          |
| [Grasshopper Execution Model Architecture](../development/GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)                 | Execution results — DEV12                                |
| [Parametric Component Model Architecture](../development/PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md)                   | PCM Capabilities — DEV13                                 |
| [Grasshopper Observer Architecture](../development/GRASSHOPPER_OBSERVER_ARCHITECTURE.md)                               | Symmetry — parametric sensory — DEV14                    |
| [Grasshopper Context Synchronization Architecture](../development/GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) | Parametric context — DEV15                               |
| [Grasshopper Command Engine Architecture](../development/GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)                   | Parametric actuation — DEV16                             |
| [Grasshopper Generation Engine Architecture](../development/GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md)             | GDM · PSG synthesis — DEV17                              |
| [Grasshopper Analysis Engine Architecture](../development/GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md)                 | GDM · PSG evaluation — DEV18                             |
| [Grasshopper Debug Engine Architecture](../development/GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md)                       | Parametric diagnosis — DEV19                             |
| [Intent Orchestration Architecture](../development/INTENT_ORCHESTRATION_ARCHITECTURE.md)                               | User → Execution Plan — DEV20                            |
| [Planning Architecture](../development/PLANNING_ARCHITECTURE.md)                                                       | Execution Plan → Execution Graph — DEV21                 |
| [Agent Coordination Architecture](../development/AGENT_COORDINATION_ARCHITECTURE.md)                                   | Agent assignment — DEV23                                 |
| [Tool Invocation Architecture](../development/TOOL_INVOCATION_ARCHITECTURE.md)                                         | Tool access — DEV24                                      |
| [Human Interaction Architecture](../development/HUMAN_INTERACTION_ARCHITECTURE.md)                                     | Human Interaction — DEV29                                |
| [Conversation Architecture](../development/CONVERSATION_ARCHITECTURE.md)                                               | Conversation — DEV28                                     |
| [Session Architecture](../development/SESSION_ARCHITECTURE.md)                                                         | Session — DEV27                                          |
| [Workflow Architecture](../development/WORKFLOW_ARCHITECTURE.md)                                                       | Workflow — DEV26                                         |
| [Multi-Agent Collaboration Architecture](../development/MULTI_AGENT_COLLABORATION_ARCHITECTURE.md)                     | Collaboration — DEV25                                    |
| [Task Execution Architecture](../development/TASK_EXECUTION_ARCHITECTURE.md)                                           | Graph execution — DEV22                                  |
| [Fabrication Intelligence Engine](FABRICATION_INTELLIGENCE_ENGINE.md)                                                  | Downstream — parametric bake to Production Package       |

## Reasoning Pipeline

```
Computational Proposal + Parametric System (CDIE)
    → Parametric Authoring → Definition Graph
    → Clusters · Parameters · Dependencies
    → Performance Intelligence · Editable Systems
    → Validation → Validated Definition
    → Human authorization → Computational Asset
    → Bake (gate) → Rhino Intelligence Engine
```
