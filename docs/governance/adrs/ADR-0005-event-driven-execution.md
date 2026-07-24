# ADR-0005: Event Driven Execution

| Field           | Value                                                                                            |
| --------------- | ------------------------------------------------------------------------------------------------ |
| **Document ID** | ADR0005-PEAI-2026                                                                                |
| **Status**      | **Accepted**                                                                                     |
| **Date**        | 2026-07-23                                                                                       |
| **Parent**      | [ADR-0001 Architecture Freeze v1.0](ADR-0001-architecture-freeze-v1.md)                          |
| **Related ADR** | [`adr/0013`](../../../adr/0013-event-driven-inter-engine-communication.md) — inter-engine events |

---

## Objective

The runtime adopts an **Event Driven Architecture**.

---

## Decision

- Modules **SHALL communicate through events**
- **Direct coupling is discouraged**
- Domain events · integration events · execution events distinguished per [`adr/0013`](../../../adr/0013-event-driven-inter-engine-communication.md)
- SPR01 delivers in-process event bus stub; full dispatch evolves per IMP02 · KRN04

---

## Consequences

- Clean Architecture layers preserved — events cross boundaries via ports
- AUT execution queue publishes completion events to MEM_HIST
- Synchronous calls **only** where latency-critical with documented exception ADR

---

## Mermaid

```mermaid
flowchart LR
    MOD_A[Module A] -->|event| BUS[Event Bus]
    BUS --> MOD_B[Module B]
    BUS --> MEM[MEM History]
    MOD_A -.->|discouraged| MOD_B
```

---

## Status

**Accepted**
