# Changelog

All notable changes to PE AI Studio are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Planned

- Domain event bus and `DomainEventPublisher` port (Sprint 3 / `v1.2.0`)
- JWT authentication at HTTP boundary (Sprint 4 / `v1.3.0`)

---

## [1.1.0] — 2026-07-22

**Release name:** Phase 2 — Persistence  
**Roadmap phase:** 2  
**Sprint:** 2  
**Git commit:** `83362e9`

### Added

- `SqliteProjectBrainRepository` — file-backed SQLite adapter for development and CI
- `PostgresProjectBrainRepository` — production adapter with JSONB snapshot storage
- `_sql_base.py` — shared SQL save/get/exists/list/delete logic for SQLite and PostgreSQL
- `ProjectBrainMapper` — whole-aggregate snapshot translation (snapshot version 1)
- `ProjectBrainRow` ORM model and `project_brains` table schema
- Alembic migration `001_create_project_brains.py` under `infrastructure/persistence/migrations/`
- Shared `run_migrations()` helper in `persistence/migrations/runner.py`
- Engine and session factory in `persistence/base.py`
- `create_project_brain_repository()` — env-driven repository factory in `api/dependencies.py`
- `GetProjectBrainUseCase` and REST `GET /api/v1/project-brains/{project_id}` wiring
- FastAPI presentation layer — app factory, routers, request/response models, error handlers, response mappers
- Environment variables: `PE_REPOSITORY_ADAPTER`, `SQLITE_DATABASE_PATH`, `DATABASE_URL`
- Makefile targets: `make migrate`, `make migrate-new MSG=...`
- Runtime dependencies: SQLAlchemy 2.x, Alembic, psycopg v3
- [ADR-0028](adr/0028-project-brain-persistence.md) — Project Brain persistence technology (Accepted)
- `CHANGELOG.md`, `docs/RELEASE_MANIFEST_v1.1.0.md`, `docs/RELEASE_CANDIDATE_REPORT.md`

### Changed

- Composition root (`configure_container`) uses `create_project_brain_repository()` instead of hardcoded in-memory adapter
- `ProjectBrainRepository` port moved to `domain/ports/` per ADR-0027
- Application use cases import repository port from `domain/ports/` (import path only — signatures unchanged)
- `pyproject.toml` package version bumped to `1.1.0`
- README updated to Sprint 2 status and v1.1.0

### Improved

- Repository adapter swappability — same port, three adapters (InMemory, SQLite, PostgreSQL) with no use case changes
- Mapper test coverage extended to unsupported snapshot version and serialization edge cases (97% line coverage)
- Infrastructure line coverage increased to 91% overall
- Test suite expanded from 142 to 173 collected tests (+31)
- `DEVELOPMENT.md` expanded with env configuration, migration commands, and local PostgreSQL Docker setup

### Architecture

- Whole-aggregate snapshot persistence — no normalized tables (dumb persistence pattern)
- Domain and application layers unchanged for Sprint 2 — adapter swap at composition root only
- Port contract frozen at five methods: `save`, `get_by_id`, `exists`, `list`, `delete`
- ADR-0028 Accepted — SQLAlchemy 2.x, Alembic, SQLite + PostgreSQL adapters
- ADR-0027, ADR-0025, ADR-0022 (interim env config) honored
- import-linter contracts preserved — bounded contexts must not import `ai_gateway`; atlas must not import `design_critic` directly
- Sprint 2 acceptance criteria: **13/13 Pass**

### Infrastructure

- `infrastructure/persistence/` — ORM models, engine factory, Alembic env, initial migration
- `infrastructure/mappers/project_brain_mapper.py` — aggregate ↔ row translation; domain events cleared on load
- `infrastructure/repositories/sqlite_project_brain_repository.py` — runs Alembic on init
- `infrastructure/repositories/postgres_project_brain_repository.py` — fails fast when `DATABASE_URL` missing
- JSON column type on SQLite; JSONB on PostgreSQL for `aggregate_data`
- Default SQLite path: `./data/project_brain.db` (overridable via `SQLITE_DATABASE_PATH`)

### Documentation

