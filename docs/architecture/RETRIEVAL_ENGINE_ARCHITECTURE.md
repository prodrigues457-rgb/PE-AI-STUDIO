# Retrieval Engine Architecture

## MEM-08 — Autoridade Máxima sobre Recuperação de Informação

| Field                | Value                                                                                          |
| -------------------- | ---------------------------------------------------------------------------------------------- |
| **Document ID**      | MEM08-PEAI-2026                                                                                |
| **Version**          | 1.0                                                                                            |
| **Status**           | **Active — Maximum Retrieval Authority**                                                       |
| **Owner**            | Chief AI Architect · Chief Cognitive Architect                                                 |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #163                     |
| **Parent authority** | [Project Memory Architecture](PROJECT_MEMORY_ARCHITECTURE.md) MEM01                            |
| **Alignment**        | [Semantic Search Engine Architecture](SEMANTIC_SEARCH_ENGINE_ARCHITECTURE.md) MEM05 · RA · KGA |
| **Last Reviewed**    | 2026-07-23                                                                                     |
| **Nature**           | **Retrieval engine** — policies · ranking · context assembly                                   |

**Autoridade:** Controla **toda recuperação de informação** — policies · ranking · confidence · filtering · relevance · multi-source · context assembly · caching.

---

## 1. Retrieval Policy (`MEM_RET_*`)

```
Policy select → Multi-source fetch (MEM02 · MEM03 · MEM04 · KGA)
    → Rank · Filter · Confidence score
    → Context assembly (KRN08) → Cache optional
```

| Policy              | Scope                  |
| ------------------- | ---------------------- |
| Project-only        | MEM01 hierarchy filter |
| Knowledge-augmented | MEM02 + KGA            |
| Client-aware        | MEM03 + restrictions   |
| Design-history      | MEM04 timeline slice   |

**MEM08R1:** Retrieval **must** declare policy id in trace.

**MEM08R2:** Confidence **min threshold** configurable per task.

---

## 2. Mermaid

```mermaid
flowchart TB
    REQ[Retrieval Request] --> MEM08[MEM-08 Engine]
    MEM05[MEM05 Search] --> MEM08
    MEM02[MEM02] --> MEM08
    MEM03[MEM03] --> MEM08
    KGA[KGA] --> MEM08
    MEM08 --> CTX[KRN08 Context Assembly]
    MEM08 --> CACHE[Cache Layer]
```

---

## 3. Rules — MEM08R1–MEM08R50

| Rule             | Statement                                                                                                                                          |
| ---------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| **MEM08R1**      | Policy id **in** trace.                                                                                                                            |
| **MEM08R2**      | Confidence **threshold** configurable.                                                                                                             |
| **MEM08R3**      | Multi-source **merge** dedupe.                                                                                                                     |
| **MEM08R4**      | Filter **tenant** L01–L03.                                                                                                                         |
| **MEM08R5**      | Client restrictions **MEM03** enforce.                                                                                                             |
| **MEM08R6**      | Cache **TTL** declare · invalidate on write.                                                                                                       |
| **MEM08R7**      | Context assembly **max tokens** budget.                                                                                                            |
| **MEM08R8**      | Relevance **explain** top sources.                                                                                                                 |
| **MEM08R9**      | MEM08 **read** — write via MEM01.                                                                                                                  |
| **MEM08R10**     | MEM08 **subordinate** MEM01.                                                                                                                       |
| **MEM08R11–R50** | Compatible RA DEC DOC · audit permanent · export JSON · CI schema · checklists 100% · no DEV30R12 alter · stale cache flag · AUT14 RAG path · etc. |

---

## Integration Index

| Document                                                                      | Integration |
| ----------------------------------------------------------------------------- | ----------- |
| [Semantic Search Engine Architecture](SEMANTIC_SEARCH_ENGINE_ARCHITECTURE.md) | MEM05       |
| [Context Kernel Architecture](CONTEXT_KERNEL_ARCHITECTURE.md)                 | KRN08       |
| [Governance](../GOVERNANCE.md)                                                | #109        |

---

## Document History

| Version | Date       | Author             | Changes                   |
| ------- | ---------- | ------------------ | ------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial — MEM08-PEAI-2026 |
