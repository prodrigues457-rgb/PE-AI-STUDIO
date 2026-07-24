# Rhino Command Engine Architecture

## Rhino Command Engine — Sistema Motor PE AI Studio

| Field                   | Value                                                                                                                   |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| **Document ID**         | DEV06-PEAI-2026                                                                                                         |
| **Version**             | 1.0                                                                                                                     |
| **Status**              | **Active — Maximum Rhino Command Engine Authority**                                                                     |
| **Owner**               | Chief Software Architect · Chief Product Architect                                                                      |
| **Co-owners**           | CTO · Chief AI Architect                                                                                                |
| **Issued under**        | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                     |
| **Parent authority**    | [Rhino Plugin Architecture](RHINO_PLUGIN_ARCHITECTURE.md) DEV04 · [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV03 |
| **Sensory companion**   | [Rhino Observer Architecture](RHINO_OBSERVER_ARCHITECTURE.md) DEV05 — perception ↔ action cycle                         |
| **Cognitive alignment** | [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) CA-06                                 |
| **Last Reviewed**       | 2026-07-23                                                                                                              |
| **Horizon**             | Permanent — evolves via ADR + versioned amendment only                                                                  |
| **Nature**              | **Action / execution layer** — execute approved decisions — not cognition                                               |

**Autoridade:** Este documento define **oficialmente o Rhino Command Engine** — o **sistema motor** da plataforma dentro do Rhino.

**Distinção inviolável:**

| Documento                                                     | Pergunta                                   | Escopo                                  |
| ------------------------------------------------------------- | ------------------------------------------ | --------------------------------------- |
| **Rhino Command Engine (este doc)**                           | _Como executar acções aprovadas no Rhino?_ | Commands, transactions, executors, undo |
| [Rhino Observer Architecture](RHINO_OBSERVER_ARCHITECTURE.md) | _Como perceber eventos Rhino?_             | Read-only sensory — DEV05               |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)             | _Onde são tomadas as decisões?_            | Decision, reasoning — DEV02             |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)               | _Como despachar comandos?_                 | Command Dispatcher — DEV03              |

**Regras de isolamento:**

- Command Engine **NÃO** contém inteligência cognitiva — DEV06R12
- Command Engine **NÃO** toma decisões — **NÃO** raciocina — DEV06R1
- Todas as decisões pertencem ao **Core SDK** — engine **executa** acções aprovadas
- Comandos iniciados **exclusivamente pelo Runtime** — DEV06R2, DEV06R10
- RhinoCommon **apenas** via Adapters — DEV06R11

---

## Princípio Fundamental

O Rhino Command Engine representa o **sistema motor** do PE AI Studio no Rhino.

Transforma **intenções provenientes do Runtime** — já decididas pelo Core SDK — em **acções executáveis** sobre o documento Rhino.

**Não** contém cognição. **Não** decide. **Não** raciocina. **Executa**.

---

## Princípio Arquitetural Oficial

> _"O Rhino Command Engine constitui o sistema motor do PE AI Studio. Sua responsabilidade é transformar decisões já tomadas pela inteligência cognitiva em ações concretas, preservando a separação entre decisão, execução e integração com o ambiente Rhino."_

---

## Official Artifacts

| Artefacto                | Definição                                         |
| ------------------------ | ------------------------------------------------- |
| **Command Registry**     | Comandos registados — tipos, parâmetros, policies |
| **Execution Registry**   | Execuções activas e histórico                     |
| **Transaction Registry** | Transacções — estados, ids                        |
| **Rollback Registry**    | Rollbacks executados                              |
| **Execution Timeline**   | Ordem temporal execuções — DEV06R4                |
| **Audit Report**         | Conformidade DEV06R — audit trail                 |
| **Performance Report**   | Latência, throughput, failures                    |
| **Command Manifest**     | Versão engine, executors, compat Rhino            |

---

## Official Command Graph

O **Command Graph (RCG Graph)** — node type `RCG_*`:

