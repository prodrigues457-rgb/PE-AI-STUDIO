# Infrastructure Architecture

## Document Metadata

| Field | Value |
|-------|-------|
| **Version** | 1.0 |
| **Status** | Active |
| **Architecture Version** | 1.0 |
| **Implementation Version** | Sprint 2 |
| **Related Sprint** | 2 |
| **Related ADRs** | ADR-0001, ADR-0006, ADR-0012, ADR-0013, ADR-0014, ADR-0025, ADR-0027, ADR-0028 |
| **Owner** | Infrastructure architecture team |
| **Last Reviewed** | 2026-07-22 |

**Document type:** Official architecture reference  
**Scope:** Infrastructure Layer — Project Brain bounded context (Sprint 2)  
**Audience:** Senior engineers, architects, technical leads  
**Parent references:** [Software Architecture Bible](../Software_Architecture_Bible.md), [C4 Level 4 — Code Organization](../c4/04-code-organization.md), [ADR-0001](../../adr/0001-clean-architecture-layers.md)

---

## Purpose

The Infrastructure Layer is the **adapter ring** of a bounded context. For Project Brain, it fulfills technical promises the application makes through its ports — persisting aggregates, and in future sprints, integrating with databases, parsers, AI gateways, and message brokers.

Its sole responsibility is to **implement ports with concrete technology**:

- Provide repository adapters that materialize aggregate persistence
- Isolate vendor SDKs, ORM libraries, and network clients from inner layers
- Enable swappable implementations without changing domain or application code
- Wire into the composition root — never into route handlers or use case constructors directly

Infrastructure **must not contain business rules**. If deleting an adapter and replacing it with another technology changes what the system *means*, business logic has leaked outward.

---

## Non-goals

### Define business invariants

Repository adapters store and retrieve aggregates — they do not validate workflow rules, authorship, or decision immutability.

**Why elsewhere:** [Domain Architecture](DOMAIN_ARCHITECTURE.md).

### Be imported by domain or application (except via ports)

Use cases depend on `ProjectBrainRepository` Protocol — not on `InMemoryProjectBrainRepository` class.

**Why elsewhere:** Dependency Inversion at the composition root ([ADR-0025](../../adr/0025-presentation-layer.md)).

### Expose HTTP endpoints

Infrastructure implements technical capabilities; presentation exposes them over HTTP.

**Why elsewhere:** [API Architecture](API_ARCHITECTURE.md).

### Leak ORM entities into domain

No SQLAlchemy models, Django models, or document schemas in domain packages. Adapters translate between storage representation and domain aggregates internally.

**Why elsewhere:** Repository pattern ([ADR-0001](../../adr/0001-clean-architecture-layers.md)).

### Call domain behavior to "fix" data

Adapters must not invoke aggregate mutation methods during load/save to repair invalid state. Invalid persisted state is an infrastructure error surfaced to application layer.

**Why elsewhere:** Aggregate owns consistency; infrastructure is dumb persistence.

### Embed AI business logic

AI prompts and LLM parsing belong in `ai_gateway/` infrastructure called by bounded-context adapters — not in domain ([ADR-0014](../../adr/0014-ai-gateway-isolation.md)).

**Why elsewhere:** AI Gateway isolation.

---

## Position inside Clean Architecture

Infrastructure sits at the **outer ring alongside Presentation**, implementing ports defined for the Application Layer while depending on Domain types for aggregate serialization.

```
Presentation Layer (composition root wires adapters)
        ↓
Application Layer (depends on port Protocols)
        ↓
Domain Layer
        ↑
Infrastructure Layer    ← you are here (implements ports)
```

Within `atlas/project_brain/infrastructure/`:

```
infrastructure/
├── repositories/     # ProjectBrainRepository adapters (InMemory, SQLite, PostgreSQL)
├── persistence/      # ORM models, Alembic migrations, engine factory
└── mappers/          # Aggregate snapshot ↔ storage row translation
```

The Infrastructure Layer answers: *How are application port contracts fulfilled in the real world?*

---

## Responsibilities

| Responsibility | Infrastructure artifact |
|----------------|------------------------|
| Aggregate persistence | Repository adapters |
| In-memory development storage | `InMemoryProjectBrainRepository` |
| SQLite / PostgreSQL persistence | `SqliteProjectBrainRepository`, `PostgresProjectBrainRepository` (Sprint 2) |
| Future document parsing | Parser adapters (deferred) |
| Future event bus client | Event publisher adapter (Sprint 3) |
| Adapter registration | Composition root in `api/dependencies.py` |

