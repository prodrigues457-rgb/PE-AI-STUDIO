# Knowledge Memory Engine Architecture

## MEM-02 — Autoridade Máxima sobre Memória de Conhecimento

| Field                | Value                                                                             |
| -------------------- | --------------------------------------------------------------------------------- |
| **Document ID**      | MEM02-PEAI-2026                                                                   |
| **Version**          | 1.0                                                                               |
| **Status**           | **Active — Maximum Knowledge Memory Authority**                                   |
| **Owner**            | Chief AI Architect · Domain Intelligence Lead                                     |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #157        |
| **Parent authority** | [Project Memory Architecture](PROJECT_MEMORY_ARCHITECTURE.md) MEM01               |
| **Alignment**        | [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md) KGA · INT01–INT05 |
| **Last Reviewed**    | 2026-07-23                                                                        |
| **Nature**           | **Knowledge memory engine** — domain facts · versioning · semantic relations      |

**Autoridade:** Formaliza **memória de conhecimento** — architectural · norms · systems · materials · GIS · solar · climate · events · BIM · procedural.

---

## 1. Knowledge Domains (`MEM_KNOW_*`)

| Domain                  | Source INT | MEM02 store              |
| ----------------------- | ---------- | ------------------------ |
| Architectural Knowledge | INT01      | Criteria · typology refs |
| Norms                   | INT05      | REG refs · not full text |
| Construction Systems    | INT01      | System catalog           |
| Materials               | INT01      | Material specs           |
| Furniture               | INT01      | FF&E refs                |
| GIS · Solar · Climate   | INT02–04   | Study refs               |
| Events · BIM            | Program    | Event · model refs       |
| Procedural Knowledge    | DES02      | Process refs             |
| Learning Sources        | DOC · RA   | Provenance               |

**MEM02R1:** INT **owns** knowledge — MEM02 **stores project-bound refs**.

**MEM02R2:** Knowledge versioning **semver** per record.

---

## 2. Semantic Relationships · Versioning

| Construct        | Schema       |
| ---------------- | ------------ |
| Knowledge record | `MEM_KREC_*` |
| Version chain    | `MEM_KVER_*` |
| Semantic rel     | `MEM_KREL_*` |
| Learning source  | `MEM_KSRC_*` |

---

## 3. Mermaid

```mermaid
flowchart TB
    INT[INT01–05] --> MEM02[MEM-02 Knowledge Memory]
    KGA[Knowledge Graph KGA] --> MEM02
    MEM02 --> MEM01[MEM01 Project Graph]
    MEM02 --> MEM05[MEM05 Search]
    MEM02 --> MEM07[MEM07 Embeddings]
```

---

## 4. Rules — MEM02R1–MEM02R50

| Rule             | Statement                                                                                                                                                                                                                                                                                                                                         |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **MEM02R1**      | INT owns knowledge — MEM02 refs only.                                                                                                                                                                                                                                                                                                             |
| **MEM02R2**      | Version **semver** mandatory.                                                                                                                                                                                                                                                                                                                     |
| **MEM02R3**      | Provenance **MEM_KSRC** mandatory.                                                                                                                                                                                                                                                                                                                |
| **MEM02R4**      | No duplicate KGA node — link MEM_SLINK.                                                                                                                                                                                                                                                                                                           |
| **MEM02R5**      | Norm text **INT05** — not MEM02 body.                                                                                                                                                                                                                                                                                                             |
| **MEM02R6**      | BIM **ref** not full model in MEM02.                                                                                                                                                                                                                                                                                                              |
| **MEM02R7**      | Procedural **DES02** graph ref.                                                                                                                                                                                                                                                                                                                   |
| **MEM02R8**      | Learning **confidence** score 0–1.                                                                                                                                                                                                                                                                                                                |
| **MEM02R9**      | Deprecate **map** successor MEM_KVER.                                                                                                                                                                                                                                                                                                             |
| **MEM02R10**     | MEM02 **subordinate** MEM01 hierarchy.                                                                                                                                                                                                                                                                                                            |
| **MEM02R11–R50** | Compatible INT · KGA · MEM05–08 · audit permanent · export JSON · CI schema · checklists 100% · no DEV30R12 alter · retention MA aligned · multi-tenant L03 · human confirm L4+ canonical · LLM provisional · promotional scope · event time-box · semantic rel acyclic · max records declare · deterministic read · tombstone soft delete · etc. |

---

## Integration Index

| Document                                                      | Integration |
| ------------------------------------------------------------- | ----------- |
| [Project Memory Architecture](PROJECT_MEMORY_ARCHITECTURE.md) | MEM01       |
| [Governance](../GOVERNANCE.md)                                | #103        |

---

## Document History

| Version | Date       | Author             | Changes                   |
| ------- | ---------- | ------------------ | ------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial — MEM02-PEAI-2026 |