```
Decision
    ↓
Runtime
    ↓
Command Dispatcher
    ↓
Command Queue
    ↓
Execution Manager
    ↓
Rhino Adapter
    ↓
Rhino Document
```

---

## Perception–Action Cycle

| System                   | Role             | DEV doc |
| ------------------------ | ---------------- | ------- |
| **Rhino Observer**       | Sensorial — read | DEV05   |
| **Rhino Command Engine** | Motor — write    | DEV06   |
| **Runtime**              | Coordinator      | DEV03   |
| **Core SDK**             | Decision         | DEV02   |

```
Observer (perceive) → Runtime → Core SDK (decide)
    → Runtime → Command Engine (act) → Rhino
    → Observer (perceive result) → …
```

---

## 1. Mission

Executar comandos de forma **segura**, **rastreável**, **reversível** e **desacoplada** — traduzindo instruções do Runtime em operações concretas sobre o documento Rhino.

**Objectivos:**

1. Motor oficial para todas as mutações Rhino aprovadas pela cognição
2. Transacções — undo-friendly — Constitution human authorship
3. Cancelamento, rollback, retry policies
4. Separacao total decisão vs execução
5. Execution Trace + telemetry — DEV06R4, DEV06R8
6. Completar ciclo percepção–actuação com DEV05

---

## 2. Vision

**Visão:** Assim como o [Rhino Observer](RHINO_OBSERVER_ARCHITECTURE.md) é o **sistema sensorial**, o Command Engine é o **sistema de actuação**. Percepção e acção **completamente separadas**.

| Dimensão                 | Estado alvo             |
| ------------------------ | ----------------------- |
| **Zero cognition**       | DEV06R1, DEV06R12       |
| **Runtime-only ingress** | DEV06R2, DEV06R10       |
| **Transactional**        | DEV06R3 — every command |
| **Undo**                 | DEV06R6 — modifier ops  |
| **Observable**           | Timeline, telemetry     |
| **Cancelable**           | DEV06R5                 |
| **Adapter isolated**     | DEV06R11                |

---

## 3. Development Principles

### 3.1 Engine qualities (DEV06P1–11)

| ID           | Princípio                                                |
| ------------ | -------------------------------------------------------- |
| **DEV06P1**  | **Zero cognitive logic** — execute only — DEV06R12       |
| **DEV06P2**  | **Command driven** — Runtime dispatches                  |
| **DEV06P3**  | **Transaction safe** — DEV06R3                           |
| **DEV06P4**  | **Undo friendly** — Rhino undo stack — DEV06R6           |
| **DEV06P5**  | **Observable** — monitor + timeline                      |
| **DEV06P6**  | **Async ready** — non-blocking where possible            |
| **DEV06P7**  | **Cancelable** — DEV06R5                                 |
| **DEV06P8**  | **Deterministic** — same command + params → same outcome |
| **DEV06P9**  | **Extensible** — executor registry                       |
| **DEV06P10** | **Recoverable** — rollback — DEV06R7                     |
| **DEV06P11** | **Auditable** — DEV06R4, audit pipeline                  |

### 3.2 Inviolable rules (DEV06R1–12)

| ID           | Regra                                                         |
| ------------ | ------------------------------------------------------------- |
| **DEV06R1**  | **Nenhum comando toma decisões**                              |
| **DEV06R2**  | **Todo comando iniciado exclusivamente pelo Runtime**         |
| **DEV06R3**  | **Toda execução dentro de uma transação**                     |
| **DEV06R4**  | **Todo comando gera Execution Trace**                         |
| **DEV06R5**  | **Todo comando suporta cancelamento quando aplicável**        |
| **DEV06R6**  | **Toda operação modificadora suporta Undo**                   |
| **DEV06R7**  | **Toda falha gera Rollback quando possível**                  |
| **DEV06R8**  | **Toda execução registrada em telemetria**                    |
| **DEV06R9**  | **Nenhum comando acede directamente ao Core SDK**             |
| **DEV06R10** | **Toda comunicação via Runtime**                              |
| **DEV06R11** | **Toda integração Rhino via Adapters**                        |
| **DEV06R12** | **Command Engine totalmente desacoplado da lógica cognitiva** |

