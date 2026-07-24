# Embedding Engine Architecture

## MEM-07 — Autoridade Máxima sobre Vetorização de Memória

| Field                | Value                                                                                              |
| -------------------- | -------------------------------------------------------------------------------------------------- |
| **Document ID**      | MEM07-PEAI-2026                                                                                    |
| **Version**          | 1.0                                                                                                |
| **Status**           | **Active — Maximum Embedding Authority**                                                           |
| **Owner**            | Chief AI Architect · Platform Engineering Lead                                                     |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #162                         |
| **Parent authority** | [Project Memory Architecture](PROJECT_MEMORY_ARCHITECTURE.md) MEM01                                |
| **Alignment**        | [OpenAI Cognitive Runtime Architecture](OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md) AUT14 · ADR-0006 |
| **Last Reviewed**    | 2026-07-23                                                                                         |
| **Nature**           | **Embedding engine** — chunk · vectorize · reindex · hybrid                                        |

**Autoridade:** Formaliza **vetorização do conhecimento** — embeddings · chunking · vectorization · similarity · metadata · incremental updates · reindex · hybrid embeddings.

---

## 1. Pipeline (`MEM_EMB_*`)

```
MEM_OBJ → Chunk policy → Embed (AUT14 / model)
    → Vector store + metadata → Index (MEM05)
    → Incremental on change → Reindex on model change
```

| Parameter  | Default                    |
| ---------- | -------------------------- |
| Chunk size | Token-budget configurable  |
| Overlap    | 10–20%                     |
| Model id   | Declared per index version |
| Hybrid     | Dense + sparse optional    |

**MEM07R1:** Chunk **must** preserve hierarchy metadata.

**MEM07R2:** Model change **triggers** full reindex job.

---

## 2. Mermaid

```mermaid
flowchart LR
    OBJ[MEM Objects] --> CHK[Chunking]
    CHK --> EMB[Embed AUT14]
    EMB --> VEC[Vector Index]
    VEC --> MEM05[MEM05 Search]
```

---

## 3. Rules — MEM07R1–MEM07R50

| Rule             | Statement                                                                                                                                                                                 |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **MEM07R1**      | Chunk **preserve** hierarchy meta.                                                                                                                                                        |
| **MEM07R2**      | Model change **full reindex**.                                                                                                                                                            |
| **MEM07R3**      | Embedding **version** in index meta.                                                                                                                                                      |
| **MEM07R4**      | Incremental **on** MEM_OBJ update.                                                                                                                                                        |
| **MEM07R5**      | PII **exclude** from embed unless policy.                                                                                                                                                 |
| **MEM07R6**      | Similarity **cosine** default.                                                                                                                                                            |
| **MEM07R7**      | Hybrid **declare** weights.                                                                                                                                                               |
| **MEM07R8**      | Reindex **background** KRN06 queue.                                                                                                                                                       |
| **MEM07R9**      | Cost **AUT14** budget track.                                                                                                                                                              |
| **MEM07R10**     | MEM07 **subordinate** MEM01.                                                                                                                                                              |
| **MEM07R11–R50** | Compatible MEM05 MEM08 · audit permanent · export schema · CI validate · checklists 100% · no DEV30R12 alter · max chunk declare · deterministic same input model · tenant isolate · etc. |

---

## Integration Index

| Document                                                                      | Integration |
| ----------------------------------------------------------------------------- | ----------- |
| [Semantic Search Engine Architecture](SEMANTIC_SEARCH_ENGINE_ARCHITECTURE.md) | MEM05       |
| [Governance](../GOVERNANCE.md)                                                | #108        |

---

## Document History

| Version | Date       | Author             | Changes                   |
| ------- | ---------- | ------------------ | ------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial — MEM07-PEAI-2026 |
