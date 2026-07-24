# EDR-0003: Redis para Cache e Rate-Limit State do AI Gateway

## Metadata

| Field                | Value                                             |
| -------------------- | ------------------------------------------------- |
| **EDR ID**           | EDR-0003                                          |
| **Título**           | Redis para Cache e Rate-Limit State do AI Gateway |
| **Status**           | Approved                                          |
| **Tipo**             | Caching                                           |
| **Data**             | 2026-07-23                                        |
| **Sprint**           | Sprint 11 (v1.5.0 Insight)                        |
| **Owner**            | Platform Engineer                                 |
| **Autores**          | Platform Engineer · AI Lead                       |
| **Revisores**        | Tech Lead · Security Champion                     |
| **ADR relacionados** | [ADR-0014](../adr/0014-ai-gateway-isolation.md)   |

---

## Contexto

Sprint 11 instrumenta AI Gateway com telemetry, fallback router, e rate limiting centralizado ([ADR-0014](../adr/0014-ai-gateway-isolation.md)). Multiple workers e API replicas require **shared state** for rate limits and optional embedding cache — in-memory dict fails across processes.

---

## Problema

Without distributed cache:

- Rate limits per-process → 3 workers = 3× API quota burn
- Duplicate embedding requests across replicas → unnecessary OpenAI cost
- No fast TTL cache for idempotent prompt hashes
- KPI AI cost untrackable per replica

---

## Alternativas avaliadas

| #   | Alternativa               | Prós                                | Contras                                | Descartada?     |
| --- | ------------------------- | ----------------------------------- | -------------------------------------- | --------------- |
| A   | **Redis 7.x standalone**  | Fast; TTL native; industry standard | New infra component                    | **Escolhida**   |
| B   | PostgreSQL UNLOGGED table | No new service                      | Slow for rate limit; wrong tool        | Sim             |
| C   | In-memory per worker      | Zero deps                           | Incorrect limits multi-worker          | Sim             |
| D   | Memcached                 | Simple cache                        | No data structures; rate limit awkward | Sim             |
| E   | AWS ElastiCache managed   | Ops-free prod                       | Vendor lock; cost Sprint 11            | Defer prod v2.0 |

---

## Critérios de decisão

| Critério                 | Peso  | Descrição                              |
| ------------------------ | ----- | -------------------------------------- |
| Multi-worker correctness | Alta  | Shared rate limit counters             |
| Latency                  | Alta  | <2ms p95 local Redis                   |
| ADR-0014 isolation       | Alta  | Redis only in ai_gateway/infra         |
| Operational cost staging | Média | Docker compose acceptable              |
| Fail-open behavior       | Alta  | Gateway works if Redis down (degraded) |

---

## Decisão

1. **Redis 7.2** via Docker Compose staging; managed ElastiCache EDR supersede at v2.0 prod.
2. Client: **`redis-py`** `>=5.0` async not required — sync client in worker threads.
3. Use cases:
    - **Rate limit:** sliding window counter key `pe:ai:ratelimit:{actor_id}:{window}`
    - **Embedding cache:** key `pe:ai:emb:{sha256(text)}` TTL **24h**
    - **Prompt cache (optional):** TTL **1h** for identical completion requests
4. Fail-open: if Redis unavailable → log WARN, allow request, disable cache (rate limit local-only fallback with 50% quota).
5. Namespace prefix: `pe:ai:*` — no other BC keys in same DB index 0.
6. Secrets: `REDIS_URL` env — never commit.

---

## Justificativa

Redis is optimal for TTL counters and embedding cache at Sprint 11 scale. Fail-open prevents AI outage cascade. Staging Docker keeps cost €0; prod managed deferred to avoid blocking v1.5.

---

## Trade-offs

| Ganho                              | Custo                            |
| ---------------------------------- | -------------------------------- |
| Correct multi-worker limits        | +1 infra component               |
| Embedding cost reduction ~30% est. | Cache invalidation complexity    |
| Centralized AI state               | Redis SPOF — mitigated fail-open |