---

## 4. Repository Architecture

### 4.1 Code location

```
apps/rhino-plugin/
├── commands/               # PEAI* user commands (DEV04) — thin entry
└── command-engine/         # DEV06 primary — motor subsystem
    ├── dispatcher/         # Receives from Runtime Command Dispatcher
    ├── queue/              # Command Queue
    ├── execution/          # Execution Manager, Monitor
    ├── transactions/       # Transaction Manager
    ├── undo/               # Undo/Redo coordination
    ├── rollback/           # Rollback Manager
    ├── executors/          # Geometry, Layer, Material, …
    ├── adapters/           # Rhino write adapters — DEV06R11
    ├── pipelines/          # Validation, execution, audit
    └── diagnostics/        # Performance, audit reports
```

**Note:** User-facing `PEAI*` Rhino commands (DEV04) **invoke Runtime** for cognition; **Runtime returns** execution commands to Command Engine for document mutation.

### 4.2 Stack

```
Core SDK
    ↓ Decision (approved action)
Runtime
    ↓ Command Dispatcher
Command Engine (DEV06)
    ↓ Rhino Adapter
Rhino Document
```

---

## 5. Package Architecture

### 5.1 Official components

| Component               | Responsibility                                    |
| ----------------------- | ------------------------------------------------- |
| **Command Dispatcher**  | Receive canonical commands from Runtime — DEV06R2 |
| **Command Queue**       | Order, priority, batch dequeue                    |
| **Execution Manager**   | Orchestrate executor invocation                   |
| **Transaction Manager** | Begin/commit/rollback — DEV06R3                   |
| **Undo Manager**        | Coordinate with Rhino undo — DEV06R6              |
| **Redo Manager**        | Redo stack coordination                           |
| **Geometry Executor**   | Create, delete, modify, transform geometry        |
| **Layer Executor**      | Layer CRUD, visibility                            |
| **Material Executor**   | Assign, change materials                          |
| **Annotation Executor** | Dimensions, annotations                           |
| **Viewport Executor**   | Zoom, pan, view, display mode, capture            |
| **Selection Executor**  | Select, deselect                                  |
| **Block Executor**      | Create, insert blocks                             |
| **Group Executor**      | Group, ungroup                                    |
| **Import Executor**     | Import file                                       |
| **Export Executor**     | Export file                                       |
| **Validation Executor** | Pre-exec param validation — **not** cognitive     |
| **Execution Monitor**   | Active executions, progress                       |
| **Rollback Manager**    | Failure recovery — DEV06R7                        |

### 5.2 Official Rhino commands (execution types)

| Command type           | Executor           |
| ---------------------- | ------------------ |
| **Create Geometry**    | Geometry Executor  |
| **Delete Geometry**    | Geometry Executor  |
| **Modify Geometry**    | Geometry Executor  |
| **Transform Geometry** | Geometry Executor  |
| **Assign Material**    | Material Executor  |
| **Create Layer**       | Layer Executor     |
| **Delete Layer**       | Layer Executor     |
| **Rename Layer**       | Layer Executor     |
| **Hide Objects**       | Geometry Executor  |
| **Show Objects**       | Geometry Executor  |
| **Lock Objects**       | Geometry Executor  |
| **Unlock Objects**     | Geometry Executor  |
| **Select Objects**     | Selection Executor |
| **Group Objects**      | Group Executor     |
| **Ungroup Objects**    | Group Executor     |
| **Create Block**       | Block Executor     |
| **Insert Block**       | Block Executor     |
| **Import File**        | Import Executor    |
| **Export File**        | Export Executor    |
| **Zoom**               | Viewport Executor  |
| **Pan**                | Viewport Executor  |
| **Set Display Mode**   | Viewport Executor  |
| **Set View**           | Viewport Executor  |
| **Capture View**       | Viewport Executor  |

---

## 6. Application Architecture

### 6.1 Execution flow

