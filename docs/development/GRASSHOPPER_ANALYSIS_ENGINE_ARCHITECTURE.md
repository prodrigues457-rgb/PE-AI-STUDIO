# Grasshopper Analysis Engine Architecture

## Grasshopper Analysis Engine — Avaliação Paramétrica GDM · PSG · Execução

| Field                   | Value                                                                                                                                                                                                                                                           |
| ----------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**         | DEV18-PEAI-2026                                                                                                                                                                                                                                                 |
| **Version**             | 1.0                                                                                                                                                                                                                                                             |
| **Status**              | **Active — Maximum Grasshopper Analysis Engine Authority**                                                                                                                                                                                                      |
| **Owner**               | Chief Software Architect · Chief AI Architect                                                                                                                                                                                                                   |
| **Co-owners**           | CTO · Chief Product Architect                                                                                                                                                                                                                                   |
| **Issued under**        | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                                                                                                                                                             |
| **Parent authority**    | [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV08 · [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV02                                                                                                                       |
| **Schema authority**    | [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md) DEV09 · [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md) DEV10 · [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) DEV13 |
| **Execution alignment** | [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md) DEV12 — execution graph metrics                                                                                                                                         |
| **Synthesis symmetry**  | [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) DEV17 — compose vs evaluate                                                                                                                                         |
| **Cognitive alignment** | [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md) GHIE — behavior spec                                                                                                                                                                |
| **Last Reviewed**       | 2026-07-23                                                                                                                                                                                                                                                      |
| **Horizon**             | Permanent — evolves via ADR + versioned amendment only                                                                                                                                                                                                          |
| **Nature**              | **Parametric evaluation layer** — GDM + PSG → operational knowledge — read-only — platform-independent                                                                                                                                                          |

**Autoridade:** Este documento define **oficialmente o Grasshopper Analysis Engine** — mecanismo de **análise de definições paramétricas** sobre GDM válido e PSG, produzindo conhecimento operacional sem modificar a definição.

**Distinção inviolável:**

| Documento                                                                                   | Pergunta                                | Escopo                                              |
| ------------------------------------------------------------------------------------------- | --------------------------------------- | --------------------------------------------------- |
| **Analysis Engine (este doc)**                                                              | _Como avaliar definições paramétricas?_ | Structural, semantic, execution metrics — read-only |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) | _Como sintetizar definições?_           | GDM + PSG composition — DEV17                       |
| [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md)                 | _Como a IA deve pensar sobre GH?_       | Cognitive behavior — GHIE                           |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)                                           | _Onde nasce a intenção de analisar?_    | Reasoning, planning — DEV02                         |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)       | _Como modificar o canvas?_              | Transactions, mutations — DEV16                     |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)     | _Como o grafo executa?_                 | Scheduling, resolution — DEV12                      |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                   | _Onde está a UI?_                       | `analysis/` bridge — DEV08 — **no cognition**       |

**Regras de isolamento:**

- **Toda** análise ocorre sobre **GDM válido** — DEV18R1
- **Toda** análise utiliza **PSG** — DEV18R2
- **Nenhuma** análise modifica a definição — DEV18R3
- Toda comunicação **exclusivamente via Runtime** — DEV18R7
- **Nenhuma** lógica depende directamente da API Grasshopper — DEV18R8
- Generation Engine **compõe**; Analysis Engine **avalia** — separação DEV17/DEV18

---

## Princípio Fundamental

O Grasshopper Analysis Engine transforma **definições paramétricas canónicas** — GDM validado, PSG associado, contexto de execução quando disponível — em **conhecimento operacional**: relatórios de qualidade, complexidade, dependências, desempenho e recomendações explicáveis.

Compreende **GDM**, **PSG**, **PCM** e métricas de **execução** — não GUIDs Grasshopper, não tipos nativos GH, não mutação de canvas.

---

## Princípio Arquitetural Oficial

> _"O Grasshopper Analysis Engine transforma definições paramétricas em conhecimento operacional por meio de avaliações estruturais, semânticas e computacionais, preservando independência da plataforma e separação entre análise, execução e cognição."_