---

## Riscos

| Risco                                    | Probabilidade | Impacto | Mitigação                                    |
| ---------------------------------------- | ------------- | ------- | -------------------------------------------- |
| Redis memory exhaustion                  | Média         | Médio   | maxmemory-policy allkeys-lru; monitor        |
| Stale embedding cache after model change | Média         | Alto    | Flush cache on EDR-0007 model bump           |
| PII in cache keys                        | Baixa         | Alto    | Hash keys only; no raw document text in keys |

---

## Impactos

| Área          | Impacto                                           |
| ------------- | ------------------------------------------------- |
| **Código**    | `ai_gateway/infrastructure/cache/redis_client.py` |
| **CI/CD**     | Optional redis service job for integration tests  |
| **Operações** | docker-compose.redis.yml staging                  |
| **Custos**    | ~€15/mo staging VM; prod TBD v2.0                 |

---

## Arquivos afetados

```
ai_gateway/infrastructure/cache/
ai_gateway/infrastructure/rate_limit/redis_sliding_window.py
docker-compose.redis.yml
pyproject.toml
tests/integration/ai_gateway/test_rate_limit_redis.py
DEVELOPMENT.md
```

---

## Dependências

| Dependência              | Tipo     | Estado   |
| ------------------------ | -------- | -------- |
| ADR-0014 Accepted        | Blocking | Done     |
| AI Gateway core S7       | Blocking | Planned  |
| EDR-0006 OpenAI provider | Soft     | Approved |

---

## Plano de implementação

| Step | Acção                           | Owner    | Sprint    |
| ---- | ------------------------------- | -------- | --------- |
| 1    | redis-py + connection factory   | Platform | S11       |
| 2    | Rate limit sliding window       | AI Lead  | S11 T11.2 |
| 3    | Embedding cache wrapper         | AI Lead  | S11 T11.1 |
| 4    | Fail-open integration tests     | QA       | S11       |
| 5    | docker-compose + DEVELOPMENT.md | Platform | S11       |

---

## Plano de rollback

| Cenário                   | Acção                              | Tempo estimado |
| ------------------------- | ---------------------------------- | -------------- |
| Redis outage              | Automatic fail-open (built-in)     | 0 min          |
| Remove Redis entirely     | `PE_REDIS_ENABLED=false`           | 5 min          |
| Rate limit too aggressive | Adjust env `AI_RATE_LIMIT_PER_MIN` | 5 min          |

---

## Métricas

| Métrica                         | Baseline         | Target pós-implementação |
| ------------------------------- | ---------------- | ------------------------ |
| OpenAI embedding duplicate rate | ~100% (no cache) | <70% duplicates          |
| Rate limit 429 responses        | 0 (no limit)     | Correct per actor        |
| Redis op p95                    | N/A              | <2ms                     |

---

## KPIs impactados

| KPI ID | Impacto esperado                         |
| ------ | ---------------------------------------- |
| KPI-06 | ↑ AI cost efficiency                     |
| KPI-05 | ↑ Security — rate limit abuse prevention |
| KPI-07 | ↑ Production readiness                   |

---

## Links

| Tipo             | URL / Path                                      |
| ---------------- | ----------------------------------------------- |
| **ADR**          | [ADR-0014](../adr/0014-ai-gateway-isolation.md) |
| **Issue**        | Sprint 11 E11.2                                 |
| **Pull Request** | TBD — S11                                       |

---

## Histórico

| Data       | Autor                | Alteração                  |
| ---------- | -------------------- | -------------------------- |
| 2026-07-23 | Platform Engineer    | Created — Status: Proposed |
| 2026-07-23 | Tech Lead + Security | Approved                   |

---

## Validação de encerramento

- [ ] Implementação merged em `develop`
- [ ] Testes aplicáveis verdes
- [ ] Documentação actualizada
- [ ] Métricas baseline capturadas
- [ ] Status → **Implemented**
- [ ] Index actualizado
