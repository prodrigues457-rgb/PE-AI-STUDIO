# PE AI Studio — Development Guide

Sprint 0 engineering foundation. No business logic is implemented yet.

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
| `make test` | Run pytest |
| `make import-lint` | Verify architectural import boundaries |
| `make ci` | Run lint + typecheck + test + import-lint |
| `make tree` | Show `src/` folder structure |

## Project Structure

See [Software Architecture Bible](docs/Software_Architecture_Bible.md) Chapter 20 and [C4 Level 4](docs/c4/04-code-organization.md).

```
src/
├── shared/          # Shared kernel, DI, logging
├── platform/        # Studio Brain, Workflow, Human Actors, KR, Genome
├── atlas/           # Project Brain, Knowledge Model, Intent, Design Language
├── design_critic/
├── orion/
├── nexus/
├── lumen/
└── ai_gateway/
```

Each bounded context module contains empty `domain/`, `application/`, `infrastructure/`, and `api/` packages (where applicable).

## Tooling

| Tool | Config | Purpose |
|------|--------|---------|
| Ruff | `pyproject.toml` | Lint + format |
| MyPy | `pyproject.toml` | Strict type checking |
| Pytest | `pyproject.toml` | Tests |
| import-linter | `pyproject.toml` | Enforce layer boundaries (ADR-0001) |
| pre-commit | `.pre-commit-config.yaml` | Git hooks |
| EditorConfig | `.editorconfig` | Editor consistency |

## Logging

```python
from shared.infrastructure.logging import configure_logging, get_logger

configure_logging("INFO")
logger = get_logger("atlas.project_brain")
logger.info("Ready")
```

## Dependency Injection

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

Layer-level import-linter contracts (domain must not import ai_gateway) will be
expanded in Sprint 1. Sprint 0 uses bounded-context level contracts only.

## Constitution

Before writing business logic, read [docs/00_Constitution.md](docs/00_Constitution.md).

## Next Sprint

Sprint 1 implements Project Brain domain model (PRD-001). Wait for explicit approval before starting.