---

## Official Artifacts

| Artefacto                    | Definição                                                |
| ---------------------------- | -------------------------------------------------------- |
| **Analysis Manifest**        | Schema version, analyzers registry, pipeline refs        |
| **Analysis Report**          | Consolidated findings — DEV18R5                          |
| **Complexity Report**        | Graph complexity metrics — nodes, depth, fan-out         |
| **Performance Report**       | Execution timing, bottleneck nodes — DEV12 alignment     |
| **Dependency Report**        | Component and data-flow dependency graph                 |
| **Optimization Suggestions** | Explainable recommendations — DEV18R6 — **non-mutating** |
| **Quality Score**            | Composite quality index — traceable — DEV18R10           |
| **Analysis Audit**           | Conformidade DEV18R — traceability — DEV18R9             |
| **Analysis Timeline**        | Ordered analysis steps — DEV18R4                         |

---

## Official Analysis Graph

O **Grasshopper Analysis Graph (GAE Graph)** — node type `GAE_*`:

```
GDM Definition + PSG (validated)
    ↓
Runtime
    ↓
Analysis Engine (DEV18)
    ↓
Analysis Reports + Quality Score
    ↓
Audit · Serialization
    ↓
Runtime
    ↓
Core SDK (reasoning) · Memory · Platform UI (DEV08)
```

---

## Parametric Stack Position

| Layer          | DEV                | Analysis role                                   |
| -------------- | ------------------ | ----------------------------------------------- |
| Platform       | DEV08              | UI bridge — `analysis/` — triggers Runtime only |
| Perception     | DEV14              | Execution events feed Performance Analysis      |
| Context        | DEV15              | Context preserved in reports — DEV18R11         |
| Synthesis      | DEV17 Generation   | Symmetric counterpart — compose vs evaluate     |
| **Evaluation** | **DEV18 Analysis** |
| **Diagnosis**  | **DEV19 Debug**    | **GDM + PSG → operational knowledge**           |
| Structure      | DEV09 GDM          | **Input schema** — DEV18R1                      |
| Semantics      | DEV10 PSG          | **Required input** — DEV18R2                    |
| Execution      | DEV12              | Execution Analysis input                        |
| Components     | DEV13 PCM          | Dependency and contract analysis                |
| Actuation      | DEV16              | **Not invoked** by Analysis — DEV18R3           |
| Cognition      | DEV02 + GHIE       | Consumes reports — not in engine                |

---

## 1. Mission

Avaliar **qualidade**, **desempenho**, **dependências**, **complexidade**, **reutilização**, **padrões** e **consistência** de definições paramétricas.

**Objectivos:**

1. Autoridade oficial sobre análise paramétrica — DEV18R12
2. Análise exclusivamente sobre GDM válido — DEV18R1
3. PSG obrigatório em toda análise — DEV18R2
4. Zero mutação de definição — DEV18R3
5. Reproducibilidade — DEV18R4
6. Relatório em toda execução — DEV18R5
7. Recomendações explicáveis — DEV18R6
8. Runtime-only I/O — DEV18R7
9. Core SDK desacoplado da API GH — DEV18R8
10. Auditabilidade e rastreabilidade — DEV18R9, DEV18R10
11. Preservação de contexto — DEV18R11

---

## 2. Vision

**Visão:** Análise paramétrica deixa de ser inspecção manual no canvas. Torna-se **avaliação declarativa** sobre GDM, PSG e métricas de execução — independente de Grasshopper, Dynamo ou qualquer VPL.

| Dimensão                 | Estado alvo                                       |
| ------------------------ | ------------------------------------------------- |
| **GDM-native**           | Input is canonical graph — not `.gh`              |
| **PSG-informed**         | Semantic analysis uses PSG — DEV18R2              |
| **Read-only**            | No definition mutation — DEV18R3                  |
| **Explainable**          | Every recommendation traceable — DEV18R6          |
| **Reproducible**         | Same GDM + PSG + context → same reports — DEV18R4 |
| **Report-driven**        | Every run produces Analysis Report — DEV18R5      |
| **Platform independent** | No GH types — DEV18R8                             |
| **Context-aware**        | Parametric context preserved — DEV18R11           |

