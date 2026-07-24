# Capability Registry Kernel Architecture

## KRN-09 — Autoridade Máxima sobre Registo de Capacidades

| Field                | Value                                                                                       |
| -------------------- | ------------------------------------------------------------------------------------------- |
| **Document ID**      | KRN09-PEAI-2026                                                                             |
| **Version**          | 1.0                                                                                         |
| **Status**           | **Active — Maximum Capability Registry Authority**                                          |
| **Owner**            | Chief Systems Architect · Platform Engineering Lead                                         |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #154                  |
| **Parent authority** | [PE AI Core Runtime Architecture](PE_AI_CORE_RUNTIME_ARCHITECTURE.md) KRN01                 |
| **Alignment**        | [Capability Routing Architecture](CAPABILITY_ROUTING_ARCHITECTURE.md) DEC07 · DEV24 · KRN02 |
| **Last Reviewed**    | 2026-07-23                                                                                  |
| **Nature**           | **Capability registry kernel** — discovery · metadata · routing infra                       |

**Autoridade:** Registra **todas as capacidades** — discovery · versioning · metadata · compatibility · permissions · routing · validation.

---

## Distinção inviolável

| Documento | Escopo                         |
| --------- | ------------------------------ |
| **KRN09** | Registry **infrastructure**    |
| DEC07     | Routing **policy** · selection |
| DEV24     | Tool invocation spec           |

---

## 1. Capability Record (`KRN_CAP_*`)

| Field         | Description             |
| ------------- | ----------------------- |
| id            | Stable capability id    |
| version       | Semver                  |
| metadata      | Skills · tags · cost    |
| compatibility | Platform · deps         |
| permissions   | Required scopes         |
| routing hints | Agent · tool · software |
| health        | Last probe status       |

**KRN09R1:** Unregistered capability **forbidden** in production routing.

**KRN09R2:** Registry snapshot **immutable** per routing session — aligns DEC07R2.

---

## 2. Mermaid

```mermaid
flowchart LR
    REG[Register] --> K09[KRN-09 Registry]
    K09 --> DISC[Discovery]
    DISC --> K02[KRN02 Agents]
    DISC --> DEC7[DEC07 Routing]
    DEC7 --> VAL[Validation]
    K09 --> META[Metadata]
```

---

## 3. Rules — KRN09R1–KRN09R50

| Rule             | Statement                                                                                                                                                                                                                                                       |
| ---------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **KRN09R1**      | Unregistered **forbidden** prod routing.                                                                                                                                                                                                                        |
| **KRN09R2**      | Snapshot immutable per session.                                                                                                                                                                                                                                 |
| **KRN09R3**      | Version **semver** mandatory.                                                                                                                                                                                                                                   |
| **KRN09R4**      | Metadata **schema** validated.                                                                                                                                                                                                                                  |
| **KRN09R5**      | Permissions **check** before route.                                                                                                                                                                                                                             |
| **KRN09R6**      | Discovery **index** by skill tag.                                                                                                                                                                                                                               |
| **KRN09R7**      | Health probe **periodic**.                                                                                                                                                                                                                                      |
| **KRN09R8**      | Stale capability **flag** offline.                                                                                                                                                                                                                              |
| **KRN09R9**      | DEC07 **consumes** KRN09.                                                                                                                                                                                                                                       |
| **KRN09R10**     | KRN02 **consumes** KRN09.                                                                                                                                                                                                                                       |
| **KRN09R11**     | AUT02/03 **register** on boot.                                                                                                                                                                                                                                  |
| **KRN09R12**     | DEV24 tools **register** via IMP10.                                                                                                                                                                                                                             |
| **KRN09R13**     | Export KRN_CAP JSON.                                                                                                                                                                                                                                            |
| **KRN09R14**     | Audit register/deregister.                                                                                                                                                                                                                                      |
| **KRN09R15**     | KRN09 **subordinate** KRN01.                                                                                                                                                                                                                                    |
| **KRN09R16–R50** | Max capabilities 10000 · deprecate not delete · migration map · compatible DEC07 · no domain logic · CI schema · checklists 100% · retention permanent · no DEV30R12 alter · high-risk L4+ gate · multi-tenant namespace · plugin capabilities via KRN10 · etc. |

---

## Integration Index

| Document                                                                            | Integration |
| ----------------------------------------------------------------------------------- | ----------- |
| [Capability Routing Architecture](CAPABILITY_ROUTING_ARCHITECTURE.md)               | DEC07       |
| [Agent Orchestrator Kernel Architecture](AGENT_ORCHESTRATOR_KERNEL_ARCHITECTURE.md) | KRN02       |
| [Governance](../GOVERNANCE.md)                                                      | #100        |

---

## Document History

| Version | Date       | Author                  | Changes                   |
| ------- | ---------- | ----------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Systems Architect | Initial — KRN09-PEAI-2026 |
