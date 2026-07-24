# Sprint 3 — Development Factory

## Metadados

| Campo        | Valor                    |
| ------------ | ------------------------ |
| Sprint ID    | MEP-S3                   |
| MIP Sprint   | 3                        |
| Exec Sprint  | EXEC-S1 (parte 1)        |
| Release alvo | v1.2.0 (1/2)             |
| Duração      | 2 semanas                |
| Gate         | G0 → G1 prep             |
| Tests target | ≥175                     |
| Owner        | Backend Lead + Architect |

> Sprint Development Factory · [MASTER_PROGRAM](../../MASTER_PROGRAM.md) · [Kanban](KANBAN_ENTERPRISE.md)

## Objetivo

Acceptar ADRs 0029–0030; implementar **Core Event Framework** — `DomainEventPublisher` port, outbox schema, UoW hook, serialization ACL — **sem activar bus/dispatch** (Sprint 4).

## Arquitetura afetada

| Camada         | Mudança                                                        |
| -------------- | -------------------------------------------------------------- |
| Domain         | Eventos alinhados ADR-0029; ports em `domain/ports/`           |
| Application    | `DomainEventPublisher` port; `EventDispatchService`            |
| Infrastructure | Outbox ORM, repository, `OutboxEventPublisher`, UoW SQLAlchemy |
| Presentation   | DI wiring; fail-fast prod config                               |
| ADRs           | 0029 Accepted, 0030 Accepted                                   |
| CI             | PostgreSQL service; pip-audit warn                             |

## Épicos

| ID   | Épico                                   | Owner        |
| ---- | --------------------------------------- | ------------ |
| E3.1 | ADR Reconciliation Pack                 | Architect    |
| E3.2 | DomainEventPublisher & dispatch context | Backend Lead |
| E3.3 | Outbox infrastructure                   | Backend      |
| E3.4 | UoW transaction boundary                | Backend      |
| E3.5 | Event serialization ACL v1              | Backend      |
| E3.6 | CI & engineering hardening              | Platform     |
| E3.7 | Documentation sync                      | Architect    |

## Features

| ID   | Feature                                          |
| ---- | ------------------------------------------------ |
| F3.1 | ADR-0029 Event naming reconciliation             |
| F3.2 | ADR-0030 Transactional outbox                    |
| F3.3 | DomainEventPublisher port                        |
| F3.4 | Outbox Alembic migration 002                     |
| F3.5 | OutboxEventPublisher adapter                     |
| F3.6 | SQLAlchemy UnitOfWork                            |
| F3.7 | EventSerializationACL + IntegrationEventEnvelope |
| F3.8 | PostgreSQL CI job                                |
| F3.9 | Prod fail-fast memory adapter guard              |

## User Stories

| ID    | Story                                              | SP  |
| ----- | -------------------------------------------------- | --- |
| US3.1 | Como arquitecto, quero ADRs 0029–0030 Accepted.    | 8   |
| US3.2 | Como use case, publico eventos via port após save. | 8   |
| US3.3 | Como SRE, CI valida PostgreSQL.                    | 5   |
| US3.4 | Como integrador, envelope wire v1 serializável.    | 5   |

## Tasks

| ID    | Task                               | P   |
| ----- | ---------------------------------- | --- |
| T3.1  | Draft + Accept ADR-0029            | P0  |
| T3.2  | Draft + Accept ADR-0030            | P0  |
| T3.3  | DomainEventPublisher port          | P0  |
| T3.4  | Outbox model + repository          | P0  |
| T3.5  | Migration 002_outbox_events        | P0  |
| T3.6  | OutboxEventPublisher adapter       | P0  |
| T3.7  | SQLAlchemy UoW + session repos     | P0  |
| T3.8  | EventSerializationACL all 9 events | P0  |
| T3.9  | CI postgres + pip-audit            | P0  |
| T3.10 | Docs + IMPLEMENTATION_VERSION bump | P1  |

## Dependências

| Upstream        | Status      |
| --------------- | ----------- |
| v1.1.0 Sprint 2 | ✅ Required |
| ADR-0013 EDA    | ✅ Accepted |
| ADR-0027 ports  | ✅ Accepted |

## Arquivos envolvidos