---

## 3. Development Principles

### 3.1 Analysis qualities (DEV18P1–10)

| ID           | Princípio                                  |
| ------------ | ------------------------------------------ |
| **DEV18P1**  | **GDM-valid input** — DEV18R1              |
| **DEV18P2**  | **PSG-required** — DEV18R2                 |
| **DEV18P3**  | **Read-only** — DEV18R3                    |
| **DEV18P4**  | **Reproducible** — DEV18R4                 |
| **DEV18P5**  | **Report-producing** — DEV18R5             |
| **DEV18P6**  | **Explainable recommendations** — DEV18R6  |
| **DEV18P7**  | **Runtime mediated** — DEV18R7             |
| **DEV18P8**  | **Platform independent** — DEV18R8         |
| **DEV18P9**  | **Auditable** — DEV18R9                    |
| **DEV18P10** | **Traceable metrics** — DEV18R10, DEV18R11 |

### 3.2 Inviolable rules (DEV18R1–12)

| ID           | Regra                                                               |
| ------------ | ------------------------------------------------------------------- |
| **DEV18R1**  | **Toda análise ocorre sobre GDM válido**                            |
| **DEV18R2**  | **Toda análise utiliza PSG**                                        |
| **DEV18R3**  | **Nenhuma análise modifica a definição**                            |
| **DEV18R4**  | **Toda análise é reproduzível**                                     |
| **DEV18R5**  | **Toda análise gera relatório**                                     |
| **DEV18R6**  | **Toda recomendação é explicável**                                  |
| **DEV18R7**  | **Runtime coordena todas as operações**                             |
| **DEV18R8**  | **Core SDK permanece desacoplado da API GH**                        |
| **DEV18R9**  | **Todo resultado é auditável**                                      |
| **DEV18R10** | **Toda métrica é rastreável**                                       |
| **DEV18R11** | **Toda análise preserva contexto**                                  |
| **DEV18R12** | **Este documento é a autoridade oficial sobre análise paramétrica** |

---

## 4. Repository Architecture

### 4.1 Code location

```
packages/grasshopper/
└── analysis/                   # DEV18 authority
    ├── structural/             # Structural Analysis
    ├── semantic/               # Semantic Analysis — PSG
    ├── execution/              # Execution Analysis — DEV12 metrics
    ├── performance/            # Performance Analysis
    ├── dependency/             # Dependency Analysis
    ├── complexity/             # Complexity Analysis
    ├── optimization/           # Optimization Analysis — suggestions only
    ├── quality/                # Quality Analysis — Quality Score
    ├── maintainability/        # Maintainability Analysis
    ├── explainability/         # Explainability Analysis
    ├── aggregation/            # Report consolidation
    ├── monitor/                # Analysis Monitor
    ├── serialization/          # Report serializers
    └── pipelines/              # Official pipelines §15.1

apps/grasshopper-platform/
└── analysis/                   # DEV08 — UI bridge only — Runtime triggers
```

**Note:** Cognitive interpretation of reports belongs to [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md) and [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) — Analysis Engine **produces metrics and reports**, not reasoning policy.

### 4.2 Analysis flow

```
Runtime receives AnalyzeRequest
    → Intake Pipeline — validate GDM + PSG — DEV18R1, DEV18R2
    → Structural Pipeline
    → Semantic Pipeline — PSG traversals
    → Execution Pipeline — DEV12 graph when available
    → Performance Pipeline — telemetry + execution metrics
    → Dependency Pipeline
    → Complexity Pipeline
    → Optimization Pipeline — suggestions only — DEV18R3
    → Quality Pipeline — Quality Score — DEV18R10
    → Maintainability + Explainability Pipelines
    → Aggregation Pipeline — Analysis Report — DEV18R5
    → Audit Pipeline — DEV18R9
    → Runtime delivers AnalysisResult DTO
    → Core SDK (reasoning) · Memory · Platform UI
```

