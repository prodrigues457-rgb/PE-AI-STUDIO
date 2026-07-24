# Client Memory Engine Architecture

## MEM-03 — Autoridade Máxima sobre Memória do Cliente

| Field                | Value                                                                             |
| -------------------- | --------------------------------------------------------------------------------- |
| **Document ID**      | MEM03-PEAI-2026                                                                   |
| **Version**          | 1.0                                                                               |
| **Status**           | **Active — Maximum Client Memory Authority**                                      |
| **Owner**            | Chief AI Architect · Chief Product Architect                                      |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #158        |
| **Parent authority** | [Project Memory Architecture](PROJECT_MEMORY_ARCHITECTURE.md) MEM01               |
| **Alignment**        | [Briefing Intelligence Architecture](BRIEFING_INTELLIGENCE_ARCHITECTURE.md) DOC01 |
| **Last Reviewed**    | 2026-07-23                                                                        |
| **Nature**           | **Client memory engine** — profile · brand · feedback · decisions                 |

**Autoridade:** Toda informação do **cliente** permanece organizada — profile · preferences · identity · visual language · brand · history · meetings · feedback · approvals · restrictions · decision history.

---

## 1. Client Record Model (`MEM_CLI_*`)

| Block            | Content                                   |
| ---------------- | ----------------------------------------- |
| Profile          | `MEM_CLI-PROF` — org · contacts           |
| Preferences      | `MEM_CLI-PREF` — design · comms           |
| Identity         | `MEM_CLI-ID` — legal · roles              |
| Visual Language  | `MEM_CLI-VIS` — palette · typography refs |
| Brand            | `MEM_CLI-BRD` — guidelines refs           |
| History          | `MEM_CLI-HIST` — engagement timeline      |
| Meetings         | `MEM_CLI-MTG` — notes · actions           |
| Feedback         | `MEM_CLI-FBK` — structured feedback       |
| Approvals        | `MEM_CLI-APR` — signed approvals          |
| Restrictions     | `MEM_CLI-REST` — hard constraints         |
| Decision History | `MEM_CLI-DEC` — DEC · client decisions    |

**MEM03R1:** Client memory **scoped** MEM-L01 Cliente — never leak cross-client.

**MEM03R2:** Brand assets **ref** — not binary store in MEM03.

---

## 2. Mermaid

```mermaid
flowchart TB
    DOC01[DOC01 Briefing] --> MEM03[MEM-03 Client Memory]
    DEC[DEC Decisions] --> MEM03
    MEM03 --> MEM01[MEM01 L01 Cliente]
    MEM03 --> MEM04[MEM04 Design History]
```

---

## 3. Rules — MEM03R1–MEM03R50

| Rule             | Statement                                                                                                                                                                                                                                                        |
| ---------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **MEM03R1**      | Scope **L01** — no cross-client.                                                                                                                                                                                                                                 |
| **MEM03R2**      | Brand **ref** only.                                                                                                                                                                                                                                              |
| **MEM03R3**      | PII **encrypt** at rest policy.                                                                                                                                                                                                                                  |
| **MEM03R4**      | Approvals **immutable** post-sign.                                                                                                                                                                                                                               |
| **MEM03R5**      | Restrictions **P0** for DEC04 feed.                                                                                                                                                                                                                              |
| **MEM03R6**      | Feedback **link** MEM04 versions.                                                                                                                                                                                                                                |
| **MEM03R7**      | Meetings **append-only** notes.                                                                                                                                                                                                                                  |
| **MEM03R8**      | Decision history **DEC06** ref.                                                                                                                                                                                                                                  |
| **MEM03R9**      | DOC01 **seed** client blocks.                                                                                                                                                                                                                                    |
| **MEM03R10**     | MEM03 **subordinate** MEM01.                                                                                                                                                                                                                                     |
| **MEM03R11–R50** | ACL role-based · export redact · audit permanent · retention client contract · GDPR delete L5 · compatible DOC DEC · no DEV30R12 alter · CI schema · checklists 100% · multi-org L02 · visual language version · preference conflict log · human override · etc. |

---

## Integration Index

| Document                                                                    | Integration |
| --------------------------------------------------------------------------- | ----------- |
| [Project Memory Architecture](PROJECT_MEMORY_ARCHITECTURE.md)               | MEM01       |
| [Briefing Intelligence Architecture](BRIEFING_INTELLIGENCE_ARCHITECTURE.md) | DOC01       |
| [Governance](../GOVERNANCE.md)                                              | #104        |

---

## Document History

| Version | Date       | Author             | Changes                   |
| ------- | ---------- | ------------------ | ------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial — MEM03-PEAI-2026 |
