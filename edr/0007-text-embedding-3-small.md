# EDR-0007: text-embedding-3-small como Modelo Default de Embeddings

## Metadata

| Field                | Value                                                                                                              |
| -------------------- | ------------------------------------------------------------------------------------------------------------------ |
| **EDR ID**           | EDR-0007                                                                                                           |
| **Título**           | text-embedding-3-small como Modelo Default de Embeddings                                                           |
| **Status**           | Approved                                                                                                           |
| **Tipo**             | Embeddings                                                                                                         |
| **Data**             | 2026-07-23                                                                                                         |
| **Sprint**           | Sprint 8 (v1.4.0 Cognition)                                                                                        |
| **Owner**            | AI Lead                                                                                                            |
| **Autores**          | AI Engineer                                                                                                        |
| **Revisores**        | Tech Lead · QA Lead                                                                                                |
| **ADR relacionados** | [ADR-0006](../adr/0006-knowledge-graph-vector-infrastructure.md) · [ADR-0014](../adr/0014-ai-gateway-isolation.md) |

---

## Contexto

Knowledge Model ingestion pipeline (Sprint 8) requires embedding generation for document chunks RAG retrieval. [EDR-0002](0002-pgvector-extension.md) locks vector dimension at **1536**. Team must select OpenAI embedding model, batch size, and normalization policy.

---

## Problema

- Model choice affects cost, quality, vector dimensions, and pgvector schema
- ada-002 legacy vs embedding-3 family
- Batch API limits and retry behavior undefined
- Eval threshold for retrieval quality not baselined

---

## Alternativas avaliadas

| #   | Alternativa                            | Prós                                  | Contras                                    | Descartada?   |
| --- | -------------------------------------- | ------------------------------------- | ------------------------------------------ | ------------- |
| A   | **text-embedding-3-small (1536 dims)** | Cost effective; quality; 1536 default | OpenAI only                                | **Escolhida** |
| B   | text-embedding-3-large (3072)          | Higher quality                        | 2× storage; slower; EDR-0002 schema change | Sim           |
| C   | text-embedding-ada-002                 | Legacy familiar                       | Deprecated path; worse $/quality           | Sim           |
| D   | Local sentence-transformers            | No API cost                           | Ops GPU; quality variance; not ADR gateway | Sim           |
| E   | Cohere embed v3                        | Multi-lingual                         | Second provider Sprint 8 scope             | Sim           |

---

## Critérios de decisão

| Critério                   | Peso  | Descrição               |
| -------------------------- | ----- | ----------------------- |
| pgvector schema fit (1536) | Alta  | Matches EDR-0002        |
| Cost per 1M tokens         | Alta  | Pilot budget            |
| Retrieval quality MRR@5    | Alta  | ≥0.75 fixed eval set    |
| Gateway isolation          | Alta  | Via EmbeddingPort only  |
| Batch throughput           | Média | Ingestion 100 docs/hour |

---

## Decisão

1. Default model: **`text-embedding-3-small`** with **`dimensions=1536`** explicit API param.
2. **`EmbeddingPort`** in `ai_gateway/domain/ports/` — infrastructure calls OpenAI.
3. Batch size: **96 texts/request** (OpenAI limit 2048 inputs; conservative).
4. Normalization: **L2 normalize vectors in adapter** before pgvector insert (cosine = dot product).
5. Env override: `OPENAI_EMBEDDING_MODEL=text-embedding-3-small`.
6. Eval harness: fixed corpus 50 chunks — **MRR@5 ≥ 0.75** nightly advisory S8.
7. Model version bump requires **new EDR** superseding EDR-0007 + migration if dims change.

---

## Justificativa

text-embedding-3-small at 1536 dims aligns with EDR-0002 pgvector schema without migration. Cost ~5× lower than large model with acceptable retrieval on architecture domain corpus pilot tests.

---

## Trade-offs

| Ganho                  | Custo                           |
| ---------------------- | ------------------------------- |
| Schema stability 1536  | Slightly lower quality vs large |
| Low pilot cost         | OpenAI embedding dependency     |
| Normalized cosine fast | Normalization CPU negligible    |