- [SPRINT_2_VALIDATION.md](docs/SPRINT_2_VALIDATION.md) — sprint validation report
- [SPRINT_2_CLOSURE_REPORT.md](docs/SPRINT_2_CLOSURE_REPORT.md) — closure gate GO
- [SPRINT_2_IMPLEMENTATION_PLAN.md](docs/SPRINT_2_IMPLEMENTATION_PLAN.md) — execution authority
- [IMPLEMENTATION_VERSION.md](docs/IMPLEMENTATION_VERSION.md) — registry updated to Sprint 2
- [INFRASTRUCTURE_ARCHITECTURE.md](docs/architecture/INFRASTRUCTURE_ARCHITECTURE.md) — Sprint 2 implementation refresh
- Tier-1 architecture documents synced to Implementation Version Sprint 2
- [ROADMAP_2_0.md](docs/ROADMAP_2_0.md), [REPOSITORY_RELEASE_GUIDE.md](REPOSITORY_RELEASE_GUIDE.md), governance and handoff corpus
- Architecture Phase closure record — Engineering Phase entered 2026-07-22

### Testing

- Parametrized port contract suite — InMemory, SQLite, and optional PostgreSQL adapters
- `test_api_persistence_integration.py` — REST create/get survives app restart with SQLite backend
- `test_api_integration.py` — end-to-end API tests with composition root
- `test_dependencies.py` — factory paths, adapter selection, and container wiring
- `test_postgres_project_brain_repository.py` — Postgres contract tests with `@pytest.mark.postgres`
- `test_project_brain_mapper.py` — round-trip, full aggregate, unsupported version, type errors, naive datetime
- `test_get_project_brain_use_case.py` — query use case unit test
- `test_project_brain_router.py`, `test_app.py` — presentation layer unit tests
- SQLite file-backed persistence survival test (new repository instance reads same data)

### CI

- `make ci` green — lint (Ruff), typecheck (MyPy, 265 files), pytest, import-linter
- `make docs-check` green — 12 tier-1 documents validated
- `@pytest.mark.postgres` registered in `pyproject.toml` — skips when `DATABASE_URL` unset
- Documentation Gate added to GitHub Actions CI workflow as Phase 1 warning (`continue-on-error: true`)
- **172 tests passing**, 1 skipped (Postgres optional), 0 failures

### Known Issues

- PostgreSQL contract tests are skipped in CI when `DATABASE_URL` is not set — run locally with Docker (see `DEVELOPMENT.md`)
- No PostgreSQL service job in GitHub Actions — SQLite is the required CI persistence backend
- Domain events are collected on aggregates but **not persisted or dispatched** — deferred to Sprint 3 (`v1.2.0`)
- Full bootstrap module (`src/bootstrap/`) not implemented — interim env vars per ADR-0022
- Normalized database schema out of scope — snapshot-only persistence in this release
- Six application use cases remain unexposed via REST — create/get only
- Git tag `v1.1.0` and merge to `main` pending GitFlow release execution
- `develop` branch and git remote not yet configured
- Python stdlib `platform` module conflicts with `src/platform/` — test conftest bootstrap workaround (ADR-0019 rename deferred)

---

## [1.0.0] — 2026-07-22

**Release name:** Phase 1 — Project Brain Foundation  
**Roadmap phase:** 1  
**Sprint:** 1.4

### Added

- Project Brain domain layer — aggregate, entities, value objects, events, domain services
- Application layer — 8 use cases, commands, queries, DTOs
- `InMemoryProjectBrainRepository` adapter
- `ProjectBrainRepository` port (five methods)
- FastAPI REST API — `POST/GET /api/v1/project-brains`, `/health`, OpenAPI/Swagger
- Shared DI `Container` primitive and composition root pattern
- import-linter architectural boundary contracts
- Development tooling — Ruff, MyPy, pytest, pre-commit, `make ci`
- Architecture documentation v1.3.2 corpus and ADR registry (0001–0027)
- **142 tests** — domain, application, infrastructure, API

### Architecture

- Clean Architecture four-layer stack for `atlas/project_brain/`
- ADR-0025 Presentation Layer — `api/` package
- ADR-0003 Project Brain central aggregate
- Architecture v1.0 frozen — CTO-approved Bible and Constitution

---

[1.1.0]: https://github.com/pe-ai-studio/pe-ai-studio/releases/tag/v1.1.0
[1.0.0]: https://github.com/pe-ai-studio/pe-ai-studio/releases/tag/v1.0.0
