# Task Scheduler Kernel Architecture

## KRN-06 — Autoridade Máxima sobre Agendamento de Tarefas

| Field                | Value                                                                              |
| -------------------- | ---------------------------------------------------------------------------------- |
| **Document ID**      | KRN06-PEAI-2026                                                                    |
| **Version**          | 1.0                                                                                |
| **Status**           | **Active — Maximum Task Scheduler Authority**                                      |
| **Owner**            | Chief Systems Architect · Platform Engineering Lead                                |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #151         |
| **Parent authority** | [PE AI Core Runtime Architecture](PE_AI_CORE_RUNTIME_ARCHITECTURE.md) KRN01        |
| **Alignment**        | [Task Execution Architecture](../development/TASK_EXECUTION_ARCHITECTURE.md) DEV22 |
| **Last Reviewed**    | 2026-07-23                                                                         |
| **Nature**           | **Task scheduler kernel** — queues · workers · retry · DLQ                         |

**Autoridade:** Gerencia **filas e execução de tarefas** — priority queue · cron · delayed · async · workers · timeout · retry · dead letter · concurrency.

---

## 1. Queue Types (`KRN_TS_*`)

| Type           | ID            | Use                          |
| -------------- | ------------- | ---------------------------- |
| Priority Queue | `KRN_TS-PQ`   | Urgent · normal · background |
| Async Queue    | `KRN_TS-AQ`   | Fire-and-forget              |
| Delayed        | `KRN_TS-DEL`  | Schedule future              |
| Cron           | `KRN_TS-CRON` | Recurring                    |
| Dead Letter    | `KRN_TS-DLQ`  | Failed exhaust               |

**KRN06R1:** Priority **must** preserve FIFO within same tier.

**KRN06R2:** DLQ **mandatory** when retry exhausted.

---

## 2. Workers · Concurrency · Timeout

| Parameter       | Default                     |
| --------------- | --------------------------- |
| Worker pool     | Configurable per queue      |
| Concurrency max | Per queue · global cap      |
| Task timeout    | Per task type               |
| Retry           | Exponential backoff · max 3 |

---

## 3. Mermaid

```mermaid
flowchart LR
    ENQ[Enqueue] --> PQ[Priority Queue]
    PQ --> W[Workers]
    W -->|ok| DONE[Complete]
    W -->|fail| RET[Retry]
    RET -->|exhaust| DLQ[Dead Letter]
    CRON[Cron] --> ENQ
    DEL[Delayed] --> ENQ
```

---

## 4. Rules — KRN06R1–KRN06R50

| Rule         | Statement                                |
| ------------ | ---------------------------------------- |
| **KRN06R1**  | FIFO within priority tier.               |
| **KRN06R2**  | DLQ on retry exhaust.                    |
| **KRN06R3**  | Timeout **kill** worker task · log.      |
| **KRN06R4**  | Concurrency **respect** global cap.      |
| **KRN06R5**  | Cron **timezone** declare.               |
| **KRN06R6**  | Delayed **precision** ≥ 1s.              |
| **KRN06R7**  | Task id **unique** UUID.                 |
| **KRN06R8**  | Idempotency key **optional** dedupe.     |
| **KRN06R9**  | KRN04 **schedules** via KRN06.           |
| **KRN06R10** | KRN03 retry **via** KRN06.               |
| **KRN06R11** | Worker health **heartbeat**.             |
| **KRN06R12** | Queue depth **metric** export.           |
| **KRN06R13** | DLQ **Human Review** L3+ drain.          |
| **KRN06R14** | Priority override **Human L4+**.         |
| **KRN06R15** | Cancel **remove** pending only.          |
| **KRN06R16** | Running cancel **grace** then kill.      |
| **KRN06R17** | Backpressure **reject** when full.       |
| **KRN06R18** | Persistent queue **production** default. |
| **KRN06R19** | In-memory **dev only**.                  |
| **KRN06R20** | Audit **enqueue/dequeue**.               |
| **KRN06R21** | KRN06 **subordinate** KRN01.             |
| **KRN06R22** | Compatible DEV22 · KRN04.                |
| **KRN06R23** | No domain logic in scheduler.            |
| **KRN06R24** | Retry jitter **±20%**.                   |
| **KRN06R25** | Max queue size **declare**.              |
| **KRN06R26** | Poison message → DLQ immediate.          |
| **KRN06R27** | Batch dequeue **max 100**.               |
| **KRN06R28** | Fairness **across** tenants KRN08.       |
| **KRN06R29** | Promotional **fast** queue optional.     |
| **KRN06R30** | Event pavilion **time-box** queue.       |
| **KRN06R31** | Export KRN_TS JSON schema.               |
| **KRN06R32** | CI validate queue config.                |
| **KRN06R33** | Deterministic order same priority+time.  |
| **KRN06R34** | No DEV30R12 alter.                       |
| **KRN06R35** | Retention permanent audit.               |
| **KRN06R36** | Checklist queue types 100%.              |
| **KRN06R37** | Sprint 2 normative only.                 |
| **KRN06R38** | Correlation ID on task.                  |
| **KRN06R39** | State **via** KRN05.                     |
| **KRN06R40** | Context **via** KRN08 attach.            |
| **KRN06R41** | AUT handoff **task ref**.                |
| **KRN06R42** | LLM tasks **rate limit**.                |
| **KRN06R43** | Geometry tasks **isolate** pool.         |
| **KRN06R44** | Budget cap **DEC01 DT-07** flag.         |
| **KRN06R45** | Schedule cap **DEC01 DT-08** flag.       |
| **KRN06R46** | Multi-software **AUT15** queue tier.     |
| **KRN06R47** | Human pause **freeze** dequeue.          |
| **KRN06R48** | Resume **preserve** order.               |
| **KRN06R49** | Shutdown **drain** with timeout.         |
| **KRN06R50** | Retention permanent — scheduler audit.   |

---

## Integration Index

| Document                                                                      | Integration |
| ----------------------------------------------------------------------------- | ----------- |
| [Task Execution Architecture](../development/TASK_EXECUTION_ARCHITECTURE.md)  | DEV22       |
| [Execution Graph Kernel Architecture](EXECUTION_GRAPH_KERNEL_ARCHITECTURE.md) | KRN04       |
| [Governance](../GOVERNANCE.md)                                                | #97         |

---

## Document History

| Version | Date       | Author                  | Changes                   |
| ------- | ---------- | ----------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Systems Architect | Initial — KRN06-PEAI-2026 |
