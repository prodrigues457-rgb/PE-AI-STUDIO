# PE AI Core Runtime Architecture

## KRN-01 — Autoridade Máxima sobre o Núcleo de Execução Cognitiva

| Field                 | Value                                                                                                                                                                        |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**       | KRN01-PEAI-2026                                                                                                                                                              |
| **Version**           | 1.0                                                                                                                                                                          |
| **Status**            | **Active — Maximum Core Runtime Authority**                                                                                                                                  |
| **Owner**             | Chief Systems Architect · Chief Software Architect                                                                                                                           |
| **Co-owners**         | Platform Engineering Lead · Runtime Lead                                                                                                                                     |
| **Issued under**      | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #146                                                                                                   |
| **Implements**        | **POST-IT 02** · **POST-IT 03** · **POST-IT 11** · **POST-IT 12** — Kernel Domain                                                                                            |
| **Parent authority**  | [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md) · [PE AI Studio Operating System](PE_AI_STUDIO_OPERATING_SYSTEM.md) PAOS                                                 |
| **Runtime alignment** | [Runtime Architecture](../development/RUNTIME_ARCHITECTURE.md) DEV03 · [Runtime Implementation Architecture](../implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md) IMP02 |
| **Kernel siblings**   | KRN02–KRN10 (see Integration Index)                                                                                                                                          |
| **Last Reviewed**     | 2026-07-23                                                                                                                                                                   |
| **Horizon**           | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                                      |
| **Nature**            | **Core runtime kernel** — coordinates modules — no architectural knowledge                                                                                                   |

**Autoridade:** Define o **núcleo de execução** do PE AI Studio. O Kernel **coordena todos os módulos** — **não contém conhecimento arquitectónico** — **apenas executa a arquitectura cognitiva**.

---

## Distinção inviolável

| Documento                                                        | Escopo                                           |
| ---------------------------------------------------------------- | ------------------------------------------------ |
| **KRN01 (este doc)**                                             | Core runtime · boot · DI · lifecycle · event bus |
| [Runtime Architecture](../development/RUNTIME_ARCHITECTURE.md)   | Host · `packages/runtime/` — DEV03               |
| [Core SDK Architecture](../development/CORE_SDK_ARCHITECTURE.md) | Cognitive services — DEV02                       |
| INT · DES · DEC                                                  | Knowledge · process · decision — **not kernel**  |

**KRN01R1:** Kernel **must not** embed INT · DES · DEC domain logic.

---

## Princípio Arquitetural Oficial

> _"O Kernel não pensa. O Kernel executa — com ordem, observabilidade e recuperação."_

---

## 1. Core Runtime Components (`KRN_CORE_*`)

| Component            | ID               | Responsibility                     |
| -------------------- | ---------------- | ---------------------------------- |
| Boot Process         | `KRN_BOOT_*`     | Ordered startup · config load      |
| Service Registry     | `KRN_SVC_REG_*`  | Register · resolve services        |
| Dependency Injection | `KRN_DI_*`       | Container · scopes · wiring        |
| Module Loader        | `KRN_MOD_LD_*`   | Dynamic module load · KRN07        |
| Configuration        | `KRN_CFG_*`      | Layered config · env · secrets ref |
| Event Bus            | `KRN_EVT_*`      | Pub/sub · domain events            |
| Message Queue        | `KRN_MQ_*`       | Async dispatch · KRN06             |
| State Management     | `KRN_STATE_*`    | Global runtime state · KRN05       |
| Execution Context    | `KRN_EXEC_CTX_*` | Per-request · per-session context  |
| Plugin Loading       | `KRN_PLUGIN_*`   | Delegate KRN10                     |

---

## 2. Boot Process

```
PreBoot → LoadConfig → InitDI → RegisterServices
    → LoadModules (KRN07) → InitEventBus → HealthProbe
    → Ready → AcceptWork
```

**KRN01R2:** Boot **must** fail-fast on critical service missing.

**KRN01R3:** Boot phases **logged** with timing.

---

## 3. Lifecycle · Thread Model · Async

| Phase        | States                                     |
| ------------ | ------------------------------------------ |
| Lifecycle    | `Init → Running → Draining → Stopped`      |
| Thread model | Worker pool · IO-bound async · CPU isolate |
| Async tasks  | Task queue via KRN06 · cancellation tokens |

**KRN01R4:** Graceful shutdown **must** drain queues ≤ configured timeout.

**KRN01R5:** Long-running task **must** register with execution context.

---

## 4. Observability · Health · Recovery

| Concern        | Mechanism                                 |
| -------------- | ----------------------------------------- |
| Logging        | Structured · correlation ID from KRN08    |
| Observability  | Metrics · traces — ENG10 aligned          |
| Health checks  | Liveness · readiness · dependency probes  |
| Error recovery | Retry policy · circuit breaker · escalate |

**KRN01R6:** Every service **must** expose health endpoint.

**KRN01R7:** Unrecoverable error → state Failed · audit · notify AUT01.

---

## 5. Mermaid

```mermaid
flowchart TB
    subgraph KRN01["KRN-01 Core Runtime"]
        BOOT[Boot Process]
        DI[Dependency Injection]
        REG[Service Registry]
        EVT[Event Bus]
        MQ[Message Queue]
        CTX[Execution Context]
    end
    subgraph Siblings["Kernel Siblings"]
        K02[KRN02 Agents]
        K03[KRN03 Workflow]
        K04[KRN04 Exec Graph]
        K05[KRN05 State Machine]
        K06[KRN06 Scheduler]
        K07[KRN07 Dependencies]
        K08[KRN08 Context]
        K09[KRN09 Capabilities]
        K10[KRN10 Plugins]
    end
    subgraph Domains["Cognitive Domains"]
        DOC[DOC]
        INT[INT]
        DES[DES]
        DEC[DEC]
        MEM[MEM]
        AUT[AUT]
    end
    BOOT --> DI --> REG
    REG --> K02 & K03 & K04 & K05 & K06 & K07 & K08 & K09 & K10
    EVT --> MQ
    CTX --> Domains
    KRN01 --> Domains
```