```
adr/0029-event-naming-reconciliation.md
adr/0030-transactional-outbox.md
src/atlas/project_brain/domain/ports/domain_event_publisher.py
src/atlas/project_brain/infrastructure/events/outbox_*.py
src/atlas/project_brain/infrastructure/persistence/sqlalchemy_unit_of_work.py
src/atlas/project_brain/api/dependencies.py
.github/workflows/ci.yml
tests/integration/atlas/project_brain/test_outbox_*.py
docs/sprints/prompts/S1-T*.md
```

## Componentes

| Componente            | Camada                     | Ação          |
| --------------------- | -------------------------- | ------------- |
| DomainEventPublisher  | domain/ports               | Create        |
| OutboxRepository      | infrastructure/events      | Create        |
| OutboxEventPublisher  | infrastructure/events      | Create        |
| EventSerializationACL | infrastructure/events      | Create        |
| SQLAlchemyUnitOfWork  | infrastructure/persistence | Create        |
| EventCollector        | application/services       | Refactor prep |

## DDD envolvidos

- **Aggregate:** ProjectBrain (unchanged behaviour; events collected)
- **VOs:** EventDispatchContext (new)
- **Ports:** DomainEventPublisher, UnitOfWork
- **Domain events:** All 9 PB events — naming per ADR-0029
- **Invariantes:** Events only after successful save (outbox same TX)

## Eventos

| Evento              | Acção Sprint 3                 |
| ------------------- | ------------------------------ |
| ProjectBrainCreated | Serialize via ACL → outbox row |
| DocumentRegistered  | Idem                           |
| DecisionRecorded    | Idem                           |
| (+ 6 others)        | Catalog parity ADR-0029        |
| **Dispatch**        | ❌ Not in scope — Sprint 4     |

## Testes

| Tipo        | Escopo                          | Gate                    |
| ----------- | ------------------------------- | ----------------------- |
| Unit        | Port, ACL, mapper, UoW mock     | PR blocking             |
| Integration | Outbox PG/SQLite, migration 002 | `@pytest.mark.postgres` |
| Contract    | Port placement import-linter    | CI                      |
| Snapshot    | Event envelope (planned)        | PR                      |
| **Target**  | ≥175 tests, 0 fail              | Sprint close            |

## Code Review

- **Tipo PR:** Architecture + Feature
- **Reviewers:** 1 Backend + 1 **Architecture Reviewer** (mandatory)
- **Checklist:** [CODE_REVIEW_CHECKLIST](../../governance/templates/CODE_REVIEW_CHECKLIST.md) §17 Eventos, §5 Ports
- **Blockers:** Port outside domain/ports; dispatch before outbox; ADR missing

## Observabilidade

- Structured logs on outbox append (debug)
- Log correlation_id if middleware present (optional)
- Metrics: none required Sprint 3
- Error: domain exception → API mapping unchanged

## Rollback

| Cenário             | Acção                                 |
| ------------------- | ------------------------------------- |
| Bad merge           | Revert squash on develop              |
| Migration 002 fail  | `alembic downgrade -1`; hotfix branch |
| Outbox data corrupt | Truncate outbox_events (dev only)     |
| CI postgres flaky   | Retry job; fix service container      |

## Definition of Ready

- [x] v1.1.0 validated
- [ ] ADR-0029 draft reviewed
- [ ] Team capacity 4 FTE
- [ ] Sprint prompts S1-T001–T032 assigned
- [ ] PostgreSQL CI approach agreed

## Definition of Done

- [ ] ADR 0029–0030 **Accepted** merged
- [ ] Outbox + publisher port merged
- [ ] PG tests in CI green
- [ ] ≥175 tests; `make ci` green
- [ ] IMPLEMENTATION_VERSION → Sprint 3
- [ ] No REST breaking changes
- [ ] Validation report published

## Definition of Tested

- [ ] Unit: all new modules ≥80% coverage
- [ ] Integration: outbox round-trip PG + SQLite
- [ ] Contract: repository port tests pass
- [ ] Regression: 172+ existing tests pass
- [ ] `pytest -m postgres` not skipped in CI
- [ ] Test plan in every PR template filled

## Definition of Released

**N/A** — partial release v1.2 (no tag). Release criteria deferred to Sprint 4.

## Critérios para fechar a Sprint

1. Sprint goal demo: event → outbox row (no dispatch)
2. All P0 tasks Done
3. DoD + DoT satisfied
4. Retro completed
5. Sprint 4 backlog groomed (bus + handlers)
6. Architect sign-off on ADRs
