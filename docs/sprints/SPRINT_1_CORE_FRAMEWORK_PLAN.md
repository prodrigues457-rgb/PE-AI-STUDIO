# Sprint 1 — Core Framework (Event Infrastructure Foundation)

## Metadados do Sprint

| Campo            | Valor                                                                                                                                                                                                 |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Sprint ID**    | EXEC-S1                                                                                                                                                                                               |
| **MIP mapping**  | MIP Sprint 3 — ADR Pack & Event Foundation                                                                                                                                                            |
| **Release alvo** | v1.2.0 (parte 1/2 — fundação; bus activo na Sprint 2)                                                                                                                                                 |
| **Duração**      | 2 semanas (10 dias úteis)                                                                                                                                                                             |
| **Data início**  | 2026-08-04 _(indicativa)_                                                                                                                                                                             |
| **Data fim**     | 2026-08-15                                                                                                                                                                                            |
| **Objetivo**     | **Construção do Core Event Framework** — ports, outbox, envelope, UoW hook, ADRs, CI hardening                                                                                                        |
| **Baseline**     | v1.1.0 (Sprint 2 complete · 173 tests)                                                                                                                                                                |
| **Owner**        | Technical Project Manager                                                                                                                                                                             |
| **Sprint Goal**  | _Ao fim da Sprint 1, eventos de domínio podem ser persistidos atomicamente no outbox via `DomainEventPublisher`, ADRs 0029–0030 Accepted, PostgreSQL validado em CI, zero dispatch ainda (Sprint 2)._ |

**Referências:** [MASTER_IMPLEMENTATION_PLAN.md](../MASTER_IMPLEMENTATION_PLAN.md) · [DOMAIN_EVENTS_CATALOG.md](../DOMAIN_EVENTS_CATALOG.md) · [ADR-0013](../../adr/0013-event-driven-inter-engine-communication.md)

---

## Definition of Ready (Sprint)

- [x] v1.1.0 / Sprint 2 validation complete
- [x] Architecture APPROVED WITH RECOMMENDATIONS
- [ ] Sprint planning meeting held
- [ ] Team capacity: 4 engineers × 10 days
- [ ] ADR-0029 draft assigned to Architect

## Definition of Done (Sprint)

- [ ] ADR-0029 e ADR-0030 **Accepted** merged
- [ ] `DomainEventPublisher` port + `OutboxEventPublisher` adapter merged
- [ ] Outbox Alembic migration applies SQLite + PostgreSQL
- [ ] ≥8 novos testes; total ≥175; `make ci` green
- [ ] CI job PostgreSQL pass (postgres marker tests not skipped)
- [ ] IMPLEMENTATION_VERSION → Execution Sprint 1
- [ ] Nenhum breaking change REST
- [ ] Sprint 1 review + retro documentados

---

## Épicos

| ID       | Épico                           | Story Points | Owner        |
| -------- | ------------------------------- | ------------ | ------------ |
| EP-S1-01 | ADR & Governance                | 8            | Architect    |
| EP-S1-02 | Application Event Ports         | 13           | Backend Lead |
| EP-S1-03 | Outbox Infrastructure           | 21           | Backend      |
| EP-S1-04 | Transaction Boundary (UoW Hook) | 8            | Backend      |
| EP-S1-05 | Event Envelope & Serialization  | 8            | Backend      |
| EP-S1-06 | CI & Engineering Hardening      | 13           | Platform     |
| EP-S1-07 | Documentation Sync              | 5            | Architect    |
| EP-S1-08 | Sprint Close & Handoff          | 3            | TPM          |
|          | **Total**                       | **79 SP**    |              |

---

## User Stories

| ID       | Story                                                                                              | Épico    | SP  |
| -------- | -------------------------------------------------------------------------------------------------- | -------- | --- |
| US-S1-01 | Como arquitecto, quero ADRs 0029–0030 Accepted para fixar nomenclatura de eventos e padrão outbox. | EP-S1-01 | 8   |
| US-S1-02 | Como use case, quero publicar eventos via port após save sem conhecer outbox SQL.                  | EP-S1-02 | 8   |
| US-S1-03 | Como infra, quero outbox table com migration Alembic para persistência at-least-once.              | EP-S1-03 | 13  |
| US-S1-04 | Como eng, quero save + outbox insert na mesma transação SQLAlchemy.                                | EP-S1-04 | 8   |
| US-S1-05 | Como integrador, quero envelope wire schema v1 documentado e serializável.                         | EP-S1-05 | 5   |
| US-S1-06 | Como SRE, quero CI a correr testes PostgreSQL automaticamente.                                     | EP-S1-06 | 8   |
| US-S1-07 | Como developer, quero docs de navegação reflectindo Sprint 2 / v1.1 truth.                         | EP-S1-07 | 5   |
| US-S1-08 | Como TPM, quero handoff claro para Sprint 2 (In-Process Bus).                                      | EP-S1-08 | 3   |

---

# Tarefas Detalhadas

> **Convenções:** Estimativa = horas focadas · Complexidade: **S** ≤2h · **M** 2–4h · **L** 4–6h · Prioridade: **P0** crítico · **P1** importante · **P2** nice-to-have

---

## EP-S1-01 — ADR & Governance

### S1-T001 — Draft ADR-0029 Event Naming Reconciliation

| Campo                   | Valor                                                                                                                                                                                                                                                                  |
| ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **ID**                  | S1-T001                                                                                                                                                                                                                                                                |
| **Título**              | Draft ADR-0029 — Canonical Event Naming & Ownership                                                                                                                                                                                                                    |
| **Descrição**           | Redigir ADR-0029 reconciliando `DocumentRegistered` vs `DocumentIngested`, `WorkflowAdvanced` vs `ProjectStageAdvanced`, ownership `GeometryReferenceRegistered` (PB→NEXUS target), `KnowledgeScope` VO vs AR. Mapear cada evento PB aos IDs do DOMAIN_EVENTS_CATALOG. |
| **Dependências**        | —                                                                                                                                                                                                                                                                      |
| **Estimativa**          | 4h                                                                                                                                                                                                                                                                     |
| **Complexidade**        | M                                                                                                                                                                                                                                                                      |
| **Critérios de aceite** | Draft em `adr/0029-*.md`; secções Context/Decision/Alternatives/Consequences completas; referencia Bible §18 e Catalog                                                                                                                                                 |
| **Arquivos afetados**   | `adr/0029-event-naming-reconciliation.md` (new), `adr/README.md`                                                                                                                                                                                                       |
| **Testes necessários**  | N/A (doc)                                                                                                                                                                                                                                                              |
| **Reviewer**            | Chief Software Architect                                                                                                                                                                                                                                               |
| **Prioridade**          | P0                                                                                                                                                                                                                                                                     |
| **Labels**              | `adr`, `governance`, `events`                                                                                                                                                                                                                                          |
| **Milestone**           | v1.2.0                                                                                                                                                                                                                                                                 |
| **Story Points**        | 3                                                                                                                                                                                                                                                                      |
| **Tempo estimado**      | 4h                                                                                                                                                                                                                                                                     |

