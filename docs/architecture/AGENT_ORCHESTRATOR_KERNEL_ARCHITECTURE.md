# Agent Orchestrator Kernel Architecture

## KRN-02 — Autoridade Máxima sobre Orquestração de Agentes

| Field                | Value                                                                                                                                                                               |
| -------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**      | KRN02-PEAI-2026                                                                                                                                                                     |
| **Version**          | 1.0                                                                                                                                                                                 |
| **Status**           | **Active — Maximum Agent Orchestration Authority**                                                                                                                                  |
| **Owner**            | Chief Systems Architect · Chief Cognitive Architect                                                                                                                                 |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #147                                                                                                          |
| **Parent authority** | [PE AI Core Runtime Architecture](PE_AI_CORE_RUNTIME_ARCHITECTURE.md) KRN01                                                                                                         |
| **Alignment**        | [Agent Coordination Architecture](../development/AGENT_COORDINATION_ARCHITECTURE.md) DEV23 · [Capability Routing Architecture](CAPABILITY_ROUTING_ARCHITECTURE.md) DEC07 · AUT01–03 |
| **Last Reviewed**    | 2026-07-23                                                                                                                                                                          |
| **Nature**           | **Agent orchestrator kernel** — registry · scheduling · delegation — no domain knowledge                                                                                            |

**Autoridade:** Orquestra **todos os agentes** — registry · discovery · lifecycle · communication · scheduling · supervisor.

---

## Distinção inviolável

| Documento | Escopo                               |
| --------- | ------------------------------------ |
| **KRN02** | Kernel agent orchestration · runtime |
| DEV23     | Agent coordination spec              |
| DEC07     | Strategic routing intent             |
| AUT02/03  | Agent execution behavior             |

---

## 1. Components (`KRN_AGT_*`)

| Component       | Responsibility                     |
| --------------- | ---------------------------------- |
| Agent Registry  | Register · metadata · capabilities |
| Agent Discovery | Query by skill · objective         |
| Agent Lifecycle | Spawn · idle · busy · terminate    |
| Communication   | Message channels · KRN01 event bus |
| Scheduling      | Priority · parallel · sequential   |
| Delegation      | Sub-task assign · supervisor       |
| Policies        | Timeout · retry · fallback         |
| Health          | Heartbeat · stale detection        |

---

## 2. Execution Modes

| Mode       | ID            | Use                 |
| ---------- | ------------- | ------------------- |
| Sequential | `KRN_AGT-SEQ` | Ordered pipeline    |
| Parallel   | `KRN_AGT-PAR` | Independent tasks   |
| Supervisor | `KRN_AGT-SUP` | Monitor · intervene |

**KRN02R1:** Execution plan **must** declare mode before run.

**KRN02R2:** Agent timeout **must** trigger fallback or escalate.

---

## 3. Mermaid

```mermaid
flowchart TB
    PLAN[Execution Plan IMP07] --> KRN02[KRN-02 Orchestrator]
    DEC7[DEC07 Routing Intent] --> KRN02
    KRN02 --> REG[Agent Registry]
    KRN02 --> SCH[Scheduler]
    SCH --> AUT2[AUT-RH]
    SCH --> AUT3[AUT-GH]
    SCH --> IMP9[IMP09 Runtime Assign]
    KRN02 --> SUP[Supervisor]
```

---

## 4. Rules — KRN02R1–KRN02R50

| Rule             | Statement                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ---------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **KRN02R1**      | Execution plan declares mode.                                                                                                                                                                                                                                                                                                                                                                                                                             |
| **KRN02R2**      | Timeout → fallback or escalate.                                                                                                                                                                                                                                                                                                                                                                                                                           |
| **KRN02R3**      | Agent **must** register before dispatch.                                                                                                                                                                                                                                                                                                                                                                                                                  |
| **KRN02R4**      | Discovery **via** KRN09 capability metadata.                                                                                                                                                                                                                                                                                                                                                                                                              |
| **KRN02R5**      | Priority queue **default** FIFO within tier.                                                                                                                                                                                                                                                                                                                                                                                                              |
| **KRN02R6**      | Delegation **max depth 5**.                                                                                                                                                                                                                                                                                                                                                                                                                               |
| **KRN02R7**      | Supervisor **mandatory** L4+ autonomous runs.                                                                                                                                                                                                                                                                                                                                                                                                             |
| **KRN02R8**      | Heartbeat interval **configurable** default 30s.                                                                                                                                                                                                                                                                                                                                                                                                          |
| **KRN02R9**      | Stale agent **remove** from pool.                                                                                                                                                                                                                                                                                                                                                                                                                         |
| **KRN02R10**     | Retry max **3** per task default.                                                                                                                                                                                                                                                                                                                                                                                                                         |
| **KRN02R11**     | Fallback chain **from** DEC07.                                                                                                                                                                                                                                                                                                                                                                                                                            |
| **KRN02R12**     | Parallel **max workers** configurable.                                                                                                                                                                                                                                                                                                                                                                                                                    |
| **KRN02R13**     | Sequential **block** on failure unless policy skip.                                                                                                                                                                                                                                                                                                                                                                                                       |
| **KRN02R14**     | Agent policies **versioned**.                                                                                                                                                                                                                                                                                                                                                                                                                             |
| **KRN02R15**     | Communication **via** KRN01 event bus.                                                                                                                                                                                                                                                                                                                                                                                                                    |
| **KRN02R16**     | Context **via** KRN08 per agent.                                                                                                                                                                                                                                                                                                                                                                                                                          |
| **KRN02R17**     | KRN02 **no architectural decisions**.                                                                                                                                                                                                                                                                                                                                                                                                                     |
| **KRN02R18**     | KRN02 **subordinate** KRN01.                                                                                                                                                                                                                                                                                                                                                                                                                              |
| **KRN02R19**     | KRN02 **compatible** AUT · DEC07 · DEV23.                                                                                                                                                                                                                                                                                                                                                                                                                 |
| **KRN02R20**     | Audit trail **per** dispatch.                                                                                                                                                                                                                                                                                                                                                                                                                             |
| **KRN02R21–R50** | Reserved — full registry in CI schema · retention permanent · no DEV30R12 alter · deterministic dispatch same inputs · export KRN_AGT JSON · health per agent · cancel propagate · pause/resume support · dead agent cleanup · policy Human Review L5 · promotional fast-path logged · event pavilion time-box · multi-tenant isolate · LLM agent **via** AUT14 only · geometry agent **AUT02/03** only · checklists 100% · normative Sprint 2 spec only. |

---

## Integration Index

| Document                                                                              | Integration       |
| ------------------------------------------------------------------------------------- | ----------------- |
| [PE AI Core Runtime Architecture](PE_AI_CORE_RUNTIME_ARCHITECTURE.md)                 | Parent — KRN01    |
| [Capability Registry Kernel Architecture](CAPABILITY_REGISTRY_KERNEL_ARCHITECTURE.md) | Discovery — KRN09 |
| [Governance](../GOVERNANCE.md)                                                        | #93               |

---

## Document History

| Version | Date       | Author                  | Changes                   |
| ------- | ---------- | ----------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Systems Architect | Initial — KRN02-PEAI-2026 |