```
Runtime dispatches approved command
    → Command Dispatcher (plugin-side receiver)
    → Validation Pipeline (schema, params — not cognition)
    → Authorization Pipeline (session, document scope)
    → Transaction Manager.begin()
    → Command Queue → Execution Manager
    → Appropriate Executor
    → Rhino Adapter (write)
    → Transaction commit | rollback
    → Execution Trace + Telemetry
    → Observer (DEV05) perceives result asynchronously
```

### 6.2 User-initiated vs cognitive-initiated

| Source                     | Path                                                                 |
| -------------------------- | -------------------------------------------------------------------- |
| _*User PEAI* command_*     | UI → Runtime (intent) → Core SDK (decide) → Runtime → Command Engine |
| **Cognitive auto-action**  | Core SDK Decision → Runtime → Command Engine                         |
| **Direct plugin mutation** | **FORBIDDEN** — DEV06R2                                              |

### 6.3 Human authorship — Constitution

L5 / approval gates from Core SDK **must** precede destructive or client-facing mutations — Command Engine **checks authorization token** from Runtime, does not decide.

---

## 7. SDK Architecture

**DEV06R9:** Command Engine **never** calls Core SDK.

| Direction                 | Allowed                         |
| ------------------------- | ------------------------------- |
| Runtime → Command Engine  | Yes — DEV06R2                   |
| Command Engine → Runtime  | Status, completion, errors only |
| Command Engine → Core SDK | **No**                          |

Command payloads are **Runtime-issued DTOs** — include `decision_id`, `authorization_token` when required.

---

## 8. Runtime Architecture

### 8.1 Runtime Command Dispatcher → Plugin Command Engine

| Runtime (DEV03)              | Plugin Command Engine (DEV06) |
| ---------------------------- | ----------------------------- |
| Command Dispatcher           | Command Dispatcher (receiver) |
| Routes post-decision actions | Executes on Rhino doc         |
| Maintains session scope      | Enforces transaction scope    |

### 8.2 Symmetry with Observer

| Direction        | Subsystem            |
| ---------------- | -------------------- |
| Rhino → Platform | DEV05 Observer       |
| Platform → Rhino | DEV06 Command Engine |

Both **only** talk to Runtime — DEV06R10, DEV05R7.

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
| **Validated**   | Schema + authorization pass    |
| **Executing**   | Executor running               |
| **Committed**   | Success — transaction closed   |
| **Rolled Back** | DEV06R7 — partial or full undo |
| **Failed**      | Error — rollback attempted     |
| **Canceled**    | DEV06R5 — user/system cancel   |

### 9.2 Execution policies

| Policy            | Behaviour                  |
| ----------------- | -------------------------- |
| **Immediate**     | Execute now                |
| **Deferred**      | Queue for idle             |
| **Batch**         | Group with batch id        |
| **Transactional** | Single undo record         |
| **Exclusive**     | Lock document during exec  |
| **Cancelable**    | CancellationToken          |
| **Retryable**     | Retry on transient failure |

---

## 10. Dependency Rules

### 10.1 Command model (canonical)

| Field                | Required                         |
| -------------------- | -------------------------------- |
| **Command ID**       | Yes — UUID                       |
| **Session ID**       | Yes                              |
| **Project ID**       | When bound                       |
| **User ID**          | When human actor tracked         |
| **Timestamp**        | Yes                              |
| **Origin**           | Runtime / decision ref           |
| **Command Type**     | Official enum — Command Registry |
| **Parameters**       | Type-specific payload            |
| **Execution Policy** | Immediate, Batch, …              |
| **Transaction ID**   | Yes — DEV06R3                    |
| **Execution Trace**  | Correlation id — DEV06R4         |

### 10.2 Dependency matrix

| From           | To                    | Allowed                                  |
| -------------- | --------------------- | ---------------------------------------- |
| Command Engine | adapters/ (write)     | Yes — DEV06R11                           |
| Command Engine | Runtime (status)      | Yes                                      |
| Command Engine | Core SDK              | **No** — DEV06R9                         |
| Command Engine | Observer              | **No** direct — Observer watches results |
| UI panel       | Command Engine direct | **No** — via Runtime — DEV06R2           |
| Executor       | Other Executor        | Via Execution Manager only               |