### S1-T002 — Review & Accept ADR-0029

| Campo                   | Valor                                                                                           |
| ----------------------- | ----------------------------------------------------------------------------------------------- |
| **ID**                  | S1-T002                                                                                         |
| **Título**              | CTO/Architect review — Accept ADR-0029                                                          |
| **Descrição**           | Sessão de review 60min; incorporar feedback; marcar Status **Accepted**; actualizar índice ADR. |
| **Dependências**        | S1-T001                                                                                         |
| **Estimativa**          | 2h                                                                                              |
| **Complexidade**        | S                                                                                               |
| **Critérios de aceite** | ADR-0029 Status=Accepted; `adr/README.md` index row added                                       |
| **Arquivos afetados**   | `adr/0029-event-naming-reconciliation.md`, `adr/README.md`                                      |
| **Testes necessários**  | `make docs-check` pass                                                                          |
| **Reviewer**            | CTO                                                                                             |
| **Prioridade**          | P0                                                                                              |
| **Labels**              | `adr`, `governance`                                                                             |
| **Milestone**           | v1.2.0                                                                                          |
| **Story Points**        | 1                                                                                               |
| **Tempo estimado**      | 2h                                                                                              |

### S1-T003 — Draft ADR-0030 Transactional Outbox Pattern

| Campo                   | Valor                                                                                                                                                             |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **ID**                  | S1-T003                                                                                                                                                           |
| **Título**              | Draft ADR-0030 — Transactional Outbox                                                                                                                             |
| **Descrição**           | Documentar decisão outbox: schema v1, same-transaction com aggregate save, dispatcher separado (Sprint 2), idempotency key = `event_id`, retenção, failure modes. |
| **Dependências**        | S1-T001 (event names stable)                                                                                                                                      |
| **Estimativa**          | 3h                                                                                                                                                                |
| **Complexidade**        | M                                                                                                                                                                 |
| **Critérios de aceite** | Draft completo; diagrama sequence save→outbox; explicit deferral of broker to v2.0                                                                                |
| **Arquivos afetados**   | `adr/0030-transactional-outbox.md` (new)                                                                                                                          |
| **Testes necessários**  | N/A                                                                                                                                                               |
| **Reviewer**            | Chief Software Architect                                                                                                                                          |
| **Prioridade**          | P0                                                                                                                                                                |
| **Labels**              | `adr`, `events`, `outbox`                                                                                                                                         |
| **Milestone**           | v1.2.0                                                                                                                                                            |
| **Story Points**        | 2                                                                                                                                                                 |
| **Tempo estimado**      | 3h                                                                                                                                                                |

### S1-T004 — Review & Accept ADR-0030

| Campo                   | Valor                                               |
| ----------------------- | --------------------------------------------------- |
| **ID**                  | S1-T004                                             |
| **Título**              | Accept ADR-0030                                     |
| **Descrição**           | Review arquitectural; Accept; update ADR index.     |
| **Dependências**        | S1-T003                                             |
| **Estimativa**          | 1.5h                                                |
| **Complexidade**        | S                                                   |
| **Critérios de aceite** | Status=Accepted; indexed                            |
| **Arquivos afetados**   | `adr/0030-transactional-outbox.md`, `adr/README.md` |
| **Testes necessários**  | `make docs-check`                                   |
| **Reviewer**            | CTO                                                 |
| **Prioridade**          | P0                                                  |
| **Labels**              | `adr`, `outbox`                                     |
| **Milestone**           | v1.2.0                                              |
| **Story Points**        | 1                                                   |
| **Tempo estimado**      | 1.5h                                                |

### S1-T005 — Update PRD-001 event names per ADR-0029

| Campo                   | Valor                                                                                                                                 |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| **ID**                  | S1-T005                                                                                                                               |
| **Título**              | Sync PRD-001 domain event names                                                                                                       |
| **Descrição**           | Actualizar FRs em PRD-001 para nomenclatura canónica (`DocumentRegistered`, `WorkflowAdvanced`); add deprecation notes for old names. |
| **Dependências**        | S1-T002                                                                                                                               |
| **Estimativa**          | 2h                                                                                                                                    |
| **Complexidade**        | S                                                                                                                                     |
| **Critérios de aceite** | PRD aligned with Catalog; no contradiction with code event class names                                                                |
| **Arquivos afetados**   | `docs/04_PRD/PRD_001_Project_Brain.md`                                                                                                |
| **Testes necessários**  | N/A                                                                                                                                   |
| **Reviewer**            | Product Owner                                                                                                                         |
| **Prioridade**          | P1                                                                                                                                    |
| **Labels**              | `documentation`, `events`                                                                                                             |
| **Milestone**           | v1.2.0                                                                                                                                |
| **Story Points**        | 1                                                                                                                                     |
| **Tempo estimado**      | 2h                                                                                                                                    |

---

## EP-S1-02 — Application Event Ports

### S1-T006 — Define DomainEventPublisher application port

| Campo                   | Valor                                                                                                                                                             |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **ID**                  | S1-T006                                                                                                                                                           |
| **Título**              | Create `DomainEventPublisher` Protocol                                                                                                                            |
| **Descrição**           | Port em `application/ports/` com método `publish(events: Sequence[DomainEvent]) -> None`. Sem imports infra. Documentar contrato: chamado após save bem-sucedido. |
| **Dependências**        | S1-T004                                                                                                                                                           |
| **Estimativa**          | 2h                                                                                                                                                                |
| **Complexidade**        | S                                                                                                                                                                 |
| **Critérios de aceite** | Port file exists; mypy strict pass; docstring references ADR-0030                                                                                                 |
| **Arquivos afetados**   | `src/atlas/project_brain/application/ports/domain_event_publisher.py` (new), `application/ports/__init__.py`                                                      |
| **Testes necessários**  | Import-linter; unit test mock implementation                                                                                                                      |
| **Reviewer**            | Backend Lead                                                                                                                                                      |
| **Prioridade**          | P0                                                                                                                                                                |
| **Labels**              | `core-framework`, `ports`, `events`                                                                                                                               |
| **Milestone**           | v1.2.0                                                                                                                                                            |
| **Story Points**        | 2                                                                                                                                                                 |
| **Tempo estimado**      | 2h                                                                                                                                                                |

### S1-T007 — Define EventDispatchContext value object

