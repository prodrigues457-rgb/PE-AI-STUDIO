# Sprint 08 — Desktop Application

## SPR-08 — Aplicação Desktop

| Field            | Value                                                                      |
| ---------------- | -------------------------------------------------------------------------- |
| **Sprint ID**    | SPR08-PEAI-2026                                                            |
| **Version**      | 1.0                                                                        |
| **Status**       | **Execution — Desktop Sprint Authority**                                   |
| **Owner**        | Chief Product Architect · UI Lead                                          |
| **Issued under** | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #184 |
| **Prerequisite** | [Sprint 07 — Workflow Execution](SPRINT_07_WORKFLOW_EXECUTION.md) SPR07    |
| **Output**       | **Visual Platform Operation**                                              |

**Autoridade:** Implementa UI — Workspace · Project Explorer · Memory Explorer · Execution Monitor · Command Center.

---

## 1. Objective

User can **operate the platform visually** — all core engines accessible from desktop shell.

---

## 2. Implement

| Surface           | Function                |
| ----------------- | ----------------------- |
| Workspace         | Multi-panel layout      |
| Project Explorer  | MEM01 hierarchy browser |
| Memory Explorer   | MEM02–10 views          |
| Execution Monitor | AUT · KRN live state    |
| Command Center    | Human gates · approvals |

---

## 3. Acceptance Criteria

- [ ] User **operates platform visually**
- [ ] Project create · open · save
- [ ] Execution monitor shows live AUT state
- [ ] Human Review gates accessible

---

## 4. Mermaid

```mermaid
flowchart TB
    SPR07[SPR07 Workflow] --> SPR08[SPR-08 Desktop]
    subgraph UI["apps/desktop"]
        WS[Workspace]
        PE[Project Explorer]
        ME[Memory Explorer]
        EM[Execution Monitor]
        CC[Command Center]
    end
    SPR08 --> UI
```

---

## 5. Rules — SPR08R1–SPR08R50

| Rule            | Statement                                                              |
| --------------- | ---------------------------------------------------------------------- |
| **SPR08R1**     | UI **consumes SDK/API only** — no direct packages.                     |
| **SPR08R2–R50** | HIX · DEV29 · accessibility · telemetry · no domain logic in UI · etc. |

---

## Integration Index

| Document                                                                                                                          | Integration |
| --------------------------------------------------------------------------------------------------------------------------------- | ----------- |
| [Human Interaction Engine Implementation Architecture](../implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | IMP13       |
| [Governance](../GOVERNANCE.md)                                                                                                    | #130        |

---

## Document History

| Version | Date       | Author  | Changes                   |
| ------- | ---------- | ------- | ------------------------- |
| 1.0     | 2026-07-23 | UI Lead | Initial — SPR08-PEAI-2026 |
