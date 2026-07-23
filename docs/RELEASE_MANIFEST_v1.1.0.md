# Release Manifest — v1.1.0

**Document type:** Release bill of materials  
**Release:** `v1.1.0`  
**Roadmap phase:** Phase 2 — Persistence  
**Sprint:** 2  
**Date:** 2026-07-22  
**Status:** Prepared (tag pending merge to `main`)  
**Package version:** `1.1.0` (`pyproject.toml`)  
**Git commit:** `0c9e30a` — `chore(release): prepare v1.1.0`  
**Branch:** `sprint-1/1.1a-shared-domain-foundation`

**Authority:** [REPOSITORY_RELEASE_GUIDE.md](../REPOSITORY_RELEASE_GUIDE.md) · [CHANGELOG.md](../CHANGELOG.md) · [SPRINT_2_VALIDATION.md](SPRINT_2_VALIDATION.md)

---

## 1. Release Summary

| Field | Value |
|-------|-------|
| **SemVer tag** | `v1.1.0` |
| **Architecture version** | 1.0 |
| **Implementation version** | Sprint 2 |
| **Documentation gate** | v1.3.2 corpus + Sprint 2 registry |
| **Bounded context** | `atlas/project_brain/` |
| **Breaking changes** | None (adapter swap at composition root only) |
| **Prior release** | Sprint 1.4 baseline (untagged `v1.0.0` retroactive in CHANGELOG) |
| **Next release** | `v1.2.0` — Phase 3 Messaging |

### Objective

Deliver **durable persistence** for Project Brain via SQLite (development/CI) and PostgreSQL (production) adapters, whole-aggregate snapshot mapping, Alembic migrations, and environment-driven repository selection — without modifying domain, application, or API router contracts.

---

## 2. Version Coordinates

| Stream | Identifier | Location |
|--------|------------|----------|
| Git SemVer | `v1.1.0` | Tag (pending) |
| Python package | `1.1.0` | `pyproject.toml` |
| Implementation registry | Sprint 2 | `docs/IMPLEMENTATION_VERSION.md` |
| Architecture | 1.0 | Bible + layer docs metadata |
| ADR (persistence) | ADR-0028 Accepted | `adr/0028-project-brain-persistence.md` |

---

## 3. Code Deliverables

### 3.1 Infrastructure — Persistence

| Path | Description |
|------|-------------|
| `src/atlas/project_brain/infrastructure/persistence/models.py` | `ProjectBrainRow` ORM model |
| `src/atlas/project_brain/infrastructure/persistence/base.py` | Engine/session factory, SQLite URL helper |
| `src/atlas/project_brain/infrastructure/persistence/migrations/` | Alembic env + `001_create_project_brains.py` |
| `src/atlas/project_brain/infrastructure/persistence/migrations/runner.py` | Shared `run_migrations()` |
| `src/atlas/project_brain/infrastructure/mappers/project_brain_mapper.py` | Aggregate snapshot v1 mapper |
| `src/atlas/project_brain/infrastructure/repositories/_sql_base.py` | Shared SQL repository logic |
| `src/atlas/project_brain/infrastructure/repositories/sqlite_project_brain_repository.py` | SQLite adapter |
| `src/atlas/project_brain/infrastructure/repositories/postgres_project_brain_repository.py` | PostgreSQL adapter |
| `src/atlas/project_brain/infrastructure/repositories/in_memory_project_brain_repository.py` | In-memory adapter (retained) |

### 3.2 Presentation — Composition Root

| Path | Description |
|------|-------------|
| `src/atlas/project_brain/api/dependencies.py` | `create_project_brain_repository()` factory + container wiring |
| `src/atlas/project_brain/api/app.py` | FastAPI application factory |
| `src/atlas/project_brain/api/routers/project_brain.py` | REST create/get endpoints |

### 3.3 Domain — Port (frozen)

| Path | Description |
|------|-------------|
| `src/atlas/project_brain/domain/ports/project_brain_repository.py` | Five-method repository port (ADR-0027) |

### 3.4 Makefile targets

| Target | Purpose |
|--------|---------|
| `make migrate` | Apply Alembic migrations |
| `make migrate-new MSG=...` | Create new Alembic revision |
| `make ci` | lint + typecheck + test + import-lint |

---

## 4. Runtime Configuration

