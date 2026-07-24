# Workflow Architecture

## Workflow — Orquestração de Processos Ponta-a-Ponta

| Field                    | Value                                                                                                                                                                                                                                                                                                                 |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**          | DEV26-PEAI-2026                                                                                                                                                                                                                                                                                                       |
| **Version**              | 1.0                                                                                                                                                                                                                                                                                                                   |
| **Status**               | **Active — Maximum Workflow Authority**                                                                                                                                                                                                                                                                               |
| **Owner**                | Chief Software Architect · Chief AI Architect                                                                                                                                                                                                                                                                         |
| **Co-owners**            | CTO · Chief Product Architect                                                                                                                                                                                                                                                                                         |
| **Issued under**         | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                                                                                                                                                                                                                   |
| **Parent authority**     | [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV02 · [Monorepo Architecture](MONOREPO_ARCHITECTURE.md) DEV01                                                                                                                                                                                                     |
| **Upstream alignment**   | [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md) DEV20 · [Planning Architecture](PLANNING_ARCHITECTURE.md) DEV21                                                                                                                                                                             |
| **Downstream alignment** | [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md) DEV22 · [Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md) DEV23 · [Tool Invocation Architecture](TOOL_INVOCATION_ARCHITECTURE.md) DEV24 · [Multi-Agent Collaboration Architecture](MULTI_AGENT_COLLABORATION_ARCHITECTURE.md) DEV25 |
| **Execution alignment**  | [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV03 · [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) CA-06                                                                                                                                                                       |
| **Last Reviewed**        | 2026-07-23                                                                                                                                                                                                                                                                                                            |
| **Horizon**              | Permanent — evolves via ADR + versioned amendment only                                                                                                                                                                                                                                                                |
| **Nature**               | **Workflow orchestration layer** — Execution Plan → process — no intent · no task execution · no planning replacement                                                                                                                                                                                                 |

**Autoridade:** Este documento define **oficialmente a Workflow Architecture** do PE AI Studio — camada responsável por **organizar, orquestrar e supervisionar fluxos completos de trabalho** compostos por múltiplos Plans, Tasks, Agents e Tool Invocations.

**Distinção inviolável:**

| Documento                                                                                                       | Pergunta                                    | Escopo                                        |
| --------------------------------------------------------------------------------------------------------------- | ------------------------------------------- | --------------------------------------------- |
| **Workflow (este doc)**                                                                                         | _Como orquestrar processos completos?_      | Workflow Graph, checkpoints, recovery — DEV26 |
| [Planning Architecture](PLANNING_ARCHITECTURE.md)                                                               | _Como decompor planos em tarefas?_          | Execution Graph — DEV21                       |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md)                                       | _Como transformar pedidos?_                 | Execution Plan — DEV20                        |
| [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md)                                                   | _Como executar tasks?_                      | Schedule, queue, execute — DEV22              |
| [Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md)                                           | _Quem executa cada task?_                   | Assignment — DEV23                            |
| [Tool Invocation Architecture](TOOL_INVOCATION_ARCHITECTURE.md)                                                 | _Como agentes acedem a ferramentas?_        | Capability → tool — DEV24                     |
| [Multi-Agent Collaboration Architecture](MULTI_AGENT_COLLABORATION_ARCHITECTURE.md)                             | _Como agentes colaboram?_                   | Protocols, consensus — DEV25                  |
| [Workflow Engine Implementation Architecture](../implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | _Como compor workflows a partir de Intent?_ | Builder · templates · validate — IMP06        |
| [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)     | _Como interpretar entradas humanas?_        | Parse · classify · resolve — IMP05            |

**Regras de isolamento:**

- Workflow **NÃO interpreta** intenções — IMP05 · DEV20
- Workflow **NÃO compõe** definições fora do Workflow Engine — IMP06R4
- Workflow **NÃO executa** Tasks — DEV22
- Workflow **NÃO substitui** Planning — DEV21 decomposes within workflow phases
- **Responsabilidade:** **coordenar processos completos** — DEV26R12
- Toda comunicação via **Runtime** — DEV26R7
- **Planning** organiza tarefas; **Workflow** organiza processos; **Task Execution** executa tarefas — visão oficial

---

## Princípio Fundamental

A Workflow Architecture constitui o **mecanismo oficial de orquestração de processos** do PE AI Studio.

Um **Workflow** representa uma **unidade completa de execução** capaz de atravessar diferentes plataformas, agentes e sessões — preservando consistência, rastreabilidade, recuperação e continuidade operacional.

**Planning** organiza tarefas.  
**Workflow** organiza processos.  
**Task Execution** executa tarefas.

---

## Princípio Arquitetural Oficial

> _"A Workflow Architecture estabelece o mecanismo oficial de orquestração de processos do PE AI Studio, coordenando planos, tarefas, agentes e ferramentas em fluxos contínuos, determinísticos, auditáveis e independentes da plataforma."_

---

## Official Artifacts

| Artefacto             | Definição                                    |
| --------------------- | -------------------------------------------- |
| **Workflow Manifest** | Schema version, registry refs, policy refs   |
| **Workflow Registry** | Registered workflow definitions — DEV26R1    |
| **Workflow Timeline** | Ordered workflow lifecycle events — DEV26R10 |
| **Checkpoint Report** | Per-checkpoint evidence — DEV26R4            |
| **Recovery Report**   | Recovery actions trace — DEV26R5             |
| **Execution Chain**   | Plan → graph → task chain across workflow    |
| **Workflow Audit**    | Conformidade DEV26R — traceability           |

---

## Official Workflow Graph

O **Workflow Graph (WFG Graph)** — node type `WFG_*`:

```
Execution Plan (DEV20)
    ↓
Workflow Manager (DEV26)
    ↓
Workflow Graph
    ↓
Workflow Scheduler
    ↓
Workflow State Manager
    ↓
Execution Bridge
    ↓
Planning (DEV21) → Coordination (DEV23) → Task Execution (DEV22)
    ↓
Collaboration (DEV25) · Tool Invocation (DEV24)
    ↓
Runtime (DEV03)
    ↓
Platform · Agents · Tools
```

---

## Platform Stack Position

| Layer             | DEV                 | Workflow role                            |
| ----------------- | ------------------- | ---------------------------------------- |
| Orchestration     | DEV20               | Produces **Execution Plan** — input      |
| Application       | DEV04 · DEV08 · CLI | Channel adapters                         |
| Human Interaction | DEV29               | Normalized input                         |
| Session           | DEV27               | Process host scope                       |
| Conversation      | DEV28               | Dialogue within session                  |
| **Workflow**      | **DEV26**           | **Process orchestration** — DEV26R2      |
| Planning          | DEV21               | Decomposes plan phases → Execution Graph |
| Coordination      | DEV23               | Agent assignment per workflow phase      |
| Task Execution    | DEV22               | Executes tasks within workflow           |
| Collaboration     | DEV25               | Multi-agent within workflow scope        |
| Tool Invocation   | DEV24               | Tool access within workflow scope        |
| Runtime host      | DEV03               | Hosts workflow I/O — DEV26R7             |

---

## 1. Mission

Organizar **processos de execução ponta-a-ponta** preservando consistência, rastreabilidade, recuperação e continuidade operacional.

**Objectivos:**

1. Autoridade oficial sobre processos de execução — DEV26R12
2. Identidade persistente por workflow — DEV26R1
3. Derivação de Execution Plan — DEV26R2
4. Workflow Graph obrigatório — DEV26R3
5. Checkpoints suportados — DEV26R4
6. Recuperação consistente — DEV26R5
7. Platform-independent — DEV26R6
8. Runtime-only I/O — DEV26R7
9. Reproduzível — DEV26R8
10. Versionamento — DEV26R9
11. Workflow Timeline — DEV26R10
12. Telemetria obrigatória — DEV26R11

---

## 2. Vision

**Visão:** Planning organiza tarefas. Workflow organiza processos. Task Execution executa tarefas.

| Dimensão                 | Estado alvo                                      |
| ------------------------ | ------------------------------------------------ |
| **Workflow First**       | End-to-end process unit — DEV26R1                |
| **Platform Independent** | Cross-platform workflows — DEV26R6               |
| **Composable**           | Nested workflow phases                           |
| **Recoverable**          | Checkpoint + Recovery Manager — DEV26R4, DEV26R5 |
| **Deterministic**        | Same plan + context → same graph — DEV26R8       |
| **Observable**           | Workflow Monitor + telemetry — DEV26R11          |
| **Long Running**         | Paused, Waiting states — checkpoints             |
| **Event Driven**         | Runtime events drive transitions                 |
| **Versionable**          | Workflow Version Manager — DEV26R9               |
| **Auditable**            | Workflow Audit                                   |

---

## 3. Development Principles

### 3.1 Workflow qualities (DEV26P1–10)

| ID           | Princípio                          |
| ------------ | ---------------------------------- |
| **DEV26P1**  | **Workflow First** — DEV26R1       |
| **DEV26P2**  | **Platform Independent** — DEV26R6 |
| **DEV26P3**  | **Composable**                     | Nested phases        |
| **DEV26P4**  | **Recoverable** — DEV26R4, DEV26R5 |
| **DEV26P5**  | **Deterministic** — DEV26R8        |
| **DEV26P6**  | **Observable** — DEV26R11          |
| **DEV26P7**  | **Long Running**                   | Checkpoint Manager   |
| **DEV26P8**  | **Event Driven**                   | Runtime event bridge |
| **DEV26P9**  | **Versionable** — DEV26R9          |
| **DEV26P10** | **Auditable**                      | Workflow Audit       |

### 3.2 Inviolable rules (DEV26R1–12)

| ID           | Regra                                                                                                  |
| ------------ | ------------------------------------------------------------------------------------------------------ |
| **DEV26R1**  | **Todo Workflow possui identidade persistente**                                                        |
| **DEV26R2**  | **Todo Workflow deriva de um Execution Plan**                                                          |
| **DEV26R3**  | **Todo Workflow gera um Workflow Graph**                                                               |
| **DEV26R4**  | **Toda execução suporta checkpoints**                                                                  |
| **DEV26R5**  | **Toda recuperação preserva consistência**                                                             |
| **DEV26R6**  | **Todo Workflow é independente da plataforma**                                                         |
| **DEV26R7**  | **Toda comunicação ocorre exclusivamente através do Runtime**                                          |
| **DEV26R8**  | **Todo Workflow é reproduzível**                                                                       |
| **DEV26R9**  | **Todo Workflow suporta versionamento**                                                                |
| **DEV26R10** | **Toda execução produz Workflow Timeline**                                                             |
| **DEV26R11** | **Todo Workflow gera telemetria**                                                                      |
| **DEV26R12** | **A Workflow Architecture constitui a autoridade oficial sobre processos de execução do PE AI Studio** |

---

## 4. Repository Architecture

### 4.1 Code location

```
packages/workflow/                  # DEV26 authority
├── manager/                        # Workflow Manager
├── registry/                       # Workflow Registry
├── scheduler/                      # Workflow Scheduler
├── state/                          # Workflow State Manager
├── version/                        # Workflow Version Manager
├── validator/                      # Workflow Validator
├── recovery/                       # Workflow Recovery Manager
├── checkpoint/                     # Checkpoint Manager
├── bridge/                         # Execution Bridge → DEV21–25
├── monitor/                        # Workflow Monitor
├── telemetry/                      # Workflow Telemetry
├── audit/                          # Workflow Audit Manager
├── models/                         # Workflow, Graph, State, Checkpoint
└── pipelines/                      # Official pipelines §15.1
```

**Note:** Workflow **orchestrates** — never executes tasks (DEV22) or plans (DEV21). Execution Bridge dispatches to Planning and downstream layers via Runtime — DEV26R7.

### 4.2 Workflow flow

```
Runtime receives StartWorkflowRequest (Execution Plan from DEV20)
    → Workflow Creation Pipeline — DEV26R1, DEV26R2
    → Validation Pipeline — Workflow Validator
    → Workflow Graph generation — DEV26R3
    → Scheduling Pipeline — Workflow Scheduler
    → Execution Pipeline — Execution Bridge
        → DEV21 Planning → DEV23 → DEV22 → DEV25 → DEV24 (per phase)
    → Checkpoint Pipeline (periodic / on milestone) — DEV26R4
    → On failure → Recovery Pipeline — Workflow Recovery Manager — DEV26R5
    → Workflow Timeline + Telemetry + Audit — DEV26R10, DEV26R11
```

### 4.3 Forbidden locations

- **No task execution in** workflow/ — DEV22
- **No planning decomposition in** workflow/ — DEV21
- **No intent parsing in** workflow/ — DEV20
- **No direct workflow → platform** — DEV26R7
- **No skip Workflow Graph** for multi-phase Execution Plans — DEV26R3

---

## 5. Package Architecture

### 5.1 Official components

| Component                     | Responsibility                              |
| ----------------------------- | ------------------------------------------- |
| **Workflow Manager**          | Orchestrate workflow pipelines — DEV26R12   |
| **Workflow Registry**         | Workflow definitions + identity — DEV26R1   |
| **Workflow Scheduler**        | Phase ordering, timing                      |
| **Workflow State Manager**    | Persistent workflow states — §5.2           |
| **Workflow Version Manager**  | Version lineage — DEV26R9                   |
| **Workflow Validator**        | Validate Execution Plan → Workflow Graph    |
| **Workflow Recovery Manager** | Recovery policy + Recovery Report — DEV26R5 |
| **Workflow Monitor**          | Live progress, timeline — DEV26R10          |
| **Workflow Telemetry**        | Metrics — DEV26R11                          |
| **Workflow Audit Manager**    | Workflow Audit                              |
| **Execution Bridge**          | Dispatch to DEV21–25 via Runtime            |
| **Checkpoint Manager**        | Checkpoint creation/restoration — DEV26R4   |

### 5.2 Workflow states (canonical)

| State         | Description                        |
| ------------- | ---------------------------------- |
| **Created**   | Workflow registered — DEV26R1      |
| **Validated** | Workflow Validator passed          |
| **Scheduled** | Workflow Scheduler ready           |
| **Running**   | Active execution — DEV26R10        |
| **Paused**    | User or policy pause — checkpoint  |
| **Waiting**   | External event / human gate        |
| **Completed** | All phases succeeded               |
| **Failed**    | Unrecoverable failure — audit      |
| **Recovered** | Recovery Manager success — DEV26R5 |
| **Cancelled** | Explicit cancel                    |
| **Archived**  | Immutable history — DEV26R9        |

### 5.3 Canonical models

| Model                | Schema owner    | Required                                  |
| -------------------- | --------------- | ----------------------------------------- |
| **Workflow Model**   | DEV26           | Per workflow instance — DEV26R1           |
| **Workflow Graph**   | DEV26 (`WFG_*`) | Yes — DEV26R3                             |
| **Workflow State**   | DEV26           | Persistent — state machine                |
| **Workflow Context** | DEV26           | Session, plan ref, immutable plan version |
| **Workflow Version** | DEV26           | Version lineage — DEV26R9                 |
| **Checkpoint**       | DEV26           | On checkpoint — DEV26R4                   |
| **Workflow Policy**  | DEV26           | Recovery, timeout, gate rules             |
| **Execution Chain**  | DEV26           | Cross-phase trace — DEV26R10              |

---

## 6. Application Architecture

### 6.1 Execution Plan → Workflow pipeline

```
StartWorkflowRequest (from Runtime — Execution Plan DEV20)
    → Workflow Creation Pipeline — bind Execution Plan — DEV26R2
    → Validation Pipeline
    → Workflow Graph — DEV26R3
    → Scheduling Pipeline
    → For each phase:
        → Execution Bridge → DEV21 → DEV23 → DEV22 → DEV25 → DEV24
        → Checkpoint (optional) — DEV26R4
    → Workflow Timeline — DEV26R10
    → Workflow Audit
```

### 6.2 Planning boundary — DEV26 vs DEV21

| Workflow (DEV26)                     | Planning (DEV21)                                   |
| ------------------------------------ | -------------------------------------------------- |
| Orchestrates **multi-phase process** | Decomposes **single plan phase** → Execution Graph |
| Workflow Graph (`WFG_*`)             | Execution Graph (DEV21 output)                     |
| Checkpoints across phases            | Task-level scheduling                              |
| Does **not** replace Planning        | Does **not** orchestrate cross-session process     |

Workflow invokes Planning **per phase** via Execution Bridge — never embeds task decomposition logic.

### 6.3 Recovery and checkpoints — DEV26R4, DEV26R5

```
Running → failure detected
    → Checkpoint Manager — last valid checkpoint
    → Workflow Recovery Manager — Recovery Report — DEV26R5
    → Resume from checkpoint OR Failed → Audit
```

Checkpoints capture: Workflow State, Workflow Context, Execution Chain position, DEV21 graph version refs.

---

## 7. SDK Architecture

| Direction                 | Allowed                                 |
| ------------------------- | --------------------------------------- |
| Runtime → Workflow        | StartWorkflowRequest                    |
| Workflow → Runtime        | WorkflowResult, events — DEV26R7        |
| Workflow → Planning       | **Via Execution Bridge + Runtime**      |
| Workflow → Task Execution | **Via Execution Bridge** — never direct |
| Workflow → platform APIs  | **No** — DEV26R7                        |
| Application → Workflow    | **No** direct — via Runtime             |

DTOs published in `sdk/` — `PeAiStudio.Workflow.*`.

---

## 8. Runtime Architecture

### 8.1 End-to-end flow (DEV20 → DEV26)

```
User
    → DEV27 Session
    → DEV28 Conversation
    → DEV20 → Execution Plan
    → DEV26 → Workflow Graph → orchestrated phases
    → DEV21 → Execution Graph (per phase)
    → DEV23 → DEV22 → DEV25 → DEV24
    → DEV06 / DEV16 / DEV17–19
```

### 8.2 Long-running workflow characteristics

| Capability               | DEV26 component                             |
| ------------------------ | ------------------------------------------- |
| Cross-session continuity | Workflow State Manager + Checkpoint Manager |
| Human gates              | Waiting state + Runtime event               |
| Pause/resume             | Paused state + checkpoint restore           |
| Version migration        | Workflow Version Manager — DEV26R9          |

---

## 9. State Management

### 9.1 Workflow lifecycle transitions

```
Created → Validated → Scheduled → Running
                        ↘ Paused → Running
                        ↘ Waiting → Running
                        ↘ Failed → Recovered → Running
                        ↘ Completed → Archived
                        ↘ Cancelled → Archived
```

### 9.2 Persistence — DEV26R1

| Artifact              | Persistence                        |
| --------------------- | ---------------------------------- |
| **Workflow Model**    | Persistent identity                |
| **Workflow Graph**    | Immutable once validated — DEV26R3 |
| **Workflow Timeline** | Append-only — DEV26R10             |
| **Checkpoints**       | Durable store — DEV26R4            |
| **Workflow Audit**    | Append-only                        |

---

## 10. Dependency Rules

### 10.1 Dependency matrix

| From            | To                           | Allowed                                 |
| --------------- | ---------------------------- | --------------------------------------- |
| workflow/       | intent-orchestration/ models | Read-only Execution Plan — DEV26R2      |
| workflow/       | planning/                    | **Via Execution Bridge** — per phase    |
| workflow/       | task-execution/              | **Via Execution Bridge** — never direct |
| workflow/       | agent-coordination/          | **Via Execution Bridge**                |
| workflow/       | tool-invocation/             | **Via Execution Bridge**                |
| workflow/       | multi-agent-collaboration/   | **Via Execution Bridge**                |
| workflow/       | Runtime API                  | Yes — DEV26R7                           |
| planning/       | workflow/                    | **No** — DEV21 plans only               |
| task-execution/ | workflow/                    | Status events via Runtime               |

---

## 11. Coding Standards

| Standard                               | Rule                                                           |
| -------------------------------------- | -------------------------------------------------------------- |
| **Namespace**                          | `PeAiStudio.Workflow.<area>`                                   |
| **Process-only**                       | No task execution — DEV22                                      |
| **No planning logic**                  | Delegate to DEV21                                              |
| **Checkpoint before risky transition** | DEV26R4                                                        |
| **Logging**                            | `workflow_id`, `phase_id`, `checkpoint_id`, `workflow_version` |
| **Tests**                              | Golden Execution Plan → Workflow Graph fixtures                |

---

## 12. Testing Strategy

**Location:** `tests/workflow/`.

| Test type                | Scope                                           |
| ------------------------ | ----------------------------------------------- |
| **Unit**                 | Validator, scheduler, state manager, checkpoint |
| **Contract**             | DEV26R1–R12 compliance                          |
| **Workflow Graph**       | Every plan → graph — DEV26R3                    |
| **Checkpoint restore**   | DEV26R4                                         |
| **Recovery consistency** | DEV26R5                                         |
| **Reproducibility**      | DEV26R8                                         |
| **Versioning**           | DEV26R9                                         |
| **Timeline**             | DEV26R10                                        |
| **Integration**          | Mock Runtime → DEV21–25 chain                   |

---

## 13. Build Pipeline

- Built as part of `packages/workflow/`
- **Workflow Manifest** in CI
- **Golden workflow fixtures** regression suite

---

## 14. Release Strategy

- Workflow schema version in Workflow Manifest
- New workflow template → minor version
- Breaking Workflow Model → major
- Checkpoint format change → coordinated migration

---

## 15. Rules

### 15.1 Official pipelines

| Pipeline                       | Purpose                              |
| ------------------------------ | ------------------------------------ |
| **Workflow Creation Pipeline** | Register workflow — DEV26R1, DEV26R2 |
| **Validation Pipeline**        | Workflow Validator                   |
| **Scheduling Pipeline**        | Workflow Scheduler                   |
| **Execution Pipeline**         | Execution Bridge → DEV21–25          |
| **Checkpoint Pipeline**        | Checkpoint Manager — DEV26R4         |
| **Recovery Pipeline**          | Workflow Recovery Manager — DEV26R5  |
| **Versioning Pipeline**        | Workflow Version Manager — DEV26R9   |
| **Telemetry Pipeline**         | DEV26R11                             |
| **Audit Pipeline**             | Workflow Audit — DEV26R10            |

### 15.2 Public API

| API                       | Purpose                                       |
| ------------------------- | --------------------------------------------- |
| **Workflow API**          | Start, pause, resume, cancel — Runtime bridge |
| **Workflow State API**    | Query state — DEV26R1                         |
| **Checkpoint API**        | Create, list, restore — DEV26R4               |
| **Recovery API**          | Trigger recovery — DEV26R5                    |
| **Workflow Registry API** | Registry CRUD — DEV26R1                       |
| **Telemetry API**         | Metrics export — DEV26R11                     |

---

## 16. Constraints

| Constraint                   | Descrição |
| ---------------------------- | --------- |
| **Persistent identity**      | DEV26R1   |
| **Execution Plan origin**    | DEV26R2   |
| **Workflow Graph mandatory** | DEV26R3   |
| **Checkpoint support**       | DEV26R4   |
| **No task execution**        | DEV22     |
| **No planning replacement**  | DEV21     |
| **Runtime only**             | DEV26R7   |

---

## 17. Anti-Patterns

| Anti-pattern                         | Violation                      | Correctivo                 |
| ------------------------------------ | ------------------------------ | -------------------------- |
| **Execute task in Workflow Manager** | DEV22 boundary                 | Execution Bridge           |
| **Decompose plan in workflow/**      | DEV21 boundary                 | Planning Pipeline          |
| **Parse intent in workflow/**        | DEV20 boundary                 | intent-orchestration/      |
| **Skip Workflow Graph**              | DEV26R3                        | Workflow Creation Pipeline |
| **No checkpoint on long run**        | DEV26R4                        | Checkpoint Manager         |
| **Inconsistent recovery**            | DEV26R5                        | Workflow Recovery Manager  |
| **Direct app → workflow**            | DEV26R7                        | Runtime API                |
| **Confuse DEV21 with DEV26**         | DEV21 = tasks; DEV26 = process |
| **Silent workflow failure**          | DEV26R10                       | Workflow Timeline          |
| **Skip workflow telemetry**          | DEV26R11                       | Workflow Telemetry         |

---

## 18. Future Evolution

| Horizon                             | Capability                 |
| ----------------------------------- | -------------------------- |
| **Distributed workflow execution**  | Multi-node checkpoint sync |
| **Workflow templates marketplace**  | Registry extensions        |
| **Cross-tenant workflow isolation** | Policy enhancements        |
| **ML-assisted phase scheduling**    | Not in-engine execution    |

**Frozen:** DEV26R1–12, components §5.1, states §5.2, pipelines §15.1, WFG Graph schema.

---

## 19. Integration

### 19.1 Development stack

| Documento                                                                                                                                 | Integração                                       |
| ----------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------ |
| [Conversation Architecture](CONVERSATION_ARCHITECTURE.md) DEV-28                                                                          | Message source — DEV28R2                         |
| [Conversation Engine Implementation Architecture](../implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP12             | Conversation management — IMP12R4                |
| [Session Architecture](SESSION_ARCHITECTURE.md) DEV-27                                                                                    | Workflows scoped to session — DEV27R2            |
| [Session Engine Implementation Architecture](../implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP11                       | Session management — IMP11R4                     |
| [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP05                         | Published Intent → Workflow Definition — IMP06R1 |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md) DEV-20                                                          | Execution Plan input — DEV26R2                   |
| [Workflow Engine Implementation Architecture](../implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP06                     | Workflow composition — IMP06R4                   |
| [Planning Engine Implementation Architecture](../implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP07                     | Published Workflow → Plan — IMP07R1              |
| [Task Execution Engine Implementation Architecture](../implementation/TASK_EXECUTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP08         | Published Plan → Task runs — IMP08R1             |
| [Agent Coordination Engine Implementation Architecture](../implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP09 | Task → Agent assignment — IMP09R3                |
| [Planning Architecture](PLANNING_ARCHITECTURE.md) DEV-21                                                                                  | Per-phase decomposition — DEV26R3                |
| [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md) DEV-22                                                                      | Task execution within workflow                   |
| [Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md) DEV-23                                                              | Agent assignment per phase                       |
| [Tool Invocation Architecture](TOOL_INVOCATION_ARCHITECTURE.md) DEV-24                                                                    | Tool access within workflow                      |
| [Tool Invocation Engine Implementation Architecture](../implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP10       | Tool invocation — IMP10R4                        |
| [Multi-Agent Collaboration Architecture](MULTI_AGENT_COLLABORATION_ARCHITECTURE.md) DEV-25                                                | Collaboration within workflow                    |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV-03                                                                                    | Host — DEV26R7                                   |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV-02                                                                                  | WorkflowService alignment                        |
| [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) CA-06                                                   | Workflow Manager                                 |
| [Software Orchestrator Architecture](../architecture/SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md) AUT-05                                        | Multi-software pipeline · SOR handoffs           |

### 19.2 Ownership matrix

| Topic                                          | Owner                |
| ---------------------------------------------- | -------------------- |
| **Workflow Architecture**                      | **DEV26 (this doc)** |
| **Workflow composition (Intent → Definition)** | **IMP06**            |
| **WFG Graph schema**                           | **DEV26** (`WFG_*`)  |
| **Execution Plan**                             | DEV20 input          |
| **Task graph**                                 | DEV21                |
| **Task execution**                             | DEV22                |
| **Runtime host**                               | DEV03                |

### 19.3 Cross-platform stack summary

| Layer           | DEV                      |
| --------------- | ------------------------ |
| Application     | DEV04 · DEV08 · CLI      |
| **Session**     | **DEV27**                |
| Orchestration   | DEV20                    |
| **Workflow**    | **DEV26**                |
| Planning        | DEV21                    |
| Coordination    | DEV23                    |
| Task Execution  | DEV22                    |
| Collaboration   | DEV25                    |
| Tool Invocation | DEV24                    |
| Runtime host    | DEV03                    |
| Actuation       | DEV06 · DEV16 · DEV17–19 |

---

## 20. Epilogue

Tarefas isoladas não bastam para processos reais de design, engenharia e produção. A Workflow Architecture é a **coluna vertebral de processo** — ligando planos, fases, checkpoints e recuperação num fluxo contínuo, auditável e independente de plataforma.

A [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md) **define o plano**. A **Workflow Architecture** **orquestra o processo**. A [Planning Architecture](PLANNING_ARCHITECTURE.md) **decompõe fases**. A [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md) **executa**.

Sem DEV26, processos multi-fase seriam fragmentados entre sessões. Com DEV26, **Created → Running → Checkpoint → Recovered → Completed** — cada workflow identificado, versionado, rastreado e recuperável.

> _"A Workflow Architecture estabelece o mecanismo oficial de orquestração de processos do PE AI Studio, coordenando planos, tarefas, agentes e ferramentas em fluxos contínuos, determinísticos, auditáveis e independentes da plataforma."_

---

## Document History

| Version | Date       | Author                   | Changes                                         |
| ------- | ---------- | ------------------------ | ----------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Workflow Architecture — DEV26-PEAI-2026 |

## Related Documents

| Document                                                                          | Relationship                 |
| --------------------------------------------------------------------------------- | ---------------------------- |
| [Development Index](README.md)                                                    | Navigation                   |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md)         | Upstream — DEV20             |
| [Planning Architecture](PLANNING_ARCHITECTURE.md)                                 | Phase decomposition — DEV21  |
| [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md)                     | Downstream execution — DEV22 |
| [Human Interaction Architecture](HUMAN_INTERACTION_ARCHITECTURE.md)               | Upstream input — DEV29       |
| [Session Architecture](SESSION_ARCHITECTURE.md)                                   | Upstream scope — DEV27       |
| [Conversation Architecture](CONVERSATION_ARCHITECTURE.md)                         | Upstream messages — DEV28    |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                   | Host — DEV03                 |
| [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) | CA-06 Workflow Manager       |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                | tests/workflow/              |

## Workflow Pipeline

```
Execution Plan → Validate → Graph → Schedule → Execute Phases → Checkpoint → Complete
```
