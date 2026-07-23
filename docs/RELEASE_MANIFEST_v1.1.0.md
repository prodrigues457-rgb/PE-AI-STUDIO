# Release Manifest — v1.1.0

**Document type:** Official release historical record  
**Role:** Release Manager  
**Project:** PE AI Studio — ATLAS / Project Brain  
**Status:** Prepared — tag pending GitFlow merge to `main`

**Authority reviewed:**

- [ARCHITECTURE_PHASE_CLOSURE.md](ARCHITECTURE_PHASE_CLOSURE.md)
- [SPRINT_2_VALIDATION.md](SPRINT_2_VALIDATION.md)
- [SPRINT_2_CLOSURE_REPORT.md](SPRINT_2_CLOSURE_REPORT.md)
- [IMPLEMENTATION_VERSION.md](IMPLEMENTATION_VERSION.md)
- [REPOSITORY_RELEASE_GUIDE.md](../REPOSITORY_RELEASE_GUIDE.md)
- [ROADMAP_2_0.md](ROADMAP_2_0.md) Phase 2
- [ADR Registry](../adr/README.md)

---

## Executive Summary

**v1.1.0** is the **first official SemVer implementation release** of PE AI Studio after Architecture Phase closure. It delivers **Roadmap Phase 2 — Persistence**: durable SQLite and PostgreSQL repository adapters, whole-aggregate snapshot mapping, Alembic migrations, and environment-driven adapter selection at the composition root — **without changing domain, application, or API router contracts**.

Architecture v1.0 remains **frozen**. Sprint 2 is **complete** (8/8 epics, 13/13 acceptance criteria). All quality gates are **green**. Git tag `v1.1.0` and merge to `main` are the remaining release-process steps.

| Dimension | Verdict |
|-----------|---------|
| Implementation readiness | **GO** |
| Documentation readiness | **GO** |
| Quality gates | **GO** |
| Git release execution | **PENDING** |

---

## Release Identity

| Field | Value |
|-------|-------|
| **Release name** | Phase 2 — Persistence |
| **Release version** | **v1.1.0** |
| **Release date** | **2026-07-22** |
| **Roadmap phase** | Phase 2 |
| **Sprint** | Sprint 2 |
| **Package version** | `1.1.0` (`pyproject.toml`) |
| **Architecture version** | **1.0** (frozen) |
| **Documentation version** | Closure Gate **v1.3.2** · Tier-1 Implementation Version **Sprint 2** |
| **Implementation version** | **Sprint 2** |
| **Git commit** | `83362e90d2a76f0c82079e75f1b25c00a107e18a` |
| **Git commit message** | `chore(release): finalize v1.1.0 release artifacts` |
| **Git branch (pre-release)** | `sprint-1/1.1a-shared-domain-foundation` |
| **Git tag** | **`v1.1.0`** — *pending annotated tag on `main`* |
| **Prior SemVer baseline** | Sprint 1.4 (`v1.0.0` retroactive — untagged on `main`) |
| **Next release** | `v1.2.0` — Phase 3 Messaging (Sprint 3) |
| **Bounded context** | `atlas/project_brain/` |

---

## Completed Epics (Sprint 2)

| Epic | Goal | Status |
|------|------|--------|
| **E1** | Sprint gate & dependencies | **Complete** |
| **E2** | Persistence foundation (ORM, engine, Alembic) | **Complete** |
| **E3** | Aggregate mapper (snapshot v1) | **Complete** |
| **E4** | SQLite adapter + shared SQL base | **Complete** |
| **E5** | PostgreSQL adapter + JSONB | **Complete** |
| **E6** | DI factory & env configuration | **Complete** |
| **E7** | Testing & quality | **Complete** |
| **E8** | Sprint close & release documentation | **Complete** |

---

## Completed Stories

