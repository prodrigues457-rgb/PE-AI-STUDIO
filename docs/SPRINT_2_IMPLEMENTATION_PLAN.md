# Sprint 2 — Technical Execution Plan

**Document type:** Sprint execution plan — implementation only  
**Role:** Principal Engineer  
**Project:** PE AI Studio — ATLAS / Project Brain  
**Sprint goal:** Persistence Layer  
**Version:** 2.0  
**Date:** 2026-07-22  
**Status:** Ready for execution  
**Release target:** `v1.1.0` (Roadmap 2.0 Phase 2)

**Authority (implement — do not redesign):**

| Source | Use |
|--------|-----|
| [Infrastructure Architecture](architecture/INFRASTRUCTURE_ARCHITECTURE.md) | Adapter pattern, dumb persistence, package layout |
| [API Architecture — Sprint 2](architecture/API_ARCHITECTURE.md#sprint-2--persistent-repository) | Composition root swap only |
| [Domain Architecture](architecture/DOMAIN_ARCHITECTURE.md) | Port frozen; no domain changes |
| [ADR-0027](../adr/0027-repository-port-placement.md) | Port location |
| [ADR-0022](../adr/0022-bootstrap-composition-root.md) | Env config interim (full bootstrap Phase 7) |
| [Roadmap 2.0 Phase 2](ROADMAP_2_0.md#phase-2--persistence) | Scope boundary |
| [Sprint 1.4 Validation](SPRINT_1.4_VALIDATION.md) | Baseline: 142 tests |

---

## 1. Executive Summary

Sprint 2 **implements** approved architecture — it does not change it. The existing `ProjectBrainRepository` port receives two new infrastructure adapters (SQLite, PostgreSQL) plus mapper, migrations, and composition-root wiring. Domain, application, and API routers are **untouched**.

| In scope | Out of scope |
|----------|--------------|
| SQLite + PostgreSQL adapters | Domain/application edits |
| Mapper + Alembic migrations | Event bus (Phase 3) |
| DI factory + env config | Bootstrap module (ADR-0022 full) |
| Port contract + integration tests | Normalized DB schema |
| ADR-0028 acceptance | New REST endpoints |

---

## 2. Frozen Architecture Constraints

These are **non-negotiable** for Sprint 2:

```
Client → FastAPI → Use Cases → Domain → ProjectBrainRepository (port)
                                              ↑
                         InMemory | SQLite | PostgreSQL (adapter swap only)
```

| Rule | Reference |
|------|-----------|
| Port methods unchanged (5) | `domain/ports/project_brain_repository.py` |
| No ORM entities in domain | Infrastructure Architecture §Design Principles |
| Adapters in `infrastructure/repositories/` | Infrastructure Architecture §Internal Components |
| Migrations in `infrastructure/persistence/` | Infrastructure Architecture §Future Evolution |
| Composition root only imports concrete adapters | ADR-0025, ADR-0027 |
| Whole-aggregate snapshot persistence | Roadmap Phase 2; dumb persistence |

**Port contract (frozen):**

| Method | Semantics |
|--------|-----------|
| `save(aggregate)` | Upsert by aggregate id |
| `get_by_id(project_id)` | Aggregate or `None` |
| `exists(project_id)` | Boolean |
| `list()` | All aggregates (dev/test) |
| `delete(project_id)` | Remove; idempotent if missing |

---

## 3. Target Package Layout

Implement exactly this structure (scaffolds exist):

```
src/atlas/project_brain/infrastructure/
├── repositories/
│   ├── in_memory_project_brain_repository.py    # existing
│   ├── sqlite_project_brain_repository.py       # new
│   ├── postgres_project_brain_repository.py     # new
│   └── _sql_base.py                               # new (shared SQL logic, internal)
├── persistence/
│   ├── base.py                                    # engine/session factory
│   ├── models.py                                  # ORM row (infra only)
│   └── migrations/                                # Alembic
│       ├── env.py
│       └── versions/001_create_project_brains.py
└── mappers/
    └── project_brain_mapper.py
```

```
src/atlas/project_brain/api/
└── dependencies.py                                # factory + configure_container (modify)

tests/
├── unit/atlas/project_brain/infrastructure/
│   ├── test_in_memory_project_brain_repository.py
│   ├── test_project_brain_mapper.py               # new
│   ├── test_sqlite_project_brain_repository.py    # new
│   ├── test_postgres_project_brain_repository.py  # new (optional CI service)
│   └── test_repository_port_contract.py           # new (parametrized)
└── integration/atlas/project_brain/
    ├── test_api_integration.py                    # existing (in-memory)
    └── test_api_persistence_integration.py        # new (SQLite)
```

---

## 4. Epics, Stories, and Tasks

### Epic E1 — Sprint Gate & Dependencies

**Goal:** Lock persistence technology and prepare branch.

| Story | Tasks | Complexity |
|-------|-------|------------|
| **S1.1** Accept ADR-0028 | Draft ADR-0028 (SQLAlchemy 2.x, Alembic, psycopg v3, sqlite); CTO/architect review; merge | **S** |
| **S1.2** Branch & baseline | Create `feature/persistence-sqlite-adapter` from `develop`; confirm `make ci` green (≥142 tests) | **S** |
| **S1.3** Dependencies | Add to `pyproject.toml`: `sqlalchemy>=2.0`, `alembic`, `psycopg[binary]>=3` | **S** |

**Story S1.1 tasks:**

- [ ] T1.1.1 Write `adr/0028-project-brain-persistence.md`
- [ ] T1.1.2 Add ADR-0028 to `adr/README.md`
- [ ] T1.1.3 Update affected doc `Related ADRs` if needed

**Story S1.2 tasks:**

- [ ] T1.2.1 Merge Phase 1 / arch release prerequisites on `develop`
- [ ] T1.2.2 Open feature branch
- [ ] T1.2.3 Record baseline test count

**Story S1.3 tasks:**

- [ ] T1.3.1 Add runtime deps (SQLAlchemy only if drivers pulled transitively — verify)
- [ ] T1.3.2 `pip install -e ".[dev]"` verified locally

---

### Epic E2 — Persistence Foundation

**Goal:** Schema, ORM model, engine factory, Alembic.

| Story | Tasks | Complexity |
|-------|-------|------------|
| **S2.1** Storage model | Define `ProjectBrainRow` ORM model | **M** |
| **S2.2** Engine factory | `persistence/base.py` — create_engine, session scope | **M** |
| **S2.3** Alembic setup | Init Alembic; initial migration `project_brains` table | **M** |
| **S2.4** Makefile targets | `make migrate`, `make migrate-new MSG=...` | **S** |

**Table `project_brains` (approved design — implement as specified):**

| Column | Type | Notes |
|--------|------|-------|
| `id` | TEXT PK | `ProjectId` value |
| `created_at` | TIMESTAMP | From aggregate |
| `updated_at` | TIMESTAMP | On save |
| `snapshot_version` | INTEGER | Mapper version, start at `1` |
| `aggregate_data` | JSON / JSONB | Serialized aggregate |

**Story S2.1 tasks:**

- [ ] T2.1.1 Create `persistence/models.py` with `ProjectBrainRow`
- [ ] T2.1.2 No imports from domain entities into models (IDs as primitives only)

**Story S2.2 tasks:**

- [ ] T2.2.1 `create_engine_from_url(url: str) -> Engine`
- [ ] T2.2.2 Session context manager / factory used by adapters
- [ ] T2.2.3 SQLite URL helper (`sqlite:///{path}`)

**Story S2.3 tasks:**

- [ ] T2.3.1 `alembic init` under `persistence/migrations/`
- [ ] T2.3.2 Initial revision creating `project_brains`
- [ ] T2.3.3 Document upgrade command in DEVELOPMENT.md

**Story S2.4 tasks:**

- [ ] T2.4.1 Add Makefile targets
- [ ] T2.4.2 Add `data/` to `.gitignore`

---

### Epic E3 — Aggregate Mapper

**Goal:** Lossless aggregate ↔ row translation.

| Story | Tasks | Complexity |
|-------|-------|------------|
| **S3.1** Snapshot schema | Define JSON schema v1 for aggregate snapshot | **M** |
| **S3.2** Mapper to_row | `ProjectBrainMapper.to_row(aggregate) -> ProjectBrainRow` | **L** |
| **S3.3** Mapper to_aggregate | `ProjectBrainMapper.to_aggregate(row) -> ProjectBrain` | **L** |
| **S3.4** Mapper tests | Round-trip all entity types | **L** |

**Story S3.1 tasks:**

- [ ] T3.1.1 Document snapshot_version = 1 field meanings
- [ ] T3.1.2 Handle: branded types, datetimes (UTC ISO), enums, empty collections

**Story S3.2 / S3.3 tasks:**

- [ ] T3.2.1 Implement serialization for identity, client, workflow, brand profile
- [ ] T3.2.2 Serialize collections: documents, decisions, constraints, tasks, meetings, geometry refs
- [ ] T3.3.1 Reconstruct full `ProjectBrain` via factory/constructor paths (no bypass of invariants)
- [ ] T3.3.2 Do **not** persist domain events on aggregate (Sprint 2); clear events on load

**Story S3.4 tasks:**

- [ ] T3.4.1 Happy path: minimal aggregate round-trip
- [ ] T3.4.2 Full aggregate with all collection types populated
- [ ] T3.4.3 Edge cases: empty collections, None brand profile

**Complexity note:** Epic E3 is the **highest-risk** epic (~40% of sprint effort).

---

### Epic E4 — SQLite Adapter

**Goal:** Development and CI persistence adapter.

| Story | Tasks | Complexity |
|-------|-------|------------|
| **S4.1** Shared SQL base | Extract `_sql_base.py` with shared save/get/exists/list/delete | **M** |
| **S4.2** SQLite adapter | `SqliteProjectBrainRepository` | **M** |
| **S4.3** Adapter unit tests | SQLite file + `:memory:` fixtures | **M** |

**Story S4.1 tasks:**

- [ ] T4.1.1 Base class or module functions using mapper + session
- [ ] T4.1.2 `save`: upsert on conflict (PK id)
- [ ] T4.1.3 `delete`: idempotent

**Story S4.2 tasks:**

- [ ] T4.2.1 Implement class fulfilling port (structural typing)
- [ ] T4.2.2 Default path: `./data/project_brain.db` or env override

**Story S4.3 tasks:**

- [ ] T4.3.1 Run port contract tests against SQLite adapter
- [ ] T4.3.2 Test persistence survives new repository instance (file-backed)

---

### Epic E5 — PostgreSQL Adapter

**Goal:** Production persistence adapter.

| Story | Tasks | Complexity |
|-------|-------|------------|
| **S5.1** Postgres adapter | `PostgresProjectBrainRepository` using shared base | **S** |
| **S5.2** JSONB dialect | Use JSONB for `aggregate_data` on PostgreSQL | **S** |
| **S5.3** Postgres tests | Port contract against PostgreSQL (Docker/local) | **M** |

**Story S5.1 tasks:**

- [ ] T5.1.1 Thin wrapper over shared SQL base with `DATABASE_URL`
- [ ] T5.1.2 Fail fast if URL missing when adapter selected

**Story S5.2 tasks:**

- [ ] T5.2.1 Dialect-specific column type in models or migration

**Story S5.3 tasks:**

- [ ] T5.3.1 pytest marker `@pytest.mark.postgres` (skip if no DB)
- [ ] T5.3.2 Document Docker one-liner in DEVELOPMENT.md

---

### Epic E6 — Dependency Injection & Configuration

**Goal:** Runtime adapter selection at composition root.

| Story | Tasks | Complexity |
|-------|-------|------------|
| **S6.1** Repository factory | `create_project_brain_repository() -> ProjectBrainRepository` | **M** |
| **S6.2** Wire container | Update `configure_container()` | **S** |
| **S6.3** Env documentation | DEVELOPMENT.md env vars | **S** |

**Environment variables (interim — ADR-0022 deferred):**

| Variable | Values | Default |
|----------|--------|---------|
| `PE_REPOSITORY_ADAPTER` | `memory`, `sqlite`, `postgres` | `memory` |
| `DATABASE_URL` | SQLAlchemy URL | required if `postgres` |
| `SQLITE_DATABASE_PATH` | file path | `./data/project_brain.db` |

**Story S6.1 tasks:**

- [ ] T6.1.1 Factory reads env; raises clear error on invalid combo
- [ ] T6.1.2 Run migrations on SQLite/Postgres adapter init (or explicit migrate step — document choice)
- [ ] T6.1.3 Factory is **only** module importing concrete adapter classes (besides tests)

**Story S6.2 tasks:**

- [ ] T6.2.1 Replace hardcoded `InMemoryProjectBrainRepository()` with factory
- [ ] T6.2.2 All 8 use cases still share one repository instance

**Story S6.3 tasks:**

- [ ] T6.3.1 Document env vars and local PostgreSQL setup
- [ ] T6.3.2 Document CI recommendation: integration tests use `sqlite`

---

### Epic E7 — Testing & Quality

**Goal:** Port contract suite, integration tests, no regressions.

| Story | Tasks | Complexity |
|-------|-------|------------|
| **S7.1** Port contract suite | Parametrized tests for all adapters | **M** |
| **S7.2** API integration (SQLite) | `test_api_persistence_integration.py` | **M** |
| **S7.3** DI tests update | `test_dependencies.py` for factory paths | **S** |
| **S7.4** Test debt cleanup | Align `application/conftest.py` duplicate double | **S** |
| **S7.5** Regression gate | Full `make ci` + new test count | **S** |

**Story S7.1 tasks:**

- [ ] T7.1.1 Shared test class/methods: save, get, exists, list, delete
- [ ] T7.1.2 Run against InMemory, SQLite (Postgres optional)

**Story S7.2 tasks:**

- [ ] T7.2.1 POST project brain → new app instance → GET returns same data
- [ ] T7.2.2 Use `PE_REPOSITORY_ADAPTER=sqlite` + temp db path in fixture

**Story S7.4 tasks:**

- [ ] T7.4.1 Remove duplicate fake or delegate to `InMemoryProjectBrainRepository`

**Port contract test scenarios (minimum):**

1. Save and get_by_id round-trip
2. get_by_id returns None when missing
3. exists true/false
4. list returns all saved aggregates
5. delete removes; second delete no error
6. save overwrites existing id

---

### Epic E8 — Sprint Close

**Goal:** Validation, docs, release.

| Story | Tasks | Complexity |
|-------|-------|------------|
| **S8.1** Validation report | `docs/SPRINT_2_VALIDATION.md` | **S** |
| **S8.2** Registry update | `IMPLEMENTATION_VERSION.md` → Sprint 2 | **S** |
| **S8.3** Layer doc refresh | Infrastructure Architecture Sprint 2 row | **S** |
| **S8.4** Quality gates | `make ci` + `make docs-check` | **S** |
| **S8.5** Release | Merge to `develop` → `release/v1.1.0` → `main`; tag `v1.1.0` | **S** |

---

## 5. Acceptance Criteria

| ID | Criterion | Verification |
|----|-----------|--------------|
| AC-01 | ADR-0028 Accepted before implementation merge | ADR index |
| AC-02 | `SqliteProjectBrainRepository` implements all 5 port methods | Port contract tests |
| AC-03 | `PostgresProjectBrainRepository` implements all 5 port methods | Port contract tests |
| AC-04 | Mapper round-trip preserves aggregate state (all collections) | Mapper unit tests |
| AC-05 | REST create + get works with SQLite backend | Integration test |
| AC-06 | Domain layer zero new imports | import-linter + review |
| AC-07 | Application use case signatures unchanged | Diff review |
| AC-08 | `configure_container` selects adapter via `PE_REPOSITORY_ADAPTER` | DI unit tests |
| AC-09 | Alembic migration applies on SQLite and PostgreSQL | Manual / CI |
| AC-10 | `make ci` passes; no regression below 142 baseline tests | CI |
| AC-11 | `make docs-check` passes | Docs gate |
| AC-12 | No ORM model imports outside `infrastructure/` | Architecture review |
| AC-13 | DEVELOPMENT.md documents env vars and migrate commands | Doc review |

---

## 6. Implementation Order

Execute epics **sequentially**; stories within an epic mostly sequential except noted.

```mermaid
flowchart TD
    E1[E1 Gate and deps] --> E2[E2 Persistence foundation]
    E2 --> E3[E3 Mapper]
    E3 --> E4[E4 SQLite]
    E4 --> E5[E5 PostgreSQL]
    E4 --> E6[E6 DI and config]
    E5 --> E6
    E6 --> E7[E7 Testing]
    E7 --> E8[E8 Sprint close]
```

| Step | Epic | Deliverable checkpoint |
|------|------|------------------------|
| 1 | E1 | ADR-0028 accepted; branch open; deps installed |
| 2 | E2 | Migration runs; empty table exists |
| 3 | E3 | Mapper tests green |
| 4 | E4 | SQLite port contract green |
| 5 | E5 | Postgres port contract green (or skipped in CI with local gate) |
| 6 | E6 | Factory switches adapters; DI tests green |
| 7 | E7 | Integration test green; 142+ total tests |
| 8 | E8 | Validation report; tag `v1.1.0` |

**Parallel allowed:** E5 after E4 (Postgres can start once shared base exists). E6 can start after E4 (SQLite-only factory) then extend for Postgres.

---

## 7. Complexity Estimate

| Epic | Complexity | Relative effort |
|------|------------|-----------------|
| E1 Gate & deps | **S** | 5% |
| E2 Persistence foundation | **M** | 15% |
| E3 Mapper | **L** | 35% |
| E4 SQLite adapter | **M** | 15% |
| E5 PostgreSQL adapter | **S–M** | 10% |
| E6 DI & config | **M** | 10% |
| E7 Testing | **M** | 15% |
| E8 Sprint close | **S** | 5% |

**Overall sprint complexity:** **Large (L)** — ~3.5 weeks single engineer

**Story points (reference):** 26 points across 8 epics (Fibonacci: 8 epics × ~3 avg)

---

## 8. Dependencies

### 8.1 Hard (blocking)

| Dependency | Status |
|------------|--------|
| Phase 1 / Sprint 1.4 complete | Done (code merge may be pending) |
| `ProjectBrainRepository` port stable | Done |
| ADR-0027 port in `domain/ports/` | Done |
| Architecture docs Gate v1.3.2 | GO |
| `develop` branch available | Pending arch release |

### 8.2 Soft (parallel)

| Dependency | Sprint 2 handling |
|------------|-----------------|
| ADR-0022 bootstrap | Env vars only |
| ADR-0023 architecture tests | Not in Sprint 2 |
| Phase 3 messaging | Explicitly deferred |

### 8.3 Downstream (blocked until Sprint 2 done)

| Phase | Reason |
|-------|--------|
| Phase 3 Messaging | Requires durable persistence |
| Phase 4 Authentication | Actor storage benefits from DB |
| Phase 5 AI Orchestration | Extraction results need storage |

---

## 9. Risks

| ID | Risk | Likelihood | Impact | Mitigation |
|----|------|------------|--------|------------|
| R1 | Mapper data loss on round-trip | Medium | **Critical** | Epic E3 test matrix; snapshot_version |
| R2 | JSON datetime/enum serialization bugs | Medium | High | Explicit codecs; branded type tests |
| R3 | Scope creep to normalized tables | Medium | High | Reject — snapshot only per architecture |
| R4 | PostgreSQL CI unavailable | Medium | Low | SQLite required in CI; Postgres local/optional job |
| R5 | Migration not run in test fixtures | Medium | Medium | conftest runs `alembic upgrade head` |
| R6 | Breaking 142 baseline tests | Low | High | Run `make ci` after every epic |
| R7 | Accidental domain import of SQLAlchemy | Low | **Critical** | import-linter review; architecture review |
| R8 | Transaction scope insufficient for Phase 3 | Low | Medium | Document UoW extension; no premature build |

---

## 10. Definition of Done

Sprint 2 is **done** when all of the following are true:

### Code

- [ ] `SqliteProjectBrainRepository` and `PostgresProjectBrainRepository` merged
- [ ] `ProjectBrainMapper` merged with ≥95% mapper line coverage (target)
- [ ] Alembic initial migration merged
- [ ] Factory + `configure_container` merged
- [ ] Port contract tests pass for InMemory + SQLite (+ Postgres locally)

### Quality

- [ ] `make ci` green — **≥142** existing tests plus new tests passing
- [ ] `make docs-check` green
- [ ] No changes to `domain/` or `application/` except import path fixes (none expected)
- [ ] No changes to API routers or request/response models

### Governance

- [ ] ADR-0028 Accepted
- [ ] `docs/SPRINT_2_VALIDATION.md` published
- [ ] `docs/IMPLEMENTATION_VERSION.md` updated to Sprint 2
- [ ] Infrastructure Architecture Future Evolution row marked implemented

### Release

- [ ] Merged to `main` via `release/v1.1.0`
- [ ] Tag `v1.1.0` applied
- [ ] Roadmap Phase 2 Definition of Done satisfied ([ROADMAP_2_0.md](ROADMAP_2_0.md))

---

## 11. Out of Scope Reminder

Do **not** implement in Sprint 2:

- Domain or application layer changes
- Event bus / `DomainEventPublisher`
- JWT / authentication
- Bootstrap (`src/bootstrap/`) or YAML config
- New REST endpoints beyond existing create/get
- Unit-of-work / transactional outbox
- Query-optimized normalized schema
- `make architecture` / ADR-0023 tooling

---

## References

- [Roadmap 2.0 Phase 2](ROADMAP_2_0.md#phase-2--persistence)
- [Roadmap Executive Summary](ROADMAP_EXECUTIVE_SUMMARY.md)
- [Infrastructure Architecture](architecture/INFRASTRUCTURE_ARCHITECTURE.md)
- [API Architecture — Sprint 2](architecture/API_ARCHITECTURE.md#sprint-2--persistent-repository)
- [Architecture Quality Gates](ARCHITECTURE_QUALITY_GATES.md)
- [Repository Release Guide](../REPOSITORY_RELEASE_GUIDE.md)

---

## Document History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-07-22 | Initial architect plan |
| 2.0 | 2026-07-22 | Principal Engineer execution plan — Epics/Stories/Tasks; implement-only scope |