---

## Riscos

| Risco                              | Probabilidade | Impacto | Mitigação                         |
| ---------------------------------- | ------------- | ------- | --------------------------------- |
| Model API change dimensions        | Baixa         | Alto    | Pin model string; contract tests  |
| Poor retrieval architecture jargon | Média         | Médio   | Eval harness; chunking EDR future |
| Embedding cost spike bulk import   | Média         | Médio   | Batch + cache EDR-0003            |

---

## Impactos

| Área          | Impacto                                                                  |
| ------------- | ------------------------------------------------------------------------ |
| **Código**    | `ai_gateway/infrastructure/providers/openai/openai_embedding_adapter.py` |
| **CI/CD**     | Nightly RAG eval job S8                                                  |
| **Operações** | Monitor embedding token usage                                            |
| **Custos**    | ~€0.02/1M tokens — low pilot                                             |

---

## Arquivos afetados

```
ai_gateway/domain/ports/embedding_port.py
ai_gateway/infrastructure/providers/openai/openai_embedding_adapter.py
atlas/knowledge_model/application/ingestion/extract_embeddings_handler.py
tests/fixtures/eval_corpus/
tests/nightly/test_rag_retrieval_mrr.py
```

---

## Dependências

| Dependência              | Tipo     | Estado   |
| ------------------------ | -------- | -------- |
| EDR-0006 OpenAI provider | Blocking | Approved |
| EDR-0002 pgvector 1536   | Blocking | Approved |
| ADR-0006 Accepted        | Blocking | Done     |

---

## Plano de implementação

| Step | Acção                              | Owner       | Sprint  |
| ---- | ---------------------------------- | ----------- | ------- |
| 1    | EmbeddingPort                      | AI Lead     | S8      |
| 2    | OpenAI embedding adapter + L2 norm | AI Engineer | S8 T8.4 |
| 3    | Wire ingestion UC                  | Backend     | S8 T8.4 |
| 4    | Eval corpus + nightly test         | QA          | S8      |
| 5    | Flush Redis cache on deploy        | Platform    | S8      |

---

## Plano de rollback

| Cenário                     | Acção                                         | Tempo estimado |
| --------------------------- | --------------------------------------------- | -------------- |
| Retrieval quality fail eval | Tune chunk size; not model first              | 1 sprint       |
| Model swap                  | New EDR + re-embed job                        | 1 week         |
| Disable embeddings          | Store chunks NULL embedding; keyword fallback | 30 min         |

---

## Métricas

| Métrica             | Baseline | Target pós-implementação |
| ------------------- | -------- | ------------------------ |
| MRR@5 eval corpus   | N/A      | ≥0.75                    |
| Embedding p95 batch | N/A      | <3s / 96 texts           |
| Cost per 1000 docs  | N/A      | <€5                      |

---

## KPIs impactados

| KPI ID    | Impacto esperado        |
| --------- | ----------------------- |
| KPI-06    | ↑ AI readiness RAG live |
| KPI-01    | ↑ eval + unit tests     |
| QG-15 RAG | Enables nightly gate S8 |

---

## Links

| Tipo             | URL / Path                                                                       |
| ---------------- | -------------------------------------------------------------------------------- |
| **ADR**          | [ADR-0006](../adr/0006-knowledge-graph-vector-infrastructure.md)                 |
| **EDR**          | [EDR-0002](0002-pgvector-extension.md) · [EDR-0006](0006-openai-llm-provider.md) |
| **Issue**        | Sprint 8 T8.4                                                                    |
| **Pull Request** | TBD — S8                                                                         |

---

## Histórico

| Data       | Autor       | Alteração                  |
| ---------- | ----------- | -------------------------- |
| 2026-07-23 | AI Engineer | Created — Status: Proposed |
| 2026-07-23 | Tech Lead   | Approved                   |

---

## Validação de encerramento

- [ ] Implementação merged em `develop`
- [ ] Testes aplicáveis verdes
- [ ] Documentação actualizada
- [ ] Métricas baseline capturadas
- [ ] Status → **Implemented**
- [ ] Index actualizado