| Campo                   | Valor                                                                                                  |
| ----------------------- | ------------------------------------------------------------------------------------------------------ |
| **ID**                  | S1-T007                                                                                                |
| **Título**              | Create EventDispatchContext (aggregate_id, correlation_id)                                             |
| **Descrição**           | VO application-layer leve para metadata de dispatch; optional correlation_id UUID para tracing futuro. |
| **Dependências**        | S1-T006                                                                                                |
| **Estimativa**          | 2h                                                                                                     |
| **Complexidade**        | S                                                                                                      |
| **Critérios de aceite** | Frozen dataclass; no domain imports                                                                    |
| **Arquivos afetados**   | `src/atlas/project_brain/application/dto/event_dispatch_context.py` (new)                              |
| **Testes necessários**  | Unit: construction, immutability                                                                       |
| **Reviewer**            | Backend Lead                                                                                           |
| **Prioridade**          | P1                                                                                                     |
| **Labels**              | `core-framework`, `application`                                                                        |
| **Milestone**           | v1.2.0                                                                                                 |
| **Story Points**        | 1                                                                                                      |
| **Tempo estimado**      | 2h                                                                                                     |

### S1-T008 — Create EventDispatchService application service

| Campo                   | Valor                                                                                                                                                              |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **ID**                  | S1-T008                                                                                                                                                            |
| **Título**              | EventDispatchService — collect + publish orchestration                                                                                                             |
| **Descrição**           | Service que substitui uso directo de `EventCollector.collect()` discard: pull events from aggregate → call publisher. Manter `EventCollector.pull` logic reusable. |
| **Dependências**        | S1-T006                                                                                                                                                            |
| **Estimativa**          | 3h                                                                                                                                                                 |
| **Complexidade**        | M                                                                                                                                                                  |
| **Critérios de aceite** | Service unit-tested with mock publisher; events cleared from aggregate after publish call                                                                          |
| **Arquivos afetados**   | `src/atlas/project_brain/application/services/event_dispatch_service.py` (new), `event_collector.py` (refactor)                                                    |
| **Testes necessários**  | Unit: mock publisher receives correct events                                                                                                                       |
| **Reviewer**            | Backend Lead                                                                                                                                                       |
| **Prioridade**          | P0                                                                                                                                                                 |
| **Labels**              | `core-framework`, `application`, `events`                                                                                                                          |
| **Milestone**           | v1.2.0                                                                                                                                                             |
| **Story Points**        | 3                                                                                                                                                                  |
| **Tempo estimado**      | 3h                                                                                                                                                                 |

### S1-T009 — Register DomainEventPublisher in DI container

| Campo                   | Valor                                                                                                                     |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| **ID**                  | S1-T009                                                                                                                   |
| **Título**              | Wire DomainEventPublisher in composition root                                                                             |
| **Descrição**           | Register outbox adapter in `dependencies.py`; factory reads env; inject into use cases (prepare only — wire in Sprint 2). |
| **Dependências**        | S1-T015 (OutboxEventPublisher exists)                                                                                     |
| **Estimativa**          | 2h                                                                                                                        |
| **Complexidade**        | S                                                                                                                         |
| **Critérios de aceite** | Container resolves publisher; test in `test_dependencies.py`                                                              |
| **Arquivos afetados**   | `src/atlas/project_brain/api/dependencies.py`, `tests/unit/atlas/project_brain/api/test_dependencies.py`                  |
| **Testes necessários**  | Unit: DI resolution                                                                                                       |
| **Reviewer**            | Backend Lead                                                                                                              |
| **Prioridade**          | P0                                                                                                                        |
| **Labels**              | `di`, `core-framework`                                                                                                    |
| **Milestone**           | v1.2.0                                                                                                                    |
| **Story Points**        | 2                                                                                                                         |
| **Tempo estimado**      | 2h                                                                                                                        |

### S1-T010 — Add NullEventPublisher for tests

| Campo                   | Valor                                                                         |
| ----------------------- | ----------------------------------------------------------------------------- |
| **ID**                  | S1-T010                                                                       |
| **Título**              | NullEventPublisher no-op adapter                                              |
| **Descrição**           | Implementação in-memory no-op para testes existentes até Sprint 2 full wire.  |
| **Dependências**        | S1-T006                                                                       |
| **Estimativa**          | 1.5h                                                                          |
| **Complexidade**        | S                                                                             |
| **Critérios de aceite** | Used as default in unit tests; zero side effects                              |
| **Arquivos afetados**   | `src/atlas/project_brain/infrastructure/events/null_event_publisher.py` (new) |
| **Testes necessários**  | Unit: publish does nothing                                                    |
| **Reviewer**            | Backend                                                                       |
| **Prioridade**          | P1                                                                            |
| **Labels**              | `testing`, `events`                                                           |
| **Milestone**           | v1.2.0                                                                        |
| **Story Points**        | 1                                                                             |
| **Tempo estimado**      | 1.5h                                                                          |

---

## EP-S1-03 — Outbox Infrastructure

### S1-T011 — Design outbox table schema v1

| Campo                   | Valor                                                                                                                                                              |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **ID**                  | S1-T011                                                                                                                                                            |
| **Título**              | Outbox schema design document (inline ADR-0030 annex)                                                                                                              |
| **Descrição**           | Campos: `id`, `event_id` UUID UNIQUE, `event_type`, `aggregate_id`, `payload` JSON, `occurred_at`, `published_at` NULL, `created_at`. Indexes on unpublished rows. |
| **Dependências**        | S1-T004                                                                                                                                                            |
| **Estimativa**          | 2h                                                                                                                                                                 |
| **Complexidade**        | S                                                                                                                                                                  |
| **Critérios de aceite** | Schema reviewed by Architect; matches ADR-0030                                                                                                                     |
| **Arquivos afetados**   | `adr/0030-transactional-outbox.md` (appendix)                                                                                                                      |
| **Testes necessários**  | N/A                                                                                                                                                                |
| **Reviewer**            | Chief Software Architect                                                                                                                                           |
| **Prioridade**          | P0                                                                                                                                                                 |
| **Labels**              | `outbox`, `database`                                                                                                                                               |
| **Milestone**           | v1.2.0                                                                                                                                                             |
| **Story Points**        | 1                                                                                                                                                                  |
| **Tempo estimado**      | 2h                                                                                                                                                                 |

### S1-T012 — Create OutboxRow SQLAlchemy model

| Campo                   | Valor                                                                                                             |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------- |
| **ID**                  | S1-T012                                                                                                           |
| **Título**              | OutboxRow ORM model                                                                                               |
| **Descrição**           | Model em `infrastructure/persistence/models.py` ou módulo dedicado `outbox_models.py`. JSON/JSONB payload column. |
| **Dependências**        | S1-T011                                                                                                           |
| **Estimativa**          | 2h                                                                                                                |
| **Complexidade**        | S                                                                                                                 |
| **Critérios de aceite** | Model importable; mypy pass; no domain imports                                                                    |
| **Arquivos afetados**   | `src/atlas/project_brain/infrastructure/persistence/models.py` or `outbox/outbox_row.py`                          |
| **Testes necessários**  | Unit: model metadata                                                                                              |
| **Reviewer**            | Backend Lead                                                                                                      |
| **Prioridade**          | P0                                                                                                                |
| **Labels**              | `outbox`, `sqlalchemy`                                                                                            |
| **Milestone**           | v1.2.0                                                                                                            |
| **Story Points**        | 2                                                                                                                 |
| **Tempo estimado**      | 2h                                                                                                                |