| Epic | Story | Deliverable |
|------|-------|-------------|
| E1 | **S1.1** Accept ADR-0028 | `adr/0028-project-brain-persistence.md` Accepted |
| E1 | **S1.2** Branch & baseline | ≥142 baseline tests; integration branch |
| E1 | **S1.3** Dependencies | SQLAlchemy 2.x, Alembic, psycopg v3 |
| E2 | **S2.1** Storage model | `ProjectBrainRow` ORM model |
| E2 | **S2.2** Engine factory | `persistence/base.py` |
| E2 | **S2.3** Alembic setup | `001_create_project_brains.py` |
| E2 | **S2.4** Makefile targets | `make migrate`, `make migrate-new` |
| E3 | **S3.1** Snapshot schema | Snapshot version 1 field contract |
| E3 | **S3.2** Mapper to_row | `ProjectBrainMapper.to_row()` |
| E3 | **S3.3** Mapper to_aggregate | `ProjectBrainMapper.to_aggregate()` |
| E3 | **S3.4** Mapper tests | Round-trip + edge cases (97% coverage) |
| E4 | **S4.1** Shared SQL base | `_sql_base.py` |
| E4 | **S4.2** SQLite adapter | `SqliteProjectBrainRepository` |
| E4 | **S4.3** Adapter unit tests | Port contract + file survival |
| E5 | **S5.1** Postgres adapter | `PostgresProjectBrainRepository` |
| E5 | **S5.2** JSONB dialect | JSONB `aggregate_data` on PostgreSQL |
| E5 | **S5.3** Postgres tests | `@pytest.mark.postgres` optional suite |
| E6 | **S6.1** Repository factory | `create_project_brain_repository()` |
| E6 | **S6.2** Wire container | `configure_container()` env-driven |
| E6 | **S6.3** Env documentation | `DEVELOPMENT.md` env vars + Docker |
| E7 | **S7.1** Port contract suite | Parametrized InMemory + SQLite + Postgres |
| E7 | **S7.2** API integration (SQLite) | `test_api_persistence_integration.py` |
| E7 | **S7.3** DI tests | `test_dependencies.py` factory paths |
| E7 | **S7.5** Regression gate | 173 tests; `make ci` green |
| E8 | **S8.1** Validation report | `SPRINT_2_VALIDATION.md` |
| E8 | **S8.2** Registry update | `IMPLEMENTATION_VERSION.md` → Sprint 2 |
| E8 | **S8.3** Layer doc refresh | Infrastructure Architecture Sprint 2 |
| E8 | **S8.4** Quality gates | CI + docs-check green |
| E8 | **S8.5** Release artifacts | CHANGELOG, RC report, this manifest |

---

## Completed ADRs

### Accepted in this release cycle

| ADR | Title | Role in v1.1.0 |
|-----|-------|----------------|
| [ADR-0028](../adr/0028-project-brain-persistence.md) | Project Brain Persistence Technology | **Primary** — SQLAlchemy 2.x, Alembic, SQLite/Postgres |

### Honored (no change; governing implementation)

| ADR | Title | Role in v1.1.0 |
|-----|-------|----------------|
| [ADR-0027](../adr/0027-repository-port-placement.md) | Repository Port Placement | Port in `domain/ports/` |
| [ADR-0025](../adr/0025-presentation-layer.md) | Presentation Layer | Composition root in `api/dependencies.py` |
| [ADR-0022](../adr/0022-bootstrap-composition-root.md) | Bootstrap / Env Config | Interim env vars (`PE_REPOSITORY_ADAPTER`) |
| [ADR-0001](../adr/0001-clean-architecture-layers.md) | Four-Layer Structure | Layer boundaries preserved |
| [ADR-0026](../adr/0026-no-shared-contracts-layer.md) | No shared/contracts | Honored |

### Architecture Phase registry (0001–0027)

Continuous Accepted registry per [adr/README.md](../adr/README.md). Architecture Phase closed 2026-07-22; ADR-0028 extends registry to **0001–0028**.

---

## Architecture Changes

| Layer | Sprint 2 impact | v1.1.0 state |
|-------|-----------------|--------------|
| **Domain** | **None** — port frozen; no new imports | Unchanged invariants |
| **Application** | **None** — use case signatures frozen | 8 use cases unchanged |
| **Infrastructure** | **Major** — persistence stack | InMemory + SQLite + PostgreSQL + mapper + migrations |
| **Presentation** | **Minor** — composition root factory | Env-driven adapter selection |
| **Platform / other BCs** | **None** | Scaffold only |

### Architectural principles preserved

- Whole-aggregate snapshot persistence (no normalized tables)
- Hexagonal adapter swap at composition root only
- Dumb persistence — mapper owns translation
- No ORM models outside `infrastructure/`
- import-linter contracts kept (ai_gateway isolation; atlas ↔ design_critic)

---

## Infrastructure Changes

| Component | Path | Description |
|-----------|------|-------------|
| ORM model | `infrastructure/persistence/models.py` | `ProjectBrainRow` |
| Engine factory | `infrastructure/persistence/base.py` | Engine/session factory |
| Migrations | `infrastructure/persistence/migrations/` | Alembic + `001_create_project_brains.py` |
| Migration runner | `infrastructure/persistence/migrations/runner.py` | Shared `run_migrations()` |
| Mapper | `infrastructure/mappers/project_brain_mapper.py` | Snapshot v1 |
| SQL base | `infrastructure/repositories/_sql_base.py` | Shared CRUD |
| SQLite adapter | `infrastructure/repositories/sqlite_project_brain_repository.py` | Dev/CI persistence |
| Postgres adapter | `infrastructure/repositories/postgres_project_brain_repository.py` | Production persistence |
| Composition root | `api/dependencies.py` | `create_project_brain_repository()` |

