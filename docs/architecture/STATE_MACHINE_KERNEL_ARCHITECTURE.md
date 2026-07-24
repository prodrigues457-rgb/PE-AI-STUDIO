# State Machine Kernel Architecture

## KRN-05 — Autoridade Máxima sobre Motor de Máquinas de Estado

| Field                | Value                                                                                  |
| -------------------- | -------------------------------------------------------------------------------------- |
| **Document ID**      | KRN05-PEAI-2026                                                                        |
| **Version**          | 1.0                                                                                    |
| **Status**           | **Active — Maximum State Machine Authority**                                           |
| **Owner**            | Chief Systems Architect                                                                |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #150             |
| **Parent authority** | [PE AI Core Runtime Architecture](PE_AI_CORE_RUNTIME_ARCHITECTURE.md) KRN01            |
| **Alignment**        | [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) AUT01 · PAOS |
| **Last Reviewed**    | 2026-07-23                                                                             |
| **Nature**           | **State machine engine** — formal states · transitions · recovery                      |

**Autoridade:** **Todo processo deverá possuir estados formais** — Idle · Ready · Running · Waiting · Completed · Failed · Cancelled · Retry · Paused.

---

## 1. Minimum States (`KRN_SM_*`)

| State     | ID          | Description               |
| --------- | ----------- | ------------------------- |
| Idle      | `SM-IDLE`   | Not started               |
| Ready     | `SM-READY`  | Queued · dependencies met |
| Running   | `SM-RUN`    | Active execution          |
| Waiting   | `SM-WAIT`   | Blocked on external       |
| Completed | `SM-DONE`   | Success terminal          |
| Failed    | `SM-FAIL`   | Error terminal            |
| Cancelled | `SM-CANCEL` | User/system cancel        |
| Retry     | `SM-RETRY`  | Re-attempt scheduled      |
| Paused    | `SM-PAUSE`  | Human hold                |

---

## 2. Transitions · Events · Timeouts

```
Event + guard → Transition → Action → New state
Timeout → Recovery path | Failed | Retry
```

**KRN05R1:** Invalid transition **forbidden** — log · reject.

**KRN05R2:** Terminal states **no** outbound except audit.

**KRN05R3:** Timeout **must** declare per Waiting state.

---

## 3. Mermaid

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Ready: enqueue
    Ready --> Running: start
    Running --> Waiting: block
    Waiting --> Running: resume
    Running --> Completed: success
    Running --> Failed: error
    Running --> Paused: pause
    Paused --> Running: resume
    Failed --> Retry: policy
    Retry --> Ready: requeue
    Running --> Cancelled: cancel
    Completed --> [*]
    Failed --> [*]
    Cancelled --> [*]
```

---

## 4. Rules — KRN05R1–KRN05R50

| Rule             | Statement                                                                                                                                                                                                              |
| ---------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **KRN05R1**      | Invalid transition reject.                                                                                                                                                                                             |
| **KRN05R2**      | Terminal no outbound.                                                                                                                                                                                                  |
| **KRN05R3**      | Waiting timeout declare.                                                                                                                                                                                               |
| **KRN05R4**      | State change **logged** immutable.                                                                                                                                                                                     |
| **KRN05R5**      | AUT01 AESM **maps** to KRN05.                                                                                                                                                                                          |
| **KRN05R6**      | KRN03/KRN04 **use** KRN05.                                                                                                                                                                                             |
| **KRN05R7**      | Recovery from Failed **policy**.                                                                                                                                                                                       |
| **KRN05R8**      | Retry max **declare**.                                                                                                                                                                                                 |
| **KRN05R9**      | Paused **Human** or policy.                                                                                                                                                                                            |
| **KRN05R10**     | Export state schema JSON.                                                                                                                                                                                              |
| **KRN05R11–R50** | Concurrent state machines isolate · correlation KRN08 · audit permanent · compatible AUT01 · no skip Ready · cancel from Running/Paused/Waiting · Completed immutable · Failed reason mandatory · Retry backoff · etc. |

---

## Integration Index

| Document                                                                  | Integration |
| ------------------------------------------------------------------------- | ----------- |
| [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) | AUT01       |
| [Governance](../GOVERNANCE.md)                                            | #96         |

---

## Document History

| Version | Date       | Author                  | Changes                   |
| ------- | ---------- | ----------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Systems Architect | Initial — KRN05-PEAI-2026 |
