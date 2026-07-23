# PE AI Studio — Development Guide

**Current sprint:** 2 — Project Brain persistence layer complete  
**Status:** Domain, application, infrastructure (InMemory + SQLite + PostgreSQL), and API implemented for Project Brain; 173 tests (172 passing, 1 skipped)

## Requirements

- Python 3.12+
- pip
- make (optional, recommended)

## Setup

```bash
python3.12 -m venv .venv
source .venv/bin/activate
make install-dev
make pre-commit
```

## Commands

| Command | Description |
|---------|-------------|
| `make install-dev` | Install package in editable mode with dev tools |
| `make lint` | Run Ruff linter |
| `make format` | Auto-format with Ruff |
| `make typecheck` | Run MyPy strict mode |
| `make test` | Run pytest (173 tests) |
| `make migrate` | Apply Alembic migrations (Project Brain) |
| `make migrate-new MSG=...` | Create a new Alembic revision |
| `make import-lint` | Verify architectural import boundaries |
| `make ci` | Run lint + typecheck + test + import-lint |
| `make docs-check` | Documentation Gate — metadata, links, ADR refs (Phase 1) |
| `make tree` | Show `src/` folder structure |

## Project Structure

See [Software Architecture Bible](docs/Software_Architecture_Bible.md) Chapter 20, [C4 Level 4](docs/c4/04-code-organization.md), and [API Architecture](docs/architecture/API_ARCHITECTURE.md).

```
src/
├── shared/          # Shared kernel, DI container, domain errors/types
├── platform/        # Studio Brain, Workflow, Human Actors, KR, Genome (scaffold)
├── atlas/
│   └── project_brain/   # IMPLEMENTED — domain, application, infrastructure, api
├── design_critic/   # scaffold
├── orion/           # scaffold
├── nexus/           # scaffold
├── lumen/           # scaffold
└── ai_gateway/      # scaffold
```

### Project Brain (Sprint 1.4 — implemented)

```
src/atlas/project_brain/
├── domain/          # Aggregate, entities, value objects, events, domain services, ports
├── application/     # Commands, queries, DTOs, 8 use cases
├── infrastructure/  # InMemory, SQLite, PostgreSQL repositories; mapper; Alembic
└── api/             # FastAPI app, routers, models, mappers, composition root
```

All other bounded contexts retain layer package scaffolds only (`__init__.py`).

## Running the API

```python
from atlas.project_brain.api import create_app

app = create_app()
# uvicorn atlas.project_brain.api.app:create_app --factory
```

Endpoints:

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/health` | Liveness check |
| `POST` | `/api/v1/project-brains` | Create Project Brain |
| `GET` | `/api/v1/project-brains/{project_id}` | Get Project Brain |
| `GET` | `/docs` | Swagger UI |
| `GET` | `/openapi.json` | OpenAPI schema |

## Tooling

| Tool | Config | Purpose |
|------|--------|---------|
| Ruff | `pyproject.toml` | Lint + format |
| MyPy | `pyproject.toml` | Strict type checking |
| Pytest | `pyproject.toml` | Tests |
| import-linter | `pyproject.toml` | Enforce layer boundaries (ADR-0001) |
| pre-commit | `.pre-commit-config.yaml` | Git hooks |
| EditorConfig | `.editorconfig` | Editor consistency |

## Repository Adapter Configuration

Select the persistence backend via environment variables (interim config per ADR-0022):

| Variable | Values | Default |
|----------|--------|---------|
| `PE_REPOSITORY_ADAPTER` | `memory`, `sqlite`, `postgres` | `memory` |
| `SQLITE_DATABASE_PATH` | File path | `./data/project_brain.db` |
| `DATABASE_URL` | SQLAlchemy URL | Required when adapter is `postgres` |

Examples:

```bash
# In-memory (default)
PE_REPOSITORY_ADAPTER=memory make test