### 4.3 Forbidden locations

- **No analysis logic in** `apps/grasshopper-platform/analysis/` — UI bridge only — DEV08R1
- **No GH SDK in** `packages/grasshopper/analysis/`
- **No direct Core SDK calls from** analysis/ — DEV18R7
- **No canvas mutation in** analysis/ — DEV18R3, DEV16 owns actuation
- **No definition rewrite in** optimization/ — suggestions only — DEV18R3

---

## 5. Package Architecture

### 5.1 Official analyzers

| Analyzer                     | Responsibility                                                      |
| ---------------------------- | ------------------------------------------------------------------- |
| **Structural Analysis**      | GDM schema, topology, wiring validity — DEV18R1                     |
| **Semantic Analysis**        | PSG consistency, operation coherence — DEV18R2                      |
| **Execution Analysis**       | Graph resolution, scheduling, solve path — DEV12                    |
| **Performance Analysis**     | Node timing, bottlenecks, memory hints                              |
| **Dependency Analysis**      | Component and data-flow dependency graph                            |
| **Complexity Analysis**      | Depth, fan-out, cyclomatic-style graph metrics                      |
| **Optimization Analysis**    | Redundancy, simplification **suggestions** — DEV18R6 — non-mutating |
| **Quality Analysis**         | Composite Quality Score — DEV18R10                                  |
| **Maintainability Analysis** | Modularity, naming, pattern adherence                               |
| **Explainability Analysis**  | Traceability of graph intent — DEV18R6                              |

### 5.2 Output model (canonical)

| Output                       | Schema owner | Required                                          |
| ---------------------------- | ------------ | ------------------------------------------------- |
| **Analysis Report**          | DEV18        | Yes — DEV18R5                                     |
| **Complexity Report**        | DEV18        | When complexity scope requested                   |
| **Performance Report**       | DEV18        | When performance scope requested                  |
| **Dependency Report**        | DEV18        | When dependency scope requested                   |
| **Optimization Suggestions** | DEV18        | When optimization scope requested — **read-only** |
| **Quality Score**            | DEV18        | Yes — default composite — DEV18R10                |
| **Analysis Audit**           | DEV18        | Yes — DEV18R9                                     |
| **Context snapshot ref**     | DEV15        | Yes — DEV18R11                                    |

### 5.3 Explainability model — DEV18R6

Every recommendation includes:

| Field                | Description                                   |
| -------------------- | --------------------------------------------- |
| **Finding ID**       | Stable finding identifier                     |
| **Analyzer**         | Source analyzer — Structural \| Semantic \| … |
| **Severity**         | info \| warning \| critical                   |
| **Evidence refs**    | GDM node/edge ids, PSG operation refs         |
| **Rationale**        | Human-readable explanation                    |
| **Suggested action** | Optional — **never auto-applied** — DEV18R3   |
| **Metric refs**      | Traceable metric ids — DEV18R10               |

---

## 6. Application Architecture

### 6.1 Definition → Knowledge pipeline

```
AnalyzeRequest (from Runtime)
    → Intake Pipeline — GDM validate DEV09, PSG bind DEV10 — DEV18R1, DEV18R2
    → Context bind — DEV15 snapshot — DEV18R11
    → Parallel analyzer dispatch (scoped)
        → Structural Analysis
        → Semantic Analysis
        → Execution Analysis (when execution graph available)
        → Performance Analysis
        → Dependency Analysis
        → Complexity Analysis
        → Optimization Analysis (suggestions)
        → Quality Analysis
        → Maintainability Analysis
        → Explainability Analysis
    → Aggregation Pipeline — Analysis Report
    → Analysis Monitor → Runtime progress events
    → Serialization + Audit
```

### 6.2 Post-analysis dispatch