| Must NOT contain |
|------------------|
| Use case orchestration |
| HTTP routing |
| Business validation beyond storage integrity |
| Direct imports from `api/routers/` |

---

## Dependency Rules

### Allowed dependencies

```
infrastructure/  →  domain/  +  external libraries
```

| From | May import |
|------|------------|
| `repositories/` | `domain/entities/`, `domain/ports/`, standard library |
| Future `persistence/` | ORM libraries, database drivers, Alembic |
| Future `parsers/` | PDF/DWG libraries, `ai_gateway/` |
| Composition root (`api/dependencies.py`) | `infrastructure/repositories/`, `application/use_cases/` |

Infrastructure is the **only layer** (with composition root) that may import vendor SDKs for Project Brain persistence.

### Forbidden dependencies

| Import | Reason |
|--------|--------|
| `infrastructure/` → `api/routers/` | Layer inversion |
| `domain/` → `infrastructure/` | Dependency inversion violation |
| `application/use_cases/` → concrete adapter class | Depend on port Protocol only |
| `infrastructure/` → another BC's infrastructure | Cross-context coupling |

---

## Execution Flow

Infrastructure participates when the Application Layer calls a port method. The adapter executes technology-specific work and returns domain objects.

```
Use Case.execute()
        ↓
repository.save(aggregate)          ← port call (application)
        ↓
InMemoryProjectBrainRepository.save  ← adapter (infrastructure)
        ↓
Store aggregate in dict / DB / file
        ↓
(return to use case)
```

### Load flow

```
Use Case.execute()
        ↓
repository.get_by_id(project_id)
        ↓
Adapter retrieves stored representation
        ↓
Returns ProjectBrain aggregate (or None)
        ↓
Use case invokes domain or maps to DTO
```

### Composition root flow (startup)

```
create_container()
        ↓
configure_container()
        ↓
create_project_brain_repository()   ← reads PE_REPOSITORY_ADAPTER
        ↓
Instantiate selected adapter (memory | sqlite | postgres)
        ↓
Register ProjectBrainRepository → adapter instance
        ↓
Register each UseCase(repository)
        ↓
Attach container to FastAPI app.state
```

Adapters are **constructed once at startup**, resolved per request through dependency injection.

---

## Internal Components

### Repository adapters

**`InMemoryProjectBrainRepository`** (Sprint 1.4) — process-memory dictionary keyed by `ProjectId`. Suitable for development, unit tests, and default API runs.

**`SqliteProjectBrainRepository`** (Sprint 2) — file-backed SQLite adapter; runs Alembic migrations on init.

**`PostgresProjectBrainRepository`** (Sprint 2) — production adapter; requires `DATABASE_URL`; uses JSONB for snapshot storage.

**`_sql_base.py`** (Sprint 2) — shared SQL save/get/exists/list/delete logic used by SQLite and PostgreSQL adapters.

| Method | Behavior |
|--------|----------|
| `save` | Upsert aggregate (memory dict or SQL row) |
| `get_by_id` | Return aggregate or `None` |
| `exists` | Key/row presence check |
| `list` | All stored aggregates |
| `delete` | Idempotent removal |

### Persistence (Sprint 2)

`infrastructure/persistence/` — SQLAlchemy ORM model (`ProjectBrainRow`), engine/session factory, Alembic migrations under `persistence/migrations/`, and shared `run_migrations()` helper. Whole-aggregate JSON snapshot stored in `aggregate_data` (JSON on SQLite, JSONB on PostgreSQL).

### Mappers (Sprint 2)

`infrastructure/mappers/project_brain_mapper.py` — translates between `ProjectBrain` aggregates and `ProjectBrainRow` storage records using snapshot version 1. Domain events are not persisted; aggregates reload with cleared event lists.

---

## Ports

Infrastructure **implements** ports; it does not define them.

| Port | Adapters (Sprint 2) |
|------|---------------------|
| `ProjectBrainRepository` | `InMemoryProjectBrainRepository`, `SqliteProjectBrainRepository`, `PostgresProjectBrainRepository` |

Port interface (`Protocol`) lives in `domain/ports/project_brain_repository.py`. Adapter classes implement all protocol methods without explicit inheritance — structural subtyping via Python Protocol.

Registration occurs exclusively in the composition root:

