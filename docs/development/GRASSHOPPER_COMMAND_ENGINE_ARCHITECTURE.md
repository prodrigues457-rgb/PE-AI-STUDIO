# Grasshopper Command Engine Architecture

## Grasshopper Command Engine — Sistema Motor da Platform Paramétrica

| Field                  | Value                                                                                                                                                               |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**        | DEV16-PEAI-2026                                                                                                                                                     |
| **Version**            | 1.0                                                                                                                                                                 |
| **Status**             | **Active — Maximum Grasshopper Command Engine Authority**                                                                                                           |
| **Owner**              | Chief Software Architect · Chief Product Architect                                                                                                                  |
| **Co-owners**          | CTO · Chief AI Architect                                                                                                                                            |
| **Issued under**       | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                                                                 |
| **Parent authority**   | [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV08 · [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV03                             |
| **Sensory companion**  | [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md) DEV14 — perception ↔ action cycle                                                         |
| **Context companion**  | [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) DEV15 — post-mutation sync                                  |
| **Schema alignment**   | [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md) DEV09 · [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) DEV13 |
| **Symmetry reference** | [Rhino Command Engine Architecture](RHINO_COMMAND_ENGINE_ARCHITECTURE.md) DEV06 — CAD motor layer                                                                   |
| **Last Reviewed**      | 2026-07-23                                                                                                                                                          |
| **Horizon**            | Permanent — evolves via ADR + versioned amendment only                                                                                                              |
| **Nature**             | **Action / execution layer** — execute approved parametric mutations — not cognition, not semantics                                                                 |

**Autoridade:** Este documento define **oficialmente o Grasshopper Command Engine** — o **sistema motor** da Platform Paramétrica do PE AI Studio.

**Distinção inviolável:**

| Documento                                                                                               | Pergunta                                        | Escopo                                                |
| ------------------------------------------------------------------------------------------------------- | ----------------------------------------------- | ----------------------------------------------------- |
| **Command Engine (este doc)**                                                                           | _Como mutar definições paramétricas aprovadas?_ | Commands, transactions, executors, undo               |
| [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md)                               | _Como perceber eventos GH?_                     | Read-only sensory — DEV14                             |
| [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) | _Como modelar contexto?_                        | Snapshots, deltas — DEV15                             |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)                 | _Como computar grafos?_                         | Solution resolution — **not** canvas mutation — DEV12 |
| [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)                     | _Qual o significado?_                           | PSG — **Engine NÃO modifica** — DEV10                 |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)                                                       | _Onde são tomadas as decisões?_                 | Decision, reasoning — DEV02                           |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                                         | _Como despachar comandos?_                      | Command Dispatcher — DEV03                            |

**Regras de isolamento:**

- Command Engine **NÃO** contém inteligência cognitiva — DEV16R8
- Command Engine **NÃO** interpreta semântica — DEV16R3
- Command Engine **NÃO** toma decisões — DEV16R8
- Todas as decisões pertencem ao **Core SDK** — engine **executa** mutações aprovadas
- Comandos iniciados **exclusivamente pelo Runtime** — DEV16R7
- Grasshopper SDK **apenas** via GDM/PCM Adapters — DEV16R1, DEV16R2

---

## Princípio Fundamental

O Grasshopper Command Engine representa o **sistema motor** da Platform Paramétrica.

Transforma **intenções aprovadas pelo Core SDK** — entregues via Runtime — em **mutações determinísticas** sobre definições paramétricas no canvas Grasshopper.

**Não** contém cognição. **Não** interpreta semântica. **Não** decide. **Executa**.

---

## Princípio Arquitetural Oficial

> _"O Grasshopper Command Engine constitui o sistema motor da Platform Paramétrica do PE AI Studio. Sua responsabilidade é transformar decisões já tomadas pela inteligência cognitiva em mutações determinísticas sobre definições paramétricas, preservando a separação entre decisão, execução e cognição."_

---

## Official Artifacts