| Outcome                             | Consumer                                                          |
| ----------------------------------- | ----------------------------------------------------------------- |
| **Analysis Report + Quality Score** | Runtime → Core SDK Reasoning/Memory                               |
| **Optimization Suggestions**        | Runtime → Core SDK replanning — **not** Command Engine auto-apply |
| **Performance Report**              | Runtime → Platform UI — DEV08 `analysis/`                         |
| **Reject / re-analyze**             | Runtime → new AnalyzeRequest with revised scope                   |

Analysis Engine **never** calls Command Engine or modifies GDM — DEV18R3, DEV18R7.

### 6.3 Reproducibility — DEV18R4

Deterministic analysis requires:

- Immutable **GDM** input version ref
- Immutable **PSG** input version ref
- Versioned **analyzer registry** snapshot
- Stable **execution metrics** snapshot when Performance Analysis scoped
- Immutable **context snapshot** ref — DEV18R11
- Analyzer **configuration hash** stored in Analysis Audit

---

## 7. SDK Architecture

**DEV18R7:** Analysis Engine communicates **only via Runtime**.

| Direction                        | Allowed                         |
| -------------------------------- | ------------------------------- |
| Runtime → Analysis Engine        | AnalyzeRequest, context refs    |
| Analysis Engine → Runtime        | AnalysisResult, reports, errors |
| Analysis Engine → Core SDK       | **No** direct                   |
| Analysis Engine → GH API         | **No** — DEV18R8                |
| Analysis Engine → Command Engine | **No** — DEV18R3                |
| Core SDK → GH API                | **No** — DEV18R8                |

DTOs published in `sdk/` — `PeAiStudio.Parametric.Analysis.*`.

---

## 8. Runtime Architecture

### 8.1 Runtime Analysis API

| Runtime (DEV03)              | Analysis Engine (DEV18)       |
| ---------------------------- | ----------------------------- |
| Analysis Service facade      | Orchestrates pipelines        |
| Session + definition scope   | Binds context — DEV18R11      |
| Delivers reports to Core SDK | Post-aggregate reasoning path |
| Progress events              | Analysis Monitor              |

### 8.2 Integration with GHIE

| GHIE (behavior)                  | DEV18 (implementation)                                 |
| -------------------------------- | ------------------------------------------------------ |
| Definition quality assessment    | Quality Analysis + Quality Score                       |
| Cluster / Module detection       | Structural + Semantic Analysis                         |
| Performance concern policy       | Performance Analysis thresholds                        |
| Optimization recommendation gate | Optimization Suggestions — human approval before DEV16 |

### 8.3 Symmetry with Generation Engine (DEV17)

| DEV17 Generation                 | DEV18 Analysis                          |
| -------------------------------- | --------------------------------------- |
| Intent → GDM + PSG               | GDM + PSG → Reports                     |
| Mutates canonical model (output) | **Read-only** — DEV18R3                 |
| Validation Engine (output gate)  | Intake validation (input gate)          |
| Generation Plan                  | Analysis Report                         |
| Command Engine apply path        | **No apply** — suggestions to cognition |

---

## 9. State Management

### 9.1 Analysis job states

```
Requested → Intake → Analyzing → Aggregating → Succeeded
                                    ↘ Failed → Audit + error
                                    ↘ Canceled
```

### 9.2 Report versioning

| Artifact                     | Versioning                                        |
| ---------------------------- | ------------------------------------------------- |
| **Analysis Report**          | analysis_id + GDM version + PSG version           |
| **Quality Score**            | Computed at report time — metric registry version |
| **Optimization Suggestions** | Linked to source Analysis Report — immutable      |
| **Context snapshot**         | DEV15 ref at analysis time — DEV18R11             |

---

## 10. Dependency Rules

### 10.1 AnalyzeRequest model (canonical)