### S1-T013 — Alembic migration 002_create_outbox_events

| Campo                   | Valor                                                                                                   |
| ----------------------- | ------------------------------------------------------------------------------------------------------- |
| **ID**                  | S1-T013                                                                                                 |
| **Título**              | Alembic revision — outbox table                                                                         |
| **Descrição**           | Migration `002_create_outbox_events.py`; upgrade/downgrade; JSON vs JSONB dialect per existing pattern. |
| **Dependências**        | S1-T012                                                                                                 |
| **Estimativa**          | 3h                                                                                                      |
| **Complexidade**        | M                                                                                                       |
| **Critérios de aceite** | `make migrate` applies on SQLite; manual verify PostgreSQL                                              |
| **Arquivos afetados**   | `src/atlas/project_brain/infrastructure/persistence/migrations/versions/002_create_outbox_events.py`    |
| **Testes necessários**  | Integration: migration up/down                                                                          |
| **Reviewer**            | Backend Lead                                                                                            |
| **Prioridade**          | P0                                                                                                      |
| **Labels**              | `alembic`, `outbox`, `migration`                                                                        |
| **Milestone**           | v1.2.0                                                                                                  |
| **Story Points**        | 3                                                                                                       |
| **Tempo estimado**      | 3h                                                                                                      |

### S1-T014 — Implement OutboxRepository

| Campo                   | Valor                                                                                                                      |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| **ID**                  | S1-T014                                                                                                                    |
| **Título**              | OutboxRepository — append + fetch unpublished                                                                              |
| **Descrição**           | Infra repository: `append(events, session)`, `fetch_unpublished(limit)`, `mark_published(ids)`. Session passed in for UoW. |
| **Dependências**        | S1-T012, S1-T013                                                                                                           |
| **Estimativa**          | 4h                                                                                                                         |
| **Complexidade**        | M                                                                                                                          |
| **Critérios de aceite** | Unit tests with SQLite session; idempotent on duplicate event_id                                                           |
| **Arquivos afetados**   | `src/atlas/project_brain/infrastructure/events/outbox_repository.py` (new)                                                 |
| **Testes necessários**  | Unit + integration SQLite                                                                                                  |
| **Reviewer**            | Backend Lead                                                                                                               |
| **Prioridade**          | P0                                                                                                                         |
| **Labels**              | `outbox`, `repository`                                                                                                     |
| **Milestone**           | v1.2.0                                                                                                                     |
| **Story Points**        | 5                                                                                                                          |
| **Tempo estimado**      | 4h                                                                                                                         |

### S1-T015 — Implement OutboxEventPublisher adapter

| Campo                   | Valor                                                                                                         |
| ----------------------- | ------------------------------------------------------------------------------------------------------------- |
| **ID**                  | S1-T015                                                                                                       |
| **Título**              | OutboxEventPublisher implements DomainEventPublisher                                                          |
| **Descrição**           | Adapter serializes DomainEvent → outbox row via EventSerializationACL; uses current session from UoW context. |
| **Dependências**        | S1-T006, S1-T014, S1-T018                                                                                     |
| **Estimativa**          | 4h                                                                                                            |
| **Complexidade**        | M                                                                                                             |
| **Critérios de aceite** | Implements port; integration test: publish writes row                                                         |
| **Arquivos afetados**   | `src/atlas/project_brain/infrastructure/events/outbox_event_publisher.py` (new)                               |
| **Testes necessários**  | Integration: event → outbox row                                                                               |
| **Reviewer**            | Backend Lead                                                                                                  |
| **Prioridade**          | P0                                                                                                            |
| **Labels**              | `outbox`, `adapter`, `core-framework`                                                                         |
| **Milestone**           | v1.2.0                                                                                                        |
| **Story Points**        | 5                                                                                                             |
| **Tempo estimado**      | 4h                                                                                                            |

### S1-T016 — OutboxRepository PostgreSQL integration test

| Campo                   | Valor                                                                        |
| ----------------------- | ---------------------------------------------------------------------------- |
| **ID**                  | S1-T016                                                                      |
| **Título**              | @pytest.mark.postgres outbox tests                                           |
| **Descrição**           | Port contract style tests for outbox against real PostgreSQL; mark postgres. |
| **Dependências**        | S1-T014, S1-T025 (CI PG)                                                     |
| **Estimativa**          | 3h                                                                           |
| **Complexidade**        | M                                                                            |
| **Critérios de aceite** | Tests pass locally with DATABASE_URL; pass in CI                             |
| **Arquivos afetados**   | `tests/integration/atlas/project_brain/test_outbox_postgres.py` (new)        |
| **Testes necessários**  | Self — postgres integration                                                  |
| **Reviewer**            | Platform Eng                                                                 |
| **Prioridade**          | P1                                                                           |
| **Labels**              | `postgres`, `outbox`, `testing`                                              |
| **Milestone**           | v1.2.0                                                                       |
| **Story Points**        | 3                                                                            |
| **Tempo estimado**      | 3h                                                                           |

---

## EP-S1-04 — Transaction Boundary (UoW Hook)

### S1-T017 — Define UnitOfWork port (minimal)

| Campo                   | Valor                                                                                               |
| ----------------------- | --------------------------------------------------------------------------------------------------- |
| **ID**                  | S1-T017                                                                                             |
| **Título**              | UnitOfWork port — session scope abstraction                                                         |
| **Descrição**           | Minimal port: `commit()`, `rollback()`, `session` property. Enables same-transaction save + outbox. |
| **Dependências**        | S1-T004                                                                                             |
| **Estimativa**          | 2h                                                                                                  |
| **Complexidade**        | S                                                                                                   |
| **Critérios de aceite** | Port in application/ports; no SQLAlchemy in application                                             |
| **Arquivos afetados**   | `src/atlas/project_brain/application/ports/unit_of_work.py` (new)                                   |
| **Testes necessários**  | Unit: mock UoW                                                                                      |
| **Reviewer**            | Architect                                                                                           |
| **Prioridade**          | P0                                                                                                  |
| **Labels**              | `uow`, `ports`, `core-framework`                                                                    |
| **Milestone**           | v1.2.0                                                                                              |
| **Story Points**        | 2                                                                                                   |
| **Tempo estimado**      | 2h                                                                                                  |

### S1-T018 — SqlAlchemyUnitOfWork adapter

