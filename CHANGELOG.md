# Changelog

All notable changes to PE AI Studio follow [Semantic Versioning](https://semver.org/).

## [1.1.0] — 2026-07-22

### Added

- SQLite and PostgreSQL `ProjectBrainRepository` adapters
- `ProjectBrainMapper` aggregate snapshot persistence (v1)
- Alembic migrations and `make migrate` targets
- `create_project_brain_repository()` factory with `PE_REPOSITORY_ADAPTER`
- API persistence integration tests
- `@pytest.mark.postgres` optional contract tests

### Changed

- Composition root selects repository adapter via environment variables
- `ProjectBrainRepository` port location: `domain/ports/` (ADR-0027)

### Documentation

- Sprint 2 validation and closure reports
- Infrastructure Architecture Sprint 2 refresh
- Implementation Version registry → Sprint 2

## [1.0.0] — 2026-07-22

### Added

- Project Brain four-layer stack (domain, application, infrastructure, API)
- 8 application use cases; REST create/get endpoints
- In-memory repository adapter
- 142 tests (Sprint 1.4 baseline)