| Field                      | Required                                                                                                          |
| -------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| **Request ID**             | Yes                                                                                                               |
| **Session ID**             | Yes                                                                                                               |
| **Project ID**             | When bound                                                                                                        |
| **Definition ID**          | Yes                                                                                                               |
| **Timestamp**              | Yes                                                                                                               |
| **Analysis Scope**         | structural \| semantic \| execution \| performance \| dependency \| complexity \| optimization \| quality \| full |
| **GDM ref**                | Validated GDM — DEV18R1                                                                                           |
| **PSG ref**                | Required — DEV18R2                                                                                                |
| **Execution snapshot ref** | When execution/performance scoped — DEV12                                                                         |
| **Context refs**           | DEV15 Parametric Context — DEV18R11                                                                               |
| **Trace correlation**      | DEV18R10                                                                                                          |

### 10.2 Dependency matrix

| From                  | To                    | Allowed                      |
| --------------------- | --------------------- | ---------------------------- |
| analysis/             | definition/ GDM types | Yes — read-only — DEV18R1    |
| analysis/             | psg/ traversals       | Yes — read-only — DEV18R2    |
| analysis/             | pcm/ registry         | Yes — read-only              |
| analysis/             | execution/ metrics    | Yes — read-only — DEV12      |
| analysis/             | Runtime API           | Yes — DEV18R7                |
| analysis/             | Core SDK              | **No**                       |
| analysis/             | GH SDK                | **No** — DEV18R8             |
| analysis/             | command-engine/       | **No** — DEV18R3             |
| analysis/             | generation/           | **No** direct                |
| platform analysis/ UI | analysis/ package     | **No** direct — Runtime only |

---

## 11. Coding Standards

| Standard          | Rule                                                  |
| ----------------- | ----------------------------------------------------- |
| **Namespace**     | `PeAiStudio.Grasshopper.Analysis.<area>`              |
| **Pure analysis** | Analyzers return findings — no side effects — DEV18R3 |
| **GDM read**      | Never emit modified GDM — DEV18R3                     |
| **PSG traverse**  | Follow DEV10 graph — DEV18R2                          |
| **Errors**        | Analysis Report partial + Analysis Audit              |
| **Logging**       | `request_id`, `analysis_id`, `definition_id`          |
| **Tests**         | Golden GDM+PSG → report fixtures — no GH              |

---

## 12. Testing Strategy

**Location:** `tests/grasshopper/analysis/`.

| Test type           | Scope                                         |
| ------------------- | --------------------------------------------- |
| **Unit**            | Each analyzer in isolation                    |
| **Contract**        | DEV18R1–R12 compliance                        |
| **GDM gate**        | Reject invalid GDM at intake — DEV18R1        |
| **PSG required**    | Reject missing PSG — DEV18R2                  |
| **Read-only**       | No GDM mutation after analysis — DEV18R3      |
| **Reproducibility** | Same input → same reports — DEV18R4           |
| **Report presence** | Analysis Report always emitted — DEV18R5      |
| **Explainability**  | Every suggestion has rationale — DEV18R6      |
| **Integration**     | Mock Runtime → AnalysisResult → mock Core SDK |
| **Golden fixtures** | GDM+PSG → expected report snapshots           |

---

## 13. Build Pipeline

- Built as part of `packages/grasshopper/analysis/`
- **Analysis Manifest** in CI
- **Golden analysis fixtures** regression suite
- Quality Score computation verified on every CI analysis test

---

## 14. Release Strategy

- Analysis schema version in Analysis Manifest
- New analyzer → minor version
- Breaking report shape → major
- Metric registry changes → compatibility matrix update — DEV18R10

---

## 15. Rules

### 15.1 Official pipelines

| Pipeline                  | Purpose                                               |
| ------------------------- | ----------------------------------------------------- |
| **Intake Pipeline**       | Validate GDM + bind PSG — DEV18R1, DEV18R2            |
| **Structural Pipeline**   | Structural Analysis                                   |
| **Semantic Pipeline**     | Semantic Analysis — PSG                               |
| **Execution Pipeline**    | Execution Analysis — DEV12                            |
| **Performance Pipeline**  | Performance Analysis                                  |
| **Dependency Pipeline**   | Dependency Analysis                                   |
| **Complexity Pipeline**   | Complexity Analysis                                   |
| **Optimization Pipeline** | Optimization Suggestions — **non-mutating** — DEV18R3 |
| **Quality Pipeline**      | Quality Score — DEV18R10                              |
| **Aggregation Pipeline**  | Analysis Report — DEV18R5                             |
| **Audit Pipeline**        | Analysis Audit — DEV18R9, DEV18R10                    |