### Runtime configuration

| Variable | Values | Default |
|----------|--------|---------|
| `PE_REPOSITORY_ADAPTER` | `memory`, `sqlite`, `postgres` | `memory` |
| `SQLITE_DATABASE_PATH` | File path | `./data/project_brain.db` |
| `DATABASE_URL` | SQLAlchemy URL | Required when `postgres` |

### Dependencies added

| Package | Version constraint |
|---------|-------------------|
| `sqlalchemy` | `>=2.0` |
| `alembic` | latest compatible |
| `psycopg[binary]` | `>=3` |

---

## Testing Summary

| Metric | Sprint 1.4 baseline | v1.1.0 | Delta |
|--------|---------------------|--------|-------|
| Tests collected | 142 | **173** | **+31** |
| Passing | 142 | **172** | +30 |
| Skipped | 0 | **1** | Postgres (no `DATABASE_URL`) |
| Failed | 0 | **0** | — |

### New / extended test modules

| Module | Scope |
|--------|-------|
| `test_project_brain_mapper.py` | Mapper round-trip + edge cases |
| `test_repository_port_contract.py` | Parametrized port contract |
| `test_postgres_project_brain_repository.py` | Postgres adapter (optional) |
| `test_dependencies.py` | Factory + container wiring |
| `test_api_integration.py` | End-to-end API |
| `test_api_persistence_integration.py` | SQLite restart survival |

### Acceptance criteria

**13/13 Pass** — full matrix in [SPRINT_2_VALIDATION.md](SPRINT_2_VALIDATION.md) §8.

---

## Coverage Summary

| Area | Line coverage | Target | Met |
|------|---------------|--------|-----|
| `infrastructure/mappers/` | **97%** | ≥95% | **Yes** |
| `infrastructure/repositories/` | **~91%** | ≥90% | **Yes** |
| **Infrastructure total** | **91%** | — | Strong |

Mapper gaps (non-blocking): unsupported snapshot version path, residual error-branch lines.

---

## CI Summary

| Gate | Command | Result |
|------|---------|--------|
| Lint | `make lint` (Ruff) | **PASS** |
| Type check | `make typecheck` (MyPy, 265 files) | **PASS** |
| Tests | `make test` (pytest) | **PASS** — 172 passed, 1 skipped |
| Import boundaries | `make import-lint` | **PASS** — 2 contracts kept |
| Full CI | `make ci` | **PASS** |
| Documentation Gate | `make docs-check` | **PASS** — 12 tier-1 documents |

CI workflow includes Documentation Gate as optional warning (`.github/workflows/ci.yml`).

---

## Documentation Summary

### Release artifacts (v1.1.0)

| Document | Purpose |
|----------|---------|
| [CHANGELOG.md](../CHANGELOG.md) | SemVer release notes `[1.1.0]` |
| [RELEASE_MANIFEST_v1.1.0.md](RELEASE_MANIFEST_v1.1.0.md) | This permanent historical record |
| [RELEASE_CANDIDATE_REPORT.md](RELEASE_CANDIDATE_REPORT.md) | RC gate audit |
| [SPRINT_2_VALIDATION.md](SPRINT_2_VALIDATION.md) | Sprint validation (13/13 AC) |
| [SPRINT_2_CLOSURE_REPORT.md](SPRINT_2_CLOSURE_REPORT.md) | Sprint closure gate (GO) |
| [SPRINT_2_IMPLEMENTATION_PLAN.md](SPRINT_2_IMPLEMENTATION_PLAN.md) | Execution authority |
| [IMPLEMENTATION_VERSION.md](IMPLEMENTATION_VERSION.md) | Version registry |
| [DEVELOPMENT.md](../DEVELOPMENT.md) | Env vars, migrate, Postgres Docker |
| [REPOSITORY_RELEASE_GUIDE.md](../REPOSITORY_RELEASE_GUIDE.md) | GitFlow workflow v2.0 |

### Tier-1 corpus (Implementation Version = Sprint 2)

Per [DOCUMENTATION_MANIFEST.yaml](DOCUMENTATION_MANIFEST.yaml) — 12 documents synced; `make docs-check` green.