| Artefacto                | Definição                           |
| ------------------------ | ----------------------------------- |
| **Command Manifest**     | Versão engine, executors, compat GH |
| **Execution Registry**   | Execuções activas e histórico       |
| **Transaction Registry** | Transacções — estados, ids          |
| **Rollback Registry**    | Rollbacks executados                |
| **Execution Timeline**   | Ordem temporal execuções — DEV16R9  |
| **Audit Report**         | Conformidade DEV16R — audit trail   |
| **Performance Report**   | Latência, throughput, failures      |

---

## Official Command Graph

O **Grasshopper Command Graph (GCE Graph)** — node type `GCE_*`:

```
Core SDK
    ↓ Decision
Runtime
    ↓ Command Dispatcher
GH Command Engine (DEV16)
    ↓ GDM / PCM Adapter
Grasshopper API
    ↓
Canvas Mutation
    ↓
Observer (DEV14) → Context Sync (DEV15)
```

---

## Perception–Context–Action Cycle

| System                      | Role             | DEV doc |
| --------------------------- | ---------------- | ------- |
| **Grasshopper Observer**    | Sensorial — read | DEV14   |
| **Context Synchronization** | Model — sync     | DEV15   |
| **Command Engine**          | Motor — write    | DEV16   |
| **Runtime**                 | Coordinator      | DEV03   |
| **Core SDK**                | Decision         | DEV02   |

```
Observer (perceive) → Context Sync (model) → Runtime → Core SDK (decide)
    → Runtime → Command Engine (act) → Grasshopper canvas
    → Observer (perceive result) → Context Sync (update) → …
```

**Symmetry:** DEV16 para programação visual = [DEV06](RHINO_COMMAND_ENGINE_ARCHITECTURE.md) para modelagem CAD.

---

## Parametric Stack Position

| Layer         | DEV                      | Command Engine role                               |
| ------------- | ------------------------ | ------------------------------------------------- |
| Platform      | DEV08                    | Host — `command-engine/` module                   |
| Perception    | DEV14                    | Emits events after mutation — DEV16R4             |
| Context       | DEV15                    | Consumes post-mutation state                      |
| **Actuation** | **DEV16 Command Engine** | **Canvas mutations**                              |
| Structure     | DEV09 GDM                | All mutations on valid GDM — DEV16R1              |
| Components    | DEV13 PCM                | Respects PCM contracts — DEV16R2                  |
| Semantics     | DEV10 PSG                | **Never modified directly** — DEV16R3             |
| Lifecycle     | DEV11                    | Lifecycle transitions after commit                |
| Execution     | DEV12                    | Recompute Solution command only — not solver core |

---

## 1. Mission

Executar operações sobre definições paramétricas de forma **segura**, **transacional**, **rastreável**, **reversível** e **desacoplada**.

**Objectivos:**

1. Motor oficial para todas as mutações paramétricas aprovadas pela cognição
2. Transacções — undo-friendly — Constitution human authorship
3. GDM-valid mutations — DEV16R1; PCM contract compliance — DEV16R2
4. Observer events on every change — DEV16R4
5. Rollback, undo, replay — DEV16R5, DEV16R6, DEV16R11
6. Execution Trace + telemetry — DEV16R9
7. Completar ciclo percepção–contexto–actuação com DEV14–DEV15

---

## 2. Vision

**Visão:** O Grasshopper Observer **percebe**. O Context Synchronizer **modela contexto**. O Command Engine **actua**. Percepção, contexto, execução e cognição permanecem **totalmente separados**.

| Dimensão                 | Estado alvo                             |
| ------------------------ | --------------------------------------- |
| **Zero cognition**       | DEV16R8                                 |
| **Zero semantics**       | DEV16R3 — no PSG writes                 |
| **Runtime-only ingress** | DEV16R7                                 |
| **Transactional**        | Every command in transaction            |
| **Undo friendly**        | DEV16R5                                 |
| **Replayable**           | DEV16R11                                |
| **Observable**           | Timeline, telemetry — DEV16R9           |
| **Cancelable**           | CancellationToken support               |
| **Deterministic**        | Same command + GDM state → same outcome |
| **Recoverable**          | DEV16R6 rollback                        |

---

## 3. Development Principles

### 3.1 Engine qualities (DEV16P1–10)

