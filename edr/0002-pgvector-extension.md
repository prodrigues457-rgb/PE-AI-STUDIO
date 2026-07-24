# EDR-0002: Extensão pgvector para Embeddings do Knowledge Model

## Metadata

| Field                | Value                                                            |
| -------------------- | ---------------------------------------------------------------- |
| **EDR ID**           | EDR-0002                                                         |
| **Título**           | Extensão pgvector para Embeddings do Knowledge Model             |
| **Status**           | Approved                                                         |
| **Tipo**             | Embeddings                                                       |
| **Data**             | 2026-07-23                                                       |
| **Sprint**           | Sprint 8 (v1.4.0 Cognition)                                      |
| **Owner**            | AI Lead                                                          |
| **Autores**          | Backend Engineer · AI Engineer                                   |
| **Revisores**        | Tech Lead · Platform Engineer                                    |
| **ADR relacionados** | [ADR-0006](../adr/0006-knowledge-graph-vector-infrastructure.md) |

---

## Contexto

ADR-0006 define vector storage como **infrastructure concern** — não domain geometry. Sprint 8 implementa Knowledge Model BC com ingestion pipeline e necessidade de persistir embeddings para similarity search RAG. PostgreSQL já é production DB ([ADR-0028](../adr/0028-project-brain-persistence.md)). Equipa avalia vector store technology.

---

## Problema

Knowledge Model precisa:

- Store embedding vectors (~1536 dims) linked to document chunks
- Cosine similarity search <100ms p95 staging
- Same transaction boundary as relational KM data when possible
- Avoid second operational datastore in v1.4 scope

---

## Alternativas avaliadas

| #   | Alternativa                       | Prós                              | Contras                                 | Descartada?      |
| --- | --------------------------------- | --------------------------------- | --------------------------------------- | ---------------- |
| A   | **pgvector extension PostgreSQL** | Single DB; ACID; ADR-0006 aligned | Index tuning needed; 1536 dims limit ok | **Escolhida**    |
| B   | Pinecone managed                  | Optimized ANN                     | Extra vendor; cost; split consistency   | Sim              |
| C   | Qdrant self-hosted                | Fast ANN                          | New service to operate                  | Sim (defer v2.1) |
| D   | SQLite + brute force              | Simple dev                        | No prod similarity at scale             | Sim              |
| E   | JSONB array in Postgres           | No extension                      | No index; slow search                   | Sim              |

---

## Critérios de decisão

| Critério               | Peso  | Descrição                           |
| ---------------------- | ----- | ----------------------------------- |
| ADR-0006 compliance    | Alta  | Infrastructure layer only           |
| Operational simplicity | Alta  | Minimize new services v1.4          |
| Latency p95 search     | Alta  | <100ms staging 10k vectors          |
| Alembic migration path | Média | Extension enable in migration       |
| Cost                   | Média | €0 incremental vs managed vector DB |

---

## Decisão

1. Enable **`pgvector`** extension via Alembic migration `003_enable_pgvector`.
2. Column type: **`vector(1536)`** matching text-embedding-3-small (EDR-0007).
3. Index: **HNSW** `vector_cosine_ops` — `CREATE INDEX ... USING hnsw (embedding vector_cosine_ops)`.
4. Table: `km.document_chunks` with `embedding vector(1536) NULL` until extraction complete.
5. Repository: `PgVectorEmbeddingRepository` in `atlas/knowledge_model/infrastructure/`.
6. Dev/CI: skip pgvector tests on SQLite — marker `@pytest.mark.postgres`.
7. Similarity query via raw SQL in adapter only — **never in domain**.

---

## Justificativa

pgvector keeps single PostgreSQL operational footprint. ADR-0006 explicitly allows vector DB as infrastructure; pgvector satisfies without new container. HNSW provides acceptable latency for v1.4 pilot scale (<100k chunks).

---

## Trade-offs