| Campo                   | Valor                                                                                                                     |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| **ID**                  | S1-T018                                                                                                                   |
| **Título**              | SQLAlchemy UnitOfWork infrastructure adapter                                                                              |
| **Descrição**           | Wraps existing `session_scope` pattern; expose via port; thread session through repository + outbox.                      |
| **Dependências**        | S1-T017                                                                                                                   |
| **Estimativa**          | 4h                                                                                                                        |
| **Complexidade**        | M                                                                                                                         |
| **Critérios de aceite** | Integration test: commit persists both aggregate + outbox; rollback discards both                                         |
| **Arquivos afetados**   | `src/atlas/project_brain/infrastructure/persistence/sqlalchemy_unit_of_work.py` (new), `_sql_base.py` (refactor optional) |
| **Testes necessários**  | Integration: commit/rollback atomicity                                                                                    |
| **Reviewer**            | Backend Lead                                                                                                              |
| **Prioridade**          | P0                                                                                                                        |
| **Labels**              | `uow`, `sqlalchemy`                                                                                                       |
| **Milestone**           | v1.2.0                                                                                                                    |
| **Story Points**        | 5                                                                                                                         |
| **Tempo estimado**      | 4h                                                                                                                        |

### S1-T019 — Refactor repository save to accept session (optional param)

| Campo                   | Valor                                                                                                                          |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| **ID**                  | S1-T019                                                                                                                        |
| **Título**              | Repository save() optional session parameter                                                                                   |
| **Descrição**           | Extend `_sql_base.save()` to accept optional session for UoW participation; backward compatible when None (creates own scope). |
| **Dependências**        | S1-T018                                                                                                                        |
| **Estimativa**          | 3h                                                                                                                             |
| **Complexidade**        | M                                                                                                                              |
| **Critérios de aceite** | All existing repository tests pass; new test with shared session                                                               |
| **Arquivos afetados**   | `src/atlas/project_brain/infrastructure/repositories/_sql_base.py`, port contract tests                                        |
| **Testes necessários**  | Regression: port contract suite                                                                                                |
| **Reviewer**            | Backend Lead                                                                                                                   |
| **Prioridade**          | P0                                                                                                                             |
| **Labels**              | `repository`, `uow`                                                                                                            |
| **Milestone**           | v1.2.0                                                                                                                         |
| **Story Points**        | 3                                                                                                                              |
| **Tempo estimado**      | 3h                                                                                                                             |

---

## EP-S1-05 — Event Envelope & Serialization

### S1-T020 — EventSerializationACL — domain event to JSON payload

| Campo                   | Valor                                                                                                                                        |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| **ID**                  | S1-T020                                                                                                                                      |
| **Título**              | EventSerializationACL v1                                                                                                                     |
| **Descrição**           | Mapper infra: `DomainEvent` → `dict` JSON-serializable; handle branded types (`ActorId`, `ProjectId`); schema_version=1 in envelope wrapper. |
| **Dependências**        | S1-T002                                                                                                                                      |
| **Estimativa**          | 4h                                                                                                                                           |
| **Complexidade**        | M                                                                                                                                            |
| **Critérios de aceite** | Round-trip for all 9 PB events; unknown event raises clear error                                                                             |
| **Arquivos afetados**   | `src/atlas/project_brain/infrastructure/events/event_serialization_acl.py` (new)                                                             |
| **Testes necessários**  | Unit: parametrized 9 events                                                                                                                  |
| **Reviewer**            | Backend Lead                                                                                                                                 |
| **Prioridade**          | P0                                                                                                                                           |
| **Labels**              | `serialization`, `events`, `acl`                                                                                                             |
| **Milestone**           | v1.2.0                                                                                                                                       |
| **Story Points**        | 3                                                                                                                                            |
| **Tempo estimado**      | 4h                                                                                                                                           |

### S1-T021 — IntegrationEventEnvelope dataclass (wire format)

| Campo                   | Valor                                                                                                                                    |
| ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| **ID**                  | S1-T021                                                                                                                                  |
| **Título**              | IntegrationEventEnvelope infrastructure DTO                                                                                              |
| **Descrição**           | Frozen dataclass: schema_version, event_id, event_type, aggregate_id, occurred_at, payload. Document in DOMAIN_EVENTS_CATALOG cross-ref. |
| **Dependências**        | S1-T020                                                                                                                                  |
| **Estimativa**          | 2h                                                                                                                                       |
| **Complexidade**        | S                                                                                                                                        |
| **Critérios de aceite** | Serializable to JSON; matches Catalog §1.1                                                                                               |
| **Arquivos afetados**   | `src/atlas/project_brain/infrastructure/events/integration_event_envelope.py` (new)                                                      |
| **Testes necessários**  | Unit: JSON dump/load                                                                                                                     |
| **Reviewer**            | Architect                                                                                                                                |
| **Prioridade**          | P1                                                                                                                                       |
| **Labels**              | `events`, `envelope`                                                                                                                     |
| **Milestone**           | v1.2.0                                                                                                                                   |
| **Story Points**        | 2                                                                                                                                        |
| **Tempo estimado**      | 2h                                                                                                                                       |

### S1-T022 — ProcessedEventStore schema + repository (foundation)

| Campo                   | Valor                                                                                                                                |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| **ID**                  | S1-T022                                                                                                                              |
| **Título**              | ProcessedEventStore table + repository stub                                                                                          |
| **Descrição**           | Migration 003 or combined; table `(event_id PK, processed_at)`; repository `is_processed`, `mark_processed`. Used Sprint 2 handlers. |
| **Dependências**        | S1-T013                                                                                                                              |
| **Estimativa**          | 3h                                                                                                                                   |
| **Complexidade**        | M                                                                                                                                    |
| **Critérios de aceite** | Migration applies; unit test idempotency check                                                                                       |
| **Arquivos afetados**   | `migrations/versions/003_*`, `infrastructure/events/processed_event_store.py`                                                        |
| **Testes necessários**  | Unit + migration test                                                                                                                |
| **Reviewer**            | Backend Lead                                                                                                                         |
| **Prioridade**          | P1                                                                                                                                   |
| **Labels**              | `idempotency`, `events`                                                                                                              |
| **Milestone**           | v1.2.0                                                                                                                               |
| **Story Points**        | 3                                                                                                                                    |
| **Tempo estimado**      | 3h                                                                                                                                   |

---

## EP-S1-06 — CI & Engineering Hardening

### S1-T023 — Add PostgreSQL service to GitHub Actions CI

| Campo                   | Valor                                                                                               |
| ----------------------- | --------------------------------------------------------------------------------------------------- |
| **ID**                  | S1-T023                                                                                             |
| **Título**              | CI — PostgreSQL service container                                                                   |
| **Descrição**           | Add `services.postgres` to ci.yml; set DATABASE_URL env; run `pytest -m postgres` as separate step. |
| **Dependências**        | —                                                                                                   |
| **Estimativa**          | 3h                                                                                                  |
| **Complexidade**        | M                                                                                                   |
| **Critérios de aceite** | CI green; postgres tests not skipped on PR                                                          |
| **Arquivos afetados**   | `.github/workflows/ci.yml`                                                                          |
| **Testes necessários**  | CI self-validation                                                                                  |
| **Reviewer**            | Platform Eng                                                                                        |
| **Prioridade**          | P0                                                                                                  |
| **Labels**              | `ci`, `postgres`, `platform`                                                                        |
| **Milestone**           | v1.2.0                                                                                              |
| **Story Points**        | 3                                                                                                   |
| **Tempo estimado**      | 3h                                                                                                  |

