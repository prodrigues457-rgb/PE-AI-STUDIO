# Intent Orchestration Architecture

## Intent Orchestration — Transformação de Intenções em Planos de Execução

| Field                   | Value                                                                                                                                                                         |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**         | DEV20-PEAI-2026                                                                                                                                                               |
| **Version**             | 1.0                                                                                                                                                                           |
| **Status**              | **Active — Maximum Intent Orchestration Authority**                                                                                                                           |
| **Owner**               | Chief Software Architect · Chief AI Architect                                                                                                                                 |
| **Co-owners**           | CTO · Chief Product Architect                                                                                                                                                 |
| **Issued under**        | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                                                                           |
| **Parent authority**    | [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV02 · [Monorepo Architecture](MONOREPO_ARCHITECTURE.md) DEV01                                                             |
| **Execution alignment** | [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV03 — plan dispatch                                                                                                         |
| **Cognitive alignment** | [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md) CA-01 · [Reasoning Architecture](../architecture/REASONING_ARCHITECTURE.md) CA-04                         |
| **Platform alignment**  | [Rhino Command Engine Architecture](RHINO_COMMAND_ENGINE_ARCHITECTURE.md) DEV06 · [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) DEV16 |
| **Last Reviewed**       | 2026-07-23                                                                                                                                                                    |
| **Horizon**             | Permanent — evolves via ADR + versioned amendment only                                                                                                                        |
| **Nature**              | **Cross-platform intent layer** — user request → Execution Plan — platform-agnostic — no platform NL interpretation                                                           |

**Autoridade:** Este documento define **oficialmente a Intent Orchestration** do PE AI Studio — camada responsável por transformar **solicitações do utilizador** em **planos de execução determinísticos**, independentes de plataforma.

**Distinção inviolável:**

| Documento                                                                                                   | Pergunta                                          | Escopo                                           |
| ----------------------------------------------------------------------------------------------------------- | ------------------------------------------------- | ------------------------------------------------ |
| **Intent Orchestration (este doc)**                                                                         | _Como transformar pedidos em planos de execução?_ | Parse, classify, plan, validate — Execution Plan |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)                                                           | _Onde vive a inteligência cognitiva?_             | Serviços, domain, memory, reasoning — DEV02      |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                                             | _Como executar planos operacionalmente?_          | Host, dispatch, plugins — DEV03                  |
| [Rhino Plugin Architecture](RHINO_PLUGIN_ARCHITECTURE.md)                                                   | _Como apresentar UI Rhino?_                       | Presentation — **no NL interpretation** — DEV04  |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                                   | _Como apresentar UI GH?_                          | Presentation — **no NL interpretation** — DEV08  |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md)                 | _Como sintetizar GDM?_                            | Receives GenerateIntent from plan — DEV17        |
| [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | _Como interpretar entradas humanas?_              | Parse · classify · resolve — IMP05               |
| [Architectural Intent Language Architecture](../architecture/ARCHITECTURAL_INTENT_LANGUAGE_ARCHITECTURE.md) | _Como representar intenção canónica?_             | AIL contract — DEC08                             |

**Regras de isolamento:**

- **Nenhuma** plataforma (Rhino, Grasshopper, Revit, …) interpreta linguagem natural — DEV20R3 · IMP05R9
- **Toda** interpretação de entrada humana passa pelo **Intent Engine** (IMP05) antes da orquestração — IMP05R9
- **Toda** intenção publicada é transformada em plano pela **Intent Orchestrator** (DEV20) antes do Runtime — DEV20R7
- Planejamento **independente** de plataforma — DEV20R7
- Runtime **executa** planos; Intent Orchestration **produz** planos — separação DEV20/DEV03
- Plataformas **apenas** executam intenções já planeadas — visão oficial

---

## Princípio Fundamental

A Intent Orchestration constitui a **camada oficial de transformação** entre interacção humana e execução técnica.

O utilizador **nunca** conversa directamente com Rhino ou Grasshopper.  
O utilizador conversa com o **PE AI Studio**.  
As plataformas **apenas executam** intenções já planeadas.

Nenhuma plataforma interpreta linguagem natural, classifica objectivos ou compõe planos de execução.

---

## Princípio Arquitetural Oficial

> _"A Intent Orchestration estabelece a arquitetura oficial de transformação de intenções em planos de execução, desacoplando completamente a interação humana das plataformas de modelagem."_

---

## Official Artifacts

| Artefacto                  | Definição                                       |
| -------------------------- | ----------------------------------------------- |
| **Orchestration Manifest** | Schema version, classifiers, strategy registry  |
| **Intent Model**           | Canonical normalized intent — DEV20R1           |
| **Goal Model**             | Extracted objectives — explainable              |
| **Constraint Model**       | Boundaries, policies, session rules             |
| **Execution Plan**         | Deterministic plan output — DEV20R2             |
| **Planning Graph**         | Internal plan decomposition — `IOG_*`           |
| **Strategy Graph**         | Strategy selection trace — versioned — DEV20R10 |
| **Orchestration Audit**    | Conformidade DEV20R — traceability — DEV20R8    |
| **Orchestration Timeline** | Ordered pipeline steps — DEV20R4                |

---

## Official Orchestration Graph

O **Intent Orchestration Graph (IOG Graph)** — node type `IOG_*`:

```
User / Application
    ↓
Intent Parser
    ↓
Intent Classifier
    ↓
Context Resolver · Goal Extractor · Constraint Resolver
    ↓
Execution Planner · Strategy Selector
    ↓
Validation Engine
    ↓
User · Application (DEV04 · DEV08 · CLI)
    ↓
Session (DEV27)
    ↓
Conversation (DEV28)
    ↓
Execution Plan
    ↓
Workflow (DEV26)
    ↓
Planning (DEV21)
    ↓
Execution Graph
    ↓
Agent Coordination (DEV23)
    ↓
Task Execution (DEV22)
    ↓
Tool Invocation (DEV24)
    ↓
Multi-Agent Collaboration (DEV25)
    ↓
Runtime (DEV03)
    ↓
Platform Command Engines (DEV06 · DEV16 · …)
```

---

## Platform Stack Position

| Layer                  | DEV                 | Orchestration role                    |
| ---------------------- | ------------------- | ------------------------------------- |
| Application            | DEV04 · DEV08 · CLI | **Submits raw request** — no planning |
| **Human Interaction**  | **DEV29**           | **Normalizes human input** — DEV29R3  |
| **Session**            | **DEV27**           | **Operational continuity**            |
| **Conversation**       | **DEV28**           | **Dialogue structure · messages**     |
| **Orchestration**      | **DEV20 Intent**    | **Message → Execution Plan**          |
| **Workflow**           | **DEV26**           | **Process orchestration**             |
| **Planning**           | **DEV21 Planning**  | **Execution Plan → Execution Graph**  |
| **Agent Coordination** | **DEV23**           | **Task → agent assignment**           |
| **Task Execution**     | **DEV22**           | **Assigned graph → operations**       |
| **Tool Invocation**    | **DEV24**           | **Agent capability → tool**           |
| **Collaboration**      | **DEV25**           | **Multi-agent protocols · consensus** |
| Execution host         | DEV03 Runtime       | Hosts DEV22 · DEV24 · DEV25           |
| CAD actuation          | DEV06 Rhino CE      | Executes planned commands             |
| Parametric actuation   | DEV16 GH CE         | Executes planned commands             |
| Parametric engines     | DEV17–19            | Plan steps — generate/analyze/debug   |

---

## 1. Mission

Converter **linguagem natural**, **comandos estruturados** ou **objectivos cognitivos** em **planos determinísticos de execução**.

**Objectivos:**

1. Autoridade oficial sobre orquestração de intenções — DEV20R12
2. Normalização de toda intenção — DEV20R1
3. Plano em toda intenção — DEV20R2
4. Zero interpretação NL em plataformas — DEV20R3
5. Reproducibilidade — DEV20R4
6. Decisões explicáveis — DEV20R5
7. Runtime coordena execução — DEV20R6
8. Planejamento platform-agnostic — DEV20R7
9. Auditabilidade — DEV20R8
10. Preservação de contexto — DEV20R9
11. Estratégias versionáveis — DEV20R10
12. Suporte a replanejamento — DEV20R11

---

## 2. Vision

**Visão:** O utilizador nunca conversa com Rhino ou Grasshopper. O utilizador conversa com o PE AI Studio. As plataformas apenas executam intenções já planeadas.

| Dimensão                   | Estado alvo                                                |
| -------------------------- | ---------------------------------------------------------- |
| **Platform Agnostic**      | Plans reference capabilities — not GH/Rhino APIs — DEV20R7 |
| **Intent First**           | Every interaction starts as Intent Model — DEV20R1         |
| **Planning Before Acting** | No platform command without Execution Plan — DEV20R2       |
| **Deterministic**          | Same intent + context → same plan — DEV20R4                |
| **Explainable**            | Every plan step traceable — DEV20R5                        |
| **Composable**             | Plan steps compose across platforms — DEV20P6              |
| **Auditable**              | Full orchestration trace — DEV20R8                         |

---

## 3. Development Principles

### 3.1 Orchestration qualities (DEV20P1–7)

| ID          | Princípio                                     |
| ----------- | --------------------------------------------- |
| **DEV20P1** | **Platform Agnostic** — DEV20R7               |
| **DEV20P2** | **Intent First** — DEV20R1                    |
| **DEV20P3** | **Planning Before Acting** — DEV20R2, DEV20R3 |
| **DEV20P4** | **Deterministic** — DEV20R4                   |
| **DEV20P5** | **Explainable** — DEV20R5                     |
| **DEV20P6** | **Composable** — multi-platform plans         |
| **DEV20P7** | **Auditable** — DEV20R8                       |

### 3.2 Inviolable rules (DEV20R1–12)

| ID           | Regra                                                                             |
| ------------ | --------------------------------------------------------------------------------- |
| **DEV20R1**  | **Toda intenção é normalizada**                                                   |
| **DEV20R2**  | **Toda intenção gera um plano**                                                   |
| **DEV20R3**  | **Nenhuma plataforma interpreta linguagem natural**                               |
| **DEV20R4**  | **Todo plano é reproduzível**                                                     |
| **DEV20R5**  | **Toda decisão é explicável**                                                     |
| **DEV20R6**  | **Runtime coordena toda execução**                                                |
| **DEV20R7**  | **Planejamento é independente da plataforma**                                     |
| **DEV20R8**  | **Todo plano é auditável**                                                        |
| **DEV20R9**  | **Toda intenção preserva contexto**                                               |
| **DEV20R10** | **Toda estratégia é versionável**                                                 |
| **DEV20R11** | **Todo plano suporta replanejamento**                                             |
| **DEV20R12** | **Este documento constitui a autoridade oficial sobre orquestração de intenções** |

---

## 4. Repository Architecture

### 4.1 Code location

```
packages/core-sdk/
└── intent-orchestration/       # DEV20 authority
    ├── parser/                 # Intent Parser
    ├── classifier/             # Intent Classifier
    ├── context/                # Context Resolver
    ├── goals/                  # Goal Extractor
    ├── constraints/            # Constraint Resolver
    ├── planner/                # Execution Planner
    ├── strategy/               # Strategy Selector
    ├── validation/             # Validation Engine
    ├── serialization/          # Plan Serializer
    ├── telemetry/              # Telemetry
    ├── models/                 # Intent, Goal, Constraint, Execution Plan
    └── pipelines/              # Official pipelines §15.1
```

**Note:** Intent Orchestration lives **inside** Core SDK package tree — cognitive planning authority — but **documented separately** as DEV20. Runtime **never** parses NL — DEV20R3, DEV03R1.

### 4.2 Orchestration flow

```
Application submits UserRequest
    → Intent Parsing Pipeline — normalize — DEV20R1
    → Classification Pipeline — Intent Classifier
    → Context Resolver — session, project, platform context — DEV20R9
    → Goal Extractor — Goal Model
    → Constraint Resolver — Constraint Model
    → Planning Pipeline — Execution Planner + Strategy Selector — DEV20R10
    → Validation Pipeline — Validation Engine
    → Optimization Pipeline (optional) — plan simplify
    → Serialization Pipeline — Execution Plan — DEV20R2
    → Audit Pipeline — DEV20R8
    → Runtime receives ExecutionPlan DTO — DEV20R6
    → Runtime dispatches to Command Engines / Generation / Analysis / Debug
```

### 4.3 Forbidden locations

- **No NL parsing in** `apps/rhino-plugin/` — DEV20R3, DEV04
- **No NL parsing in** `apps/grasshopper-platform/` — DEV20R3, DEV08
- **No intent planning in** `packages/runtime/` — DEV03R1 — Runtime dispatches only
- **No direct platform API in** intent-orchestration/ — DEV20R7
- **No skip-plan platform commands** — DEV20R2

---

## 5. Package Architecture

### 5.1 Official components

| Component               | Responsibility                                                         |
| ----------------------- | ---------------------------------------------------------------------- |
| **Intent Parser**       | NL, structured commands, cognitive objectives → Intent Model — DEV20R1 |
| **Intent Classifier**   | Intent type, domain, urgency, platform targets                         |
| **Context Resolver**    | Bind session, project, platform context — DEV20R9                      |
| **Goal Extractor**      | Decompose Intent → Goal Model — DEV20R5                                |
| **Constraint Resolver** | Policies, permissions, resource limits                                 |
| **Execution Planner**   | Compose Execution Plan steps — DEV20R2                                 |
| **Strategy Selector**   | Choose planning strategy — versioned — DEV20R10                        |
| **Validation Engine**   | Plan completeness, constraint satisfaction                             |
| **Plan Serializer**     | Canonical Execution Plan output — DEV20R4                              |
| **Telemetry**           | Orchestration metrics, timing — DEV20R8                                |

### 5.2 Canonical models

| Model                   | Schema owner    | Required                 |
| ----------------------- | --------------- | ------------------------ |
| **Intent Model**        | DEV20           | Yes — DEV20R1            |
| **Goal Model**          | DEV20           | Yes — DEV20R5            |
| **Constraint Model**    | DEV20           | When constraints present |
| **Execution Plan**      | DEV20           | Yes — DEV20R2            |
| **Planning Graph**      | DEV20 (`IOG_*`) | Internal — audit         |
| **Strategy Graph**      | DEV20           | Yes — DEV20R10           |
| **Orchestration Audit** | DEV20           | Yes — DEV20R8            |

### 5.3 Intent Model (canonical)

| Field                 | Required                                                      |
| --------------------- | ------------------------------------------------------------- |
| **Intent ID**         | Yes                                                           |
| **Session ID**        | Yes                                                           |
| **Timestamp**         | Yes                                                           |
| **Source**            | natural_language \| structured_command \| cognitive_objective |
| **Raw payload**       | Original user input — audit only                              |
| **Normalized text**   | Parsed canonical form — DEV20R1                               |
| **Intent type**       | create \| modify \| analyze \| debug \| query \| …            |
| **Platform hints**    | Optional — resolved by planner — not binding                  |
| **Context refs**      | DEV20R9                                                       |
| **Trace correlation** | DEV20R8                                                       |

### 5.4 Execution Plan (canonical)

| Field                     | Required                                      |
| ------------------------- | --------------------------------------------- |
| **Plan ID**               | Yes                                           |
| **Intent ID**             | Yes — DEV20R5                                 |
| **Plan version**          | Yes — DEV20R10                                |
| **Steps**                 | Ordered plan steps — platform capability refs |
| **Goals covered**         | Goal Model refs                               |
| **Constraints satisfied** | Constraint Model refs                         |
| **Strategy ref**          | Strategy Graph version — DEV20R10             |
| **Explainability trace**  | Plan rationale — DEV20R5                      |
| **Replan token**          | Supports replanning — DEV20R11                |

### 5.5 Plan step types (platform-agnostic)

| Step type                | Typical dispatch                    |
| ------------------------ | ----------------------------------- |
| **rhino.command**        | Runtime → DEV06 Command Engine      |
| **grasshopper.command**  | Runtime → DEV16 Command Engine      |
| **grasshopper.generate** | Runtime → DEV17 Generation Engine   |
| **grasshopper.analyze**  | Runtime → DEV18 Analysis Engine     |
| **grasshopper.debug**    | Runtime → DEV19 Debug Engine        |
| **cognitive.reason**     | Runtime → Core SDK ReasoningService |
| **cognitive.memory**     | Runtime → Core SDK MemoryService    |

Steps reference **capabilities** — never native platform APIs — DEV20R7.

---

## 6. Application Architecture

### 6.1 Request → Plan pipeline

```
UserRequest (from Application)
    → Intent Parsing Pipeline
    → Classification Pipeline
    → Context Resolver + Goal Extractor + Constraint Resolver
    → Planning Pipeline
        → Strategy Selector — DEV20R10
        → Execution Planner — compose steps
    → Validation Engine
    → Plan Serializer
    → Orchestration Audit
    → Runtime.dispatch(ExecutionPlan) — DEV20R6
```

### 6.2 Post-plan dispatch (Runtime)

| Plan step                | Runtime routes to                        |
| ------------------------ | ---------------------------------------- |
| **rhino.***              | DEV06 Rhino Command Engine               |
| **grasshopper.command**  | DEV16 Command Engine                     |
| **grasshopper.generate** | DEV17 — GenerateIntent derived from plan |
| **grasshopper.analyze**  | DEV18 — AnalyzeRequest                   |
| **grasshopper.debug**    | DEV19 — DebugRequest                     |
| **cognitive.***          | DEV02 Core SDK services                  |

Intent Orchestration **never** calls platform APIs directly — DEV20R7, DEV20R6.

### 6.3 Replanning — DEV20R11

When execution fails or context changes:

```
Runtime failure signal
    → ReplanRequest (intent_id, plan_id, failure context)
    → Intent Orchestration — partial replan
    → New Execution Plan version
    → Runtime re-dispatch
```

Prior plan versions remain immutable in Orchestration Audit.

### 6.4 Reproducibility — DEV20R4

Deterministic orchestration requires:

- Versioned **Strategy Graph** snapshot — DEV20R10
- Immutable **Intent Model** at plan time
- Stable **Context Resolver** inputs — DEV20R9
- Versioned **classifier registry**
- Configuration hash in Orchestration Audit

---

## 7. SDK Architecture

| Direction                                | Allowed                       |
| ---------------------------------------- | ----------------------------- |
| Application → Intent Orchestration       | UserRequest                   |
| Intent Orchestration → Runtime           | ExecutionPlan — DEV20R6       |
| Intent Orchestration → Core SDK services | Yes — memory, reasoning input |
| Intent Orchestration → Platform APIs     | **No** — DEV20R7              |
| Runtime → Intent Orchestration           | ReplanRequest — DEV20R11      |
| Platform → Intent Orchestration          | **No** — DEV20R3              |

DTOs published in `sdk/` — `PeAiStudio.Intent.*` · `PeAiStudio.ExecutionPlan.*`.

---

## 8. Runtime Architecture

### 8.1 Runtime ↔ Orchestration boundary

| Intent Orchestration (DEV20) | Runtime (DEV03)                        |
| ---------------------------- | -------------------------------------- |
| Produces Execution Plan      | Consumes and dispatches plan           |
| Parses NL                    | **Never** parses NL — DEV20R3          |
| Selects strategies           | Executes steps in order — DEV20R6      |
| Supports replanning          | Signals failures for replan — DEV20R11 |
| Platform-agnostic            | Routes to platform adapters            |

### 8.2 Integration with PAOS (CA-06)

| PAOS Manager          | DEV20 integration                |
| --------------------- | -------------------------------- |
| **Intent Manager**    | Intent Model lifecycle — DEV20R1 |
| **Planning Manager**  | Execution Planner alignment      |
| **Context Manager**   | Context Resolver input — DEV20R9 |
| **Execution Manager** | Runtime dispatch — DEV20R6       |

---

## 9. State Management

### 9.1 Orchestration job states

```
Received → Parsing → Classifying → Planning → Validating → Planned
                                              ↘ Failed → Audit + error
                                              ↘ Replanning → Planned (new version)
```

### 9.2 Plan versioning — DEV20R10

| Artifact                | Versioning                  |
| ----------------------- | --------------------------- |
| **Execution Plan**      | plan_id + monotonic version |
| **Strategy Graph**      | strategy_registry_version   |
| **Intent Model**        | Immutable per intent_id     |
| **Orchestration Audit** | Append-only — DEV20R8       |

---

## 10. Dependency Rules

### 10.1 Dependency matrix

| From                  | To                         | Allowed                               |
| --------------------- | -------------------------- | ------------------------------------- |
| intent-orchestration/ | core-sdk services          | Yes — read/write cognitive context    |
| intent-orchestration/ | Runtime API                | Yes — deliver ExecutionPlan — DEV20R6 |
| intent-orchestration/ | runtime/ internals         | **No**                                |
| intent-orchestration/ | rhino/ · grasshopper/ apps | **No** — DEV20R7                      |
| intent-orchestration/ | command-engine/            | **No** direct                         |
| apps/                 | intent-orchestration/      | Yes — via Core SDK facade             |
| apps/                 | platform NL parsing        | **No** — DEV20R3                      |

---

## 11. Coding Standards

| Standard            | Rule                                                    |
| ------------------- | ------------------------------------------------------- |
| **Namespace**       | `PeAiStudio.Core.IntentOrchestration.<area>`            |
| **Pure planning**   | Planners emit Execution Plan — no platform side effects |
| **Capability refs** | Plan steps use capability ids — not GH/Rhino GUIDs      |
| **Explainability**  | Every plan includes trace — DEV20R5                     |
| **Errors**          | Orchestration Audit + partial Intent Model              |
| **Logging**         | `intent_id`, `plan_id`, `session_id`                    |
| **Tests**           | Golden request → plan fixtures — no platform            |

---

## 12. Testing Strategy

**Location:** `tests/core-sdk/intent-orchestration/`.

| Test type           | Scope                                          |
| ------------------- | ---------------------------------------------- |
| **Unit**            | Parser, classifier, planner, strategy selector |
| **Contract**        | DEV20R1–R12 compliance                         |
| **Normalization**   | Every input → Intent Model — DEV20R1           |
| **Plan presence**   | Every intent → Execution Plan — DEV20R2        |
| **Reproducibility** | Same input → same plan — DEV20R4               |
| **Explainability**  | Plan trace present — DEV20R5                   |
| **Replanning**      | Failure → new plan version — DEV20R11          |
| **Integration**     | Mock Runtime dispatch — no platform            |
| **Golden fixtures** | NL/command → expected Execution Plan           |

---

## 13. Build Pipeline

- Built as part of `packages/core-sdk/intent-orchestration/`
- **Orchestration Manifest** in CI
- **Golden orchestration fixtures** regression suite
- Strategy registry version pinned in CI

---

## 14. Release Strategy

- Orchestration schema version in Orchestration Manifest
- New intent type → minor version
- Breaking Execution Plan shape → major
- Strategy registry changes → compatibility matrix — DEV20R10

---

## 15. Rules

### 15.1 Official pipelines

| Pipeline                    | Purpose                                         |
| --------------------------- | ----------------------------------------------- |
| **Intent Parsing Pipeline** | Normalize input — DEV20R1                       |
| **Classification Pipeline** | Intent Classifier                               |
| **Planning Pipeline**       | Goal + Constraint + Execution Planner — DEV20R2 |
| **Validation Pipeline**     | Plan completeness gate                          |
| **Optimization Pipeline**   | Optional plan simplification                    |
| **Serialization Pipeline**  | Execution Plan output — DEV20R4                 |
| **Audit Pipeline**          | Orchestration Audit — DEV20R8                   |

### 15.2 Public API

| API                   | Purpose                           |
| --------------------- | --------------------------------- |
| **Orchestration API** | Submit request, get plan status   |
| **Intent API**        | Retrieve Intent Model             |
| **Plan API**          | Retrieve Execution Plan, versions |
| **Replan API**        | Trigger replanning — DEV20R11     |
| **Diagnostics API**   | Timeline, telemetry               |

---

## 16. Constraints

| Constraint                | Descrição |
| ------------------------- | --------- |
| **Normalized intent**     | DEV20R1   |
| **Plan mandatory**        | DEV20R2   |
| **No platform NL**        | DEV20R3   |
| **Runtime dispatch only** | DEV20R6   |
| **Platform agnostic**     | DEV20R7   |
| **Context preserved**     | DEV20R9   |
| **Versioned strategies**  | DEV20R10  |

---

## 17. Anti-Patterns

| Anti-pattern                        | Violation        | Correctivo                     |
| ----------------------------------- | ---------------- | ------------------------------ |
| **NL parsing in Rhino/GH plugin**   | DEV20R3          | intent-orchestration/          |
| **Direct platform command from UI** | DEV20R2          | Execution Plan → Runtime       |
| **Planning in Runtime**             | DEV03R1, DEV20R6 | intent-orchestration/          |
| **GH GUID in plan step**            | DEV20R7          | Capability ref                 |
| **Non-explainable plan**            | DEV20R5          | Explainability trace           |
| **Non-reproducible plan**           | DEV20R4          | Strategy version + config hash |
| **Skip Intent Model**               | DEV20R1          | Intent Parsing Pipeline        |
| **Silent orchestration failure**    | DEV20R8          | Orchestration Audit            |
| **Platform-specific planner**       | DEV20R7          | Capability abstraction         |
| **Mutable plan history**            | DEV20R8          | Append-only audit              |
| **No replan on failure**            | DEV20R11         | Replan API                     |

---

## 18. Future Evolution

| Horizon                      | Capability                                            |
| ---------------------------- | ----------------------------------------------------- |
| **Revit / Dynamo adapters**  | Same Execution Plan — new step types                  |
| **Multi-intent batching**    | Composite plans — DEV20P6                             |
| **Collaborative planning**   | Shared plan review before dispatch                    |
| **Learning from outcomes**   | Memory feedback → strategy ranking — not in-engine ML |
| **Voice / multimodal input** | New parser adapters — same Intent Model               |

**Frozen:** DEV20R1–12, components §5.1, models §5.2, pipelines §15.1, IOG Graph schema.

---

## 19. Integration

### 19.1 Development stack

| Documento                                                                                                         | Integração                          |
| ----------------------------------------------------------------------------------------------------------------- | ----------------------------------- |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV-02                                                          | Parent package — cognitive services |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV-03                                                            | Execution Plan → DEV21 — DEV20R6    |
| [Planning Architecture](PLANNING_ARCHITECTURE.md) DEV-21                                                          | Execution Plan input — downstream   |
| [Monorepo Architecture](MONOREPO_ARCHITECTURE.md) DEV-01                                                          | Package location                    |
| [Rhino Plugin Architecture](RHINO_PLUGIN_ARCHITECTURE.md) DEV-04                                                  | Submits requests — no NL — DEV20R3  |
| [Rhino Command Engine Architecture](RHINO_COMMAND_ENGINE_ARCHITECTURE.md) DEV-06                                  | rhino.* plan steps                  |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV-08                                  | Submits requests — no NL — DEV20R3  |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) DEV-16                      | grasshopper.command steps           |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) DEV-17                | grasshopper.generate steps          |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV-18                    | grasshopper.analyze steps           |
| [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) DEV-19                          | grasshopper.debug steps             |
| [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md) CA-01                                         | Intent-first cognition              |
| [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP05 | Published Intent input — IMP05R9    |
| [Reasoning Architecture](../architecture/REASONING_ARCHITECTURE.md) CA-04                                         | Planner input                       |
| [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) CA-06                           | Intent/Planning Managers            |

### 19.2 Ownership matrix

| Topic                                             | Owner                |
| ------------------------------------------------- | -------------------- |
| **Intent Orchestration**                          | **DEV20 (this doc)** |
| **Intent interpretation (NL → published Intent)** | **IMP05**            |
| **IOG Graph schema**                              | **DEV20** (`IOG_*`)  |
| **Intent Model**                                  | **DEV20**            |
| **Execution Plan**                                | **DEV20**            |
| **Cognitive services**                            | DEV02                |
| **Plan execution**                                | DEV03 Runtime        |
| **Platform actuation**                            | DEV06 · DEV16        |
| **Parametric engines**                            | DEV17–19             |

### 19.3 Cross-platform stack summary

| Layer                  | DEV                 |
| ---------------------- | ------------------- |
| Application            | DEV04 · DEV08 · CLI |
| **Human Interaction**  | **DEV29**           |
| **Session**            | **DEV27**           |
| **Conversation**       | **DEV28**           |
| **Orchestration**      | **DEV20 Intent**    |
| **Workflow**           | **DEV26**           |
| **Planning**           | **DEV21 Planning**  |
| **Agent Coordination** | **DEV23**           |
| **Task Execution**     | **DEV22**           |
| **Tool Invocation**    | **DEV24**           |
| **Collaboration**      | **DEV25**           |
| Execution host         | DEV03 Runtime       |
| CAD actuation          | DEV06               |
| Parametric stack       | DEV08–19            |

---

## 20. Epilogue

Orquestração de intenções não é um atalho para comandos nativos. É a **fronteira oficial** entre linguagem humana e execução técnica — intenções normalizadas, objectivos extraídos, restrições respeitadas, planos determinísticos entregues ao Runtime antes de qualquer plataforma agir.

O utilizador fala com o **PE AI Studio**. O **Intent Orchestrator** traduz. A **[Planning Architecture](PLANNING_ARCHITECTURE.md)** decompõe. A **[Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md)** atribui agentes. A **[Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md)** executa. Rhino e Grasshopper **materializam**.

Sem DEV20, cada plataforma interpretaria pedidos à sua maneira. Com DEV20, existe **uma** linguagem de execução — explicável, reproduzível, auditável, independente de plataforma.

> _"A Intent Orchestration estabelece a arquitetura oficial de transformação de intenções em planos de execução, desacoplando completamente a interação humana das plataformas de modelagem."_

---

## Document History

| Version | Date       | Author                   | Changes                                                     |
| ------- | ---------- | ------------------------ | ----------------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Intent Orchestration Architecture — DEV20-PEAI-2026 |

## Related Documents

| Document                                                                                    | Relationship                             |
| ------------------------------------------------------------------------------------------- | ---------------------------------------- |
| [Development Index](README.md)                                                              | Navigation                               |
| [Architecture Baseline & Governance](ARCHITECTURE_BASELINE_GOVERNANCE.md)                   | Normative baseline — DEV30               |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)                                           | Parent — DEV02                           |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                             | Plan dispatch — DEV03                    |
| [Planning Architecture](PLANNING_ARCHITECTURE.md)                                           | Execution Plan → Execution Graph — DEV21 |
| [Human Interaction Architecture](HUMAN_INTERACTION_ARCHITECTURE.md)                         | Input source — DEV29                     |
| [Conversation Architecture](CONVERSATION_ARCHITECTURE.md)                                   | Message source — DEV28                   |
| [Workflow Architecture](WORKFLOW_ARCHITECTURE.md)                                           | Process orchestration — DEV26            |
| [Session Architecture](SESSION_ARCHITECTURE.md)                                             | Session scope — DEV27                    |
| [Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md)                       | Agent assignment — DEV23                 |
| [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md)                               | Task Execution — DEV22                   |
| [Tool Invocation Architecture](TOOL_INVOCATION_ARCHITECTURE.md)                             | Tool Invocation — DEV24                  |
| [Multi-Agent Collaboration Architecture](MULTI_AGENT_COLLABORATION_ARCHITECTURE.md)         | Collaboration — DEV25                    |
| [Rhino Plugin Architecture](RHINO_PLUGIN_ARCHITECTURE.md)                                   | Application — DEV04                      |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                   | Application — DEV08                      |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) | Plan step — DEV17                        |
| [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md)                         | Cognitive alignment — CA-01              |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                          | tests/core-sdk/intent-orchestration/     |

## Orchestration Pipeline

```
User → Human Interaction (DEV29) → Session (DEV27) → Conversation (DEV28) → Parse → Classify → Plan → Execution Plan → Workflow (DEV26) → Planning (DEV21) → Agent Coordination (DEV23) → Task Execution (DEV22) → Collaboration (DEV25) → Tool Invocation (DEV24) → Command Engines
```
