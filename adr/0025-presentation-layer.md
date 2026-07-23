# ADR-0025: Presentation Layer Architecture

## Status

Accepted

## Context

Sprint 1.4 introduces the Project Brain HTTP API — the first Presentation Layer implementation in PE AI Studio. [ADR-0001](0001-clean-architecture-layers.md) defines a four-layer structure where the API layer exposes use cases via HTTP, but does not specify how that layer behaves in practice: which framework to use, how data crosses boundaries, where dependencies are wired, how errors map to HTTP, or how the public contract evolves over time.

Without explicit Presentation Layer decisions, common failures emerge under delivery pressure:

- Routers accumulate business logic and become untestable without HTTP
- Domain entities serialize directly to JSON, coupling clients to internal refactoring
- Repository adapters instantiate inside route handlers, bypassing dependency inversion
- Exception handling scatters across endpoints, producing inconsistent error envelopes
- Framework imports leak into application and domain layers
- Business rules duplicate at the HTTP boundary, drifting from domain authority

The Platform must expose Project Brain to external clients while preserving the architectural invariants established in Sprint 1.1–1.3: pure domain, port-based persistence, use case orchestration, and CI-enforced import boundaries. A dedicated ADR is required to record how the Presentation Layer fulfills its role without invading inner layers.

## Decision

Every bounded context that exposes HTTP endpoints follows the Presentation Layer rules defined below. Sprint 1.4 implements these rules for Project Brain (`src/atlas/project_brain/api/`). All future API modules (`*/api/`) must conform.

### 1. FastAPI as the presentation framework

FastAPI is the mandated HTTP framework for all REST APIs in PE AI Studio.

Rationale:
- OpenAPI 3.x schema generated from type-annotated Python — contract and implementation stay synchronized
- Native Pydantic integration for structural request/response validation
- Dependency injection compatible with a composition root pattern
- ASGI performance without imposing structure on inner layers
- Framework imports confined to `api/` packages

FastAPI is a delivery detail. It must not appear in domain or application imports.

### 2. Presentation depends on Application only

Routers invoke use cases. They never call repositories, domain entities, or infrastructure adapters directly.

Dependency direction at the HTTP boundary:

```
api/routers/  →  application/use_cases/
api/dependencies.py  →  application/ + infrastructure/ (composition root only)
```

Route handlers receive injected use cases via FastAPI `Depends`. The application layer defines operations; the presentation layer translates HTTP to and from those operations.

### 3. Mandatory DTO isolation

Four distinct model types must not collapse:

| Type | Layer | Role |
|------|-------|------|
| HTTP Request Model | Presentation | Inbound wire format; structural validation |
| Command / Query | Application | Operation intent |
| Application DTO | Application | Use case result; outward projection |
| HTTP Response Model | Presentation | Outbound wire format; public contract |

Mappers translate between application DTOs and HTTP response models. Request models translate to commands/queries in routers. No type serves two layers.

### 4. Domain entities never cross HTTP

Domain entities, aggregates, and value objects must never appear in:

- Route handler signatures
- Request or response body schemas exposed to clients
- OpenAPI-generated schemas returned to external consumers

Entities enforce invariants through behavior. Serializing them bypasses that behavior, exposes internal state, and couples client contracts to domain refactoring. All HTTP payloads use presentation-layer models.

### 5. Composition root centralizes dependency wiring

All object construction — repository adapters, use case wiring, container configuration — occurs in a single composition root module per bounded context (`api/dependencies.py`).

Rules:
- Routers never instantiate repositories or use cases
- Infrastructure adapter selection happens only in `configure_container()`
- The configured container attaches to application state at startup
- Per-request resolution flows through FastAPI dependency providers

The composition root is the one location where the Presentation Layer binds infrastructure to application ports.

### 6. URL-path versioning starting at `/api/v1`

All versioned REST resources are namespaced under `/api/v1`. Operational endpoints (e.g., `/health`) remain outside the version prefix.

Rules:
- Breaking contract changes require a new version prefix (`/api/v2`)
- Non-breaking additive changes (new optional fields, new endpoints) remain within the current version
- Version numbers track the public HTTP contract — not internal domain or application model versions

### 7. Centralized exception mapping

All HTTP error responses flow through globally registered exception handlers. Routers do not catch domain exceptions or construct error JSON inline.

Standard mapping:

| HTTP Status | Source |
|-------------|--------|
| 400 Bad Request | Domain validation, business rule violations |
| 404 Not Found | Resource not found (invariant violations with not-found semantics) |
| 422 Unprocessable Entity | Structural request validation failure |
| 500 Internal Server Error | Unexpected exceptions — no internal details exposed |