### S1-T024 — Add pip-audit step to CI (warn-only)

| Campo                   | Valor                                                                                     |
| ----------------------- | ----------------------------------------------------------------------------------------- |
| **ID**                  | S1-T024                                                                                   |
| **Título**              | CI — pip-audit dependency scan                                                            |
| **Descrição**           | Install pip-audit; run against prod deps; continue-on-error initially per security audit. |
| **Dependências**        | —                                                                                         |
| **Estimativa**          | 2h                                                                                        |
| **Complexidade**        | S                                                                                         |
| **Critérios de aceite** | Step runs on PR; report visible in logs                                                   |
| **Arquivos afetados**   | `.github/workflows/ci.yml`, optionally `pyproject.toml` dev deps                          |
| **Testes necessários**  | CI run                                                                                    |
| **Reviewer**            | Security / Platform                                                                       |
| **Prioridade**          | P1                                                                                        |
| **Labels**              | `ci`, `security`                                                                          |
| **Milestone**           | v1.2.0                                                                                    |
| **Story Points**        | 2                                                                                         |
| **Tempo estimado**      | 2h                                                                                        |

### S1-T025 — Production fail-fast config guard

| Campo                   | Valor                                                                                                                                 |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| **ID**                  | S1-T025                                                                                                                               |
| **Título**              | Fail-fast when PE_ENV=production + memory adapter                                                                                     |
| **Descrição**           | In `create_project_brain_repository()`, raise clear error if `PE_ENV=production` and adapter is `memory`. Document in DEVELOPMENT.md. |
| **Dependências**        | —                                                                                                                                     |
| **Estimativa**          | 2h                                                                                                                                    |
| **Complexidade**        | S                                                                                                                                     |
| **Critérios de aceite** | Unit test raises; DEVELOPMENT.md updated                                                                                              |
| **Arquivos afetados**   | `src/atlas/project_brain/api/dependencies.py`, `DEVELOPMENT.md`, `tests/unit/.../test_dependencies.py`                                |
| **Testes necessários**  | Unit: ValueError on prod+memory                                                                                                       |
| **Reviewer**            | Backend Lead                                                                                                                          |
| **Prioridade**          | P1                                                                                                                                    |
| **Labels**              | `config`, `production-safety`                                                                                                         |
| **Milestone**           | v1.2.0                                                                                                                                |
| **Story Points**        | 2                                                                                                                                     |
| **Tempo estimado**      | 2h                                                                                                                                    |

### S1-T026 — Add PE_EVENT_BUS_ADAPTER env placeholder

| Campo                   | Valor                                                                                             |
| ----------------------- | ------------------------------------------------------------------------------------------------- |
| **ID**                  | S1-T026                                                                                           |
| **Título**              | Config placeholder PE_EVENT_BUS_ADAPTER                                                           |
| **Descrição**           | Document env var; validate allowed values (`noop`, `in_process` future); default `noop` Sprint 1. |
| **Dependências**        | S1-T009                                                                                           |
| **Estimativa**          | 1.5h                                                                                              |
| **Complexidade**        | S                                                                                                 |
| **Critérios de aceite** | DEVELOPMENT.md + validation in dependencies                                                       |
| **Arquivos afetados**   | `DEVELOPMENT.md`, `dependencies.py`                                                               |
| **Testes necessários**  | Unit: invalid value raises                                                                        |
| **Reviewer**            | Backend                                                                                           |
| **Prioridade**          | P2                                                                                                |
| **Labels**              | `config`, `events`                                                                                |
| **Milestone**           | v1.2.0                                                                                            |
| **Story Points**        | 1                                                                                                 |
| **Tempo estimado**      | 1.5h                                                                                              |

---

## EP-S1-07 — Documentation Sync

### S1-T027 — Update architecture/README.md to Sprint 2 truth

| Campo                   | Valor                                                                                          |
| ----------------------- | ---------------------------------------------------------------------------------------------- |
| **ID**                  | S1-T027                                                                                        |
| **Título**              | Fix Architecture Index stale content                                                           |
| **Descrição**           | Update "Current status" section: Sprint 2, 173 tests, PostgreSQL adapters, persistence layers. |
| **Dependências**        | —                                                                                              |
| **Estimativa**          | 2h                                                                                             |
| **Complexidade**        | S                                                                                              |
| **Critérios de aceite** | No mention Sprint 1.4 as current; links to SPRINT_2_VALIDATION                                 |
| **Arquivos afetados**   | `docs/architecture/README.md`                                                                  |
| **Testes necessários**  | `make docs-check`                                                                              |
| **Reviewer**            | Architect                                                                                      |
| **Prioridade**          | P0                                                                                             |
| **Labels**              | `documentation`                                                                                |
| **Milestone**           | v1.2.0                                                                                         |
| **Story Points**        | 1                                                                                              |
| **Tempo estimado**      | 2h                                                                                             |

### S1-T028 — Update GOVERNANCE.md ADR registry 0028

| Campo                   | Valor                                                                   |
| ----------------------- | ----------------------------------------------------------------------- |
| **ID**                  | S1-T028                                                                 |
| **Título**              | Sync GOVERNANCE ADR count + Sprint validation ref                       |
| **Descrição**           | Fix 0001–0027 → 0001–0030; Sprint 2 validation as implementation truth. |
| **Dependências**        | S1-T004                                                                 |
| **Estimativa**          | 1.5h                                                                    |
| **Complexidade**        | S                                                                       |
| **Critérios de aceite** | GOVERNANCE §2 accurate                                                  |
| **Arquivos afetados**   | `docs/GOVERNANCE.md`                                                    |
| **Testes necessários**  | `make docs-check`                                                       |
| **Reviewer**            | Architect                                                               |
| **Prioridade**          | P1                                                                      |
| **Labels**              | `documentation`, `governance`                                           |
| **Milestone**           | v1.2.0                                                                  |
| **Story Points**        | 1                                                                       |
| **Tempo estimado**      | 1.5h                                                                    |

### S1-T029 — Update INFRASTRUCTURE_ARCHITECTURE.md outbox section

| Campo                   | Valor                                                                            |
| ----------------------- | -------------------------------------------------------------------------------- |
| **ID**                  | S1-T029                                                                          |
| **Título**              | Document outbox in Infrastructure Architecture                                   |
| **Descrição**           | Add § Event Outbox referencing ADR-0030; update metadata Implementation Version. |
| **Dependências**        | S1-T015                                                                          |
| **Estimativa**          | 2h                                                                               |
| **Complexidade**        | S                                                                                |
| **Critérios de aceite** | Tier-1 metadata synced IMPLEMENTATION_VERSION                                    |
| **Arquivos afetados**   | `docs/architecture/INFRASTRUCTURE_ARCHITECTURE.md`                               |
| **Testes necessários**  | `make docs-check`                                                                |
| **Reviewer**            | Architect                                                                        |
| **Prioridade**          | P1                                                                               |
| **Labels**              | `documentation`, `outbox`                                                        |
| **Milestone**           | v1.2.0                                                                           |
| **Story Points**        | 1                                                                                |
| **Tempo estimado**      | 2h                                                                               |