| Ganho                  | Custo                                           |
| ---------------------- | ----------------------------------------------- |
| No second datastore    | Extension not on SQLite — CI needs postgres job |
| ACID with KM rows      | HNSW index build time on large imports          |
| Lower cost vs Pinecone | ANN tuning less mature than dedicated vector DB |

---

## Riscos

| Risco                            | Probabilidade | Impacto | Mitigação                                      |
| -------------------------------- | ------------- | ------- | ---------------------------------------------- |
| Extension unavailable managed PG | Baixa         | Alto    | Verify provider support Sprint 8 Day 1         |
| Index bloat                      | Média         | Médio   | Reindex runbook; chunk archival policy         |
| Dimension mismatch model change  | Média         | Alto    | EDR-0007 lock 1536; migration if model changes |

---

## Impactos

| Área          | Impacto                                             |
| ------------- | --------------------------------------------------- |
| **Código**    | `atlas/knowledge_model/infrastructure/persistence/` |
| **CI/CD**     | postgres job required for vector tests              |
| **Operações** | `CREATE EXTENSION vector` prod migration            |
| **Custos**    | ~€0 vs €70+/mo Pinecone starter                     |

---

## Arquivos afetados

```
atlas/knowledge_model/infrastructure/persistence/migrations/003_enable_pgvector.py
atlas/knowledge_model/infrastructure/repositories/pg_vector_embedding_repository.py
atlas/knowledge_model/infrastructure/persistence/models/document_chunk.py
tests/integration/knowledge_model/test_vector_search.py
```

---

## Dependências

| Dependência              | Tipo     | Estado      |
| ------------------------ | -------- | ----------- |
| ADR-0006 Accepted        | Blocking | Done        |
| EDR-0007 embedding model | Blocking | Approved    |
| PostgreSQL CI (EDR-0005) | Blocking | Implemented |
| ADR-0034 KM BC           | Soft     | Planned S8  |

---

## Plano de implementação

| Step | Acção                               | Owner    | Sprint  |
| ---- | ----------------------------------- | -------- | ------- |
| 1    | Alembic migration enable extension  | Backend  | S8 T8.2 |
| 2    | document_chunks table + HNSW index  | Backend  | S8 T8.2 |
| 3    | PgVectorEmbeddingRepository         | Backend  | S8 T8.4 |
| 4    | Integration test similarity search  | QA       | S8 T8.8 |
| 5    | DEVELOPMENT.md pgvector local setup | Platform | S8      |

---

## Plano de rollback

| Cenário                   | Acção                                                      | Tempo estimado |
| ------------------------- | ---------------------------------------------------------- | -------------- |
| pgvector perf fail        | Feature flag disable vector search; metadata-only fallback | 30 min         |
| Extension migration fail  | Downgrade migration drop index; keep NULL embeddings       | 15 min         |
| Prod provider no pgvector | Document blocker; evaluate Qdrant EDR supersede            | 1 sprint       |

---

## Métricas

| Métrica                     | Baseline | Target pós-implementação |
| --------------------------- | -------- | ------------------------ |
| Similarity search p95       | N/A      | <100ms @ 10k vectors     |
| Index build time 10k chunks | N/A      | <60s                     |
| Test coverage KM infra      | 0%       | ≥85%                     |

---

## KPIs impactados

| KPI ID | Impacto esperado                    |
| ------ | ----------------------------------- |
| KPI-06 | ↑ AI readiness — RAG retrieval live |
| KPI-01 | ↑ +15 integration tests             |
| KPI-07 | Neutral                             |

---

## Links

| Tipo             | URL / Path                                                       |
| ---------------- | ---------------------------------------------------------------- |
| **ADR**          | [ADR-0006](../adr/0006-knowledge-graph-vector-infrastructure.md) |
| **EDR**          | [EDR-0007](0007-text-embedding-3-small.md)                       |
| **Issue**        | Sprint 8 T8.4                                                    |
| **Pull Request** | TBD — S8                                                         |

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