| ID           | Princípio                                         |
| ------------ | ------------------------------------------------- |
| **DEV16P1**  | **Zero cognitive logic** — execute only — DEV16R8 |
| **DEV16P2**  | **Transaction safe** — atomic mutations           |
| **DEV16P3**  | **Undo friendly** — DEV16R5                       |
| **DEV16P4**  | **Replayable** — DEV16R11                         |
| **DEV16P5**  | **Observable** — Execution Timeline               |
| **DEV16P6**  | **Cancelable**                                    | User/system cancel |
| **DEV16P7**  | **Deterministic**                                 | Reproducible ops   |
| **DEV16P8**  | **Extensible**                                    | Executor registry  |
| **DEV16P9**  | **Recoverable**                                   | DEV16R6 rollback   |
| **DEV16P10** | **Auditable**                                     | Audit Report       |

### 3.2 Inviolable rules (DEV16R1–12)

| ID           | Regra                                                                                                      |
| ------------ | ---------------------------------------------------------------------------------------------------------- |
| **DEV16R1**  | **Toda mutação ocorre sobre um GDM válido**                                                                |
| **DEV16R2**  | **Toda mutação respeita contratos do PCM**                                                                 |
| **DEV16R3**  | **Nenhum comando modifica directamente o PSG**                                                             |
| **DEV16R4**  | **Toda alteração gera eventos para o Observer**                                                            |
| **DEV16R5**  | **Toda operação suporta Undo quando aplicável**                                                            |
| **DEV16R6**  | **Toda falha gera Rollback quando possível**                                                               |
| **DEV16R7**  | **Toda comunicação ocorre exclusivamente através do Runtime**                                              |
| **DEV16R8**  | **Nenhum componente depende directamente do Core SDK**                                                     |
| **DEV16R9**  | **Toda execução gera Execution Trace**                                                                     |
| **DEV16R10** | **Toda mutação preserva consistência estrutural**                                                          |
| **DEV16R11** | **Toda operação é reproduzível**                                                                           |
| **DEV16R12** | **O Grasshopper Command Engine constitui a autoridade oficial sobre mutações das definições paramétricas** |

---

## 4. Repository Architecture

### 4.1 Code location

```
apps/grasshopper-platform/
├── command-engine/         # DEV16 primary — motor subsystem
│   ├── dispatcher/         # Receives from Runtime Command Dispatcher
│   ├── queue/              # Command Queue
│   ├── execution/          # Execution Manager, Monitor
│   ├── transactions/       # Transaction Manager
│   ├── undo/               # Undo/Redo coordination
│   ├── rollback/           # Rollback Manager
│   ├── executors/          # Component, Connection, Parameter, Layout, …
│   ├── adapters/           # GDM/PCM → GH write adapters
│   ├── solution/           # Solution Controller — Recompute Solution
│   ├── pipelines/          # Validation, authorization, execution, audit
│   └── diagnostics/        # Performance, audit reports
├── observers/              # DEV14 — consumes mutation results
└── context-sync/           # DEV15 — post-mutation context update
```

**Note:** Platform UI and generation panels **invoke Runtime** for cognition; **Runtime returns** execution commands to Command Engine for canvas mutation — never direct Core SDK calls.

### 4.2 Stack

```
Core SDK
    ↓ Decision (approved action)
Runtime
    ↓ Command Dispatcher
Command Engine (DEV16)
    ↓ GDM / PCM Adapter
Grasshopper API
```

### 4.3 Forbidden locations

- **No command-engine in** `packages/core-sdk/`
- **No cognitive validation in** executors/ — schema + GDM/PCM only
- **No PSG writes in** command-engine/ — DEV16R3
- **No direct Observer calls** — DEV16R4 via GH mutation hooks

---

## 5. Package Architecture

### 5.1 Official components

