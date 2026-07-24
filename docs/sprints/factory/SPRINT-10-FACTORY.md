# Sprint 10 — Development Factory

## Metadados

| Campo        | Valor                       |
| ------------ | --------------------------- |
| Sprint ID    | MEP-S10                     |
| MIP Sprint   | 10                          |
| Exec Sprint  | EXEC-S5 (parte 1)           |
| Release alvo | v1.5.0 (1/2)                |
| Duração      | 2 semanas                   |
| Gate         | G4 prep                     |
| Tests target | ≥250                        |
| Owner        | Platform/SRE + Backend Lead |

> Sprint Development Factory · [MASTER_PROGRAM](../../MASTER_PROGRAM.md) · [Kanban](KANBAN_ENTERPRISE.md)

## Objetivo

**OpenTelemetry** middleware; structured logging; `/ready` endpoint; ADR-0035/0036 — container builds locally; zero OTel in domain.

## Arquitetura afetada

| Camada          | Mudança                                                          |
| --------------- | ---------------------------------------------------------------- |
| api/middleware/ | OTel FastAPI middleware, correlation propagation                 |
| Infrastructure  | JSON logs + correlation_id; configure_logging() at startup       |
| Presentation    | /health/live + /health/ready (DB ping)                           |
| DevOps          | Dockerfile multi-stage; docker-compose staging                   |
| Config          | run_migrations_on_init=false prod default; disable /docs in prod |
| ADRs            | 0035 Accepted (observability stack), 0036 Accepted (correlation) |

## Épicos

| ID    | Épico                     | Owner        |
| ----- | ------------------------- | ------------ |
| E10.1 | OpenTelemetry integration | Platform/SRE |
| E10.2 | Structured logging        | Backend Lead |
| E10.3 | Health readiness          | Platform/SRE |
| E10.4 | Dockerfile v1             | Platform/SRE |

## Features

| ID    | Feature                                  |
| ----- | ---------------------------------------- |
| F10.1 | ADR-0035 Observability stack             |
| F10.2 | ADR-0036 Correlation propagation         |
| F10.3 | OTel FastAPI middleware                  |
| F10.4 | JSON logs + correlation_id               |
| F10.5 | /health/live + /health/ready (DB ping)   |
| F10.6 | configure_logging() wired at startup     |
| F10.7 | Dockerfile + docker-compose staging      |
| F10.8 | Migrations as init job (not app startup) |

## User Stories

| ID     | Story                                                           | SP  |
| ------ | --------------------------------------------------------------- | --- |
| US10.1 | Como SRE, distingo liveness de readiness (DB down = not ready). | 8   |
| US10.2 | Como eng, traces correlacionam request → UC → DB.               | 8   |

## Tasks

| ID    | Task                                                | P   |
| ----- | --------------------------------------------------- | --- |
| T10.1 | ADRs 0035–0036 Accept                               | P0  |
| T10.2 | OTel middleware + exporter config                   | P0  |
| T10.3 | Span per use case (presentation/infrastructure)     | P0  |
| T10.4 | Readiness checks PostgreSQL                         | P0  |
| T10.5 | Refactor: run_migrations_on_init=false prod default | P0  |
| T10.6 | Dockerfile multi-stage                              | P0  |
| T10.7 | Disable /docs when PE_ENV=production                | P1  |

## Dependências

| Upstream                     | Status      |
| ---------------------------- | ----------- |
| v1.4.0 (auth + AI spans)     | ✅ Required |
| Staging environment defined  | ⏳          |
| ADR-0035/0036 draft reviewed | ⏳          |

## Arquivos envolvidos

```
adr/0035-observability-stack.md
adr/0036-correlation-propagation.md
src/atlas/project_brain/api/middleware/otel_middleware.py
src/atlas/project_brain/api/middleware/correlation.py
src/atlas/project_brain/api/routers/health.py
src/bootstrap/logging.py
Dockerfile
docker-compose.staging.yml
tests/integration/api/test_readiness.py
```

## Componentes

| Componente            | Camada         | Ação   |
| --------------------- | -------------- | ------ |
| OtelMiddleware        | api/middleware | Create |
| CorrelationMiddleware | api/middleware | Create |
| HealthRouter          | api/routers    | Create |
| configure_logging     | bootstrap      | Create |
| Dockerfile            | root           | Create |

## DDD envolvidos

- **No domain changes** — observability is outer layer only
- **Rule:** Zero OTel imports in domain/application inner layers
- **Spans:** presentation/infrastructure boundaries only
- **Correlation:** correlation_id propagated HTTP → logs → spans

## Eventos

| Evento         | Acção Sprint 10                             |
| -------------- | ------------------------------------------- |
| All events     | Trace context propagated via correlation_id |
| Event dispatch | Span on handler execution (infrastructure)  |
| **Metrics**    | None required Sprint 10 — Sprint 11         |

## Testes

| Tipo        | Escopo                            | Gate         |
| ----------- | --------------------------------- | ------------ |
| Integration | Readiness probe tests             | PR blocking  |
| Unit        | Logging format                    | PR blocking  |
| Smoke       | Container builds and runs locally | Sprint close |
| **Target**  | ≥250 tests, 0 fail                | Sprint close |

## Code Review

- **Tipo PR:** Platform + Architecture
- **Reviewers:** 1 Backend + 1 **Platform/SRE** + **Architecture Reviewer**
- **Blockers:** OTel in domain layer; migrations on app startup in prod; /docs enabled in prod

## Observabilidade

- Trace ID in 100% request logs (10% sampling prod OK)
- Span per use case at presentation/infrastructure boundary
- JSON structured logs with correlation_id
- /ready fails when DB unreachable
- Observability runbook draft

## Rollback

| Cenário               | Acção                             |
| --------------------- | --------------------------------- |
| OTel perf overhead    | 10% sampling prod                 |
| Cardinality explosion | Label discipline doc              |
| Container build fail  | Revert Dockerfile; fix base image |

## Definition of Ready

- [ ] v1.4.0 tagged
- [ ] Staging environment defined
- [ ] Platform/SRE assigned
- [ ] OTel exporter endpoint configured

## Definition of Done

- [ ] ADR 0035–0036 **Accepted** merged
- [ ] Container builds and runs locally
- [ ] Trace ID in 100% request logs
- [ ] /ready fails when DB unreachable
- [ ] Zero OTel in domain layer
- [ ] Observability runbook draft

## Definition of Tested

- [ ] Integration: readiness probe tests
- [ ] Unit: logging format
- [ ] Smoke: docker-compose up health check
- [ ] api/middleware/ ≥80% coverage
- [ ] ≥250 tests

## Definition of Released

**N/A** — partial release v1.5 (no tag). Release criteria deferred to Sprint 11.

## Critérios para fechar a Sprint

1. Sprint goal demo: trace request → UC → DB; /ready fails when DB down
2. All P0 tasks Done
3. DoD + DoT satisfied
4. Retro completed
5. Sprint 11 backlog groomed (AI telemetry + fallback)
6. SRE sign-off on observability stack