---

## EP-S1-08 — Sprint Close & Handoff

### S1-T030 — Write SPRINT_1_VALIDATION.md

| Campo                   | Valor                                                                                             |
| ----------------------- | ------------------------------------------------------------------------------------------------- |
| **ID**                  | S1-T030                                                                                           |
| **Título**              | Sprint 1 validation report                                                                        |
| **Descrição**           | Document deliverables, metrics, AC checklist, deferred to Sprint 2 (bus dispatch, use case wire). |
| **Dependências**        | All P0 tasks                                                                                      |
| **Estimativa**          | 3h                                                                                                |
| **Complexidade**        | S                                                                                                 |
| **Critérios de aceite** | Report approved by Eng Lead + Architect                                                           |
| **Arquivos afetados**   | `docs/SPRINT_1_VALIDATION.md` (new)                                                               |
| **Testes necessários**  | N/A                                                                                               |
| **Reviewer**            | TPM                                                                                               |
| **Prioridade**          | P0                                                                                                |
| **Labels**              | `sprint-close`, `documentation`                                                                   |
| **Milestone**           | v1.2.0                                                                                            |
| **Story Points**        | 2                                                                                                 |
| **Tempo estimado**      | 3h                                                                                                |

### S1-T031 — Update IMPLEMENTATION_VERSION.md

| Campo                   | Valor                                             |
| ----------------------- | ------------------------------------------------- |
| **ID**                  | S1-T031                                           |
| **Título**              | Bump IMPLEMENTATION_VERSION to Execution Sprint 1 |
| **Descrição**           | Current Sprint 1; test count; next sprint 2 bus.  |
| **Dependências**        | S1-T030                                           |
| **Estimativa**          | 1h                                                |
| **Complexidade**        | S                                                 |
| **Critérios de aceite** | Tier-1 docs can sync on close                     |
| **Arquivos afetados**   | `docs/IMPLEMENTATION_VERSION.md`                  |
| **Testes necessários**  | `make docs-check`                                 |
| **Reviewer**            | Tech Lead                                         |
| **Prioridade**          | P0                                                |
| **Labels**              | `sprint-close`                                    |
| **Milestone**           | v1.2.0                                            |
| **Story Points**        | 1                                                 |
| **Tempo estimado**      | 1h                                                |

### S1-T032 — Sprint 2 backlog grooming handoff

| Campo                   | Valor                                                                              |
| ----------------------- | ---------------------------------------------------------------------------------- |
| **ID**                  | S1-T032                                                                            |
| **Título**              | Prepare Sprint 2 (In-Process Bus) backlog draft                                    |
| **Descrição**           | Create stub `SPRINT_2_PLAN.md` with MIP Sprint 4 epics; dependencies on S1 outbox. |
| **Dependências**        | S1-T030                                                                            |
| **Estimativa**          | 2h                                                                                 |
| **Complexidade**        | S                                                                                  |
| **Critérios de aceite** | Sprint 2 plan draft reviewed in retro                                              |
| **Arquivos afetados**   | `docs/sprints/SPRINT_2_PLAN.md` (new stub)                                         |
| **Testes necessários**  | N/A                                                                                |
| **Reviewer**            | TPM                                                                                |
| **Prioridade**          | P1                                                                                 |
| **Labels**              | `planning`, `sprint-close`                                                         |
| **Milestone**           | v1.2.0                                                                             |
| **Story Points**        | 1                                                                                  |
| **Tempo estimado**      | 2h                                                                                 |

---

# Resumo de Capacidade

| Métrica                    | Valor                                                       |
| -------------------------- | ----------------------------------------------------------- |
| Total tarefas              | **32**                                                      |
| Total story points         | **79 SP**                                                   |
| Tempo estimado total       | **~82h**                                                    |
| Equipa (4 devs × 10d × 6h) | **240h** capacity                                           |
| Buffer                     | **~158h (66%)** — adequado para reviews, ADR wait, unknowns |

---

# Kanban Completo — Sprint 1

## Colunas

`📋 Backlog` → `✅ Ready` → `🔵 In Progress` → `👀 In Review` → `✔️ Done` → `🚫 Blocked`

---

### 📋 Backlog (dependências não satisfeitas)

| ID      | Título                      | SP  | Prioridade | Depende de                |
| ------- | --------------------------- | --- | ---------- | ------------------------- |
| S1-T002 | Accept ADR-0029             | 1   | P0         | S1-T001                   |
| S1-T004 | Accept ADR-0030             | 1   | P0         | S1-T003                   |
| S1-T005 | Sync PRD-001 events         | 1   | P1         | S1-T002                   |
| S1-T007 | EventDispatchContext VO     | 1   | P1         | S1-T006                   |
| S1-T008 | EventDispatchService        | 3   | P0         | S1-T006                   |
| S1-T009 | DI wire publisher           | 2   | P0         | S1-T015                   |
| S1-T010 | NullEventPublisher          | 1   | P1         | S1-T006                   |
| S1-T011 | Outbox schema design        | 1   | P0         | S1-T004                   |
| S1-T012 | OutboxRow model             | 2   | P0         | S1-T011                   |
| S1-T013 | Alembic 002 outbox          | 3   | P0         | S1-T012                   |
| S1-T014 | OutboxRepository            | 5   | P0         | S1-T012, S1-T013          |
| S1-T015 | OutboxEventPublisher        | 5   | P0         | S1-T006, S1-T014, S1-T018 |
| S1-T016 | PG outbox integration test  | 3   | P1         | S1-T014, S1-T023          |
| S1-T017 | UnitOfWork port             | 2   | P0         | S1-T004                   |
| S1-T018 | SqlAlchemyUnitOfWork        | 5   | P0         | S1-T017                   |
| S1-T019 | Repository optional session | 3   | P0         | S1-T018                   |
| S1-T020 | EventSerializationACL       | 3   | P0         | S1-T002                   |
| S1-T021 | IntegrationEventEnvelope    | 2   | P1         | S1-T020                   |
| S1-T022 | ProcessedEventStore         | 3   | P1         | S1-T013                   |
| S1-T028 | Update GOVERNANCE           | 1   | P1         | S1-T004                   |
| S1-T029 | INFRASTRUCTURE doc outbox   | 1   | P1         | S1-T015                   |
| S1-T030 | SPRINT_1_VALIDATION.md      | 2   | P0         | All P0                    |
| S1-T031 | IMPLEMENTATION_VERSION bump | 1   | P0         | S1-T030                   |
| S1-T032 | Sprint 2 plan stub          | 1   | P1         | S1-T030                   |