```
repository = create_project_brain_repository()  # env-driven factory
container.register(ProjectBrainRepository, repository)
container.register(CreateProjectBrainUseCase, CreateProjectBrainUseCase(repository))
```

Swapping adapters requires **environment configuration** (`PE_REPOSITORY_ADAPTER`) — no use case or router modification.

---

## Extension Points

| Extension | Mechanism |
|-----------|-----------|
| Persistent repository | Implemented — SQLite + PostgreSQL adapters (Sprint 2) |
| Environment-driven adapter | Implemented — `create_project_brain_repository()` factory (Sprint 2) |
| Document parser | New adapter in `infrastructure/parsers/` behind future port |
| Event publisher | Implement `DomainEventPublisher` port (Sprint 3) |
| Transaction wrapper | Decorator or unit-of-work around repository adapter (Sprint 2+) |
| Read replica / caching | New adapter or repository decorator — transparent to use cases |

---

## Future Evolution

| Sprint | Infrastructure evolution |
|--------|-------------------------|
| **1.4** | InMemoryProjectBrainRepository only |
| **2 (current)** | SQLite + PostgreSQL adapters; Alembic migrations; aggregate mapper; env-driven factory |
| **3** | In-process event bus adapter; `DomainEventPublisher` implementation |
| **4** | JWT validation adapter (presentation middleware may consume) |
| **5** | OpenTelemetry exporter; structured logging sink |
| **6** | Message broker adapter (Redis/RabbitMQ) for background jobs |
| **Future** | Document parsers (PDF, DWG); ai_gateway-backed extractors |

Each sprint adds adapters **without modifying domain or use case signatures** — the extend-don't-invade principle from [API Architecture — Future Evolution](API_ARCHITECTURE.md#future-evolution).

---

## Design Principles

### Adapter pattern

Every external system is accessed through a port implementation. No direct SDK calls from use cases.

**Clean Architecture relation:** Infrastructure is the outer ring that makes ports real.

### Swappable implementations

In-memory today, PostgreSQL tomorrow — same port, same use cases, same tests (with adapter substitution).

### Composition root registration

Adapters are bound at startup — not constructed in business code paths.

### Technology isolation

ORM models, SQL strings, and connection strings exist only in infrastructure packages.

### Dumb persistence

Repositories save and load whole aggregates. They do not implement business operations.

### Test doubles as first-class adapters

In-memory adapter is not a "mock" — it is a legitimate development and test implementation of the same port.

---

## Cross References

| Document | Relationship |
|----------|--------------|
| [Application Architecture](APPLICATION_ARCHITECTURE.md) | Defines ports; invokes repository |
| [Domain Architecture](DOMAIN_ARCHITECTURE.md) | Aggregate shape persisted by adapters |
| [API Architecture](API_ARCHITECTURE.md) | Composition root lives in presentation package |
| [DTO Isolation](API_ARCHITECTURE.md#dto-isolation) | Infrastructure never serializes to HTTP |
| [Sprint 1.4 Validation](../SPRINT_1.4_VALIDATION.md) | Current adapter status |

---

## Related ADRs

| ADR | Relevance |
|-----|-----------|
| [ADR-0001](../../adr/0001-clean-architecture-layers.md) | Infrastructure implements ports |
| [ADR-0006](../../adr/0006-knowledge-graph-vector-infrastructure.md) | Graph/vector as infrastructure (future Knowledge Model) |
| [ADR-0012](../../adr/0012-execution-engine-adapter-pattern.md) | Execution adapter pattern (NEXUS/ORION) |
| [ADR-0013](../../adr/0013-event-driven-inter-engine-communication.md) | Event bus as infrastructure |
| [ADR-0014](../../adr/0014-ai-gateway-isolation.md) | AI as shared infrastructure module |
| [ADR-0025](../../adr/0025-presentation-layer.md) | Composition root wiring rules |
| [ADR-0027](../../adr/0027-repository-port-placement.md) | Repository ports in domain/ports/ |

---

## Related C4 Diagrams

| C4 Level | Document | Relevance |
|----------|----------|-----------|
| Level 2 | [02-containers.md](../c4/02-containers.md) | Infrastructure as container detail |
| Level 4 | [04-code-organization.md](../c4/04-code-organization.md) | `infrastructure/` package structure |

---

## Document History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-07-22 | Initial Project Brain Infrastructure Layer architecture (Sprint 1.4) |
