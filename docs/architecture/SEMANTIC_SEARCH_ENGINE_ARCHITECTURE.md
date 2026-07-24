# Semantic Search Engine Architecture

## MEM-05 — Autoridade Máxima sobre Busca Semântica em Memória

| Field                | Value                                                                                                                                             |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**      | MEM05-PEAI-2026                                                                                                                                   |
| **Version**          | 1.0                                                                                                                                               |
| **Status**           | **Active — Maximum Semantic Search Authority**                                                                                                    |
| **Owner**            | Chief AI Architect · Chief Software Architect                                                                                                     |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #160                                                                        |
| **Parent authority** | [Project Memory Architecture](PROJECT_MEMORY_ARCHITECTURE.md) MEM01                                                                               |
| **Alignment**        | [Embedding Engine Architecture](EMBEDDING_ENGINE_ARCHITECTURE.md) MEM07 · [Retrieval Engine Architecture](RETRIEVAL_ENGINE_ARCHITECTURE.md) MEM08 |
| **Last Reviewed**    | 2026-07-23                                                                                                                                        |
| **Nature**           | **Semantic search engine** — hybrid · ranking · filters                                                                                           |

**Autoridade:** **Busca inteligente** em toda memória — embeddings · semantic index · similarity · hybrid search · ranking · metadata filters · knowledge · project retrieval.

---

## 1. Search Pipeline (`MEM_SRCH_*`)

```
Query → Parse → Metadata filter (MEM01 hierarchy)
    → Vector search (MEM07) + Keyword (optional)
    → Hybrid fuse → Rank → MEM08 policy → Results
```

| Mode             | ID                     |
| ---------------- | ---------------------- |
| Semantic         | `MEM_SRCH-SEM`         |
| Keyword          | `MEM_SRCH-KW`          |
| Hybrid           | `MEM_SRCH-HYB` default |
| Project-scoped   | `MEM_SRCH-PRJ`         |
| Knowledge-scoped | `MEM_SRCH-KNW`         |

**MEM05R1:** Default **hybrid** when embeddings available.

**MEM05R2:** Results **must** include hierarchy path + confidence.

---

## 2. Mermaid

```mermaid
flowchart LR
    Q[Query] --> MEM05[MEM-05 Search]
    MEM07[MEM07 Embeddings] --> MEM05
    MEM01[MEM01 Index] --> MEM05
    MEM05 --> MEM08[MEM08 Retrieval]
    MEM05 --> OUT[Ranked Results]
```

---

## 3. Rules — MEM05R1–MEM05R50

| Rule             | Statement                                                                                                                                                                                                                      |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **MEM05R1**      | Default **hybrid**.                                                                                                                                                                                                            |
| **MEM05R2**      | Results **path + confidence**.                                                                                                                                                                                                 |
| **MEM05R3**      | Filter **respect** tenant L01–L03.                                                                                                                                                                                             |
| **MEM05R4**      | PII results **ACL**.                                                                                                                                                                                                           |
| **MEM05R5**      | Max results **100** default.                                                                                                                                                                                                   |
| **MEM05R6**      | Rank **explain** top-3 factors.                                                                                                                                                                                                |
| **MEM05R7**      | MEM05 **no write** — read only.                                                                                                                                                                                                |
| **MEM05R8**      | Index **via** MEM07 incremental.                                                                                                                                                                                               |
| **MEM05R9**      | Stale index **flag** degraded mode.                                                                                                                                                                                            |
| **MEM05R10**     | MEM05 **subordinate** MEM01.                                                                                                                                                                                                   |
| **MEM05R11–R50** | Compatible MEM02–08 · AUT14 embed provider · audit query log · retention query 90d · no DEV30R12 alter · CI schema · checklists 100% · similarity threshold config · rerank optional · facet tags · language PT primary · etc. |

---

## Integration Index

| Document                                                          | Integration |
| ----------------------------------------------------------------- | ----------- |
| [Embedding Engine Architecture](EMBEDDING_ENGINE_ARCHITECTURE.md) | MEM07       |
| [Retrieval Engine Architecture](RETRIEVAL_ENGINE_ARCHITECTURE.md) | MEM08       |
| [Governance](../GOVERNANCE.md)                                    | #106        |

---

## Document History

| Version | Date       | Author             | Changes                   |
| ------- | ---------- | ------------------ | ------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial — MEM05-PEAI-2026 |
