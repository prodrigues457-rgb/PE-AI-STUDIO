# Workflow Kernel Architecture

## KRN-03 — Autoridade Máxima sobre Motor de Workflows (Kernel)

| Field                | Value                                                                                                                                                                                          |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**      | KRN03-PEAI-2026                                                                                                                                                                                |
| **Version**          | 1.0                                                                                                                                                                                            |
| **Status**           | **Active — Maximum Workflow Kernel Authority**                                                                                                                                                 |
| **Owner**            | Chief Systems Architect · Chief Software Architect                                                                                                                                             |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #148                                                                                                                     |
| **Parent authority** | [PE AI Core Runtime Architecture](PE_AI_CORE_RUNTIME_ARCHITECTURE.md) KRN01                                                                                                                    |
| **Alignment**        | [Workflow Architecture](../development/WORKFLOW_ARCHITECTURE.md) DEV26 · [Workflow Engine Implementation Architecture](../implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP06 |
| **Last Reviewed**    | 2026-07-23                                                                                                                                                                                     |
| **Nature**           | **Workflow engine kernel** — graph execution substrate — not process design                                                                                                                    |

**Autoridade:** Formaliza o **motor de workflows** no kernel — graph · nodes · edges · triggers · retry · rollback.

---

## Distinção inviolável

| Documento | Escopo                                  |
| --------- | --------------------------------------- |
| **KRN03** | Kernel workflow **execution** engine    |
| DEV26     | Workflow **process** orchestration spec |
| IMP06     | Workflow engine implementation          |

---

## 1. Workflow Graph (`KRN_WF_*`)

| Element   | Schema                      |
| --------- | --------------------------- |
| Graph     | `KRN_WF_GRAPH_*`            |
| Node      | Task · gate · fork · join   |
| Edge      | Unconditional · conditional |
| Condition | Expression · event trigger  |
| Trigger   | Manual · event · cron       |
| Subflow   | Nested workflow ref         |

---

## 2. Execution · State · Recovery

```
Trigger → Validate graph → Init state (KRN05)
    → Execute nodes (KRN04) → Checkpoint
    → On fail: Retry | Rollback | Failed
    → Completed → audit
```

**KRN03R1:** Workflow graph **must** validate acyclic unless loop declared.

**KRN03R2:** Rollback **must** define compensating actions per node.

**KRN03R3:** Transaction boundary **per** node default.

---

## 3. Mermaid

```mermaid
flowchart LR
    TRG[Trigger] --> VAL[Validate]
    VAL --> K03[KRN-03 Engine]
    K03 --> K04[KRN04 Exec Graph]
    K03 --> K05[KRN05 State]
    K04 --> NODE[Nodes]
    NODE -->|fail| RET[Retry/Rollback]
```

---

## 4. Rules — KRN03R1–KRN03R50

| Rule             | Statement                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **KRN03R1**      | Graph validate — loops explicit.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **KRN03R2**      | Rollback compensations defined.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **KRN03R3**      | Transaction per node default.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| **KRN03R4**      | Events **via** KRN01 bus.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| **KRN03R5**      | Retry policy **via** KRN06.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| **KRN03R6**      | State **via** KRN05.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| **KRN03R7**      | Dependencies **via** KRN04.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| **KRN03R8**      | Subflow **max depth 8**.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| **KRN03R9**      | Validation before run mandatory.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **KRN03R10**     | DEV26 **process** maps to KRN03 **execution**.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| **KRN03R11–R50** | Immutable published graph · version semver · audit permanent · compatible DEV26 IMP06 · no INT logic · cancel propagate · pause checkpoint · Human gate nodes L4+ · timeout per node · dead letter on exhaust · export JSON · CI schema · checklists 100% · retention permanent · no DEV30R12 alter · deterministic same graph+input · correlation KRN08 · multi-tenant isolate · promotional temp scope · event time-box · parallel fork join sync · condition evidence log · rollback audit · max nodes 500 · max edges 2000 · etc. |

---

## Integration Index

| Document                                                                      | Integration          |
| ----------------------------------------------------------------------------- | -------------------- |
| [Workflow Architecture](../development/WORKFLOW_ARCHITECTURE.md)              | Process spec — DEV26 |
| [Execution Graph Kernel Architecture](EXECUTION_GRAPH_KERNEL_ARCHITECTURE.md) | KRN04                |
| [State Machine Kernel Architecture](STATE_MACHINE_KERNEL_ARCHITECTURE.md)     | KRN05                |
| [Governance](../GOVERNANCE.md)                                                | #94                  |

---

## Document History

| Version | Date       | Author                  | Changes                   |
| ------- | ---------- | ----------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Systems Architect | Initial — KRN03-PEAI-2026 |