---

### ✅ Ready (pode iniciar Day 1)

| ID      | Título                    | SP  | Owner     | Labels                |
| ------- | ------------------------- | --- | --------- | --------------------- |
| S1-T001 | Draft ADR-0029            | 3   | Architect | `adr`, `P0`           |
| S1-T003 | Draft ADR-0030            | 2   | Architect | `adr`, `P0`           |
| S1-T006 | DomainEventPublisher port | 2   | Dev-A     | `ports`, `P0`         |
| S1-T023 | CI PostgreSQL service     | 3   | Platform  | `ci`, `P0`            |
| S1-T024 | CI pip-audit              | 2   | Platform  | `security`, `P1`      |
| S1-T025 | Prod fail-fast guard      | 2   | Dev-B     | `config`, `P1`        |
| S1-T027 | Fix Architecture Index    | 1   | Dev-C     | `documentation`, `P0` |

---

### 🔵 In Progress

| ID  | Título             | SP  | Owner | Started |
| --- | ------------------ | --- | ----- | ------- |
| —   | _(vazio no Day 0)_ |     |       |         |

---

### 👀 In Review

| ID  | Título             | SP  | Reviewer |
| --- | ------------------ | --- | -------- |
| —   | _(vazio no Day 0)_ |     |          |

---

### ✔️ Done

| ID  | Título             | SP  |
| --- | ------------------ | --- |
| —   | _(vazio no Day 0)_ |     |

---

### 🚫 Blocked

| ID  | Título             | SP  | Blocker |
| --- | ------------------ | --- | ------- |
| —   | _(vazio no Day 0)_ |     |         |

---

## Kanban por Semana (fluxo recomendado)

### Semana 1 (Dias 1–5)

```mermaid
flowchart LR
    subgraph W1D1 [Dia 1-2]
        T001[S1-T001 ADR-0029 draft]
        T003[S1-T003 ADR-0030 draft]
        T023[S1-T023 CI Postgres]
        T027[S1-T027 Doc fix]
    end
    subgraph W1D3 [Dia 3-4]
        T002[S1-T002 Accept 0029]
        T004[S1-T004 Accept 0030]
        T006[S1-T006 Publisher port]
        T017[S1-T017 UoW port]
        T011[S1-T011 Schema design]
    end
    subgraph W1D5 [Dia 5]
        T012[S1-T012 OutboxRow]
        T013[S1-T013 Migration 002]
        T020[S1-T020 Serialization ACL]
    end
    W1D1 --> W1D3 --> W1D5
```

| Dia | Mover para In Progress             | Target Done               |
| --- | ---------------------------------- | ------------------------- |
| 1   | S1-T001, S1-T003, S1-T023, S1-T027 | —                         |
| 2   | S1-T006, S1-T024, S1-T025          | S1-T027, S1-T023          |
| 3   | S1-T002, S1-T011, S1-T017          | S1-T001, S1-T003          |
| 4   | S1-T004, S1-T012, S1-T020          | S1-T002, S1-T006, S1-T017 |
| 5   | S1-T013, S1-T014                   | S1-T004, S1-T011, S1-T012 |

### Semana 2 (Dias 6–10)

| Dia | In Progress                        | Target Done                                          |
| --- | ---------------------------------- | ---------------------------------------------------- |
| 6   | S1-T018, S1-T008                   | S1-T013, S1-T020                                     |
| 7   | S1-T019, S1-T015                   | S1-T014, S1-T018                                     |
| 8   | S1-T009, S1-T016, S1-T022          | S1-T019, S1-T015                                     |
| 9   | S1-T005, S1-T028, S1-T029, S1-T026 | S1-T009, S1-T016, S1-T021, S1-T022                   |
| 10  | S1-T030, S1-T031, S1-T032          | S1-T005, S1-T028, S1-T029, S1-T030, S1-T031, S1-T032 |

---

## Swimlanes (Kanban board layout)

| Lane                        | Tarefas                    |
| --------------------------- | -------------------------- |
| **Architecture / ADR**      | T001–T005, T011, T027–T029 |
| **Application Layer**       | T006–T010, T017            |
| **Infrastructure / Outbox** | T012–T016, T018–T022       |
| **Platform / CI**           | T023–T026                  |
| **Sprint Management**       | T030–T032                  |

---

## GitHub Milestone & Labels

**Milestone:** `v1.2.0 — Pulse (Sprint 1 Foundation)`

**Labels registry:**

| Label            | Cor sugerida | Uso               |
| ---------------- | ------------ | ----------------- |
| `sprint-1`       | `#0052CC`    | Todas as tarefas  |
| `core-framework` | `#5319E7`    | Framework eventos |
| `adr`            | `#B60205`    | ADRs              |
| `outbox`         | `#FBCA04`    | Outbox infra      |
| `ports`          | `#0E8A16`    | Hexagonal ports   |
| `uow`            | `#1D76DB`    | Unit of Work      |
| `ci`             | `#006B75`    | Pipeline          |
| `documentation`  | `#C5DEF5`    | Docs              |
| `P0`             | `#B60205`    | Blocker           |
| `P1`             | `#E99695`    | Important         |
| `P2`             | `#FEF2C0`    | Optional          |

---

## Explicitamente FORA de Sprint 1 (Sprint 2)

| Item                   | Razão                    |
| ---------------------- | ------------------------ |
| InProcessEventBus      | Requer outbox completo   |
| Use case wire (8 UCs)  | Requer bus               |
| ACL handlers KM/Studio | Requer bus               |
| Tag v1.2.0             | Após Sprint 2 bus activo |
| REST/API changes       | Sem breaking changes S1  |

---

## Riscos Sprint 1

| ID      | Risco                     | Prob. | Impacto | Mitigação                      | Owner     |
| ------- | ------------------------- | ----- | ------- | ------------------------------ | --------- |
| R-S1-01 | ADR review delay          | Média | Alto    | Book review Day 3 latest       | Architect |
| R-S1-02 | UoW refactor breaks tests | Média | Médio   | Port contract regression first | Dev-B     |
| R-S1-03 | CI PG flaky               | Baixa | Médio   | Health check wait in workflow  | Platform  |
| R-S1-04 | Scope creep → bus in S1   | Alta  | Alto    | TPM enforce out-of-scope list  | TPM       |

---

## Cerimónias

| Cerimónia         | Quando  | Duração |
| ----------------- | ------- | ------- |
| Sprint Planning   | Dia 0   | 2h      |
| Daily standup     | Diário  | 15min   |
| ADR review        | Dia 2–3 | 1h      |
| Mid-sprint review | Dia 5   | 30min   |
| Sprint Review     | Dia 10  | 1h      |
| Retro             | Dia 10  | 45min   |

---

**Documento preparado por:** Technical Project Manager  
**Aprovação pendente:** Engineering Lead · Chief Software Architect