### Architecture Phase closure (context)

| Record | Status |
|--------|--------|
| [ARCHITECTURE_PHASE_CLOSURE.md](ARCHITECTURE_PHASE_CLOSURE.md) | **CLOSED** 2026-07-22 |
| Documentation Closure Gate | **v1.3.2 GO** |
| ADR registry at phase close | 0001–0027 (+ ADR-0028 in Engineering) |

---

## Git Commit Manifest (Sprint 2 + release prep)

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
| `83362e9` | chore(release): finalize v1.1.0 release artifacts |

**Release tip:** `83362e9` · **Commits ahead of `main`:** 24 (includes Phase 1 implementation + architecture docs).

---

## Known Limitations

| ID | Limitation | Impact | Mitigation |
|----|------------|--------|------------|
| L-01 | Domain events not persisted | By design — snapshot only | Sprint 3 messaging |
| L-02 | Postgres tests skip without `DATABASE_URL` | CI runs SQLite only | Local Docker gate (`@pytest.mark.postgres`) |
| L-03 | No PostgreSQL CI service job | Postgres verified locally | Optional future CI job |
| L-04 | Interim env config (not full bootstrap) | ADR-0022 deferred | Phase 7 bootstrap module |
| L-05 | Single aggregate table (snapshot) | No query-optimized schema | Future ADR if normalized schema needed |
| L-06 | 6 REST endpoints deferred | Only create/get exposed | Future API sprints |
| L-07 | `platform` stdlib name shadowing | Test conftest workaround | ADR-0019 rename (long-term) |

---

## Deferred Work

| Item | Target | Reference |
|------|--------|-----------|
| Domain event bus dispatch | Sprint 3 / `v1.2.0` | [ROADMAP_2_0.md](ROADMAP_2_0.md) Phase 3 |
| Authentication / JWT | Sprint 4 / `v1.3.0` | Phase 4 |
| Observability (logging, metrics, tracing) | Sprint 5 | Phase 5 |
| Background jobs / message broker | Sprint 6 | Phase 6 |
| Bootstrap module full implementation | Phase 7 | ADR-0022 |
| Architecture Tests Gate (`make architecture`) | Phase 7 | ADR-0023 |
| Normalized DB schema | Out of scope | Snapshot persistence only |
| Remaining 6 use cases via REST | Future API sprints | API Architecture |
| Other bounded contexts business logic | Future sprints | Roadmap 2.0 |

### Release process (remaining)

| Step | Status |
|------|--------|
| Merge `release/v1.1.0` → `main` | Pending |
| Annotated tag `v1.1.0` | Pending |
| Bootstrap `develop` | Pending |
| Configure git remote + push | Pending |
| Tag `arch-v1.0.0` on `main` | Pending (Architecture Release) |
| Tag retroactive `v1.0.0` | Optional — CHANGELOG documents retroactively |

---

## Future ADRs

| ADR | Title | When | Condition |
|-----|-------|------|-----------|
| **ADR-0029** | Event publication pattern | Sprint 3 day 1 | Required before messaging code |
| **ADR-0030** | Transactional outbox | Sprint 3 | If persist + publish must be atomic |
| ADR-0013 | Event-driven inter-engine communication | Sprint 3 | **Implementação** |
| ADR-0019 | Platform services rename | Phase 7 | Disk rename pending |
| ADR-0022 | Bootstrap composition root | Phase 7 | Full YAML config |
| ADR-0023 | Architecture test suite | Phase 7 | `make architecture` gate |

---

## Sprint 3 Objectives (post v1.1.0)

**Precondition:** Tag `v1.1.0` on `main`. **Target release:** `v1.2.0`.

Per [ROADMAP_2_0.md](ROADMAP_2_0.md) Phase 3 and [SPRINT_2_CLOSURE_REPORT.md](SPRINT_2_CLOSURE_REPORT.md):

1. Accept **ADR-0029** (event publication pattern) before any code
2. Evaluate **ADR-0030** (transactional outbox) if atomic persist + publish required
3. Introduce `DomainEventPublisher` port in **application layer**
4. Implement in-process event bus infrastructure adapter
5. Use cases publish aggregate domain events after successful `save()`
6. Integration test: subscriber receives `ProjectBrainCreated`
7. Keep domain and API routers frozen unless ADR authorizes
8. Publish `SPRINT_3_VALIDATION.md` at sprint close

**Branch naming:** `feature/sprint-3-messaging` from `develop`.

---

## Release Metrics

### Composite scores (Release Manager assessment)