| Component               | Responsibility                                    |
| ----------------------- | ------------------------------------------------- |
| **Command Dispatcher**  | Receive canonical commands from Runtime — DEV16R7 |
| **Command Queue**       | Order, priority, batch dequeue                    |
| **Execution Manager**   | Orchestrate executor invocation                   |
| **Transaction Manager** | Begin/commit/rollback                             |
| **Undo Manager**        | Coordinate GH undo — DEV16R5                      |
| **Redo Manager**        | Redo stack coordination                           |
| **Definition Executor** | Import/Export Definition                          |
| **Component Executor**  | Create/Delete/Move/Enable/Disable Component       |
| **Connection Executor** | Connect/Disconnect Ports                          |
| **Parameter Executor**  | Change Parameter, Update Value                    |
| **Layout Executor**     | Auto Layout, Align Components                     |
| **Group Executor**      | Create/Delete Group                               |
| **Cluster Executor**    | Create Cluster, Explode Cluster                   |
| **Annotation Executor** | Insert Annotation                                 |
| **Solution Controller** | Recompute Solution — triggers GH solver           |
| **Execution Monitor**   | Active executions, progress                       |
| **Rollback Manager**    | Failure recovery — DEV16R6                        |

### 5.2 Official Grasshopper commands

| Command type           | Executor            |
| ---------------------- | ------------------- |
| **Create Component**   | Component Executor  |
| **Delete Component**   | Component Executor  |
| **Move Component**     | Component Executor  |
| **Connect Ports**      | Connection Executor |
| **Disconnect Ports**   | Connection Executor |
| **Change Parameter**   | Parameter Executor  |
| **Update Value**       | Parameter Executor  |
| **Create Group**       | Group Executor      |
| **Delete Group**       | Group Executor      |
| **Create Cluster**     | Cluster Executor    |
| **Explode Cluster**    | Cluster Executor    |
| **Insert Annotation**  | Annotation Executor |
| **Auto Layout**        | Layout Executor     |
| **Align Components**   | Layout Executor     |
| **Recompute Solution** | Solution Controller |
| **Enable Component**   | Component Executor  |
| **Disable Component**  | Component Executor  |
| **Import Definition**  | Definition Executor |
| **Export Definition**  | Definition Executor |

### 5.3 GDM / PCM adapter layer

Before any GH API call:

```
Runtime Command DTO
    → Validate against GDM (DEV16R1)
    → Resolve PCM Component Type + ports (DEV16R2)
    → Map to GH adapter operation
    → Execute on canvas
    → Structural consistency check (DEV16R10)
```

**DEV16R3:** Semantic enrichment (PSG) happens **after** Observer + parse pipeline — never in Command Engine.

---

## 6. Application Architecture

### 6.1 Execution flow

```
Runtime dispatches approved command
    → Command Dispatcher (platform-side receiver)
    → Validation Pipeline (GDM schema, PCM contract — not cognition)
    → Authorization Pipeline (session, definition scope, L5 token)
    → Transaction Manager.begin()
    → Command Queue → Execution Manager
    → Appropriate Executor
    → GDM/PCM Adapter → Grasshopper write API
    → Transaction commit | rollback
    → Execution Trace + Telemetry — DEV16R9
    → Observer (DEV14) perceives mutation — DEV16R4
    → Context Sync (DEV15) applies delta
```

### 6.2 User-initiated vs cognitive-initiated