| Variable | Values | Default |
|----------|--------|---------|
| `PE_REPOSITORY_ADAPTER` | `memory`, `sqlite`, `postgres` | `memory` |
| `SQLITE_DATABASE_PATH` | File path | `./data/project_brain.db` |
| `DATABASE_URL` | SQLAlchemy URL | Required when adapter is `postgres` |

### Database schema (`project_brains`)

| Column | Type | Notes |
|--------|------|-------|
| `id` | TEXT PK | `ProjectId` |
| `created_at` | TIMESTAMP | From aggregate |
| `updated_at` | TIMESTAMP | On save |
| `snapshot_version` | INTEGER | Mapper version (1) |
| `aggregate_data` | JSON / JSONB | Serialized aggregate |

---

## 5. Dependencies Added (Sprint 2)

| Package | Purpose |
|---------|---------|
| `sqlalchemy>=2.0` | ORM + engine |
| `alembic` | Migrations |
| `psycopg[binary]>=3` | PostgreSQL driver |

Existing: `fastapi>=0.115`, Python 3.12+.

---

## 6. Test Manifest

| Metric | Value |
|--------|-------|
| Total collected | 173 |
| Passing | 172 |
| Skipped | 1 (`@pytest.mark.postgres` — no `DATABASE_URL`) |
| Delta vs Sprint 1.4 | +31 |

### New / extended test modules

| Path | Scope |
|------|-------|
| `tests/unit/.../test_project_brain_mapper.py` | Mapper round-trip + edge cases |
| `tests/unit/.../test_repository_port_contract.py` | Parametrized port contract (InMemory, SQLite) |
| `tests/unit/.../test_postgres_project_brain_repository.py` | Postgres port contract (optional) |
| `tests/unit/.../api/test_dependencies.py` | Factory + container wiring |
| `tests/integration/.../test_api_integration.py` | End-to-end API (in-memory) |
| `tests/integration/.../test_api_persistence_integration.py` | SQLite restart survival |

### Coverage (infrastructure)

| Area | Line coverage |
|------|---------------|
| Mappers | 97% |
| Repositories | ~91% |
| Infrastructure total | 91% |

---

## 7. Quality Gates

| Gate | Result | Evidence |
|------|--------|----------|
| `make lint` | **PASS** | Ruff |
| `make typecheck` | **PASS** | MyPy strict — 265 files |
| `make test` | **PASS** | 172 passed, 1 skipped |
| `make import-lint` | **PASS** | 2 contracts kept |
| `make docs-check` | **PASS** | 12 tier-1 documents |
| Sprint 2 acceptance (13/13) | **PASS** | [SPRINT_2_VALIDATION.md](SPRINT_2_VALIDATION.md) |
| Sprint 2 closure gate | **GO** | [SPRINT_2_CLOSURE_REPORT.md](SPRINT_2_CLOSURE_REPORT.md) |
| Release candidate gate | **GO*** | [RELEASE_CANDIDATE_REPORT.md](RELEASE_CANDIDATE_REPORT.md) — post `0c9e30a` |

\* RC blockers resolved: clean tree, `CHANGELOG.md`, `pyproject.toml` → `1.1.0`.

---

## 8. Architecture Decision Records

| ADR | Title | Status |
|-----|-------|--------|
| [0027](../adr/0027-repository-port-placement.md) | Repository port placement | Accepted — port in `domain/ports/` |
| [0028](../adr/0028-project-brain-persistence.md) | Persistence technology | Accepted — SQLAlchemy 2.x, Alembic, SQLite/Postgres |

No new ADRs required for this release.

---

## 9. Documentation Manifest

### Release-specific

| Document | Purpose |
|----------|---------|
| [CHANGELOG.md](../CHANGELOG.md) | SemVer release notes |
| [RELEASE_MANIFEST_v1.1.0.md](RELEASE_MANIFEST_v1.1.0.md) | This manifest |
| [RELEASE_CANDIDATE_REPORT.md](RELEASE_CANDIDATE_REPORT.md) | RC gate audit |
| [SPRINT_2_VALIDATION.md](SPRINT_2_VALIDATION.md) | Sprint validation report |
| [SPRINT_2_CLOSURE_REPORT.md](SPRINT_2_CLOSURE_REPORT.md) | Sprint closure gate |
| [SPRINT_2_IMPLEMENTATION_PLAN.md](SPRINT_2_IMPLEMENTATION_PLAN.md) | Execution authority |
| [IMPLEMENTATION_VERSION.md](IMPLEMENTATION_VERSION.md) | Version registry |
| [DEVELOPMENT.md](../DEVELOPMENT.md) | Env vars, migrate, Postgres Docker |
| [REPOSITORY_RELEASE_GUIDE.md](../REPOSITORY_RELEASE_GUIDE.md) | GitFlow + tagging workflow |