### 15.2 Public API

| API                 | Purpose                                |
| ------------------- | -------------------------------------- |
| **Analysis API**    | Start, cancel, status — Runtime bridge |
| **Report API**      | Retrieve Analysis Report, sub-reports  |
| **Quality API**     | Quality Score + breakdown              |
| **Suggestion API**  | Optimization Suggestions — read-only   |
| **Diagnostics API** | Timeline, monitor metrics              |

---

## 16. Constraints

| Constraint            | Descrição                                  |
| --------------------- | ------------------------------------------ |
| **GDM-valid input**   | DEV18R1 — reject at intake                 |
| **PSG required**      | DEV18R2                                    |
| **Read-only**         | DEV18R3 — no definition mutation           |
| **Report mandatory**  | DEV18R5                                    |
| **Runtime only**      | DEV18R7                                    |
| **No GH API**         | DEV18R8                                    |
| **Context preserved** | DEV18R11                                   |
| **GHIE alignment**    | Behavior spec — not duplicated logic in UI |

---

## 17. Anti-Patterns

| Anti-pattern                           | Violation        | Correctivo                                    |
| -------------------------------------- | ---------------- | --------------------------------------------- |
| **Analyze native `.gh` directly**      | DEV18R1, DEV18R8 | GDM via DEV09                                 |
| **Skip PSG on analyze**                | DEV18R2          | PSG bind at intake                            |
| **Auto-apply optimization suggestion** | DEV18R3, DEV16   | Runtime → cognition → optional Command Engine |
| **Mutate GDM in analyzer**             | DEV18R3          | Return findings only                          |
| **GH component GUID in metrics**       | DEV18R8          | PCM Component Type refs                       |
| **Analysis in platform UI module**     | DEV08R1          | packages/grasshopper/analysis/                |
| **Direct Core SDK call**               | DEV18R7          | Runtime API                                   |
| **Silent analysis failure**            | DEV18R5, DEV18R9 | Analysis Audit + partial report               |
| **Non-reproducible random scores**     | DEV18R4          | Config hash + input version refs              |
| **Untraceable metric**                 | DEV18R10         | Metric registry + evidence refs               |
| **Drop context from report**           | DEV18R11         | DEV15 snapshot ref                            |
| **Confuse analysis with generation**   | DEV17/DEV18      | Generation composes; Analysis evaluates       |

---

## 18. Future Evolution

| Horizon                     | Capability                                                     |
| --------------------------- | -------------------------------------------------------------- |
| **Cross-VPL analysis**      | Same GDM+PSG metrics — platform adapters                       |
| **Incremental re-analysis** | Delta GDM → scoped analyzer refresh                            |
| **Trend analysis**          | Memory-stored Quality Score time series                        |
| **Collaborative review**    | Shared Analysis Report annotations                             |
| **Learning from edits**     | Observer deltas → maintainability baselines — not in-engine ML |

**Frozen:** DEV18R1–12, analyzers §5.1, pipelines §15.1, GAE Graph schema, output model §5.2.

---

## 19. Integration

### 19.1 Development stack