| Source                       | Path                                                                                                                                       |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| _*User PEAI* component_*     | UI → DEV29 Human Interaction → DEV27 Session → DEV28 Conversation → DEV20 → DEV26 → DEV21 → DEV23 → DEV22 → DEV25 → DEV24 → Command Engine |
| **Generation output**        | DEV22 Task → [Generation Engine](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) DEV17 → Command Engine                                     |
| **Analysis output**          | DEV22 Task → [Analysis Engine](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV18 — **no Command Engine** — DEV18R3                        |
| **Debug output**             | DEV22 Task → [Debug Engine](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) DEV19 → optional Repair Plan → Command Engine                        |
| **Direct platform mutation** | **FORBIDDEN** — DEV16R7                                                                                                                    |

### 6.3 Human authorship — Constitution

L5 / approval gates from Core SDK **must** precede destructive or client-facing canvas mutations — Command Engine **checks authorization token** from Runtime, does not decide.

### 6.4 Lifecycle alignment — DEV16R10

| Command outcome                   | Lifecycle signal (via Observer → DEV11) |
| --------------------------------- | --------------------------------------- |
| **Import Definition**             | Load → Parse path                       |
| **Structural mutation committed** | Validated+ structural delta             |
| **Recompute Solution success**    | Execute → Solved                        |
| **Rollback**                      | Failed / Recovery transitions           |

Command Engine **signals** through mutations; Lifecycle **governs** state.

---

## 7. SDK Architecture

**DEV16R8:** Command Engine **never** calls Core SDK.

| Direction                 | Allowed                                    |
| ------------------------- | ------------------------------------------ |
| Runtime → Command Engine  | Yes — DEV16R7                              |
| Command Engine → Runtime  | Status, completion, errors only            |
| Command Engine → Core SDK | **No**                                     |
| Command Engine → Observer | **No** direct — GH mutation triggers DEV14 |
| Command Engine → PSG      | **No** — DEV16R3                           |

Command payloads are **Runtime-issued DTOs** — include `decision_id`, `definition_id`, `authorization_token` when required.

---

## 8. Runtime Architecture

### 8.1 Runtime Command Dispatcher → Platform Command Engine

| Runtime (DEV03)              | Platform Command Engine (DEV16)  |
| ---------------------------- | -------------------------------- |
| Command Dispatcher           | Command Dispatcher (receiver)    |
| Routes post-decision actions | Executes on GH canvas            |
| Maintains session scope      | Enforces transaction + GDM scope |

### 8.2 Three-layer Grasshopper integration

| Direction              | Subsystem            |
| ---------------------- | -------------------- |
| Grasshopper → Platform | DEV14 Observer       |
| Platform → Grasshopper | DEV16 Command Engine |
| State → Cognition      | DEV15 Context Sync   |

All three communicate with platform intelligence **only through Runtime**.

---

## 9. State Management

### 9.1 Transaction states

```
Pending → Validated → Executing → Committed
                              ↘ Rolled Back
                              ↘ Failed
                              ↘ Canceled
```

| State           | Meaning                        |
| --------------- | ------------------------------ |
| **Pending**     | Received, queued               |
| **Validated**   | GDM + PCM + authorization pass |
| **Executing**   | Executor running               |
| **Committed**   | Success — transaction closed   |
| **Rolled Back** | DEV16R6 — partial or full undo |
| **Failed**      | Error — rollback attempted     |
| **Canceled**    | User/system cancel             |

### 9.2 Execution policies

| Policy            | Behaviour                         |
| ----------------- | --------------------------------- |
| **Immediate**     | Execute now                       |
| **Deferred**      | Queue for idle canvas             |
| **Batch**         | Group with batch id — Auto Layout |
| **Transactional** | Single undo record                |
| **Exclusive**     | Lock definition during exec       |
| **Cancelable**    | CancellationToken                 |
| **Retryable**     | Retry on transient GH failure     |
| **Replayable**    | DEV16R11 — deterministic replay   |

---

## 10. Dependency Rules

### 10.1 Command model (canonical)

| Field                | Required                            |
| -------------------- | ----------------------------------- |
| **Command ID**       | Yes — UUID                          |
| **Definition ID**    | Yes — GDM-compatible                |
| **Session ID**       | Yes                                 |
| **Project ID**       | When bound                          |
| **Timestamp**        | Yes                                 |
| **Command Type**     | Official enum — Command Registry    |
| **Parameters**       | Type-specific payload — GDM-aligned |
| **Execution Policy** | Immediate, Batch, …                 |
| **Transaction ID**   | Yes                                 |
| **Execution Trace**  | Correlation id — DEV16R9            |

### 10.2 Dependency matrix

| From           | To                       | Allowed                                                          |
| -------------- | ------------------------ | ---------------------------------------------------------------- |
| Command Engine | adapters/ (GDM/PCM → GH) | Yes                                                              |
| Command Engine | Runtime (status)         | Yes — DEV16R7                                                    |
| Command Engine | Core SDK                 | **No** — DEV16R8                                                 |
| Command Engine | Observer                 | **No** direct — DEV16R4 via GH hooks                             |
| Command Engine | context-sync/            | **No** direct — via Observer events                              |
| Command Engine | psg/                     | **No** — DEV16R3                                                 |
| Command Engine | execution/ package       | **No** — DEV12 separate; Recompute uses Solution Controller only |
| UI panel       | Command Engine direct    | **No** — via Runtime                                             |
| Executor       | Other Executor           | Via Execution Manager only                                       |

---

## 11. Coding Standards

| Standard         | Rule                                                           |
| ---------------- | -------------------------------------------------------------- |
| **Namespace**    | `PeAiStudio.GrasshopperPlatform.CommandEngine.<area>`          |
| **Executors**    | One command family per executor class                          |
| **Transactions** | Single logical undo record per command — DEV16R5               |
| **GDM first**    | Validate GDM before GH API — DEV16R1                           |
| **PCM ports**    | Resolve Component Type + port schema — DEV16R2                 |
| **Errors**       | Never swallow — Rollback + Audit Report — DEV16R6              |
| **Async**        | `CancellationToken` on cancelable ops                          |
| **Logging**      | `command_id`, `transaction_id`, `definition_id`, `decision_id` |
| **Tests**        | Mock write adapters — no GH in unit tests                      |
| **Entity IDs**   | Stable node ids — DEV08R4, DEV16R10                            |

---

## 12. Testing Strategy

**Location:** `tests/grasshopper/command-engine/`.

| Test type             | Scope                                             |
| --------------------- | ------------------------------------------------- |
| **Unit**              | Queue, transaction state machine, policy          |
| **Executor unit**     | Mock GDM/PCM adapter — each executor              |
| **GDM validation**    | Invalid graph rejected — DEV16R1                  |
| **PCM contract**      | Wrong port type rejected — DEV16R2                |
| **Integration**       | Mock Runtime dispatcher → full pipeline           |
| **Undo round-trip**   | DEV16R5 compliance                                |
| **Rollback**          | DEV16R6 failure paths                             |
| **Replay**            | DEV16R11 deterministic replay                     |
| **Observer coupling** | Mutation emits canonical event — DEV16R4          |
| **GH harness**        | Transaction commit — nightly                      |
| **Compliance**        | DEV16R1–R12                                       |
| **Symmetry**          | Parity with `tests/rhino/command-engine/` — DEV06 |

---

## 13. Build Pipeline

- Built as part of `grasshopper-platform`
- **Command Manifest** — executors + command types
- **Execution Registry** artifact in CI
- Performance Report on release benchmarks
- GCE Graph schema validation

---

## 14. Release Strategy

- Command schema version in Command Manifest
- Breaking command parameter shape → major platform version
- New executor → minor + registry update
- DEV16R1/R2 compliance tests gate release

---

## 15. Rules

### 15.1 Official pipelines

| Pipeline                   | Purpose                                             |
| -------------------------- | --------------------------------------------------- |
| **Validation Pipeline**    | GDM validity, PCM contracts, params — not cognition |
| **Authorization Pipeline** | Session token, L5 approval ref                      |
| **Execution Pipeline**     | Queue → executor → GDM/PCM adapter → GH             |
| **Undo Pipeline**          | Post-commit undo verification — DEV16R5             |
| **Redo Pipeline**          | Redo coordination                                   |
| **Rollback Pipeline**      | Failure → Rollback Manager — DEV16R6                |
| **Telemetry Pipeline**     | Metrics                                             |
| **Audit Pipeline**         | Audit Report — DEV16R9                              |

### 15.2 Public API

| API                 | Purpose                                        |
| ------------------- | ---------------------------------------------- |
| **Command API**     | Register command types — internal + extensions |
| **Execution API**   | Status, cancel — from Runtime bridge           |
| **Transaction API** | Query transaction state                        |
| **Undo API**        | Request undo/redo coordination                 |
| **Diagnostics API** | Timeline, performance                          |

---

## 16. Constraints

| Constraint              | Descrição                                         |
| ----------------------- | ------------------------------------------------- |
| **GDM valid only**      | DEV16R1                                           |
| **PCM contracts**       | DEV16R2                                           |
| **No PSG mutation**     | DEV16R3                                           |
| **No decisions**        | DEV16R8                                           |
| **Runtime-only start**  | DEV16R7                                           |
| **No Core SDK**         | DEV16R8                                           |
| **Observer separation** | Engine writes; Observer reads                     |
| **Constitution**        | Human approval before irreversible client actions |

---

## 17. Anti-Patterns

| Anti-pattern                       | Violation         | Correctivo                            |
| ---------------------------------- | ----------------- | ------------------------------------- |
| **Semantic patch in executor**     | DEV16R3           | Core SDK → GDM patch → Command Engine |
| **Direct PSG node create**         | DEV16R3           | GDM mutation only                     |
| **Panel calls executor directly**  | DEV16R7           | Runtime dispatch                      |
| **No transaction**                 | Structural safety | Transaction Manager                   |
| **Invalid GDM mutation**           | DEV16R1           | Validation Pipeline                   |
| **Wrong PCM port type**            | DEV16R2           | PCM contract check                    |
| **Silent failure**                 | DEV16R6           | Rollback + audit                      |
| **No undo record**                 | DEV16R5           | Undo Manager                          |
| **Core SDK callback in executor**  | DEV16R8           | Runtime only                          |
| **GH SDK in Execution Manager**    | Isolation         | GDM/PCM Adapter                       |
| **Skip Observer events**           | DEV16R4           | GH mutation hooks                     |
| **Cognitive validation in engine** | DEV16R8           | Schema validation only                |
| **Solver logic in Command Engine** | DEV12 boundary    | Solution Controller triggers only     |

---

## 18. Future Evolution

| Horizon                        | Capability                              |
| ------------------------------ | --------------------------------------- |
| **Preview-before-commit**      | Ghost canvas — user confirm via Runtime |
| **Macro command sequences**    | Batch transactional generation          |
| **Cross-platform command DTO** | Dynamo / Houdini adapter packs          |
| **Collaborative editing**      | Operational transform + Command Queue   |
| **Performance budgets**        | SLA per command type                    |

**Frozen:** DEV16R1–12, components §5.1, command types §5.2, transaction states §9.1, pipelines §15.1, GCE Graph schema, command model §10.1.

---

## 19. Integration

### 19.1 Development stack

| Documento                                                                                                      | Integração                             |
| -------------------------------------------------------------------------------------------------------------- | -------------------------------------- |
| [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) CA-06                        | Decision → action cycle                |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV-02                                                       | Decision source — DEV16R8              |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV-03                                                         | Command Dispatcher — DEV16R7           |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md) DEV-20                               | Upstream pipeline                      |
| [Planning Architecture](PLANNING_ARCHITECTURE.md) DEV-21                                                       | Task graph                             |
| [Tool Invocation Architecture](TOOL_INVOCATION_ARCHITECTURE.md) DEV-24                                         | Platform Tool adapter target — DEV24R8 |
| [Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md) DEV-23                                   | Assigns agent before dispatch          |
| [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md) DEV-22                                           | Dispatches to Command Engine           |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV-08                               | Parent — command-engine/ module        |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md) DEV-09                                         | GDM validation — DEV16R1               |
| [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md) DEV-10                     | **Not** modified — DEV16R3             |
| [Grasshopper Definition Lifecycle Architecture](GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md) DEV-11       | Post-commit lifecycle signals          |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md) DEV-12                 | Recompute Solution alignment           |
| [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) DEV-13                   | PCM contracts — DEV16R2                |
| [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md) DEV-14                               | Mutation events — DEV16R4              |
| [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) DEV-15 | Post-mutation context                  |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) DEV-17             | GDM source for apply — DEV17R1         |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV-18                 | **Not invoked** — DEV18R3              |
| [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) DEV-19                       | Repair Plan apply — post-auth          |
| [Rhino Command Engine Architecture](RHINO_COMMAND_ENGINE_ARCHITECTURE.md) DEV-06                               | Symmetry reference                     |
| Grasshopper SDK                                                                                                | Write operations via adapters          |