All errors use a uniform envelope: machine-readable `error` code, human-readable `message`, optional structured `details`.

### 8. Thin routers (thin controllers)

Each route handler performs exactly one coordination sequence:

1. Accept validated request model
2. Construct command or query
3. Invoke single use case
4. Map result to response model

Routers must not: orchestrate multiple use cases, execute workflows, manage transactions, publish events, call external APIs, or enforce business invariants.

### 9. Business rules belong to Domain only

The Presentation Layer performs structural validation only — field presence, types, formats. Business validation, invariant enforcement, workflow rules, and domain calculations belong exclusively to the Domain Layer (and orchestration to the Application Layer).

Duplicating business rules at the HTTP boundary creates drift between what the API accepts and what the domain permits.

### Cross-cutting presentation structure

Every `api/` module follows:

```
api/
├── app.py              # Application factory
├── config.py           # Presentation settings
├── dependencies.py     # Composition root
├── routers/            # Thin route handlers
├── models/             # Request and response schemas
├── mappers/            # DTO ↔ response model translation
└── errors/             # Centralized exception handlers
```

## Alternatives Considered

**Django REST Framework as the presentation framework.**
Rejected because DRF bundles ORM-centric patterns that conflict with repository-based persistence and port/adapter boundaries. Serializer models tend to collapse domain and HTTP concerns. OpenAPI generation is secondary, not first-class.

**Flask with manual OpenAPI maintenance.**
Rejected because OpenAPI schema would drift from implementation. No native dependency injection. Presentation layer would require additional libraries and conventions without structural enforcement.

**Returning domain entities directly — "the fields match."**
Rejected because field similarity is not architectural equivalence. Entities carry behavior, internal state, and lifecycle rules that must not serialize to clients. DTO isolation prevents coupling and accidental data exposure.

**Per-router dependency construction without a composition root.**
Rejected because scattered construction produces inconsistent wiring, prevents test substitution, and violates Dependency Inversion. Each endpoint would reimplement dependency graphs with subtle differences.

**Header-based or content-negotiation versioning instead of URL path.**
Rejected for Phase 1 because URL-path versioning (`/api/v1`) is explicit, cache-friendly, routable at gateway level, and visible in OpenAPI documentation. Header versioning may be reconsidered via future ADR for internal services.

**Per-endpoint exception handling in route handlers.**
Rejected because inconsistent error envelopes break client integration. Centralized handlers ensure uniform semantics, reduce boilerplate, and keep domain exceptions HTTP-agnostic.

**Fat controllers with embedded business logic.**
Rejected because logic that survives removal of FastAPI belongs in use cases or domain services. Fat controllers are untestable without HTTP, duplicated across endpoints, and violate Single Responsibility.

**GraphQL or gRPC as primary external protocol (Sprint 1.4).**
Rejected for initial delivery. REST with OpenAPI satisfies Sprint 1.4 scope. GraphQL and gRPC remain optional future presentation adapters over the same use cases — requiring separate ADRs before adoption.

**No versioning prefix — global `/project-brains` routes.**
Rejected because breaking changes would silently break clients. Explicit `/api/v1` namespace provides a stable contract boundary and a migration path for v2.

## Consequences

**Positive:**
- Domain and application layers remain fully testable without HTTP, FastAPI, or running web server
- Client contracts (request/response models) evolve independently from domain entities
- Infrastructure adapters swap at the composition root without router changes
- Error responses are consistent and documented in OpenAPI across all endpoints
- New engineers and AI agents apply the same presentation pattern to every bounded context
- Import boundary enforcement in CI extends naturally to `api/` packages
- Future capabilities (authentication, observability, async processing) attach at the presentation boundary without rewriting use cases

**Negative:**
- More model types and mappers per operation than a flat "entity in, entity out" API
- Composition root adds startup wiring overhead per bounded context
- Strict thin-router discipline can feel verbose for trivial CRUD endpoints
- Centralized exception mapping requires careful status code semantics for domain exceptions
- URL-path versioning means maintaining parallel route namespaces during migration periods

**Alignment:** Software Architecture Bible, Chapter 19 (Clean Architecture), Chapter 21 (Dependency Rules). See also [API Architecture](../docs/architecture/API_ARCHITECTURE.md) for the full presentation layer reference.

**Supersedes:** Nothing. Extends [ADR-0001](0001-clean-architecture-layers.md) with Presentation Layer implementation rules.

**Related:** [ADR-0013](0013-event-driven-inter-engine-communication.md) (events dispatched by use cases, not routers), [ADR-0015](0015-human-actors-authorship-preservation.md) (authentication identity separate from domain authorship), [ADR-0016](0016-mandatory-workflow-pipeline.md) (workflow orchestration in application layer).
