# PE AI Studio

Knowledge-first AI platform for architecture.

## Vision

- Read briefs, manuals and brandbooks before generating geometry.
- Preserve architect authorship.
- Rhino + Grasshopper are execution engines.

## Current Status (Sprint 2 — v1.1.0)

Project Brain is **fully implemented** across four Clean Architecture layers with **durable persistence**:

- **Domain** — aggregate, entities, value objects, events, domain services
- **Application** — 8 use cases, commands, queries, DTOs
- **Infrastructure** — InMemory, SQLite, and PostgreSQL repository adapters; Alembic migrations
- **Presentation** — FastAPI REST API with OpenAPI; env-driven composition root

**173 tests** (172 passing, 1 skipped) via `make ci`.

## Quick Start

See [DEVELOPMENT.md](DEVELOPMENT.md) for setup, commands, and API endpoints.

## Architecture Documentation

**Start here:** [Architecture Index](docs/architecture/README.md) — official landing page for architects.

| Document | Purpose |
|----------|---------|
| [Architecture Index](docs/architecture/README.md) | Full navigation — Bible, C4, ADRs, layers, governance |
| [Constitution](docs/00_Constitution.md) | Inviolable principles |
| [Software Architecture Bible](docs/Software_Architecture_Bible.md) | Architecture v1.0 specification |
| [Layer docs](docs/architecture/README.md#layer-architecture) | Domain · Application · Infrastructure · API |
| [C4 Model](docs/c4/README.md) | Structural views (4 levels) |
| [ADRs](adr/README.md) | Architecture Decision Records |
| [Sprint 2 Validation](docs/SPRINT_2_VALIDATION.md) | Current implementation status |
| [Sprint 1.4 Validation](docs/SPRINT_1.4_VALIDATION.md) | Previous sprint baseline |
| [Repository Release Guide](REPOSITORY_RELEASE_GUIDE.md) | GitFlow and SemVer release process |
| [Governance](docs/GOVERNANCE.md) | RFC → ADR → Implementação process |

## Next Sprint

Sprint 3 — domain event bus / messaging (Roadmap Phase 3). See [Roadmap 2.0](docs/ROADMAP_2_0.md).