### 19.2 Ownership matrix

| Topic                          | Owner                             |
| ------------------------------ | --------------------------------- |
| **Grasshopper Command Engine** | **DEV16 (this doc)**              |
| **Command Graph schema**       | **DEV16** (`GCE_*`)               |
| **Grasshopper Observer**       | DEV14                             |
| **Context Sync**               | DEV15                             |
| **GDM validation**             | DEV09 + DEV16 Validation Pipeline |
| **PCM contracts**              | DEV13 + DEV16 executors           |
| **PSG semantics**              | DEV10 — never written by DEV16    |
| **Decisions**                  | DEV02 Core SDK                    |
| **Dispatch**                   | DEV03 Runtime                     |
| **Platform shell**             | DEV08                             |
| **CAD Command Engine**         | DEV06 — Rhino                     |

### 19.3 Parametric stack summary

| Layer          | DEV                  |
| -------------- | -------------------- |
| Platform       | DEV08                |
| Perception     | DEV14                |
| Context        | DEV15                |
| **Synthesis**  | **DEV17 Generation** |
| **Evaluation** | **DEV18 Analysis**   |
| **Diagnosis**  | **DEV19 Debug**      |
| **Actuation**  | **DEV16**            |
| Components     | DEV13 PCM            |
| Structure      | DEV09 GDM            |
| Semantics      | DEV10 PSG            |
| Lifecycle      | DEV11                |
| Execution      | DEV12                |

