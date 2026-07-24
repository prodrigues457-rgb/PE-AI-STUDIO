# Planning Architecture

## Planning — Decomposição de Execution Plans em Grafos de Tarefas Executáveis

| Field                   | Value                                                                                                                                                               |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**         | DEV21-PEAI-2026                                                                                                                                                     |
| **Version**             | 1.0                                                                                                                                                                 |
| **Status**              | **Active — Maximum Planning Authority**                                                                                                                             |
| **Owner**               | Chief Software Architect · Chief AI Architect                                                                                                                       |
| **Co-owners**           | CTO · Chief Product Architect                                                                                                                                       |
| **Issued under**        | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                                                                 |
| **Parent authority**    | [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV02 · [Monorepo Architecture](MONOREPO_ARCHITECTURE.md) DEV01                                                   |
| **Upstream alignment**  | [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md) DEV20 — Execution Plan input                                                              |
| **Execution alignment** | [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV03 — Execution Graph dispatch                                                                                    |
| **Cognitive alignment** | [Reasoning Architecture](../architecture/REASONING_ARCHITECTURE.md) CA-04 · [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) CA-06 |
| **Last Reviewed**       | 2026-07-23                                                                                                                                                          |
| **Horizon**             | Permanent — evolves via ADR + versioned amendment only                                                                                                              |
| **Nature**              | **Execution planning layer** — Execution Plan → Execution Graph — read-only on context — no platform invocation                                                     |

**Autoridade:** Este documento define **oficialmente a Planning Architecture** do PE AI Studio — camada responsável por transformar **Execution Plans** produzidos pela [Intent Orchestration](INTENT_ORCHESTRATION_ARCHITECTURE.md) em **planos executáveis** compostos por Tasks, Dependencies, Resources, Policies e Estratégias de Execução.

**Distinção inviolável:**

| Documento                                                                                                       | Pergunta                                       | Escopo                                                |
| --------------------------------------------------------------------------------------------------------------- | ---------------------------------------------- | ----------------------------------------------------- |
| **Planning Architecture (este doc)**                                                                            | _Como decompor planos em tarefas executáveis?_ | Task Graph, scheduling, constraints — Execution Graph |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md)                                       | _Como transformar pedidos em Execution Plan?_  | Parse, classify — DEV20                               |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                                                 | _Como executar tarefas?_                       | Dispatch, monitor — DEV03                             |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)                                                               | _Onde vive a cognição?_                        | Memory, reasoning — DEV02                             |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)                         | _Como executar grafos paramétricos?_           | GDM compute — DEV12                                   |
| [Workflow Engine Implementation Architecture](../implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | _Como compor workflows a partir de Intent?_    | Builder · templates — IMP06                           |
| [Planning Engine Implementation Architecture](../implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | _Como gerar planos a partir de Workflow?_      | Plan · dependencies · optimize — IMP07                |

**Regras de isolamento:**

- O Planning **NÃO executa** acções — DEV21R6
- O Planning **NÃO constrói** planos fora do Planning Engine — IMP07R4
- O Planning **NÃO invoca** plataformas — DEV21R6
- O Planning **NÃO modifica** contexto — read-only bind
- Intent descreve o **objectivo**; Planning determina **como** alcançá-lo; Execution **realiza** — visão oficial
- Toda comunicação via **Runtime** — DEV21R7

---

## Princípio Fundamental

A Planning Architecture constitui o **mecanismo oficial de decomposição** entre intenção planificada e execução operacional.

**Intent** descreve o objectivo.  
**Planning** determina como alcançá-lo.  
**Execution** realiza o plano.

O Planning produz **Execution Graphs** determinísticos, explicáveis e auditáveis — entregues ao Runtime sem side effects.

---

## Princípio Arquitetural Oficial

> _"A Planning Architecture estabelece o mecanismo oficial de decomposição de intenções em tarefas executáveis, preservando independência de plataforma, determinismo, rastreabilidade e separação entre planejamento, execução e cognição."_

---

## Official Artifacts

| Artefacto             | Definição                                    |
| --------------------- | -------------------------------------------- |
| **Planning Manifest** | Schema version, task registry, strategy refs |
| **Execution Graph**   | Canonical runnable output — DEV21R1          |
| **Task Registry**     | Persistent task identities — DEV21R2         |
| **Dependency Report** | Explicit dependency graph — DEV21R3          |
| **Constraint Report** | Constraint satisfaction evidence             |
| **Scheduling Report** | Schedule order, parallelism groups           |
| **Recovery Plan**     | Failure-aware recovery strategy — DEV21R9    |
| **Planning Audit**    | Conformidade DEV21R — DEV21R11               |
| **Planning Graph**    | Internal decomposition — `PLG_*`             |

---

## Official Planning Graph

O **Planning Graph (PLG Graph)** — node type `PLG_*`:

```
Execution Plan (DEV20)
    ↓
Planning Engine (DEV21)
    ↓
Task Graph Builder
    ↓
Dependency Resolver
    ↓
Constraint Solver
    ↓
Resource Planner · Scheduling Planner
    ↓
Execution Graph
    ↓
Agent Coordination (DEV23)
    ↓
Task Execution (DEV22)
    ↓
Runtime (DEV03)
    ↓
Platform Command Engines · DEV17–19
```

---

## Platform Stack Position

| Layer                | DEV             | Planning role                        |
| -------------------- | --------------- | ------------------------------------ |
| Application          | DEV04 · DEV08   | No planning                          |
| Orchestration        | DEV20           | Produces **Execution Plan** — input  |
| **Workflow**         | **DEV26**       | **Process scope — per-phase input**  |
| **Planning**         | **DEV21**       | **Execution Plan → Execution Graph** |
| Cognition            | DEV02           | Reasoning input — no execution       |
| Execution host       | DEV03           | Hosts Task Execution                 |
| **Coordination**     | **DEV23 Agent** | **Task → agent assignment**          |
| **Task Execution**   | **DEV22**       | **Executes assigned tasks**          |
| **Tool Invocation**  | **DEV24**       | **Agent tool access**                |
| **Collaboration**    | **DEV25**       | **Multi-agent protocols**            |
| CAD actuation        | DEV06           | Task target — DEV22 dispatch         |
| Parametric actuation | DEV16           | Task target                          |
| Parametric engines   | DEV17–19        | Task targets                         |

---

## 1. Mission

Produzir planos **determinísticos**, **explicáveis** e **auditáveis** que possam ser executados pelo Runtime em **qualquer plataforma suportada**.

**Objectivos:**

1. Autoridade oficial sobre planejamento de execução — DEV21R12
2. Execution Plan → Planning Graph — DEV21R1
3. Task identity persistente — DEV21R2
4. Dependências explícitas — DEV21R3
5. Reproducibilidade — DEV21R4
6. Estratégias explicáveis — DEV21R5
7. Zero execução em Planning — DEV21R6
8. Runtime-only I/O — DEV21R7
9. Platform-independent — DEV21R8
10. Replanejamento — DEV21R9
11. Rastreabilidade — DEV21R10
12. Artefactos auditáveis — DEV21R11

---

## 2. Vision

**Visão:** Intent descreve o objectivo. Planning determina como alcançá-lo. Execution realiza o plano.

| Dimensão                 | Estado alvo                                 |
| ------------------------ | ------------------------------------------- |
| **Planning First**       | No Runtime dispatch without Execution Graph |
| **Platform Independent** | Tasks use capability refs — DEV21R8         |
| **Deterministic**        | Same Execution Plan → same graph — DEV21R4  |
| **Explainable**          | Every strategy traceable — DEV21R5          |
| **Composable**           | Composite tasks nest cleanly                |
| **Incremental**          | Partial replan on delta — DEV21R9           |
| **Constraint Driven**    | Constraint Solver gate                      |
| **Resource Aware**       | Resource Planner binds capacity             |
| **Failure Aware**        | Recovery Planner — DEV21P9                  |
| **Auditable**            | Planning Audit — DEV21R11                   |

---

## 3. Development Principles

### 3.1 Planning qualities (DEV21P1–10)

| ID           | Princípio                                 |
| ------------ | ----------------------------------------- |
| **DEV21P1**  | **Planning First** — DEV21R1              |
| **DEV21P2**  | **Platform Independent** — DEV21R8        |
| **DEV21P3**  | **Deterministic** — DEV21R4               |
| **DEV21P4**  | **Explainable** — DEV21R5                 |
| **DEV21P5**  | **Composable** — task nesting             |
| **DEV21P6**  | **Incremental** — DEV21R9                 |
| **DEV21P7**  | **Constraint Driven** — Constraint Solver |
| **DEV21P8**  | **Resource Aware** — Resource Planner     |
| **DEV21P9**  | **Failure Aware** — Recovery Planner      |
| **DEV21P10** | **Auditable** — DEV21R11                  |

### 3.2 Inviolable rules (DEV21R1–12)

| ID           | Regra                                                                                                     |
| ------------ | --------------------------------------------------------------------------------------------------------- |
| **DEV21R1**  | **Todo Execution Plan gera um Planning Graph**                                                            |
| **DEV21R2**  | **Todo Task possui identidade persistente**                                                               |
| **DEV21R3**  | **Toda dependência é explícita**                                                                          |
| **DEV21R4**  | **Todo plano é reproduzível**                                                                             |
| **DEV21R5**  | **Toda estratégia é explicável**                                                                          |
| **DEV21R6**  | **Nenhum componente executa ações**                                                                       |
| **DEV21R7**  | **Toda comunicação ocorre exclusivamente através do Runtime**                                             |
| **DEV21R8**  | **Todo planejamento é independente da plataforma**                                                        |
| **DEV21R9**  | **Todo plano suporta replanejamento**                                                                     |
| **DEV21R10** | **Toda alteração preserva rastreabilidade**                                                               |
| **DEV21R11** | **Todo planejamento gera artefatos auditáveis**                                                           |
| **DEV21R12** | **A Planning Architecture constitui a autoridade oficial sobre planejamento de execução do PE AI Studio** |

---

## 4. Repository Architecture

### 4.1 Code location

```
packages/core-sdk/
└── planning/                   # DEV21 authority
    ├── engine/                 # Planning Engine
    ├── tasks/                  # Task Graph Builder
    ├── dependency/             # Dependency Resolver
    ├── constraints/            # Constraint Solver
    ├── goals/                  # Goal Planner
    ├── resources/              # Resource Planner
    ├── priority/               # Priority Planner
    ├── scheduling/             # Scheduling Planner
    ├── recovery/               # Recovery Planner
    ├── optimization/           # Optimization Planner
    ├── validation/             # Validation Engine
    ├── telemetry/              # Planning Telemetry
    ├── models/                 # Graphs, strategies, tasks
    └── pipelines/              # Official pipelines §15.1
```

**Note:** Planning lives in Core SDK — **plans only**, never executes. Runtime receives **Execution Graph** and dispatches — DEV21R6, DEV21R7.

### 4.2 Planning flow

```
Runtime receives PlanningRequest (Execution Plan from DEV20)
    → Planning Pipeline — DEV21R1
    → Task Expansion Pipeline — Task Graph Builder
    → Dependency Resolution Pipeline — DEV21R3
    → Constraint Resolution Pipeline — Constraint Solver
    → Resource + Scheduling Pipelines
    → Recovery Planning (optional) — DEV21R9
    → Validation Pipeline
    → Optimization Pipeline (optional)
    → Serialization Pipeline — Execution Graph
    → Audit Pipeline — DEV21R11
    → Runtime receives ExecutionGraph DTO
    → Runtime executes tasks → DEV06 · DEV16 · DEV17–19
```

### 4.3 Forbidden locations

- **No task execution in** planning/ — DEV21R6
- **No platform API calls in** planning/ — DEV21R6, DEV21R8
- **No context mutation in** planning/ — read-only bind
- **No planning in** Runtime — DEV03R1 — Runtime executes only
- **No skip Planning** for multi-step Execution Plans — DEV21R1

---

## 5. Package Architecture

### 5.1 Official components

| Component                | Responsibility                                     |
| ------------------------ | -------------------------------------------------- |
| **Planning Engine**      | Orchestrate planning pipelines — DEV21R12          |
| **Task Graph Builder**   | Expand Execution Plan steps → Task Graph — DEV21R2 |
| **Dependency Resolver**  | Explicit dependency edges — DEV21R3                |
| **Constraint Solver**    | Satisfy Constraint Graph                           |
| **Goal Planner**         | Map goals to task coverage                         |
| **Resource Planner**     | Resource Graph allocation                          |
| **Priority Planner**     | Task priority ordering                             |
| **Scheduling Planner**   | Sequential / parallel schedule                     |
| **Recovery Planner**     | Recovery Strategy — failure aware — DEV21R9        |
| **Optimization Planner** | Plan simplify — non-executing                      |
| **Validation Engine**    | Graph completeness gate                            |
| **Planning Telemetry**   | Metrics, timing — DEV21R11                         |

### 5.2 Canonical models

| Model                  | Schema owner    | Required                 |
| ---------------------- | --------------- | ------------------------ |
| **Execution Plan**     | DEV20           | Input                    |
| **Planning Graph**     | DEV21 (`PLG_*`) | Yes — DEV21R1            |
| **Task Graph**         | DEV21           | Yes — DEV21R2            |
| **Dependency Graph**   | DEV21           | Yes — DEV21R3            |
| **Resource Graph**     | DEV21           | When resources scoped    |
| **Constraint Graph**   | DEV21           | When constraints present |
| **Execution Strategy** | DEV21           | Yes — DEV21R5            |
| **Recovery Strategy**  | DEV21           | When recovery scoped     |
| **Execution Graph**    | DEV21           | Output to Runtime        |

### 5.3 Task types

| Type                 | Description                                        |
| -------------------- | -------------------------------------------------- |
| **Atomic Task**      | Single capability invocation — indivisible         |
| **Composite Task**   | Nested sub-graph — composable                      |
| **Conditional Task** | Branch on predicate — explainable                  |
| **Parallel Task**    | Concurrent child tasks                             |
| **Sequential Task**  | Ordered child tasks                                |
| **Deferred Task**    | Scheduled for later wave                           |
| **Validation Task**  | Pre/post condition check — no platform side effect |
| **Recovery Task**    | Recovery Planner output — DEV21R9                  |

Every task **must** have persistent **task_id** — DEV21R2.

### 5.4 Execution Graph (canonical output)

| Field                    | Required                          |
| ------------------------ | --------------------------------- |
| **Graph ID**             | Yes                               |
| **Plan ID**              | Source Execution Plan ref — DEV20 |
| **Graph version**        | Yes — DEV21R10                    |
| **Tasks**                | Task Graph — DEV21R2              |
| **Dependencies**         | Explicit edges — DEV21R3          |
| **Schedule**             | Scheduling Report ref             |
| **Resources**            | Resource Graph ref                |
| **Execution Strategy**   | Strategy ref — DEV21R5            |
| **Recovery Strategy**    | When failure-aware                |
| **Explainability trace** | Plan rationale — DEV21R5          |

---

## 6. Application Architecture

### 6.1 Execution Plan → Execution Graph pipeline

```
PlanningRequest (from Runtime — carries Execution Plan DEV20)
    → Planning Pipeline — bind Execution Plan — DEV21R1
    → Task Expansion — Task Graph Builder
    → Dependency Resolution — DEV21R3
    → Constraint Resolution
    → Goal Planner alignment
    → Resource Planner + Priority Planner + Scheduling Planner
    → Recovery Planner (optional)
    → Validation Engine
    → Optimization Planner (optional)
    → Serialization — Execution Graph
    → Planning Audit — DEV21R11
    → Runtime.dispatch(ExecutionGraph)
```

### 6.2 Post-planning dispatch (Runtime)

| Task capability          | Runtime routes to          |
| ------------------------ | -------------------------- |
| **rhino.***              | DEV06 Rhino Command Engine |
| **grasshopper.command**  | DEV16 Command Engine       |
| **grasshopper.generate** | DEV17 Generation Engine    |
| **grasshopper.analyze**  | DEV18 Analysis Engine      |
| **grasshopper.debug**    | DEV19 Debug Engine         |
| **cognitive.***          | DEV02 Core SDK services    |

Planning **never** invokes these directly — DEV21R6, DEV21R7.

### 6.3 Replanning — DEV21R9

```
Runtime task failure
    → ReplanRequest (graph_id, failed_task_id, context)
    → Planning Engine — incremental replan
    → New Execution Graph version — DEV21R10
    → Runtime re-dispatch
```

Prior graph versions remain in Planning Audit — immutable history.

### 6.4 Reproducibility — DEV21R4

Deterministic planning requires:

- Immutable **Execution Plan** input version — DEV20
- Versioned **task registry** snapshot
- Stable **constraint** and **resource** inputs
- Strategy **configuration hash** in Planning Audit
- No non-deterministic hooks without documented seed

---

## 7. SDK Architecture

| Direction                    | Allowed                          |
| ---------------------------- | -------------------------------- |
| Runtime → Planning           | PlanningRequest + Execution Plan |
| Planning → Runtime           | ExecutionGraph — DEV21R7         |
| Planning → Core SDK services | Read-only — reasoning input      |
| Planning → Platform APIs     | **No** — DEV21R6                 |
| Planning → context mutation  | **No**                           |
| Application → Planning       | **No** direct — via Runtime      |

DTOs published in `sdk/` — `PeAiStudio.Planning.*` · `PeAiStudio.ExecutionGraph.*`.

---

## 8. Runtime Architecture

### 8.1 Runtime ↔ Planning boundary

| Planning (DEV21)         | Runtime (DEV03)                       |
| ------------------------ | ------------------------------------- |
| Produces Execution Graph | Consumes and schedules tasks          |
| Resolves dependencies    | Executes in schedule order — DEV21R6  |
| Plans recovery           | Signals failures for replan — DEV21R9 |
| Platform-agnostic tasks  | Routes to platform adapters           |
| **Never executes**       | **Always executes**                   |

### 8.2 End-to-end flow (DEV20 → DEV21 → DEV03)

```
UserRequest
    → DEV20 Intent Orchestration → Execution Plan
    → DEV26 Workflow → orchestrated phases
    → DEV21 Planning → Execution Graph
    → DEV23 Agent Coordination → agent assignments
    → DEV22 Task Execution → platform operations
    → DEV24 Tool Invocation → agent tool calls
    → DEV25 Multi-Agent Collaboration → agent protocols
    → DEV06 / DEV16 / DEV17–19
```

---

## 9. State Management

### 9.1 Planning job states

```
Requested → Planning → Expanding → Resolving → Scheduling → Validating → Planned
                                              ↘ Failed → Audit + partial graph
                                              ↘ Replanning → Planned (new version)
```

### 9.2 Graph versioning — DEV21R10

| Artifact            | Versioning                         |
| ------------------- | ---------------------------------- |
| **Execution Graph** | graph_id + monotonic version       |
| **Task Registry**   | Persistent task_id across versions |
| **Planning Audit**  | Append-only — DEV21R11             |
| **Recovery Plan**   | Linked to graph version            |

---

## 10. Dependency Rules

### 10.1 PlanningRequest model (canonical)

| Field                  | Required                        |
| ---------------------- | ------------------------------- |
| **Request ID**         | Yes                             |
| **Session ID**         | Yes                             |
| **Execution Plan ref** | Yes — DEV20 output              |
| **Timestamp**          | Yes                             |
| **Planning scope**     | full \| incremental \| recovery |
| **Constraint refs**    | From Execution Plan             |
| **Resource hints**     | Optional                        |
| **Trace correlation**  | DEV21R10                        |

### 10.2 Dependency matrix

| From      | To                           | Allowed                       |
| --------- | ---------------------------- | ----------------------------- |
| planning/ | intent-orchestration/ models | Yes — read Execution Plan     |
| planning/ | core-sdk reasoning           | Yes — read-only               |
| planning/ | Runtime API                  | Yes — deliver graph — DEV21R7 |
| planning/ | command-engine/              | **No** — DEV21R6              |
| planning/ | generation/analysis/debug    | **No** direct                 |
| planning/ | platform apps                | **No**                        |
| Runtime   | planning/                    | Yes — PlanningRequest         |

---

## 11. Coding Standards

| Standard            | Rule                                                        |
| ------------------- | ----------------------------------------------------------- |
| **Namespace**       | `PeAiStudio.Core.Planning.<area>`                           |
| **Pure planning**   | Components emit graphs — no side effects — DEV21R6          |
| **Task IDs**        | Stable, persistent — DEV21R2                                |
| **Dependencies**    | Explicit edges only — DEV21R3                               |
| **Capability refs** | Tasks reference capabilities — not platform GUIDs — DEV21R8 |
| **Errors**          | Planning Audit + partial graph when possible                |
| **Logging**         | `request_id`, `graph_id`, `plan_id`, `task_id`              |
| **Tests**           | Golden Execution Plan → Execution Graph — no platform       |

---

## 12. Testing Strategy

**Location:** `tests/core-sdk/planning/`.

| Test type           | Scope                                           |
| ------------------- | ----------------------------------------------- |
| **Unit**            | Task builder, dependency resolver, schedulers   |
| **Contract**        | DEV21R1–R12 compliance                          |
| **Planning Graph**  | Every Execution Plan → Planning Graph — DEV21R1 |
| **Task identity**   | Persistent task_id — DEV21R2                    |
| **Dependencies**    | All edges explicit — DEV21R3                    |
| **Reproducibility** | Same input → same graph — DEV21R4               |
| **Explainability**  | Strategy trace present — DEV21R5                |
| **No execution**    | Zero platform calls — DEV21R6                   |
| **Replanning**      | Failure → new graph version — DEV21R9           |
| **Golden fixtures** | Execution Plan → expected Execution Graph       |

---

## 13. Build Pipeline

- Built as part of `packages/core-sdk/planning/`
- **Planning Manifest** in CI
- **Golden planning fixtures** regression suite
- Task registry version pinned in CI

---

## 14. Release Strategy

- Planning schema version in Planning Manifest
- New task type → minor version
- Breaking Execution Graph shape → major
- Task registry changes → compatibility matrix — DEV21R2

---

## 15. Rules

### 15.1 Official pipelines

| Pipeline                           | Purpose                         |
| ---------------------------------- | ------------------------------- |
| **Planning Pipeline**              | Orchestration entry — DEV21R1   |
| **Task Expansion Pipeline**        | Task Graph Builder              |
| **Dependency Resolution Pipeline** | Dependency Resolver — DEV21R3   |
| **Constraint Resolution Pipeline** | Constraint Solver               |
| **Scheduling Pipeline**            | Priority + Scheduling Planners  |
| **Validation Pipeline**            | Validation Engine               |
| **Optimization Pipeline**          | Optimization Planner — optional |
| **Serialization Pipeline**         | Execution Graph output          |
| **Audit Pipeline**                 | Planning Audit — DEV21R11       |

### 15.2 Public API

| API                | Purpose                                |
| ------------------ | -------------------------------------- |
| **Planning API**   | Start, cancel, status — Runtime bridge |
| **Task API**       | Task Registry lookup — DEV21R2         |
| **Scheduling API** | Schedule + parallel groups             |
| **Dependency API** | Dependency Report                      |
| **Constraint API** | Constraint Report                      |
| **Recovery API**   | Recovery Plan — DEV21R9                |

---

## 16. Constraints

| Constraint                   | Descrição      |
| ---------------------------- | -------------- |
| **Planning Graph mandatory** | DEV21R1        |
| **No execution**             | DEV21R6        |
| **Runtime only I/O**         | DEV21R7        |
| **Platform agnostic**        | DEV21R8        |
| **Explicit dependencies**    | DEV21R3        |
| **Audit mandatory**          | DEV21R11       |
| **No context mutation**      | read-only bind |

---

## 17. Anti-Patterns

| Anti-pattern                        | Violation                                       | Correctivo                     |
| ----------------------------------- | ----------------------------------------------- | ------------------------------ |
| **Execute task in Planning Engine** | DEV21R6                                         | Runtime dispatch               |
| **Skip Planning for complex plan**  | DEV21R1                                         | Planning Pipeline              |
| **Implicit dependency**             | DEV21R3                                         | Dependency Resolver            |
| **Ephemeral task_id**               | DEV21R2                                         | Task Registry                  |
| **Platform GUID in task**           | DEV21R8                                         | Capability ref                 |
| **Planning in Runtime**             | DEV03R1, DEV21R7                                | planning/ package              |
| **Direct app → Planning**           | DEV21R7                                         | Runtime bridge                 |
| **Silent planning failure**         | DEV21R11                                        | Planning Audit                 |
| **Non-reproducible schedule**       | DEV21R4                                         | Config hash + registry version |
| **Context write in planner**        | isolation                                       | read-only bind                 |
| **Confuse DEV20 with DEV21**        | DEV20 = Execution Plan; DEV21 = Execution Graph |

---

## 18. Future Evolution

| Horizon                         | Capability                              |
| ------------------------------- | --------------------------------------- |
| **Cross-platform task library** | Shared capability registry              |
| **ML-assisted scheduling**      | Ranking hints — not in-engine execution |
| **Multi-tenant resource pools** | Resource Graph extensions               |
| **Collaborative plan review**   | Shared Execution Graph annotations      |
| **Long-running deferred tasks** | Deferred Task wave scheduling           |

**Frozen:** DEV21R1–12, components §5.1, task types §5.3, pipelines §15.1, PLG Graph schema.

---

## 19. Integration

### 19.1 Development stack

| Documento                                                                                                             | Integração                                 |
| --------------------------------------------------------------------------------------------------------------------- | ------------------------------------------ |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md) DEV-20                                      | Execution Plan input — DEV21R1             |
| [Decision Intelligence Architecture](../architecture/DECISION_INTELLIGENCE_ARCHITECTURE.md) DEC-01                    | Decision Plan input — decomposes strategy  |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV-03                                                                | Execution Graph dispatch — DEV21R7         |
| [Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md) DEV-23                                          | Assigns agents — DEV23R1                   |
| [Workflow Architecture](WORKFLOW_ARCHITECTURE.md) DEV-26                                                              | Process orchestration — DEV26R2            |
| [Workflow Engine Implementation Architecture](../implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP06 | Published Workflow input — IMP07R1         |
| [Planning Engine Implementation Architecture](../implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP07 | Plan generation — IMP07R4                  |
| [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md) DEV-22                                                  | Executes graph — DEV22R1                   |
| [Tool Invocation Architecture](TOOL_INVOCATION_ARCHITECTURE.md) DEV-24                                                | Agent tools — DEV24R2                      |
| [Multi-Agent Collaboration Architecture](MULTI_AGENT_COLLABORATION_ARCHITECTURE.md) DEV-25                            | Collaboration — DEV25R1                    |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV-02                                                              | Parent package — PlanningService alignment |
| [Monorepo Architecture](MONOREPO_ARCHITECTURE.md) DEV-01                                                              | `packages/planning/` — IMP07               |
| [Rhino Command Engine Architecture](RHINO_COMMAND_ENGINE_ARCHITECTURE.md) DEV-06                                      | rhino.* task targets                       |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) DEV-16                          | grasshopper.command tasks                  |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) DEV-17                    | grasshopper.generate tasks                 |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV-18                        | grasshopper.analyze tasks                  |
| [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) DEV-19                              | grasshopper.debug tasks                    |
| [Reasoning Architecture](../architecture/REASONING_ARCHITECTURE.md) CA-04                                             | Planner input                              |
| [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) CA-06                               | Planning Manager                           |

### 19.2 Ownership matrix

| Topic                                 | Owner                    |
| ------------------------------------- | ------------------------ |
| **Planning Architecture**             | **DEV21 (this doc)**     |
| **Plan generation (Workflow → Plan)** | **IMP07**                |
| **PLG Graph schema**                  | **DEV21** (`PLG_*`)      |
| **Execution Plan**                    | DEV20                    |
| **Execution Graph**                   | **DEV21**                |
| **Task execution**                    | DEV03 Runtime            |
| **Platform actuation**                | DEV06 · DEV16 · DEV17–19 |

### 19.3 Cross-platform stack summary

| Layer                  | DEV                      |
| ---------------------- | ------------------------ |
| Application            | DEV04 · DEV08            |
| Orchestration          | DEV20 Intent             |
| **Workflow**           | **DEV26**                |
| **Planning**           | **DEV21 Planning**       |
| **Agent Coordination** | **DEV23**                |
| Execution host         | DEV03 Runtime            |
| **Task Execution**     | **DEV22**                |
| **Tool Invocation**    | **DEV24**                |
| **Collaboration**      | **DEV25**                |
| Actuation              | DEV06 · DEV16 · DEV17–19 |

---

## 20. Epilogue

Planejamento não é execução adiada no canvas. É **decomposição disciplinada** — Execution Plan expandido em Task Graph, dependências explicitadas, recursos alocados, estratégias documentadas, Recovery Plan preparado — tudo entregue ao Runtime antes de qualquer plataforma mover.

A [Intent Orchestration](INTENT_ORCHESTRATION_ARCHITECTURE.md) diz **o quê** fazer. A **Planning Architecture** diz **como organizar** a execução. A **[Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md)** **atribui agentes**. A **[Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md)** **executa**. O [Runtime](RUNTIME_ARCHITECTURE.md) **hospeda**.

Sem DEV21, Execution Plans permaneceriam listas opacas de passos. Com DEV21, tornam-se **grafos executáveis** — determinísticos, explicáveis, auditáveis, independentes de plataforma.

> _"A Planning Architecture estabelece o mecanismo oficial de decomposição de intenções em tarefas executáveis, preservando independência de plataforma, determinismo, rastreabilidade e separação entre planejamento, execução e cognição."_

---

## Document History

| Version | Date       | Author                   | Changes                                         |
| ------- | ---------- | ------------------------ | ----------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Planning Architecture — DEV21-PEAI-2026 |

## Related Documents

| Document                                                                                    | Relationship                  |
| ------------------------------------------------------------------------------------------- | ----------------------------- |
| [Development Index](README.md)                                                              | Navigation                    |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md)                   | Upstream — DEV20              |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                             | Downstream — DEV03            |
| [Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md)                       | Assigns agents — DEV23        |
| [Workflow Architecture](WORKFLOW_ARCHITECTURE.md)                                           | Process orchestration — DEV26 |
| [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md)                               | Executes graph — DEV22        |
| [Tool Invocation Architecture](TOOL_INVOCATION_ARCHITECTURE.md)                             | Agent tools — DEV24           |
| [Multi-Agent Collaboration Architecture](MULTI_AGENT_COLLABORATION_ARCHITECTURE.md)         | Collaboration — DEV25         |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)                                           | Parent — DEV02                |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) | Task target — DEV17           |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                          | tests/core-sdk/planning/      |

## Planning Pipeline

```
Execution Plan → Plan → Expand Tasks → Resolve → Schedule → Execution Graph → Runtime
```
