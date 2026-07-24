# Version Graph Engine Architecture

## MEM-06 — Autoridade Máxima sobre Grafo de Versões

| Field                | Value                                                                             |
| -------------------- | --------------------------------------------------------------------------------- |
| **Document ID**      | MEM06-PEAI-2026                                                                   |
| **Version**          | 1.0                                                                               |
| **Status**           | **Active — Maximum Version Graph Authority**                                      |
| **Owner**            | Chief Software Architect · Chief AI Architect                                     |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #161        |
| **Parent authority** | [Project Memory Architecture](PROJECT_MEMORY_ARCHITECTURE.md) MEM01               |
| **Alignment**        | [Design History Engine Architecture](DESIGN_HISTORY_ENGINE_ARCHITECTURE.md) MEM04 |
| **Last Reviewed**    | 2026-07-23                                                                        |
| **Nature**           | **Version graph engine** — commit · project · document graphs · merge             |

**Autoridade:** Representa **toda evolução como grafo** — commit graph · project graph · document graph · dependencies · branches · merge · conflict resolution · timeline.

---

## 1. Graph Types (`MEM_VG_*`)

| Graph      | Nodes        | Edges             |
| ---------- | ------------ | ----------------- |
| Commit     | `MEM_VG-CMT` | parent · merge    |
| Project    | `MEM_VG-PRJ` | MEM01 objects     |
| Document   | `MEM_VG-DOC` | MEM-L07 versions  |
| Dependency | `MEM_VG-DEP` | requires · blocks |

**MEM06R1:** Merge **must** detect conflicts before commit.

**MEM06R2:** Timeline **derived** from graph topological order.

---

## 2. Mermaid

```mermaid
flowchart TB
    MEM04[MEM04 History] --> MEM06[MEM-06 Version Graph]
    MEM01[MEM01 Objects] --> MEM06
    MEM06 --> MERGE{Merge}
    MERGE -->|conflict| RES[Resolution]
    MERGE -->|ok| TL[Timeline]
```

---

## 3. Rules — MEM06R1–MEM06R50

| Rule             | Statement                                                                                                                                                     |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **MEM06R1**      | Merge **conflict detect** pre-commit.                                                                                                                         |
| **MEM06R2**      | Timeline **topological**.                                                                                                                                     |
| **MEM06R3**      | Branch head **single** per branch id.                                                                                                                         |
| **MEM06R4**      | Conflict **Human Review** L4+ default.                                                                                                                        |
| **MEM06R5**      | Document graph **per** MEM-L07.                                                                                                                               |
| **MEM06R6**      | Project graph **unifies** subgraphs.                                                                                                                          |
| **MEM06R7**      | Dependency **acyclic** hard.                                                                                                                                  |
| **MEM06R8**      | Rollback **graph pointer** move.                                                                                                                              |
| **MEM06R9**      | Export **DOT** optional.                                                                                                                                      |
| **MEM06R10**     | MEM06 **subordinate** MEM01.                                                                                                                                  |
| **MEM06R11–R50** | Compatible MEM04 · audit permanent · export JSON · CI schema · checklists 100% · no DEV30R12 alter · max nodes declare · merge audit · three-way merge · etc. |

---

## Integration Index

| Document                                                                    | Integration |
| --------------------------------------------------------------------------- | ----------- |
| [Design History Engine Architecture](DESIGN_HISTORY_ENGINE_ARCHITECTURE.md) | MEM04       |
| [Governance](../GOVERNANCE.md)                                              | #107        |

---

## Document History

| Version | Date       | Author                   | Changes                   |
| ------- | ---------- | ------------------------ | ------------------------- |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial — MEM06-PEAI-2026 |