| Documento                                                                                                      | Integração                  |
| -------------------------------------------------------------------------------------------------------------- | --------------------------- |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV-02                                                       | Consumes reports — DEV18R8  |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV-03                                                         | Analysis API — DEV18R7      |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV-08                               | UI bridge — `analysis/`     |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md) DEV-09                                         | Input schema — DEV18R1      |
| [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md) DEV-10                     | PSG input — DEV18R2         |
| [Grasshopper Definition Lifecycle Architecture](GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md) DEV-11       | Validated+ analysis trigger |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md) DEV-12                 | Execution Analysis          |
| [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) DEV-13                   | Dependency analysis         |
| [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md) DEV-14                               | Performance telemetry       |
| [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) DEV-15 | Context — DEV18R11          |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) DEV-16                   | **Not invoked** — DEV18R3   |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) DEV-17             | Synthesis symmetry          |
| [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) DEV-19                       | Failure diagnosis — DEV19   |
| [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md) GHIE                               | Behavior authority          |
| [Reasoning Architecture](../architecture/REASONING_ARCHITECTURE.md) CA-04                                      | Downstream replanning       |

### 19.2 Ownership matrix

| Topic                           | Owner                            |
| ------------------------------- | -------------------------------- |
| **Grasshopper Analysis Engine** | **DEV18 (this doc)**             |
| **GAE Graph schema**            | **DEV18** (`GAE_*`)              |
| **GDM input schema**            | DEV09                            |
| **PSG input schema**            | DEV10                            |
| **Execution metrics**           | DEV12 + DEV18 Execution Analysis |
| **Canvas mutation**             | DEV16 — **never from DEV18**     |
| **Cognitive behavior**          | GHIE + DEV02                     |
| **Platform UI bridge**          | DEV08 `analysis/`                |
| **Orchestration**               | DEV03 Runtime                    |

### 19.3 Parametric stack summary

| Layer          | DEV                |
| -------------- | ------------------ |
| Platform       | DEV08              |
| Perception     | DEV14              |
| Context        | DEV15              |
| Synthesis      | DEV17 Generation   |
| **Evaluation** | **DEV18 Analysis** |
| **Diagnosis**  | **DEV19 Debug**    |
| Actuation      | DEV16              |
| Components     | DEV13 PCM          |
| Structure      | DEV09 GDM          |
| Semantics      | DEV10 PSG          |
| Lifecycle      | DEV11              |
| Execution      | DEV12              |

---

## 20. Epilogue

Análise paramétrica inteligente não é inspecção ocular no canvas. É **avaliação disciplinada** — GDM validado percorrido por analisadores, significado interpretado via PSG, métricas de execução correlacionadas, recomendações explicáveis entregues sem tocar na definição.

O [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md) define **como** a IA deve interpretar qualidade e risco. O **Analysis Engine** **quantifica** e **documenta** esse estado em relatórios canónicos. O [Generation Engine](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) **compõe** melhorias quando a cognição decide agir. O [Command Engine](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) **aplica** apenas o que foi autorizado.

Sem DEV18, a cognição operaria sobre intuição. Com DEV18, opera sobre **conhecimento** — rastreável, reproduzível, auditável, independente da plataforma.

> _"O Grasshopper Analysis Engine transforma definições paramétricas em conhecimento operacional por meio de avaliações estruturais, semânticas e computacionais, preservando independência da plataforma e separação entre análise, execução e cognição."_

---

## Document History

| Version | Date       | Author                   | Changes                                                            |
| ------- | ---------- | ------------------------ | ------------------------------------------------------------------ |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Grasshopper Analysis Engine Architecture — DEV18-PEAI-2026 |

## Related Documents

| Document                                                                                    | Relationship                |
| ------------------------------------------------------------------------------------------- | --------------------------- |
| [Development Index](README.md)                                                              | Navigation                  |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                   | UI bridge — DEV08           |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md)                             | Input — DEV09               |
| [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)         | PSG input — DEV10           |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)     | Execution metrics — DEV12   |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) | Synthesis symmetry — DEV17  |
| [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md)           | Diagnosis symmetry — DEV19  |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)       | Not invoked — DEV16         |
| [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md)                 | Cognitive behavior — GHIE   |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                             | Orchestration — DEV03       |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                          | tests/grasshopper/analysis/ |

## Analysis Pipeline

```
GDM + PSG → Intake → Analyze (scoped) → Aggregate → Report → Runtime → Cognition (DEV02) · UI (DEV08)
```