---

## 6. Rules — KRN01R1–KRN01R50

| Rule         | Statement                                               |
| ------------ | ------------------------------------------------------- |
| **KRN01R1**  | No INT · DES · DEC logic in kernel.                     |
| **KRN01R2**  | Boot fail-fast on critical missing.                     |
| **KRN01R3**  | Boot phases **logged** with timing.                     |
| **KRN01R4**  | Graceful shutdown drains queues.                        |
| **KRN01R5**  | Long tasks register execution context.                  |
| **KRN01R6**  | Services expose health endpoint.                        |
| **KRN01R7**  | Unrecoverable → Failed · audit.                         |
| **KRN01R8**  | DI container **single** root per process.               |
| **KRN01R9**  | Service registry **immutable** snapshot per boot.       |
| **KRN01R10** | Module load **via** KRN07 only.                         |
| **KRN01R11** | Plugin load **via** KRN10 only.                         |
| **KRN01R12** | Event bus **at-least-once** delivery default.           |
| **KRN01R13** | Message queue **persistent** when configured.           |
| **KRN01R14** | Config layers: default · env · override file.           |
| **KRN01R15** | Secrets **never** in config files — vault ref.          |
| **KRN01R16** | Correlation ID **mandatory** cross-service.             |
| **KRN01R17** | Thread pool size **configurable**.                      |
| **KRN01R18** | Async cancellation **propagate** to workers.            |
| **KRN01R19** | State changes **via** KRN05.                            |
| **KRN01R20** | Execution context **via** KRN08.                        |
| **KRN01R21** | Capability lookup **via** KRN09.                        |
| **KRN01R22** | Agent dispatch **via** KRN02.                           |
| **KRN01R23** | Workflow run **via** KRN03.                             |
| **KRN01R24** | Graph exec **via** KRN04.                               |
| **KRN01R25** | Task schedule **via** KRN06.                            |
| **KRN01R26** | KRN01 **subordinate** PAOS · DEV03.                     |
| **KRN01R27** | KRN01 **compatible** DOC · INT · DES · DEC · MEM · AUT. |
| **KRN01R28** | KRN01 **does not alter** DEV30R12.                      |
| **KRN01R29** | Kernel version **semver** in boot log.                  |
| **KRN01R30** | Hot reload **forbidden** production L4+.                |
| **KRN01R31** | Draining **reject** new work · finish in-flight.        |
| **KRN01R32** | Circuit breaker **per** external dependency.            |
| **KRN01R33** | Recovery max **3** auto retries default.                |
| **KRN01R34** | Human escalation after recovery exhaust.                |
| **KRN01R35** | Boot timeout **declare** default 120s.                  |
| **KRN01R36** | Service dependency graph **acyclic**.                   |
| **KRN01R37** | Event schema **versioned**.                             |
| **KRN01R38** | MQ dead letter **via** KRN06.                           |
| **KRN01R39** | Observability **ENG10** contract.                       |
| **KRN01R40** | Health aggregate **KRN01** root status.                 |
| **KRN01R41** | Multi-tenant isolation **context** KRN08.               |
| **KRN01R42** | Kernel **no LLM** calls direct.                         |
| **KRN01R43** | Kernel **no geometry** operations.                      |
| **KRN01R44** | Audit trail **permanent** boot/shutdown.                |
| **KRN01R45** | Deterministic boot **same config**.                     |
| **KRN01R46** | Export KRN_* **JSON** stable.                           |
| **KRN01R47** | CI validate service registry schema.                    |
| **KRN01R48** | Checklist components **100%** registered.               |
| **KRN01R49** | Sprint 2 **normative only** — no packages yet.          |
| **KRN01R50** | Retention permanent — kernel audit.                     |

---

## Integration Index

| Document                                                                              | Integration  |
| ------------------------------------------------------------------------------------- | ------------ |
| [Runtime Architecture](../development/RUNTIME_ARCHITECTURE.md)                        | Host — DEV03 |
| [Agent Orchestrator Kernel Architecture](AGENT_ORCHESTRATOR_KERNEL_ARCHITECTURE.md)   | KRN02        |
| [Workflow Kernel Architecture](WORKFLOW_KERNEL_ARCHITECTURE.md)                       | KRN03        |
| [Execution Graph Kernel Architecture](EXECUTION_GRAPH_KERNEL_ARCHITECTURE.md)         | KRN04        |
| [State Machine Kernel Architecture](STATE_MACHINE_KERNEL_ARCHITECTURE.md)             | KRN05        |
| [Task Scheduler Kernel Architecture](TASK_SCHEDULER_KERNEL_ARCHITECTURE.md)           | KRN06        |
| [Dependency Resolver Kernel Architecture](DEPENDENCY_RESOLVER_KERNEL_ARCHITECTURE.md) | KRN07        |
| [Context Kernel Architecture](CONTEXT_KERNEL_ARCHITECTURE.md)                         | KRN08        |
| [Capability Registry Kernel Architecture](CAPABILITY_REGISTRY_KERNEL_ARCHITECTURE.md) | KRN09        |
| [Plugin Manager Kernel Architecture](PLUGIN_MANAGER_KERNEL_ARCHITECTURE.md)           | KRN10        |
| [Governance](../GOVERNANCE.md)                                                        | #92          |

---

## Document History

| Version | Date       | Author                  | Changes                   |
| ------- | ---------- | ----------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Systems Architect | Initial — KRN01-PEAI-2026 |