---

## 20. Epilogue

Percepção sem acção é diagnóstico passivo. Contexto sem actuação é modelo estático. Acção sem percepção é cegueira perigosa. O PE AI Studio no Grasshopper exige **três camadas** — Observer, Context Sync, Command Engine — separadas, simétricas ao Rhino, coordenadas pelo Runtime.

O [Grasshopper Observer](GRASSHOPPER_OBSERVER_ARCHITECTURE.md) vê. A [Context Synchronization](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) modela. O **Command Engine** actua. Entre eles, o Core SDK **pensa** e o Runtime **coordena**. Nenhuma linha de raciocínio no motor; nenhuma mutação fora de GDM e PCM; nenhuma alteração sem evento observável.

O designer paramétrico mantém authorship — undo, approval, rollback — enquanto a plataforma executa com precisão o que a inteligência **já decidiu** sobre o grafo.

> _"O Grasshopper Command Engine constitui o sistema motor da Platform Paramétrica do PE AI Studio. Sua responsabilidade é transformar decisões já tomadas pela inteligência cognitiva em mutações determinísticas sobre definições paramétricas, preservando a separação entre decisão, execução e cognição."_

---

## Document History

| Version | Date       | Author                   | Changes                                                           |
| ------- | ---------- | ------------------------ | ----------------------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Grasshopper Command Engine Architecture — DEV16-PEAI-2026 |