| Dimension | Score (0–10) | Weight | Weighted | Basis |
|-----------|--------------|--------|----------|-------|
| **Architecture score** | **9.5** | 25% | 2.38 | 10/10 Sprint 2 compliance; frozen layers honored |
| **Documentation score** | **9.0** | 20% | 1.80 | docs-check green; full release corpus |
| **Implementation score** | **9.5** | 30% | 2.85 | 13/13 AC; 8/8 epics; mapper 97% |
| **Repository health** | **6.5** | 15% | 0.98 | Local only; develop/tag pending |
| **Technical debt burden** | **7.5** | 10% | 0.75 | Known, documented, non-blocking |

**Composite release readiness score: 8.8 / 10**

Interpretation: **Implementation and quality ready for production tag.** Git release process execution is the remaining gap.

---

### Architecture score — detail

| Criterion | Score |
|-----------|-------|
| ADR compliance (0028, 0027, 0025) | 10/10 |
| Layer boundary preservation | 10/10 |
| Port frozen / adapter swap only | 10/10 |
| import-linter contracts | 10/10 |
| Whole-aggregate snapshot discipline | 10/10 |
| Architecture Phase closure honored | 9/10 |

**Architecture score: 9.5 / 10**

---

### Documentation score — detail

| Criterion | Score |
|-----------|-------|
| Tier-1 metadata sync (Sprint 2) | 10/10 |
| `make docs-check` | 10/10 |
| Sprint validation + closure reports | 10/10 |
| Release guide + CHANGELOG + manifest | 9/10 |
| Documentation Gate CI blocking | 7/10 (warning-only in CI) |

**Documentation score: 9.0 / 10**

---

### Implementation score — detail

| Criterion | Score |
|-----------|-------|
| Epic completion (8/8) | 10/10 |
| Acceptance criteria (13/13) | 10/10 |
| Test regression (0 failures) | 10/10 |
| Coverage targets met | 9/10 |
| Postgres CI optional skip | 8/10 |

**Implementation score: 9.5 / 10**

---

### Repository health — detail

| Criterion | Status | Score |
|-----------|--------|-------|
| Conventional Commits | High adoption | 9/10 |
| Linear feature narrative | Clean | 9/10 |
| `main` synchronized | **24 commits behind** | 4/10 |
| `develop` branch | **Absent** | 3/10 |
| SemVer tags | **None on main** | 3/10 |
| Remote configured | **None** | 3/10 |
| Working tree | Clean at `83362e9` | 10/10 |

**Repository health: 6.5 / 10**

---

### Technical debt — detail

| ID | Debt | Severity | Sprint 3+ owner |
|----|------|----------|-----------------|
| TD-01 | GitFlow not operational (`develop`, tags, remote) | Medium | Release Manager |
| TD-02 | ADR-0019 platform rename on disk | Medium | Phase 7 |
| TD-03 | ADR-0023 architecture tests not implemented | Medium | Phase 7 |
| TD-04 | Documentation Gate CI non-blocking | Low | Sprint 3 close |
| TD-05 | Domain events collected but not dispatched | Expected | Sprint 3 |
| TD-06 | Bootstrap module deferred (ADR-0022) | Medium | Phase 7 |
| TD-07 | `v1.0.0` never tagged on `main` | Low | Optional retroactive tag |

**Technical debt burden: 7.5 / 10** (lower = heavier debt; inverted scale where 10 = minimal blocking debt)

---

## Official Release Statement

> **PE AI Studio v1.1.0 — Phase 2 Persistence**
>
> First official implementation release following Architecture Phase closure. Delivers durable SQLite and PostgreSQL persistence for Project Brain with full quality gate compliance. Permanent historical record established by this manifest.
>
> **Release Manager sign-off:** Prepared for tag — pending GitFlow merge per [REPOSITORY_RELEASE_GUIDE.md](../REPOSITORY_RELEASE_GUIDE.md) §13.2.

**Date:** 2026-07-22  
**Git commit:** `83362e9`  
**Target tag:** `v1.1.0`

---

## References

- [Roadmap 2.0 Phase 2](ROADMAP_2_0.md#phase-2--persistence)
- [Infrastructure Architecture](architecture/INFRASTRUCTURE_ARCHITECTURE.md)
- [API Architecture — Sprint 2](architecture/API_ARCHITECTURE.md#sprint-2--persistent-repository)
- [Engineering Handoff](ENGINEERING_HANDOFF.md)
- [Architecture Quality Gates](ARCHITECTURE_QUALITY_GATES.md)

---

## Document History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-07-22 | Initial bill of materials |
| 2.0 | 2026-07-22 | Official Release Manager historical record — full gate review |