---

## 11. Coding Standards

| Standard         | Rule                                                        |
| ---------------- | ----------------------------------------------------------- |
| **Namespace**    | `PeAiStudio.RhinoPlugin.CommandEngine.<area>`               |
| **Executors**    | One command type family per executor class                  |
| **Transactions** | `using var tx = doc.BeginTransaction()` pattern via adapter |
| **Undo**         | Prefer single Rhino undo record per logical command         |
| **Errors**       | Never swallow — Rollback + Audit Report                     |
| **Async**        | `CancellationToken` on all cancelable ops                   |
| **Logging**      | `command_id`, `transaction_id`, `decision_id`               |
| **Tests**        | Mock write adapters — no Rhino in unit tests                |

---

## 12. Testing Strategy

**Location:** `tests/rhino/command-engine/`

| Test type         | Scope                                         |
| ----------------- | --------------------------------------------- |
| **Unit**          | Queue, transaction state machine, policy      |
| **Executor unit** | Mock adapter — each executor                  |
| **Integration**   | Mock Runtime dispatcher → full pipeline       |
| **Rhino**         | Undo round-trip, transaction commit — nightly |
| **Compliance**    | DEV06R1–R12                                   |

---

## 13. Build Pipeline

- Built as part of `rhino-plugin`
- **Command Manifest** — executors + command types
- **Command Registry** artifact in CI
- Performance Report on release benchmarks

---

## 14. Release Strategy

- Command schema version in Command Manifest
- Breaking command parameter shape → major
- New executor → minor + registry update

---

## 15. Rules

### 15.1 Official pipelines

| Pipeline                   | Purpose                              |
| -------------------------- | ------------------------------------ |
| **Validation Pipeline**    | Params, schema, document scope       |
| **Authorization Pipeline** | Session token, L5 approval ref       |
| **Execution Pipeline**     | Queue → executor → adapter           |
| **Undo Pipeline**          | Post-commit undo record verification |
| **Redo Pipeline**          | Redo coordination                    |
| **Rollback Pipeline**      | Failure → Rollback Manager           |
| **Telemetry Pipeline**     | Metrics — DEV06R8                    |
| **Audit Pipeline**         | Audit Report — DEV06R4               |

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
| **No decisions**        | DEV06R1                                           |
| **Runtime-only start**  | DEV06R2                                           |
| **No Core SDK**         | DEV06R9                                           |
| **Adapter-only Rhino**  | DEV06R11                                          |
| **Constitution**        | Human approval before irreversible client actions |
| **Observer separation** | Engine writes; Observer reads — no coupling       |

---

## 17. Anti-Patterns

| Anti-pattern                         | Violation   | Correctivo                        |
| ------------------------------------ | ----------- | --------------------------------- |
| **Geometry logic decides design**    | DEV06R1     | Core SDK Decision first           |
| **Panel calls executor directly**    | DEV06R2     | Runtime dispatch                  |
| **No transaction**                   | DEV06R3     | Transaction Manager               |
| **Silent failure**                   | DEV06R7     | Rollback + audit                  |
| **No undo record**                   | DEV06R6     | Undo Manager                      |
| **Core SDK callback in executor**    | DEV06R9     | Runtime only                      |
| **RhinoCommon in Execution Manager** | DEV06R11    | Adapter                           |
| **Skip telemetry**                   | DEV06R8     | Telemetry Pipeline                |
| **Observer triggers write**          | Separation  | Command Engine only writes        |
| **Retry without policy**             | Determinism | Execution Policy                  |
| **Cognitive validation in engine**   | DEV06R12    | Validation Executor = schema only |

---

## 18. Future Evolution

