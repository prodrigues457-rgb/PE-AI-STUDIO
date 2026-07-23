# ADR-0022: Bootstrap Composition Root and Environment Config

## Status

Accepted

## Context

Cross-cutting composition concerns — dependency injection container, logging configuration, application settings, and startup lifecycle — were initially split between `shared/di/`, `shared/infrastructure/logging/`, and ad hoc wiring. This scatters the composition root and makes environment-specific configuration implicit.

A dedicated `bootstrap/` module and explicit `config/*.yaml` files centralize composition without polluting bounded contexts or the shared kernel domain layer.

This ADR was reserved during Sprint 0 correction planning and accepted at CTO approval (2026-07-22). Filed retroactively during ADR registry cleanup v2.0.

## Decision

1. **Create `src/bootstrap/`** as the application composition root module:
   - `container.py` — DI container (migrate from `shared/di/`)
   - `logging.py` — logging setup (migrate from `shared/infrastructure/logging/`)
   - `settings.py` — configuration loader
   - `startup.py` — application startup hooks
2. **Create `config/`** at repository root:
   - `development.yaml`, `production.yaml`, `testing.yaml`
3. **Environment selection** via `PE_ENV` variable; `bootstrap/settings.py` loads the matching file.
4. **Bounded contexts must not import `bootstrap/`** — only presentation entrypoints and integration tests wire through bootstrap.
5. **Presentation layer composition roots** (e.g. `api/dependencies.py`) may use bootstrap primitives but remain per–bounded-context wiring surfaces.

## Alternatives Considered

**Keep DI and logging in `shared/infrastructure/`.**
Rejected — shared kernel should not own application composition; bootstrap is explicitly outer-layer wiring.

**Single `.env` file only.**
Rejected — insufficient for multi-environment deployment; YAML config supports structured settings per ADR governance.

**One global composition root only — no per-BC `dependencies.py`.**
Rejected — each bounded context owns its use case wiring; bootstrap provides shared primitives only.

## Consequences

**Positive:**
- Single discoverable location for cross-cutting startup concerns.
- Environment configuration explicit and version-controlled.
- Enables removal of legacy `shared/di/` and logging migration path.

**Negative:**
- Migration touches tests, DEVELOPMENT.md, and all composition roots.
- Not yet implemented — legacy paths remain in code.

**Alignment:** Software Architecture Bible, Chapter 19 (Dependency Injection), Chapter 20 (Folder Organization); [ADR-0001](0001-clean-architecture-layers.md).

**Implementation status:** Pending — decision accepted; `src/bootstrap/` and `config/` not yet created.