## Related Documents

| Document                                                                                                  | Relationship                      |
| --------------------------------------------------------------------------------------------------------- | --------------------------------- |
| [Development Index](README.md)                                                                            | Navigation                        |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                                 | Parent — DEV08                    |
| [Grasshopper Autonomous Agent Architecture](../architecture/GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md) | AUT-GH command consumer — AUT03   |
| [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md)                                 | Sensory counterpart — DEV14       |
| [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)   | Context consumer — DEV15          |
| [Rhino Command Engine Architecture](RHINO_COMMAND_ENGINE_ARCHITECTURE.md)                                 | Symmetry — DEV06                  |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md)                                           | GDM validation — DEV09            |
| [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md)                     | PCM contracts — DEV13             |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md)               | GDM source — DEV17                |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md)                   | Not invoked — DEV18R3             |
| [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md)                         | Repair Plan source — DEV19        |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                                           | Command dispatch — DEV03          |
| [Human Interaction Architecture](HUMAN_INTERACTION_ARCHITECTURE.md)                                       | Human I/O — DEV29                 |
| [Session Architecture](SESSION_ARCHITECTURE.md)                                                           | Session scope — DEV27             |
| [Conversation Architecture](CONVERSATION_ARCHITECTURE.md)                                                 | Dialogue — DEV28                  |
| [Workflow Architecture](WORKFLOW_ARCHITECTURE.md)                                                         | Process orchestration — DEV26     |
| [Tool Invocation Architecture](TOOL_INVOCATION_ARCHITECTURE.md)                                           | Platform Tool adapter — DEV24     |
| [Multi-Agent Collaboration Architecture](MULTI_AGENT_COLLABORATION_ARCHITECTURE.md)                       | Agent collaboration — DEV25       |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                                        | tests/grasshopper/command-engine/ |

## Command Pipeline

```
Decision → Runtime → Command Engine → GDM/PCM Adapter → Grasshopper
    → Observer → Context Sync → Core SDK (updated context)
```