# SQLite file persistence
PE_REPOSITORY_ADAPTER=sqlite SQLITE_DATABASE_PATH=./data/project_brain.db uvicorn atlas.project_brain.api.app:create_app --factory

# PostgreSQL
export DATABASE_URL=postgresql+psycopg://pe:pe@localhost:5432/pe_ai_studio
export PE_REPOSITORY_ADAPTER=postgres
uvicorn atlas.project_brain.api.app:create_app --factory
```

### Migrations

Apply schema migrations before or at adapter startup (SQLite/Postgres adapters run Alembic on init):

```bash
make migrate
```

Create a new revision:

```bash
make migrate-new MSG="add example table"
```

### Local PostgreSQL (Docker)

```bash
docker run --name pe-postgres -e POSTGRES_USER=pe -e POSTGRES_PASSWORD=pe \
  -e POSTGRES_DB=pe_ai_studio -p 5432:5432 -d postgres:16

export DATABASE_URL=postgresql+psycopg://pe:pe@localhost:5432/pe_ai_studio
pytest -m postgres
```

Postgres contract tests are marked `@pytest.mark.postgres` and skip when `DATABASE_URL` is unset.

## Dependency Injection

Project Brain wires dependencies via the composition root in `api/dependencies.py`:

```python
from atlas.project_brain.api import create_app, create_container

container = create_container()  # reads PE_REPOSITORY_ADAPTER
app = create_app()
```

Shared container primitive:

```python
from shared.di import Container

container = Container()
container.register(MyPort, MyImplementation())
service = container.resolve(MyPort)
```

## Important: `platform` Package Name

Python ships a stdlib module named `platform` that conflicts with `src/platform/`.
Tests and import-linter use a bootstrap that prepends `src/` to `sys.path` before
stdlib resolution. When running tools manually, use:

```bash
PYTHONPATH=src pytest
python scripts/run_import_linter.py
```

Import-linter enforces bounded-context contracts (e.g., atlas must not import design_critic directly; bounded contexts must not import ai_gateway).

## Documentation Gate (Phase 1)

Validate architecture documentation before doc PRs and at sprint close:

```bash
make docs-check
```

Checks: metadata on Tier-1 docs, Implementation Version sync, ADR references, broken links, stale implementation markers (warnings).

**Phase 1:** Local + sprint-close gate. GitHub Actions runs docs-check as an **optional warning** (non-blocking). See [Documentation Governance](docs/DOCUMENTATION_GOVERNANCE.md).

## Constitution

Before writing business logic, read [docs/00_Constitution.md](docs/00_Constitution.md).

## Architecture Documentation

| Document | Purpose |
|----------|---------|
| [Architecture Index](docs/architecture/README.md) | Layer documentation hub |
| [Domain Architecture](docs/architecture/DOMAIN_ARCHITECTURE.md) | Domain Layer reference |
| [Application Architecture](docs/architecture/APPLICATION_ARCHITECTURE.md) | Application Layer reference |
| [Infrastructure Architecture](docs/architecture/INFRASTRUCTURE_ARCHITECTURE.md) | Infrastructure Layer reference |
| [API Architecture](docs/architecture/API_ARCHITECTURE.md) | Presentation Layer reference |
| [ADR-0025](adr/0025-presentation-layer.md) | Presentation Layer decisions |
| [Governance](docs/GOVERNANCE.md) | Process and hierarchy |
| [Documentation Governance](docs/DOCUMENTATION_GOVERNANCE.md) | Freshness and `make docs-check` |
| [Sprint 2 Validation](docs/SPRINT_2_VALIDATION.md) | Current implementation status |
| [Sprint 1.4 Validation](docs/SPRINT_1.4_VALIDATION.md) | Previous sprint baseline |
| [C4 Model](docs/c4/README.md) | Structural views |

## Next Sprint

Sprint 3 targets domain event bus / messaging per [Roadmap 2.0 Phase 3](docs/ROADMAP_2_0.md). Domain and application use case signatures remain unchanged; a `DomainEventPublisher` port adapter is added in infrastructure.
