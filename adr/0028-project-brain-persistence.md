# ADR-0028: Project Brain Persistence Technology

## Status

Accepted

## Context

Sprint 2 (Roadmap Phase 2 — Persistence) replaces the in-memory `ProjectBrainRepository` adapter with durable SQLite (development/CI) and PostgreSQL (production) adapters. The domain port ([ADR-0027](0027-repository-port-placement.md)) is frozen: five methods, whole-aggregate semantics.

Technology choices must satisfy:

- Clean Architecture: ORM and drivers confined to `infrastructure/`
- Whole-aggregate snapshot persistence (no normalized schema in Phase 2)
- Alembic-managed schema migrations
- Adapter swap at composition root only ([ADR-0025](0025-presentation-layer.md))
- Interim env-based configuration until ADR-0022 bootstrap lands in Phase 7

## Decision

1. **ORM:** SQLAlchemy **2.x** (declarative models, `session.execute` style).
2. **Migrations:** **Alembic** under `atlas/project_brain/infrastructure/persistence/migrations/`.
3. **SQLite driver:** built-in (`sqlite3` via SQLAlchemy URL `sqlite:///…`) for dev and CI.
4. **PostgreSQL driver:** **psycopg v3** (`psycopg[binary]>=3`).
5. **Storage model:** single table `project_brains` with JSON/JSONB `aggregate_data` column and `snapshot_version` integer (start at `1`).
6. **Mapper:** dedicated `ProjectBrainMapper` in `infrastructure/mappers/` — no ORM entity types in domain.
7. **Runtime selection:** `PE_REPOSITORY_ADAPTER` env var (`memory` | `sqlite` | `postgres`) at composition root; full bootstrap deferred per [ADR-0022](0022-bootstrap-composition-root.md).

## Alternatives Considered

**Raw SQL without ORM.**
Rejected — higher mapper boilerplate; Alembic integration weaker; no gain for snapshot-only schema.

**SQLAlchemy 1.x.**
Rejected — 2.x is current standard; async session not required in Sprint 2.

**asyncpg + async SQLAlchemy.**
Rejected — Sprint 2 uses synchronous adapters; async deferred to Phase 7 background jobs.

**Normalized relational schema (separate tables per entity).**
Rejected — violates dumb persistence and Phase 2 scope; snapshot-only per Roadmap 2.0.

**Django ORM / Tortoise / other ORM.**
Rejected — SQLAlchemy aligns with Python ecosystem and Alembic; no framework coupling.

**Peewee / sqlite3 stdlib only (no Postgres path).**
Rejected — PostgreSQL production adapter is a Sprint 2 deliverable.

## Consequences

**Positive:**
- Industry-standard stack with Alembic revision history.
- SQLite enables fast CI and local dev without external services.
- PostgreSQL JSONB supports production deployment.
- Domain and application layers remain unchanged.

**Negative:**
- SQLAlchemy adds dependency weight.
- Snapshot JSON grows with aggregate size; normalization deferred.
- Two dialect code paths (JSON vs JSONB) in infrastructure.

**Alignment:** [Infrastructure Architecture](../docs/architecture/INFRASTRUCTURE_ARCHITECTURE.md); Roadmap 2.0 Phase 2; [ADR-0027](0027-repository-port-placement.md).

**Related:** [ADR-0022](0022-bootstrap-composition-root.md) (env interim); Phase 3 messaging may add outbox table via new ADR.

**Implementação:** Sprint 2 — SQLite adapter, PostgreSQL adapter, mapper, Alembic initial migration.
