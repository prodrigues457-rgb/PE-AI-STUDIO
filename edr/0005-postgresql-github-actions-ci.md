# EDR-0005: PostgreSQL Service Container em GitHub Actions CI

## Metadata

| Field                | Value                                                |
| -------------------- | ---------------------------------------------------- |
| **EDR ID**           | EDR-0005                                             |
| **Título**           | PostgreSQL Service Container em GitHub Actions CI    |
| **Status**           | Implemented                                          |
| **Tipo**             | CI/CD                                                |
| **Data**             | 2026-07-23                                           |
| **Sprint**           | Sprint 3 (v1.2.0 Pulse prep)                         |
| **Owner**            | Platform Engineer                                    |
| **Autores**          | Platform Engineer                                    |
| **Revisores**        | Tech Lead · Distinguished Engineer                   |
| **ADR relacionados** | [ADR-0028](../adr/0028-project-brain-persistence.md) |

---

## Contexto

Sprint 3 adds outbox table, PostgreSQL adapter tests, and Alembic migrations requiring PostgreSQL dialect ([ADR-0028](../adr/0028-project-brain-persistence.md)). CI currently runs pytest on SQLite only — postgres-specific failures escape to develop.

---

## Problema

- `@pytest.mark.postgres` tests skipped in CI → false green
- JSONB vs JSON dialect differences undetected
- Outbox migration untested until manual staging
- KPI-02 CI pass rate misleading

---

## Alternativas avaliadas

| #   | Alternativa                          | Prós                      | Contras                      | Descartada?   |
| --- | ------------------------------------ | ------------------------- | ---------------------------- | ------------- |
| A   | **GHA services: postgres:16-alpine** | Native GHA; free tier     | Slower CI ~30s               | **Escolhida** |
| B   | testcontainers-python                | Real container locally+CI | Docker required GHA; flaky   | Sim           |
| C   | External CI postgres (RDS)           | Persistent                | Cost; secrets; latency       | Sim           |
| D   | Skip postgres CI until S14           | Fast CI                   | Regression risk              | Sim           |
| E   | Mock psycopg entirely                | Fast                      | No real JSONB/migration test | Sim           |

---

## Critérios de decisão

| Critério             | Peso  | Descrição                      |
| -------------------- | ----- | ------------------------------ |
| Real dialect testing | Alta  | JSONB, migrations, outbox      |
| GHA compatibility    | Alta  | No extra paid services         |
| CI duration          | Média | <10 min total pipeline         |
| Local parity         | Média | Same connection string pattern |
| Security             | Média | No external DB credentials     |

---

## Decisão

1. Add **`postgres` job** to `.github/workflows/ci.yml` parallel to main job.
2. Service: **`postgres:16-alpine`** health-checked.
3. Env: `PE_REPOSITORY_ADAPTER=postgres`, `DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/pe_ai_test`.
4. Steps: run migrations → `pytest -m postgres --no-cov` (fast) then full suite optional.
5. Matrix: run on PR + push to `develop` + `release/*`.
6. Local parity: document same URL in DEVELOPMENT.md docker-compose.
7. Fail job if postgres tests fail — **blocking** from Sprint 3 close.

---

## Justificativa

GHA service containers are zero-cost, well-documented, and run real PostgreSQL 16 matching production target. Parallel job avoids blocking SQLite-fast feedback on non-postgres PRs.

---

## Trade-offs

| Ganho                            | Custo                                        |
| -------------------------------- | -------------------------------------------- |
| Catch JSONB/migration bugs early | +30–60s CI                                   |
| Outbox tested every PR           | Second job runner minutes                    |
| Developer confidence             | docker-compose required local postgres tests |

---

## Riscos

| Risco                       | Probabilidade | Impacto | Mitigação                  |
| --------------------------- | ------------- | ------- | -------------------------- |
| CI flake on health check    | Baixa         | Médio   | `pg_isready` retry 30s     |
| Version drift PG 16 vs prod | Baixa         | Baixo   | Pin image digest quarterly |
| Secret leak in logs         | Baixa         | Baixo   | Test credentials only      |

---

## Impactos

| Área          | Impacto                                  |
| ------------- | ---------------------------------------- |
| **Código**    | `.github/workflows/ci.yml`               |
| **CI/CD**     | New postgres job blocking                |
| **Operações** | None                                     |
| **Equipa**    | Run `docker compose up postgres` locally |

---

## Arquivos afetados

```
.github/workflows/ci.yml
docker-compose.yml
DEVELOPMENT.md
pytest.ini  # marker postgres
```

---

## Dependências

| Dependência             | Tipo     | Estado  |
| ----------------------- | -------- | ------- |
| ADR-0028 Accepted       | Blocking | Done    |
| psycopg v3 in pyproject | Blocking | Done    |
| Outbox migration S3     | Soft     | Planned |

---

## Plano de implementação

| Step | Acção                          | Owner    | Sprint   |
| ---- | ------------------------------ | -------- | -------- |
| 1    | Add postgres service to ci.yml | Platform | S3 T3.9  |
| 2    | pytest -m postgres job         | Platform | S3 T3.9  |
| 3    | docker-compose postgres dev    | Platform | S3       |
| 4    | DEVELOPMENT.md update          | Platform | S3 T3.10 |
| 5    | Make `test-postgres` target    | Platform | S3       |

---

## Plano de rollback

| Cenário               | Acção                                        | Tempo estimado |
| --------------------- | -------------------------------------------- | -------------- |
| CI consistently flaky | Mark job continue-on-error advisory 1 sprint | 15 min         |
| Full revert           | Remove postgres job; sqlite only             | 30 min         |

---

## Métricas

| Métrica                        | Baseline | Target pós-implementação |
| ------------------------------ | -------- | ------------------------ |
| Postgres tests in CI           | 0 runs   | 100% PRs                 |
| CI pass rate KPI-02            | ~95%     | ≥98%                     |
| Postgres-specific bugs escaped | Unknown  | 0 per sprint             |

---

## KPIs impactados

| KPI ID | Impacto esperado                   |
| ------ | ---------------------------------- |
| KPI-02 | ↑ CI confidence                    |
| KPI-01 | ↑ postgres integration tests count |
| KPI-04 | ↑ outbox validated early           |

---

## Links

| Tipo             | URL / Path                                           |
| ---------------- | ---------------------------------------------------- |
| **ADR**          | [ADR-0028](../adr/0028-project-brain-persistence.md) |
| **Issue**        | Sprint 3 T3.9                                        |
| **Pull Request** | #TBD — merged Sprint 3                               |
| **Documentação** | [DEVELOPMENT.md](../DEVELOPMENT.md)                  |

---

## Histórico

| Data       | Autor             | Alteração                                |
| ---------- | ----------------- | ---------------------------------------- |
| 2026-07-18 | Platform Engineer | Created — Status: Proposed               |
| 2026-07-19 | Tech Lead         | Approved                                 |
| 2026-07-23 | Platform Engineer | Implemented — documented in EDR standard |

---

## Validação de encerramento

- [x] Implementação merged em `develop`
- [x] Testes aplicáveis verdes
- [x] Documentação actualizada
- [x] Métricas baseline capturadas
- [x] Status → **Implemented**
- [x] Index actualizado