### Tier-1 (Implementation Version = Sprint 2)

Per [DOCUMENTATION_MANIFEST.yaml](DOCUMENTATION_MANIFEST.yaml):

- `docs/DOCUMENTATION_GOVERNANCE.md`
- `docs/GOVERNANCE.md`
- `docs/architecture/README.md`
- `docs/architecture/API_ARCHITECTURE.md`
- `docs/architecture/APPLICATION_ARCHITECTURE.md`
- `docs/architecture/DOMAIN_ARCHITECTURE.md`
- `docs/architecture/INFRASTRUCTURE_ARCHITECTURE.md`
- `docs/c4/README.md`
- `docs/c4/01-system-context.md`
- `docs/c4/02-containers.md`
- `docs/c4/03-components.md`
- `docs/c4/04-code-organization.md`

---

## 10. Git Commit Manifest (Sprint 2 scope)

| Commit | Message |
|--------|---------|
| `f1eac02` | docs(adr): accept ADR-0028 Project Brain persistence technology |
| `739b364` | chore(deps): add SQLAlchemy, Alembic, and psycopg for Sprint 2 |
| `c9ac9d2` | feat(infrastructure): add persistence foundation for Sprint 2 |
| `5a26e03` | feat(infrastructure): add ProjectBrain aggregate snapshot mapper |
| `0308014` | feat(infrastructure): add SQLite Project Brain repository adapter |
| `5347352` | feat(persistence): complete Sprint 2 persistence implementation |
| `b6d49cd` | docs(release): close Sprint 2 and prepare v1.1.0 |
| `0c9e30a` | chore(release): prepare v1.1.0 |

**Commits ahead of `main`:** 23 (includes Sprint 1 implementation + architecture docs).

---

## 11. Explicitly Out of Scope

| Item | Deferred to |
|------|-------------|
| Domain event bus | Sprint 3 (`v1.2.0`) |
| Authentication / JWT | Sprint 4 |
| Bootstrap module (`src/bootstrap/`) | Phase 7 (ADR-0022) |
| Normalized DB schema | Out of scope — snapshot only |
| New REST endpoints | Future API sprints |
| PostgreSQL CI service job | Optional local/Docker gate |

---

## 12. Known Limitations

| ID | Limitation | Mitigation |
|----|------------|------------|
| L-01 | Postgres tests skip without `DATABASE_URL` | Run locally with Docker (see DEVELOPMENT.md) |
| L-02 | Domain events not persisted | By design — Sprint 2 snapshot only |
| L-03 | No git remote configured | Configure before push |
| L-04 | `develop` branch not yet bootstrapped | Create on release merge |
| L-05 | `v1.0.0` never tagged on `main` | Retroactive entry in CHANGELOG |

---

## 13. Release Checklist

| Step | Status |
|------|--------|
| Sprint 2 implementation complete | **Done** |
| Sprint 2 validation published | **Done** |
| CHANGELOG `[1.1.0]` entry | **Done** |
| `pyproject.toml` → `1.1.0` | **Done** |
| RC gate remediations | **Done** |
| Create `release/v1.1.0` branch | Pending |
| Merge to `main` | Pending |
| Annotated tag `v1.1.0` | Pending |
| Bootstrap `develop` | Pending |
| Push to remote | Pending |

---

## 14. Tag Command (reference)

```bash
git tag -a v1.1.0 -m "v1.1.0 — Phase 2 Persistence

SQLite and PostgreSQL repository adapters, Alembic migrations,
aggregate snapshot mapper, env-driven composition root.
173 tests (172 passing).
"
```

---

## 15. References

- [Roadmap 2.0 Phase 2](ROADMAP_2_0.md)
- [Infrastructure Architecture](architecture/INFRASTRUCTURE_ARCHITECTURE.md)
- [API Architecture — Sprint 2](architecture/API_ARCHITECTURE.md#sprint-2--persistent-repository)
- [Sprint 1.4 Validation](SPRINT_1.4_VALIDATION.md) (baseline)

---

## Document History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-07-22 | Initial release manifest for v1.1.0 |
