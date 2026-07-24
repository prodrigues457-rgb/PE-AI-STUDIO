# Decision Intelligence Architecture

## DEC-01 — Autoridade Máxima sobre Tomada de Decisões Cognitivas

| Field                       | Value                                                                                                                                                                                          |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**             | DEC01-PEAI-2026                                                                                                                                                                                |
| **Version**                 | 1.0                                                                                                                                                                                            |
| **Status**                  | **Active — Maximum Decision Intelligence Authority**                                                                                                                                           |
| **Owner**                   | Chief Cognitive Architect · Chief AI Architect                                                                                                                                                 |
| **Co-owners**               | CTO · Chief Product Architect · Domain Intelligence Lead                                                                                                                                       |
| **Issued under**            | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #129                                                                                                                     |
| **Parent authority**        | [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md) · [Constitution](../00_Constitution.md)                                                                                                    |
| **Reasoning alignment**     | [Reasoning Architecture](REASONING_ARCHITECTURE.md) RA · [AI Cognitive Architecture](../ai/AI_COGNITIVE_ARCHITECTURE.md)                                                                       |
| **Comprehension alignment** | [Briefing Intelligence Architecture](BRIEFING_INTELLIGENCE_ARCHITECTURE.md) DOC01                                                                                                              |
| **Knowledge alignment**     | [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md) · [Memory Architecture](MEMORY_ARCHITECTURE.md)                                                                                |
| **Planning alignment**      | [Planning Architecture](../development/PLANNING_ARCHITECTURE.md) DEV21 · [Planning Engine Implementation Architecture](../implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP07 |
| **Execution alignment**     | [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) AUT01 · [Software Orchestrator Architecture](SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md) AUT15                            |
| **Runtime alignment**       | [OpenAI Cognitive Runtime Architecture](OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md) AUT14                                                                                                        |
| **Last Reviewed**           | 2026-07-23                                                                                                                                                                                     |
| **Horizon**                 | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                                                        |
| **Nature**                  | **Decision intelligence architecture** — selection · trade-offs · commitment — not execution · not comprehension                                                                               |

**Autoridade:** Este documento estabelece **oficialmente** a Decision Intelligence Architecture do PE AI Studio.

Este documento **NÃO executa tarefas**. Define **COMO o sistema decide**.

- A **execução** pertence ao domínio **AUT**.
- A **compreensão** pertence ao domínio **DOC**.
- A **decisão** pertence **exclusivamente** ao domínio **DEC**.

O Decision Intelligence **não é um chatbot que escolhe opções**. É a **camada cognitiva que transforma conhecimento, inferência e contexto em compromissos estratégicos, táticos e operacionais** — com critérios explícitos, trade-offs quantificados, rastreabilidade completa e handoff determinístico para execução autônoma.

**Nenhum subsistema tomará decisões cognitivas fora da autoridade definida neste documento.**

---

## Distinção inviolável

| Documento                                                                                                       | Pergunta                                      | Escopo                                                     |
| --------------------------------------------------------------------------------------------------------------- | --------------------------------------------- | ---------------------------------------------------------- |
| **Decision Intelligence (este doc)**                                                                            | _Como o sistema decide o quê fazer e porquê?_ | Alternativas · critérios · trade-offs · commitment — DEC01 |
| [Briefing Intelligence Architecture](BRIEFING_INTELLIGENCE_ARCHITECTURE.md)                                     | _Como compreender briefings?_                 | Compreensão · inferência · perguntas — DOC01               |
| [Reasoning Architecture](REASONING_ARCHITECTURE.md)                                                             | _Como raciocinar de forma justificável?_      | Hipóteses · evidências · traces — RA                       |
| [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md)                                                 | _Como representar conhecimento?_              | USG · claims · relações — KGA                              |
| [Memory Architecture](MEMORY_ARCHITECTURE.md)                                                                   | _Como persistir contexto cognitivo?_          | Snapshots · retrieval — MA                                 |
| [Planning Architecture](../development/PLANNING_ARCHITECTURE.md)                                                | _Como decompor planos em grafos?_             | Execution Graph · tasks — DEV21                            |
| [Planning Engine Implementation Architecture](../implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | _Como materializar planos?_                   | Plan builder — IMP07                                       |
| [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                                       | _Como executar autonomamente?_                | AEC · AESM · rollback — AUT01                              |
| [Software Orchestrator Architecture](SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md)                                     | _Como coordenar múltiplos softwares?_         | SOR · pipeline — AUT15                                     |
| [OpenAI Cognitive Runtime Architecture](OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md)                               | _Como inferir com OpenAI?_                    | OCR · tool proposals — AUT14                               |
| [Architectural Decision Engine Architecture](ARCHITECTURAL_DECISION_ENGINE_ARCHITECTURE.md)                     | _Qual solução arquitectónica escolher?_       | Selecção · ranking · ADR-ARCH — DEC02                      |
| [Multi-Criteria Evaluation Engine Architecture](MULTI_CRITERIA_EVALUATION_ENGINE_ARCHITECTURE.md)               | _Como comparar alternativas?_                 | MCE · AHP · Pareto — DEC03                                 |
| [Architectural Constraint Engine Architecture](ARCHITECTURAL_CONSTRAINT_ENGINE_ARCHITECTURE.md)                 | _Quais constraints e conflitos?_              | Constraint graph · resolution — DEC04                      |
| [Optimization Engine Architecture](OPTIMIZATION_ENGINE_ARCHITECTURE.md)                                         | _Como optimizar soluções?_                    | GA · Pareto front · fitness — DEC05                        |
| [Explainability Engine Architecture](EXPLAINABILITY_ENGINE_ARCHITECTURE.md)                                     | _Porquê esta decisão?_                        | Reason chain · audit — DEC06                               |
| [Capability Routing Architecture](CAPABILITY_ROUTING_ARCHITECTURE.md)                                           | _Quais tools · software usar?_                | Registry · matching · routing — DEC07                      |
| [Architectural Intent Language Architecture](ARCHITECTURAL_INTENT_LANGUAGE_ARCHITECTURE.md)                     | _Como representar intenção canónica?_         | AIL grammar · entities — DEC08                             |
| [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md)                             | _O que é conhecimento arquitectónico?_        | Ontology · criteria — INT01                                |
| LLM / chat layer                                                                                                | _Como gerar texto conversacional?_            | **Not Decision Intelligence** — no commitment              |

**Regra de fronteira:** DOC01 **compreende**. RA **raciocina**. DEC01 **decide e compromete**. DEV21/IMP07 **decompõem** o plano de decisão em grafos executáveis. AUT01 **executa**. DEC01 **nunca** invoca Command Engines directamente.

---

## Princípio Fundamental

Conhecimento informa. Inferência explora. Planeamento estrutura. **Decisão compromete.**

Um arquiteto experiente não confunde **saber** com **decidir**. Pode conhecer dez soluções possíveis, inferir três viáveis, planear duas — mas **uma** decisão activa o projecto.

O PE AI Studio reproduz esta disciplina: **toda acção materializada em software profissional deve originar-se de uma decisão registada, justificada e rastreável**.

> _"Decision Intelligence transforma conhecimento e raciocínio em compromissos explícitos — nunca em suposições silenciosas nem em execução impulsiva."_

---

## Princípio Arquitetural Oficial

> _"O valor do PE AI Studio não está nas respostas que produz, mas nas decisões que assume — com critérios claros, trade-offs honestos e rastreabilidade total até à execução."_

---

## 1. Objectives

| #      | Objective                                                         | Success criterion                                                    |
| ------ | ----------------------------------------------------------------- | -------------------------------------------------------------------- |
| **O1** | Transformar intent + contexto em decisões explícitas e acionáveis | Decision Record completo · handoff AUT válido                        |
| **O2** | Separar conhecimento, inferência, planeamento, decisão e execução | Fronteiras DEC01R1–R5 respeitadas em 100% dos fluxos                 |
| **O3** | Avaliar alternativas com critérios mensuráveis                    | MCDA score · trade-off matrix · rejected alternatives logged         |
| **O4** | Quantificar confiança e risco de cada decisão                     | Confidence Score · Risk Score · gates humanos quando limiar excedido |
| **O5** | Produzir Decision Trace completo para auditoria                   | Trace imutável · explainability · decision logs                      |
| **O6** | Respeitar regras normativas, geométricas e comerciais             | Rule consultation obrigatória · normative veto quando aplicável      |
| **O7** | Integrar com stack CA · DEV · ENG · IMP · DOC · AUT               | DEC01R28–R30 · DEV30R12                                              |
| **O8** | Nunca decidir silenciosamente                                     | Toda decisão = artefacto DEC_* publicado                             |

---

## 2. Scope

| In scope                             | Out of scope                                   |
| ------------------------------------ | ---------------------------------------------- |
| Decision Lifecycle completo          | Execução de tasks (AUT01)                      |
| Tipos de decisão arquitectónica      | Compreensão de briefing (DOC01)                |
| Critérios · trade-offs · MCDA        | Raciocínio hipotético sem commitment (RA only) |
| Confidence · Risk · Decision Trace   | Parsing OCR · ingestão bruta                   |
| Explainability · Decision Logs       | Invocação directa de Rhino/GH/Revit            |
| Decision Plan handoff para AUT/IMP07 | Orquestração multi-software (AUT15)            |
| Gates humanos por tipo e risco       | Chat conversacional sem decisão                |

**Baseline (Sprint 2):** Especificação normativa only — no `packages/decision-intelligence/` · integração documentada · **173 tests** existentes não cobrem DEC01 ainda.

---

## 3. Papel da Camada DEC

### 3.1 Component identity

| Field            | Value                                   |
| ---------------- | --------------------------------------- |
| **Component ID** | `DEC` — Decision Intelligence           |
| **Graph schema** | `DEC_*`                                 |
| **Parent cycle** | Cognitive Architecture — decision layer |
| **Upstream**     | DOC01 · RA · KGA · MA · IMP05           |
| **Downstream**   | IMP07 · AUT01 · AUT15 · Human Review    |

### 3.2 Responsibilities

| Responsibility               | Owner       | Forbidden elsewhere                |
| ---------------------------- | ----------- | ---------------------------------- |
| Receber Intent estruturado   | DEC         | Raw briefing → DOC01 first         |
| Consultar memória e regras   | DEC         | —                                  |
| Gerar e avaliar alternativas | DEC         | RA generates hypotheses only       |
| Calcular risco e confiança   | DEC         | —                                  |
| Seleccionar estratégia       | DEC         | AUT never selects strategy         |
| Publicar Decision Plan       | DEC         | IMP07 decomposes · does not decide |
| Handoff para execução        | DEC → AUT01 | AUT never decides _what_           |

### 3.3 Position in cognitive stack

```
Constitution
    ↓
Cognitive Architecture (CA)
    ↓
DOC01 (comprehension) ──→ DEC01 (decision) ──→ AUT01 (execution)
         ↑                        ↑                      ↑
    RA (reasoning)          DEV21/IMP07            AUT02–05 · IMP08
    KGA · MA (knowledge)
```

**DEC01R1:** Nenhum motor executa sem Decision Record publicado — except Human Review bypass explícito.

---

## 4. Diferença entre Conhecimento · Inferência · Planeamento · Decisão · Execução

| Camada           | Pergunta                      | Output                     | Autoridade       | Exemplo                                          |
| ---------------- | ----------------------------- | -------------------------- | ---------------- | ------------------------------------------------ |
| **Conhecimento** | _O que sabemos?_              | Claims · USG · facts       | KGA · MA         | "Área máxima = 12.000 m²"                        |
| **Inferência**   | _O que podemos concluir?_     | Hypotheses · traces        | RA · DOC01       | "Provável uso misto residencial+comercial"       |
| **Planeamento**  | _Como decompor em trabalho?_  | Execution Graph · tasks    | DEV21 · IMP07    | "Fase 1: massing · Fase 2: fachadas"             |
| **Decisão**      | _O que vamos fazer e porquê?_ | Decision Record · strategy | **DEC01**        | "Adoptar torre única · altura 80m · tipologia A" |
| **Execução**     | _Como materializar?_          | Geometry · files · audit   | AUT01 · AUT02–05 | Rhino model · IFC export                         |

### 4.1 Boundary rules

| Rule        | Statement                                                                      |
| ----------- | ------------------------------------------------------------------------------ |
| **DEC01R2** | Conhecimento **informa** decisão — nunca a substitui.                          |
| **DEC01R3** | Inferência **explora** alternativas — decisão **selecciona** uma.              |
| **DEC01R4** | Planeamento **decompõe** decisão aprovada — não redefine estratégia.           |
| **DEC01R5** | Execução **materializa** decisão — nunca altera commitment sem novo DEC cycle. |

### 4.2 Anti-patterns (forbidden)

| Anti-pattern                         | Violation           | Correct flow                   |
| ------------------------------------ | ------------------- | ------------------------------ |
| LLM escolhe e executa Rhino          | DEC + AUT collapsed | DEC → AUT01 → AUT02            |
| Briefing → plano directo             | DOC01 bypass        | DOC01 → DEC01 → IMP07          |
| Task executor escolhe estratégia     | AUT decides         | DEC01 publishes · AUT executes |
| Planning redefine altura do edifício | DEV21 decides       | DEC01 strategic decision first |

---

## 5. Decision Lifecycle

Ciclo oficial — **10 fases sequenciais** com gates de validação:

```
Receber Intent
    ↓
Analisar contexto
    ↓
Consultar memória
    ↓
Consultar regras
    ↓
Gerar alternativas
    ↓
Avaliar alternativas
    ↓
Calcular riscos
    ↓
Seleccionar estratégia
    ↓
Gerar plano de decisão
    ↓
Enviar ao AUT
```

### 5.1 Phase details

| Phase                      | ID      | Input                                     | Output                             | Gate                                   |
| -------------------------- | ------- | ----------------------------------------- | ---------------------------------- | -------------------------------------- |
| **Receive Intent**         | DEC-P1  | Structured Intent (IMP05) · BIR (DOC01)   | Intent envelope · scope            | Intent valid                           |
| **Analyze Context**        | DEC-P2  | Session · PCM · project state             | Context snapshot                   | Context complete                       |
| **Consult Memory**         | DEC-P3  | MA retrieval · KG query                   | Memory bundle · precedents         | Retrieval logged                       |
| **Consult Rules**          | DEC-P4  | Constitution · DEV30 · normative · domain | Rule evaluation report             | Rules applied                          |
| **Generate Alternatives**  | DEC-P5  | Context + memory + rules                  | Alternative set (≥2 when feasible) | ≥1 viable alternative                  |
| **Evaluate Alternatives**  | DEC-P6  | Alternatives · criteria                   | Scored matrix · MCDA               | All criteria scored                    |
| **Calculate Risks**        | DEC-P7  | Selected candidates                       | Risk Score · risk register         | Risk quantified                        |
| **Select Strategy**        | DEC-P8  | Scores · risks · gates                    | Selected strategy · rejected log   | Confidence ≥ threshold OR Human Review |
| **Generate Decision Plan** | DEC-P9  | Strategy · constraints                    | Decision Plan (DEC_*)              | Plan immutable post-publish            |
| **Send to AUT**            | DEC-P10 | Decision Plan                             | Handoff AUT01 · IMP07 input        | AUT acknowledges                       |

### 5.2 State machine

| State           | Description         | Transitions              |
| --------------- | ------------------- | ------------------------ |
| **Idle**        | Aguardando intent   | → Receiving              |
| **Receiving**   | Intent intake       | → Analyzing · Failed     |
| **Analyzing**   | Context analysis    | → Consulting             |
| **Consulting**  | Memory + rules      | → Generating             |
| **Generating**  | Alternatives        | → Evaluating             |
| **Evaluating**  | MCDA · trade-offs   | → Risking                |
| **Risking**     | Risk calculation    | → Selecting              |
| **Selecting**   | Strategy selection  | → Planning · HumanReview |
| **HumanReview** | Gate humano         | → Planning · Rejected    |
| **Planning**    | Decision Plan build | → Handoff                |
| **Handoff**     | Send to AUT         | → Completed              |
| **Completed**   | Decision sealed     | terminal                 |
| **Rejected**    | Decision aborted    | terminal                 |
| **Failed**      | Error · retry       | → Idle (max 2)           |

**DEC01R6:** State transitions **must** be logged — aligned with AUT01R5 audit discipline.

---

## 6. Tipos de Decisão

Cada decisão recebe **primary type** + **secondary tags** + **autonomy tier**.

| ID        | Type            | Horizon         | Typical scope                              | Human gate default |
| --------- | --------------- | --------------- | ------------------------------------------ | ------------------ |
| **DT-01** | **Estratégica** | Project · phase | Concept · program · massing strategy       | L4–L5              |
| **DT-02** | **Tática**      | Week · sprint   | Design approach · system selection         | L3–L4              |
| **DT-03** | **Operacional** | Task · session  | Tool choice · layer naming · export format | L1–L2              |
| **DT-04** | **Normativa**   | Regulatory      | Code compliance · certification path       | L4–L5              |
| **DT-05** | **Geométrica**  | Model           | Form · dimensions · topology               | L2–L4              |
| **DT-06** | **Construtiva** | Buildability    | Structure · systems · detailing approach   | L3–L5              |
| **DT-07** | **Comercial**   | Business        | Budget · VGV · fee · scope trade-off       | L4–L5              |
| **DT-08** | **Temporal**    | Schedule        | Phasing · deadline · resource allocation   | L2–L4              |

### 6.1 Type interaction matrix

| Primary     | Often combines with      | Risk multiplier |
| ----------- | ------------------------ | --------------- |
| Estratégica | Comercial · Temporal     | ×1.5            |
| Normativa   | Geométrica · Construtiva | ×2.0            |
| Geométrica  | Construtiva              | ×1.3            |
| Operacional | Temporal                 | ×1.0            |

**DEC01R7:** Decisões **DT-04 Normativa** com Risk Score > 0.6 → Human Review **mandatory** — no auto-commit.

**DEC01R8:** Decisões **DT-07 Comercial** → Human Review L5 unless explicit T4 policy.

---

## 7. Critérios de Decisão

### 7.1 Universal criteria (all decisions)

| ID        | Criterion                  | Weight range | Measurement                         |
| --------- | -------------------------- | ------------ | ----------------------------------- |
| **CR-01** | **Viabilidade técnica**    | 0.15–0.25    | Can be built · modeled · exported   |
| **CR-02** | **Conformidade normativa** | 0.10–0.30    | Regulatory · code · certification   |
| **CR-03** | **Alinhamento briefing**   | 0.10–0.20    | DOC01 objectives match              |
| **CR-04** | **Custo / orçamento**      | 0.05–0.25    | CAPEX · OPEX · fee impact           |
| **CR-05** | **Prazo**                  | 0.05–0.15    | Schedule feasibility                |
| **CR-06** | **Qualidade de entrega**   | 0.05–0.15    | Deliverable completeness            |
| **CR-07** | **Risco residual**         | 0.10–0.20    | Inverse — lower risk = higher score |
| **CR-08** | **Reversibilidade**        | 0.05–0.10    | Rollback cost · undo depth          |
| **CR-09** | **Sustentabilidade / ESG** | 0.00–0.15    | Domain-dependent                    |
| **CR-10** | **Valor estratégico**      | 0.05–0.20    | Opportunity · differentiation       |

### 7.2 Criteria by decision type

| Type        | Mandatory criteria            | Optional |
| ----------- | ----------------------------- | -------- |
| Estratégica | CR-03 · CR-04 · CR-07 · CR-10 | CR-09    |
| Normativa   | CR-02 · CR-07                 | CR-01    |
| Geométrica  | CR-01 · CR-03 · CR-08         | CR-05    |
| Construtiva | CR-01 · CR-02 · CR-06         | CR-04    |
| Comercial   | CR-04 · CR-07 · CR-10         | CR-05    |
| Temporal    | CR-05 · CR-07 · CR-08         | CR-04    |
| Operacional | CR-01 · CR-08                 | CR-05    |
| Tática      | CR-01 · CR-03 · CR-07         | CR-06    |

**DEC01R9:** Weights **must** sum to 1.0 ± 0.01 per decision evaluation.

**DEC01R10:** Criteria weights **must** be declared in Decision Record — no hidden weighting.

---

## 8. Avaliação de Trade-offs

### 8.1 Trade-off matrix

Para cada par de alternativas (A, B) e critério (CR-*):

| Field                 | Description                               |
| --------------------- | ----------------------------------------- |
| `criterion_id`        | CR-* reference                            |
| `alternative_a_score` | Normalized 0–1                            |
| `alternative_b_score` | Normalized 0–1                            |
| `delta`               | B − A                                     |
| `dominance`           | A dominates · B dominates · non-dominated |
| `sensitivity`         | Score change if weight ±10%               |

### 8.2 Pareto frontier

Alternativas **non-dominated** formam a Pareto frontier — apenas estas avançam para seleção final.

**DEC01R11:** Alternativa dominada **must** appear in rejected log with dominance proof.

### 8.3 Trade-off narrative

Cada decisão produz **Trade-off Summary** — texto explicável:

```
Selected: Alternative B (torre única 80m)
Rejected: Alternative A (duas torres 45m) — CR-04 cost +18%, CR-05 schedule +3 weeks
Rejected: Alternative C (torre 100m) — CR-02 normative risk, CR-07 risk score 0.82
Key trade-off: B sacrifices CR-10 strategic differentiation vs A for CR-04 · CR-05 gains
```

---

## 9. Multi-Criteria Decision Analysis (MCDA)

### 9.1 MCDA method — Weighted Sum Model (WSM)

Score final por alternativa:

```
Score(A) = Σ (weight_i × normalized_score_i(A))
```

Normalização: min-max por critério across alternatives.

### 9.2 MCDA extensions

| Method                   | When used                                |
| ------------------------ | ---------------------------------------- |
| **WSM**                  | Default — ≥2 alternatives · ≤10 criteria |
| **TOPSIS**               | Conflicting criteria · distance to ideal |
| **Sensitivity analysis** | Always — weight ±10% · rank stability    |

### 9.3 MCDA output schema (`DEC_MCDA_*`)

```yaml
decision_id: DEC-2026-00142
method: WSM
alternatives:
    - id: ALT-A
      scores: { CR-01: 0.85, CR-03: 0.92, ... }
      weighted_total: 0.78
    - id: ALT-B
      scores: { CR-01: 0.90, CR-03: 0.88, ... }
      weighted_total: 0.82
selected: ALT-B
rank_stability: stable # under ±10% weight perturbation
pareto_frontier: [ALT-A, ALT-B, ALT-C]
```

**DEC01R12:** MCDA input scores **must** cite evidence refs — KGA claims · RA traces · DOC01 facts.

**DEC01R13:** Rank instability under sensitivity → Human Review **mandatory**.

---

## 10. Confidence Score

### 10.1 Definition

**Confidence Score** (0.0–1.0) — grau de certeza de que a decisão seleccionada é correcta **dado o conhecimento disponível**.

### 10.2 Confidence factors

| Factor                    | Weight | Source                         |
| ------------------------- | ------ | ------------------------------ |
| Evidence completeness     | 0.25   | DOC01 gaps · KGA coverage      |
| Inference quality         | 0.20   | RA trace · hypothesis count    |
| Criteria score separation | 0.15   | MCDA margin between #1 and #2  |
| Rule certainty            | 0.15   | Normative · regulatory clarity |
| Memory precedent match    | 0.10   | Similar past decisions         |
| Stakeholder alignment     | 0.15   | Briefing · human input         |

### 10.3 Confidence thresholds

| Range     | Label            | Action                                      |
| --------- | ---------------- | ------------------------------------------- |
| 0.85–1.00 | **High**         | Auto-commit if risk allows                  |
| 0.65–0.84 | **Medium**       | Proceed · enhanced logging                  |
| 0.45–0.64 | **Low**          | Human Review recommended                    |
| 0.00–0.44 | **Insufficient** | Human Review **mandatory** · no auto-commit |

**DEC01R14:** Confidence Score **must** be published in every Decision Record.

**DEC01R15:** Confidence < 0.45 → decision **cannot** proceed to AUT without Human Review approval.

---

## 11. Risk Score

### 11.1 Definition

**Risk Score** (0.0–1.0) — probabilidade × impacto de consequências negativas se a decisão estiver errada.

### 11.2 Risk dimensions

| Dimension         | Examples                                           |
| ----------------- | -------------------------------------------------- |
| **Technical**     | Model failure · export invalid · geometry conflict |
| **Normative**     | Code violation · certification loss                |
| **Financial**     | Budget overrun · scope creep                       |
| **Schedule**      | Deadline miss · rework                             |
| **Reputational**  | Client trust · deliverable quality                 |
| **Safety**        | Structural · fire · accessibility                  |
| **Reversibility** | Cost to undo · data loss                           |

### 11.3 Risk calculation

```
Risk Score = max(dimension_risks) × 0.6 + mean(dimension_risks) × 0.4
```

Each dimension: `likelihood (0–1) × impact (0–1)`.

### 11.4 Risk thresholds

| Range     | Label        | Action                     |
| --------- | ------------ | -------------------------- |
| 0.00–0.30 | **Low**      | Auto-commit allowed        |
| 0.31–0.55 | **Medium**   | Proceed · risk register    |
| 0.56–0.75 | **High**     | Human Review recommended   |
| 0.76–1.00 | **Critical** | Human Review **mandatory** |

**DEC01R16:** Risk Score **must** be published in every Decision Record.

**DEC01R17:** Risk > 0.75 → Human Review L4+ **mandatory** — aligned with Constitution.

---

## 12. Decision Trace

### 12.1 Definition

**Decision Trace** — sequência imutável e ordenada de todos os inputs, processos e outputs que levaram à decisão final.

### 12.2 Trace components

| Component             | Content                     |
| --------------------- | --------------------------- |
| `intent_ref`          | IMP05 intent ID             |
| `context_snapshot_id` | PCM · session state         |
| `memory_refs[]`       | MA retrieval IDs            |
| `rule_evaluations[]`  | Rules consulted · pass/fail |
| `alternatives[]`      | Full alternative set        |
| `mcda_ref`            | MCDA artifact ID            |
| `trade_off_summary`   | Narrative                   |
| `confidence_score`    | 0.0–1.0                     |
| `risk_score`          | 0.0–1.0                     |
| `selected_strategy`   | Commitment                  |
| `rejected[]`          | With reasons                |
| `human_gates[]`       | Approvals · timestamps      |
| `decision_plan_ref`   | Output artifact             |

### 12.3 Trace immutability

**DEC01R18:** Decision Trace **immutable** after publish — amendments require new DEC cycle with `supersedes` ref.

**DEC01R19:** Trace **must** link to RA Reasoning Traces and DOC01 BIR claims — full chain Intent → Decision.

---

## 13. Explainability

### 13.1 Explainability layers

| Layer              | Audience             | Format                                         |
| ------------------ | -------------------- | ---------------------------------------------- |
| **L1 — Executive** | Client · PM          | 3-sentence summary · why this · why not others |
| **L2 — Technical** | Architect · engineer | Criteria scores · trade-offs · risks           |
| **L3 — Audit**     | Compliance · legal   | Full trace · evidence refs · rule evaluations  |
| **L4 — Debug**     | Platform · AI team   | MCDA raw · sensitivity · state machine log     |

### 13.2 Explainability requirements

| Requirement                     | Rule                     |
| ------------------------------- | ------------------------ |
| Every score explainable         | CR score cites evidence  |
| Rejected alternatives explained | Not silent discard       |
| Confidence decomposed           | Factor breakdown visible |
| Risk decomposed                 | Per-dimension breakdown  |
| Human-readable default          | L1 always generated      |

**DEC01R20:** Explainability L1 **must** be generated for every decision — no decision without "why".

---

## 14. Decision Logs

### 14.1 Log types

| Log                         | Content                                  | Retention |
| --------------------------- | ---------------------------------------- | --------- |
| **Decision Event Log**      | State transitions · timestamps           | Permanent |
| **Criteria Evaluation Log** | Per-alternative · per-criterion scores   | Permanent |
| **Risk Register Log**       | Risk dimensions · mitigations            | Permanent |
| **Human Gate Log**          | Review requests · approvals · rejections | Permanent |
| **Handoff Log**             | AUT01 · IMP07 receipt · ack              | Permanent |

### 14.2 Decision Record package

```
DecisionRecord/
├── decision_record.yaml          # Core DEC_* artifact
├── mcda_result.yaml
├── trade_off_summary.md
├── confidence_breakdown.yaml
├── risk_register.yaml
├── decision_trace.json           # Immutable trace
├── explainability/
│   ├── L1_executive.md
│   ├── L2_technical.md
│   └── L3_audit.json
├── rejected_alternatives.yaml
├── decision_plan.yaml            # Handoff IMP07 · AUT01
└── logs/
    ├── event_log.jsonl
    ├── criteria_log.jsonl
    └── handoff_log.jsonl
```

**DEC01R21:** Decision Logs **cannot be disabled** — aligned with AUT01R15 logging discipline.

**DEC01R22:** Failed decisions **must** seal audit package before terminal `Rejected` state.

---

## 15. Mermaid

### 15.1 Decision Lifecycle

```mermaid
flowchart TD
    I[Receive Intent] --> C[Analyze Context]
    C --> M[Consult Memory]
    M --> R[Consult Rules]
    R --> G[Generate Alternatives]
    G --> E[Evaluate Alternatives]
    E --> K[Calculate Risks]
    K --> S[Select Strategy]
    S --> H{Human Gate?}
    H -->|Required| HR[Human Review]
    H -->|Not required| P[Generate Decision Plan]
    HR -->|Approved| P
    HR -->|Rejected| X[Rejected]
    P --> A[Send to AUT]
    A --> D[Completed]
    S -->|Insufficient confidence| HR
    K -->|Critical risk| HR
```

### 15.2 Cognitive stack — Knowledge to Execution

```mermaid
flowchart LR
    subgraph DOC["DOC Domain"]
        DOC01[Briefing Intelligence]
    end
    subgraph Knowledge["Knowledge Layer"]
        KGA[Knowledge Graph]
        MA[Memory]
    end
    subgraph RA["Reasoning"]
        RA1[Reasoning Architecture]
    end
    subgraph DEC["DEC Domain"]
        DEC01[Decision Intelligence]
    end
    subgraph Plan["Planning"]
        DEV21[Planning DEV21]
        IMP07[Planning IMP07]
    end
    subgraph AUT["AUT Domain"]
        AUT01[Autonomous Execution]
        AUT15[Software Orchestrator]
    end

    DOC01 --> DEC01
    KGA --> DEC01
    MA --> DEC01
    RA1 --> DEC01
    DEC01 --> DEV21
    DEC01 --> IMP07
    IMP07 --> AUT01
    DEC01 --> AUT01
    AUT01 --> AUT15
```

### 15.3 MCDA selection flow

```mermaid
sequenceDiagram
    participant DEC as Decision Intelligence
    participant KGA as Knowledge Graph
    participant RA as Reasoning
    participant MCDA as MCDA Engine
    participant HR as Human Review
    participant AUT as AUT01

    DEC->>KGA: Consult claims · precedents
    DEC->>RA: Request hypothesis evaluation
    RA-->>DEC: Reasoning traces
    DEC->>DEC: Generate alternatives
    DEC->>MCDA: Score · Pareto · sensitivity
    MCDA-->>DEC: Ranked alternatives · confidence · risk
    alt Confidence < 0.45 or Risk > 0.75
        DEC->>HR: Request approval
        HR-->>DEC: Approved / Rejected
    end
    DEC->>DEC: Publish Decision Record
    DEC->>AUT: Decision Plan handoff
    AUT-->>DEC: Ack · execution_id
```

---

## 16. Rules — DEC01R1–DEC01R30

| Rule         | Statement                                                                                  |
| ------------ | ------------------------------------------------------------------------------------------ |
| **DEC01R1**  | Nenhum motor executa sem Decision Record publicado — except Human Review bypass explícito. |
| **DEC01R2**  | Conhecimento **informa** decisão — nunca a substitui.                                      |
| **DEC01R3**  | Inferência **explora** alternativas — decisão **selecciona** uma.                          |
| **DEC01R4**  | Planeamento **decompõe** decisão aprovada — não redefine estratégia.                       |
| **DEC01R5**  | Execução **materializa** decisão — nunca altera commitment sem novo DEC cycle.             |
| **DEC01R6**  | State transitions **must** be logged.                                                      |
| **DEC01R7**  | DT-04 Normativa · Risk > 0.6 → Human Review **mandatory**.                                 |
| **DEC01R8**  | DT-07 Comercial → Human Review L5 unless T4 policy.                                        |
| **DEC01R9**  | Criteria weights **must** sum to 1.0 ± 0.01.                                               |
| **DEC01R10** | Criteria weights **must** be declared in Decision Record.                                  |
| **DEC01R11** | Dominated alternatives **must** appear in rejected log.                                    |
| **DEC01R12** | MCDA scores **must** cite evidence refs.                                                   |
| **DEC01R13** | MCDA rank instability → Human Review **mandatory**.                                        |
| **DEC01R14** | Confidence Score **must** be published in every Decision Record.                           |
| **DEC01R15** | Confidence < 0.45 → no auto-commit without Human Review.                                   |
| **DEC01R16** | Risk Score **must** be published in every Decision Record.                                 |
| **DEC01R17** | Risk > 0.75 → Human Review L4+ **mandatory**.                                              |
| **DEC01R18** | Decision Trace **immutable** after publish.                                                |
| **DEC01R19** | Trace **must** link RA traces and DOC01 BIR claims.                                        |
| **DEC01R20** | Explainability L1 **must** be generated for every decision.                                |
| **DEC01R21** | Decision Logs **cannot be disabled**.                                                      |
| **DEC01R22** | Failed decisions **must** seal audit before `Rejected`.                                    |
| **DEC01R23** | DEC **never** invokes Command Engines or platform adapters directly.                       |
| **DEC01R24** | OCR/AUT14 **never** publishes Decision Records — proposes to DEC only.                     |
| **DEC01R25** | ≥2 alternatives **required** when feasible — single-option requires justification.         |
| **DEC01R26** | Decision Plan **immutable** after publish — amend = new DEC cycle.                         |
| **DEC01R27** | Handoff to AUT **must** include decision_id · trace_ref · confidence · risk.               |
| **DEC01R28** | DEC01 **fully compatible** with CA-01→CA-06 · DEV30R12.                                    |
| **DEC01R29** | DEC01 **fully compatible** with DOC01 · AUT01 · AUT15 — clear boundaries.                  |
| **DEC01R30** | DEC01 **does not alter** public contracts — conforme DEV30R12.                             |

**Status:** Frozen — public Decision Intelligence contract changes require EDR + DEC01 amendment.

---

## 17. Compatibility Declaration

| Scope                      | Reference                   | Relationship                                                |
| -------------------------- | --------------------------- | ----------------------------------------------------------- |
| **CA-01 → CA-06**          | Cognitive stack             | DEC01 is decision layer between comprehension and execution |
| **DOC01**                  | Briefing Intelligence       | Upstream comprehension — BIR feeds DEC-P1                   |
| **RA**                     | Reasoning Architecture      | Hypothesis evaluation — not commitment                      |
| **DEV-01 → DEV-30**        | Development architecture    | DEV21 decomposes Decision Plan — no frozen contract changes |
| **ENG01 → ENG12**          | Engineering governance      | Observability · audit alignment                             |
| **IMP01 → IMP13**          | Implementation stack        | IMP05 intent · IMP07 plan · IMP13 human gates               |
| **AUT01 → AUT15**          | Execution domain            | Downstream — receives Decision Plan only                    |
| **AR01**                   | Architecture Release 1.0    | Extends cognitive authority                                 |
| **DEV30R12**               | Baseline compatibility      | Public API stability                                        |
| **GOVERNANCE**             | Documentation hierarchy #75 | Process · ownership                                         |
| **DOCUMENTATION_MANIFEST** | Tier-1 gate                 | Documentation compliance                                    |

**Compatível com CA-01→CA-06 · DEV-01→DEV-30 · ENG01→ENG12 · IMP01→IMP13 · DOC01 · AUT01→AUT15 · AR01 · GOVERNANCE · DOCUMENTATION_MANIFEST. Não altera contratos públicos. Implementa exclusivamente Decision Intelligence. Conforme DEV30R12.**

---

## 18. Integration Index

| Document                                                                                                                          | Integration                                |
| --------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------ |
| [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                                                                               | Parent — decision layer in cognitive stack |
| [Reasoning Architecture](REASONING_ARCHITECTURE.md)                                                                               | Hypothesis evaluation · traces             |
| [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md)                                                                   | Claims · evidence · precedents             |
| [Memory Architecture](MEMORY_ARCHITECTURE.md)                                                                                     | Retrieval · snapshots                      |
| [Briefing Intelligence Architecture](BRIEFING_INTELLIGENCE_ARCHITECTURE.md)                                                       | Upstream comprehension — DOC01             |
| [Planning Architecture](../development/PLANNING_ARCHITECTURE.md)                                                                  | Decision Plan decomposition — DEV21        |
| [Intent Orchestration Architecture](../development/INTENT_ORCHESTRATION_ARCHITECTURE.md)                                          | Intent → decision input — DEV20            |
| [Human Interaction Architecture](../development/HUMAN_INTERACTION_ARCHITECTURE.md)                                                | Human Review gates — DEV29                 |
| [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                                                         | Downstream execution — AUT01               |
| [Software Orchestrator Architecture](SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md)                                                       | Multi-software from decision — AUT15       |
| [OpenAI Cognitive Runtime Architecture](OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md)                                                 | Proposals only — AUT14                     |
| [Planning Engine Implementation Architecture](../implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                   | Plan builder — IMP07                       |
| [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                       | Intent intake — IMP05                      |
| [Human Interaction Engine Implementation Architecture](../implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | Human gates — IMP13                        |
| [Engineering Governance Architecture](../engineering/ENGINEERING_GOVERNANCE_ARCHITECTURE.md)                                      | ENG01                                      |
| [Architecture Baseline](../development/ARCHITECTURE_BASELINE_GOVERNANCE.md)                                                       | DEV30                                      |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                               | #129                                       |
| [Governance](../GOVERNANCE.md)                                                                                                    | Documentation hierarchy #75                |
| [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md)                                               | Criteria · vocabulary — INT01              |
| [Capability Routing Architecture](CAPABILITY_ROUTING_ARCHITECTURE.md)                                                             | Downstream routing — DEC07                 |
| [Architectural Intent Language Architecture](ARCHITECTURAL_INTENT_LANGUAGE_ARCHITECTURE.md)                                       | AIL contract layer — DEC08                 |

---

## 19. Epilogue

Decision Intelligence não é um botão "aceitar sugestão". Não é um prompt que escolhe A ou B. Não é execução disfarçada de raciocínio.

É a **camada que transforma conhecimento em compromisso** — com critérios explícitos, trade-offs honestos, confiança quantificada, risco visível e rastreabilidade total até ao Rhino, ao Revit e ao PDF entregue ao cliente.

> _"Decision Intelligence transforma conhecimento e raciocínio em compromissos explícitos — nunca em suposições silenciosas nem em execução impulsiva."_

**Objetivo final:** Materializar o subsistema oficial de tomada de decisões cognitivas do PE AI Studio como a autoridade máxima sobre **o quê fazer e porquê** — subordinando toda execução autônoma a decisões registadas e auditáveis.

---

## Document History

| Version | Date       | Author                                         | Changes                                                      |
| ------- | ---------- | ---------------------------------------------- | ------------------------------------------------------------ |
| 1.0     | 2026-07-23 | Chief Cognitive Architect · Chief AI Architect | Initial Decision Intelligence Architecture — DEC01-PEAI-2026 |

**Retention:** Permanent — decision intelligence governance record.  
**Distribution:** All architecture · AI · product engineering; audit on request.