| Horizon                       | Capability                                                                                   |
| ----------------------------- | -------------------------------------------------------------------------------------------- |
| **Preview-before-commit**     | Ghost geometry — user confirm via Runtime                                                    |
| **Distributed command queue** | Cloud-side approval, local exec                                                              |
| **Macro command sequences**   | Batch transactional                                                                          |
| **GH command bridge**         | [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) DEV-16 |
| **Performance budgets**       | SLA per command type                                                                         |

**Frozen:** DEV06R1–12, components §5.1, command types §5.2, transaction states §9.1, pipelines §15.1, RCG Graph schema, command model §10.1.

---

## 19. Integration

### 19.1 Development stack

| Documento                                                                                    | Integração                              |
| -------------------------------------------------------------------------------------------- | --------------------------------------- |
| [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) CA-06      | Decision → action cycle                 |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV-02                                     | Decision source — never called directly |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV-03                                       | Command Dispatcher — DEV06R2            |
| [Rhino Plugin Architecture](RHINO_PLUGIN_ARCHITECTURE.md) DEV-04                             | Parent plugin                           |
| [Rhino Observer Architecture](RHINO_OBSERVER_ARCHITECTURE.md) DEV-05                         | Perception counterpart                  |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) DEV-16 | Parametric symmetry                     |
| Rhino SDK                                                                                    | Write operations via adapters           |

### 19.2 Ownership matrix

| Topic                    | Owner                |
| ------------------------ | -------------------- |
| **Rhino Command Engine** | **DEV06 (this doc)** |
| **Command Graph schema** | **DEV06** (`RCG_*`)  |
| **Rhino Observer**       | DEV05                |
| **Decisions**            | DEV02 Core SDK       |
| **Dispatch**             | DEV03 Runtime        |
| **Plugin shell / UI**    | DEV04                |

---

## 20. Epilogue

Percepção sem acção é diagnóstico passivo. Acção sem percepção é cegueira perigosa. O PE AI Studio no Rhino exige **ambos** — separados, simétricos, coordenados pelo Runtime.

O [Rhino Observer](RHINO_OBSERVER_ARCHITECTURE.md) vê. O **Command Engine** actua. Entre eles, o Core SDK **pensa** e o Runtime **coordena**. Nenhuma linha de raciocínio no motor; nenhuma mutação silenciosa fora de transacção; nenhuma decisão tomada na camada de integração.

O arquitecto mantém authorship — undo, approval, rollback — enquanto a plataforma executa com precisão o que a inteligência **já decidiu**.

> _"O Rhino Command Engine constitui o sistema motor do PE AI Studio. Sua responsabilidade é transformar decisões já tomadas pela inteligência cognitiva em ações concretas, preservando a separação entre decisão, execução e integração com o ambiente Rhino."_

---

## Document History

| Version | Date       | Author                   | Changes                                                     |
| ------- | ---------- | ------------------------ | ----------------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Rhino Command Engine Architecture — DEV06-PEAI-2026 |

## Related Documents

| Document                                                                                                  | Relationship                    |
| --------------------------------------------------------------------------------------------------------- | ------------------------------- |
| [Development Index](README.md)                                                                            | Navigation                      |
| [Rhino Observer Architecture](RHINO_OBSERVER_ARCHITECTURE.md)                                             | Sensory counterpart — DEV05     |
| [Rhino Context Synchronization Architecture](RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)               | Context consumer — DEV07        |
| [Rhino Plugin Architecture](RHINO_PLUGIN_ARCHITECTURE.md)                                                 | Parent — DEV04                  |
| [Grasshopper Autonomous Agent Architecture](../architecture/GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md) | Sibling agent AUT-GH — AUT03    |
| [Rhino Autonomous Agent Architecture](../architecture/RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md)             | AUT-RH command consumer — AUT02 |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                                           | Command dispatch — DEV03        |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)                     | Parametric actuation — DEV16    |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                                        | tests/rhino/                    |

## Command Pipeline

```
Decision → Runtime → Command Queue → Transaction → Executor → Adapter → Rhino
    → Observer perceives → Context Sync updates model → Memory / Context update
```
