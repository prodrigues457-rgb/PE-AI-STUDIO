# Execution Graph Kernel Architecture

## KRN-04 — Autoridade Máxima sobre Motor de Grafos de Execução

| Field                | Value                                                                                                                                                       |
| -------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**      | KRN04-PEAI-2026                                                                                                                                             |
| **Version**          | 1.0                                                                                                                                                         |
| **Status**           | **Active — Maximum Execution Graph Authority**                                                                                                              |
| **Owner**            | Chief Systems Architect                                                                                                                                     |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #149                                                                                  |
| **Parent authority** | [PE AI Core Runtime Architecture](PE_AI_CORE_RUNTIME_ARCHITECTURE.md) KRN01                                                                                 |
| **Alignment**        | [Planning Architecture](../development/PLANNING_ARCHITECTURE.md) DEV21 · [Task Execution Architecture](../development/TASK_EXECUTION_ARCHITECTURE.md) DEV22 |
| **Last Reviewed**    | 2026-07-23                                                                                                                                                  |
| **Nature**           | **Execution graph engine** — DAG · critical path · node states                                                                                              |

**Autoridade:** Representa **toda execução como grafo** — DAG · dependency order · critical path · context flow · cancellation · recovery.

---

## 1. Graph Model (`KRN_EG_*`)

| Construct       | Description                                 |
| --------------- | ------------------------------------------- |
| DAG             | Directed acyclic execution graph            |
| Dependency edge | Hard · soft                                 |
| Execution order | Topological sort                            |
| Critical path   | Longest path · slack                        |
| Node state      | Pending · Running · Done · Failed · Skipped |
| Context flow    | Input/output payload per edge               |

**KRN04R1:** Graph **must** be DAG — cycle detection mandatory.

**KRN04R2:** Critical path **computed** at plan publish.

---

## 2. Cancellation · Recovery

```
Cancel signal → Mark pending cancelled → Stop running (grace)
    → Recovery: resume from checkpoint · replay failed node
```

**KRN04R3:** Cancellation **propagate** downstream pending nodes.

**KRN04R4:** Recovery **idempotent** nodes only without Human Review.

---

## 3. Mermaid

```mermaid
flowchart TB
    PLAN[DEV21 Execution Graph] --> K04[KRN-04 Engine]
    K04 --> TOPO[Topological Order]
    K04 --> CP[Critical Path]
    TOPO --> RUN[Run Nodes]
    RUN --> K05[KRN05 States]
    RUN --> K08[KRN08 Context Flow]
```

---

## 4. Rules — KRN04R1–KRN04R50

| Rule             | Statement                                                                                                                                                                                                                                                                                                         |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **KRN04R1**      | DAG only — cycle block.                                                                                                                                                                                                                                                                                           |
| **KRN04R2**      | Critical path at publish.                                                                                                                                                                                                                                                                                         |
| **KRN04R3**      | Cancel propagate pending.                                                                                                                                                                                                                                                                                         |
| **KRN04R4**      | Idempotent recovery default.                                                                                                                                                                                                                                                                                      |
| **KRN04R5**      | Node state **via** KRN05.                                                                                                                                                                                                                                                                                         |
| **KRN04R6**      | Context **via** KRN08.                                                                                                                                                                                                                                                                                            |
| **KRN04R7**      | Schedule **via** KRN06.                                                                                                                                                                                                                                                                                           |
| **KRN04R8**      | Agent dispatch **via** KRN02.                                                                                                                                                                                                                                                                                     |
| **KRN04R9**      | Max nodes **1000** default.                                                                                                                                                                                                                                                                                       |
| **KRN04R10**     | DEV22 **operational** layer on KRN04.                                                                                                                                                                                                                                                                             |
| **KRN04R11–R50** | Soft deps penalize not block · hard dep block · parallel ready set · audit per transition · export JSON · retention permanent · compatible DEV21 DEV22 · no domain logic · Human Review non-idempotent replay · timeout per node · slack alert · deterministic order · checklists 100% · no DEV30R12 alter · etc. |

---

## Integration Index

| Document                                                                     | Integration |
| ---------------------------------------------------------------------------- | ----------- |
| [Planning Architecture](../development/PLANNING_ARCHITECTURE.md)             | DEV21       |
| [Task Execution Architecture](../development/TASK_EXECUTION_ARCHITECTURE.md) | DEV22       |
| [Governance](../GOVERNANCE.md)                                               | #95         |

---

## Document History

| Version | Date       | Author                  | Changes                   |
| ------- | ---------- | ----------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Systems Architect | Initial — KRN04-PEAI-2026 |
