# API Architecture

## Document Metadata

| Field | Value |
|-------|-------|
| **Version** | 1.7 |
| **Status** | Active |
| **Architecture Version** | 1.0 |
| **Implementation Version** | Sprint 1.4 |
| **Related Sprint** | 1.4 |
| **Related ADRs** | ADR-0001, ADR-0003, ADR-0013, ADR-0015, ADR-0017, ADR-0024, ADR-0025, ADR-0027 |
| **Owner** | API / platform team |
| **Last Reviewed** | 2026-07-22 |

**Document type:** Official architecture reference  
**Scope:** Presentation Layer — Project Brain API (Sprint 1.4)  
**Audience:** Senior engineers, architects, technical leads  
**Parent references:** [Software Architecture Bible](../Software_Architecture_Bible.md), [C4 Level 4 — Code Organization](../c4/04-code-organization.md), [ADR-0001](../../adr/0001-clean-architecture-layers.md)

---

## Purpose

The Presentation Layer is the **HTTP boundary** of a bounded context. For Project Brain, it exposes the aggregate's application capabilities to external clients — web applications, CLI tools, integration partners, and future platform services — without leaking internal domain structure.

Its sole responsibility is to **translate between HTTP and application contracts**:

- Accept and validate incoming requests
- Map request payloads to application commands and queries
- Invoke use cases through injected dependencies
- Map application DTOs to HTTP response models
- Translate domain and infrastructure failures into consistent HTTP error envelopes

Business rules, invariants, workflow logic, and persistence decisions **never belong in the Presentation Layer**. If a rule appears in a router, request model, or exception handler beyond format validation, the architecture has been violated. The Presentation Layer is a thin adapter — not a second application layer.

This separation preserves testability: domain and application logic remain executable and verifiable without a running web server, database, or HTTP client.

---

## Non-goals

The Presentation Layer has explicit boundaries. The following responsibilities are **architecturally forbidden** in routers, request models, response mappers, and exception handlers. Each item states what the layer must never do and where that concern rightfully belongs.

### Perform business validation

The Presentation Layer validates **structure** — field presence, types, formats. It must never validate **business meaning** — whether a project stage allows an operation, whether an actor may author a decision, whether a budget exceeds firm policy.

**Why elsewhere:** Business validation encodes domain knowledge. It belongs in entities, value objects, and domain services where rules are testable without HTTP and reusable across delivery mechanisms (API, CLI, event handlers).

### Enforce invariants

Aggregate invariants — such as immutability of recorded decisions, consistency of workflow state, or referential integrity between facets — must never be checked or repaired in a router or request model.

**Why elsewhere:** Invariants define what it means for the domain to be valid. Only the Domain Layer can authoritatively enforce them. Duplicating invariant checks at the HTTP boundary creates drift: the API may accept requests the domain rejects, or reject requests the domain would allow.

### Execute workflows

Workflow progression, gatekeeper checks, and multi-step business processes must not be implemented in route handlers — including conditional branching that advances stages, skips prerequisites, or sequences operations based on business state.

**Why elsewhere:** Workflow orchestration is an application concern ([ADR-0016](../../adr/0016-mandatory-workflow-pipeline.md)). Use cases coordinate workflow transitions through domain services and ports. The Presentation Layer invokes a single use case per request; it does not interpret workflow rules.

### Contain orchestration

Routers must not coordinate multiple use cases, compose partial operations, or implement retry, compensation, or saga logic. A route handler calls one use case and maps the result.

**Why elsewhere:** Orchestration defines application transaction boundaries and operation sequencing. Collapsing orchestration into routers makes behavior untestable without HTTP, duplicates logic across endpoints, and prevents the same workflow from being triggered by non-HTTP entry points.

### Create repositories

Route handlers and presentation modules must never instantiate repository adapters — in-memory, persistent, or otherwise. Repository construction is confined to the composition root.

**Why elsewhere:** Object construction binds the system to concrete infrastructure. The Application Layer depends on port interfaces; the composition root selects adapters. Direct instantiation in routers bypasses dependency inversion and couples HTTP handlers to storage technology.

### Create use cases

Use cases must not be constructed inside route handlers (`UseCase(repository=...)`). Routers receive fully wired use cases through dependency injection.

**Why elsewhere:** Use case construction defines dependency graphs. Centralizing this in the composition root ensures consistent wiring, enables test substitution, and prevents each endpoint from reimplementing construction logic with subtle differences.

### Manage transactions

The Presentation Layer must not open, commit, or roll back database transactions, unit-of-work scopes, or distributed transaction coordinators. It has no awareness of persistence boundaries.

**Why elsewhere:** Transaction boundaries align with application operations — one use case, one consistent state transition. Use cases and infrastructure adapters own transactional scope. HTTP requests are not transaction boundaries; business operations are.

### Publish domain events

Routers and presentation middleware must not publish domain events to an event bus, message queue, or subscriber registry — even after a successful use case call.

**Why elsewhere:** Domain events are facts emitted by aggregates and orchestrated by use cases ([ADR-0013](../../adr/0013-event-driven-inter-engine-communication.md)). Event publication is part of the application operation's outcome, not a side effect of HTTP delivery. Publishing from routers would skip domain authority and break idempotency guarantees.

### Persist data directly

The Presentation Layer must never write to databases, file systems, caches, or external stores — including direct SQL, ORM calls, or repository method invocations from route handlers outside the use case path.

**Why elsewhere:** Persistence is an infrastructure concern accessed through repository ports. Direct persistence from routers bypasses use case orchestration, domain invariants, and audit trails. All state changes flow: router → use case → domain → repository port → adapter.

### Communicate with external APIs

HTTP clients, AI provider calls, CAD engine adapters, and third-party service integrations must not originate from routers, request models, or presentation middleware.

**Why elsewhere:** External communication is infrastructure ([ADR-0014](../../adr/0014-ai-gateway-isolation.md)). Adapters implement domain ports and are invoked by use cases. Presentation-layer external calls create hidden dependencies, untestable side effects, and vendor lock-in at the HTTP boundary.

### Contain business calculations

Budget aggregation, schedule analysis, constraint scoring, geometry reference validation, and any computation that derives business meaning from domain data must not live in response mappers, routers, or presentation utilities.

**Why elsewhere:** Calculations express domain rules or application read models. They belong in domain services or use cases where they are verifiable, reusable, and independent of JSON shape. Presentation mappers translate; they do not compute business outcomes.

### Depend on another bounded context

The Project Brain API must not import domain entities, application use cases, or infrastructure adapters from another bounded context — Knowledge Model, Workflow, Studio Brain, or any engine module.

**Why elsewhere:** Cross-context coupling violates bounded context isolation ([ADR-0001](../../adr/0001-clean-architecture-layers.md), [Software Architecture Bible](../Software_Architecture_Bible.md) Chapter 21). Contexts integrate through domain events and published port interfaces, not direct imports. The Presentation Layer is not an exception to this rule.

---

## Layer Position

The Project Brain API sits at the outermost ring of Clean Architecture within the `atlas/project_brain` bounded context. Every inbound HTTP request traverses the stack below before reaching persistence.

```
HTTP Client
    ↓
FastAPI
    ↓
Routers
    ↓
Request Models
    ↓
Dependency Injection
    ↓
Application Use Cases
    ↓
Domain
    ↓
Infrastructure
```

### Responsibilities by layer

| Layer | Responsibility | Must not |
|-------|----------------|----------|
| **HTTP Client** | Initiates requests; consumes OpenAPI contract | Enforce business rules |
| **FastAPI** | ASGI application host; routing dispatch; OpenAPI generation; request/response lifecycle | Contain domain logic |
| **Routers** | Map URLs and HTTP verbs to use case invocations; declare response schemas and status codes | Instantiate repositories or use cases directly |
| **Request Models** | Structural and type validation of inbound payloads (Pydantic) | Encode business invariants beyond format |
| **Dependency Injection** | Composition root: wire ports, adapters, and use cases; resolve per-request dependencies | Implement business operations |
| **Application Use Cases** | Orchestrate commands/queries; enforce transaction boundaries; return DTOs | Import HTTP frameworks or know about status codes |
| **Domain** | Entities, value objects, invariants, domain events, port interfaces | Depend on FastAPI, databases, or external APIs |
| **Infrastructure** | Repository implementations, parsers, external adapters | Define HTTP contracts or expose routes |

FastAPI is a **delivery mechanism**, not a domain concern. Routers depend on use cases; use cases depend on domain ports. Infrastructure implements those ports at the composition root.

---

## Architectural Overview

The Project Brain bounded context is organized as four concentric responsibilities. Dependencies point inward: outer layers orchestrate and translate; inner layers define truth and rules. The diagram below shows the logical structure a single HTTP request traverses — from external delivery to persistence.

```
Presentation Layer
┌──────────────────────────────┐
│ FastAPI                      │
│ Routers                      │
│ Request Models               │
│ Response Models              │
│ Exception Mapping            │
└──────────────┬───────────────┘
               │
               ▼
Application Layer
┌──────────────────────────────┐
│ Commands                     │
│ Queries                      │
│ Use Cases                    │
│ DTOs                         │
└──────────────┬───────────────┘
               │
               ▼
Domain Layer
┌──────────────────────────────┐
│ Aggregate                    │
│ Entities                     │
│ Value Objects                │
│ Domain Events                │
│ Domain Services              │
└──────────────┬───────────────┘
               │
               ▼
Infrastructure Layer
┌──────────────────────────────┐
│ Repository Adapter           │
│ Persistence                  │
│ External Services            │
└──────────────────────────────┘
```

### Presentation Layer

The outermost ring adapts the bounded context to HTTP. It owns everything a client sees and nothing the business means. FastAPI hosts the application; routers declare the public contract; request and response models define the wire format; exception mapping translates inner failures into stable HTTP semantics. This layer answers: *How does the outside world talk to Project Brain?*

It must remain free of business rules. Validation here is structural — types, required fields, formats — not semantic. Semantic validation belongs to the domain.

### Application Layer

The application layer coordinates work the domain is asked to perform. Commands express intent to change state; queries express intent to read state; use cases orchestrate the sequence; DTOs carry results across the boundary without exposing aggregate internals. This layer answers: *What operation is being requested, and in what order?*

Use cases depend on domain ports, not on concrete storage or transport. They define transaction boundaries and application-level policies without knowing whether the caller arrived via HTTP, CLI, or an event handler.

### Domain Layer

The domain layer is the center of gravity. The Project Brain aggregate, its entities and value objects, the invariants they enforce, the events they emit, and the domain services that coordinate cross-entity rules — all live here. Port interfaces (such as the repository contract) are declared in or adjacent to this layer so that persistence remains an implementation detail. This layer answers: *What is true about a project, and what rules must never be broken?*

The domain has no awareness of HTTP status codes, JSON schemas, databases, or frameworks. It raises semantic exceptions; outer layers decide how to surface them.

### Infrastructure Layer

The infrastructure layer fulfills the promises the domain makes through its ports. Repository adapters materialize aggregate persistence; storage backends hold durable state; external services integrate parsers, AI gateways, and execution engines at the system boundary. This layer answers: *How are domain contracts fulfilled in the real world?*

Infrastructure depends on domain abstractions, never the reverse. Swapping an in-memory adapter for a persistent store changes this layer alone — the domain, application, and presentation layers remain untouched.

---

## Dependency Rules

PE AI Studio enforces inward-pointing dependencies across all bounded contexts. The Presentation Layer is the only layer permitted to depend on HTTP frameworks.

### Allowed dependencies

```
Presentation (API)
    ↓
Application
    ↓
Domain
    ← Infrastructure (implements ports)
```

Within Project Brain:

| From | May import |
|------|------------|
| `api/` | `application/`, `infrastructure/` (composition root only), `shared/di`, `shared/domain/errors` |
| `application/` | `domain/` only |
| `domain/` | `shared/domain/` types and errors; nothing from outer layers |
| `infrastructure/` | `domain/`, `application/` ports; external libraries |

The composition root (`dependencies.py`) is the **single sanctioned location** where the API layer binds infrastructure adapters to application ports. This is the only place in the presentation layer that may reference concrete repository implementations.

### Forbidden dependencies

| Import | Reason |
|--------|--------|
| `domain/` → `api/` | Inward dependency violation |
| `application/` → `api/` | Use cases must not know about HTTP |
| `api/routers/` → `infrastructure/repositories/` directly | Bypasses composition root; couples routes to adapters |
| `api/` → `domain/entities/` in response bodies | Domain entities must not cross the HTTP boundary |
| Any layer → another bounded context's domain | Cross-context coupling; use events and ports |
| Routers instantiating `InMemoryProjectBrainRepository` or use cases | Violates dependency injection |

Import boundaries are enforced in CI via import-linter and architectural smoke tests. Exceptions require an ADR.

---

## Request Lifecycle

Every successful request follows the same architectural path. Error paths branch at validation or domain failure points but never skip layers.

```
HTTP Request
    ↓
Validation (FastAPI + Pydantic)
    ↓
Request Model
    ↓
Command / Query construction
    ↓
Use Case execution
    ↓
Domain logic (via aggregate / services)
    ↓
Repository (port → adapter)
    ↓
Application DTO
    ↓
Response Model (mapper)
    ↓
HTTP Response
```

### Stage descriptions

1. **HTTP Request** — Client sends a verb, path, headers, and optional body to a versioned endpoint (e.g., `POST /api/v1/project-brains`).

2. **Validation** — FastAPI and Pydantic validate structural constraints: required fields, types, formats. Failures produce **422 Unprocessable Entity** before any use case runs.

3. **Request Model** — A presentation-layer DTO (`CreateProjectBrainRequest`) captures the validated payload. It is intentionally separate from application commands to isolate HTTP schema evolution from application contracts.

4. **Command / Query construction** — The router maps the request model to an application command or query, translating primitive strings into domain value objects (`ProjectId`, `ActorId`) at this boundary.

5. **Use Case execution** — The injected use case orchestrates the operation. It loads aggregates through ports, invokes domain behavior, and persists changes.

6. **Domain logic** — Entities enforce invariants. Domain services apply cross-entity rules. Failures raise domain exceptions (`DomainValidationError`, `InvariantViolationError`, `BusinessRuleViolationError`).

7. **Repository** — The use case calls the `ProjectBrainRepository` port. The infrastructure adapter (currently in-memory; future: persistent store) fulfills the contract.

8. **Application DTO** — The use case returns a read model or result DTO — never a domain entity.

9. **Response Model** — A mapper converts the application DTO to an HTTP response model (`ProjectBrainResponse`), controlling which fields are exposed externally.

10. **HTTP Response** — FastAPI serializes the response model to JSON with the appropriate status code (e.g., **201 Created**, **200 OK**).

The Presentation Layer participates in steps 1–4 and 9–10. Steps 5–8 belong to inner layers.

---

## DTO Isolation

The Project Brain API never exposes domain entities over HTTP. Every crossing between layers uses a purpose-built data shape — not a shared class reused across boundaries. This is **DTO isolation**: each layer owns its models, and mappers translate between them at controlled boundary points.

Collapsing these models into one type — returning a `ProjectBrain` entity from a route, accepting domain value objects as request bodies, or serializing aggregate internals directly — violates Clean Architecture and creates coupling that compounds with every release.

### The four model types

Each type serves a distinct architectural role. They are not interchangeable, even when their fields appear similar.

**Domain Entity** — The authoritative representation of business state inside the aggregate. Entities carry invariants, behavior, and lifecycle rules. A `ProjectBrain` entity knows how to record a decision, enforce immutability, and emit domain events. It is the source of truth — never a transport artifact.

**Application DTO** — A read model or result object returned by use cases. DTOs flatten aggregate state into a structure safe to pass outward without exposing entity behavior, internal collections, or lazy-loaded references. The application layer projects domain state into DTOs after operations complete. DTOs express *what happened* or *what was read* — not *how the domain enforces it*.

**HTTP Request Model** — A presentation-layer schema describing the inbound wire format. Request models validate structural constraints at the HTTP boundary: required fields, types, string formats. They express client intent in API terms (`project_name`, `created_by`) without embedding domain types or business rules. Routers translate request models into application commands before invoking use cases.

**HTTP Response Model** — A presentation-layer schema describing the outbound wire format. Response models define the public contract clients depend on. They expose only fields the platform chooses to reveal, in shapes optimized for JSON serialization. Mappers convert application DTOs into response models — filtering, renaming, and restructuring as the external contract requires.

### Data flow across boundaries

```
HTTP Request Model  →  Command / Query  →  Use Case  →  Domain Entity
                                                              ↓
HTTP Response Model  ←  Response Mapper  ←  Application DTO  ←
```

Entities never appear on the left or right of this diagram. Request and response models never reach the domain layer.

### Why DTOs exist

DTO isolation is not ceremony — it protects the architecture across multiple dimensions:

| Concern | How isolation helps |
|---------|---------------------|
| **Preserving invariants** | Entities enforce rules through behavior. Serializing an entity bypasses that behavior and exposes mutable internal state clients could depend on incorrectly. |
| **Stable contracts** | HTTP response models change when clients need different fields — not when domain refactoring renames an internal attribute. |
| **Backward compatibility** | API v1 response models can remain frozen while domain models evolve internally. New API versions introduce new response shapes without touching the aggregate. |
| **Independent API evolution** | Request and response schemas version independently from commands, queries, and domain types. A field added to the wire format does not require a domain entity change. |
| **Security** | Response models act as an explicit allowlist. Internal fields — audit metadata, soft-delete flags, cross-reference identifiers — never leak because they are never mapped outward. |
| **Serialization safety** | Domain entities may hold non-serializable state, circular references, or behavior-bound collections. DTOs and response models are plain data structures designed for JSON encoding. |
| **Reduced coupling** | Clients depend on response models, not domain classes. Domain refactoring — splitting entities, renaming value objects, restructuring aggregates — does not break API consumers. |
| **Testing** | Application tests assert on DTOs without HTTP. API tests assert on response models without loading aggregates. Domain tests never import Pydantic or FastAPI. |

### Comparison

| Object | Layer | Crosses HTTP boundary? | Carries behavior? | Client-visible? |
|--------|-------|------------------------|-------------------|-----------------|
| **Domain Entity** | Domain | Never | Yes — invariants, mutations, events | Never |
| **Application DTO** | Application | No — stops at presentation mapper | No — data only | No — internal to application ↔ presentation handoff |
| **HTTP Request Model** | Presentation | Inbound only | No — structural validation only | Defines inbound contract |
| **HTTP Response Model** | Presentation | Outbound only | No — serialization schema | Defines outbound contract |

### Architectural recommendations

1. **One direction per boundary** — Request models flow inward (presentation → application). Response models flow outward (application DTO → presentation). Never pass a response model to a use case or return a request model from one.

2. **Mappers own translation** — All conversion between application DTOs and HTTP response models lives in dedicated mappers. Routers call mappers; they do not inline field copying or conditional exposure logic.

3. **Commands bridge request models and use cases** — Request models do not call use cases directly with their fields spread as keyword arguments at scale. Routers construct explicit commands or queries — preserving application-layer vocabulary independent of JSON naming.

4. **DTOs are projections, not entities** — Application DTOs may mirror entity fields but must not reference entity types, hold entity references, or expose methods that mutate domain state.

5. **Reject framework shortcuts** — FastAPI and Pydantic can serialize arbitrary Python objects. Using `response_model=DomainEntity` or returning entities because "the fields match" is an architectural violation regardless of convenience.

6. **Version at the response model** — When breaking API changes are required, introduce a new response model under a new URL version. Do not mutate domain entities to match client expectations.

7. **Enforce in CI** — Import boundary rules must prevent domain entities from appearing in `api/` route signatures. Architectural smoke tests should verify that OpenAPI schemas reference presentation models only.

---

## Dependency Injection

Dependency Injection is the mechanism that keeps routers free of construction logic. Routers declare *what* they need; the composition root decides *how* to build it.

### Composition Root

The composition root lives in the API layer (`dependencies.py`) and performs three duties:

1. **Register** infrastructure adapters against domain/application ports
2. **Register** use cases with their required dependencies
3. **Expose** FastAPI-compatible provider functions for router injection

Application startup attaches a configured `Container` to application state. Each request resolves dependencies through that container — no global singletons, no service locators.

### Container

The shared `Container` (`shared/di`) is a lightweight registry mapping types to instances or factories. The Project Brain module configures it once at startup via `configure_container()` and stores the result on `app.state.container`.

Per-request resolution flows:

```
Request → get_container → container.resolve(UseCase) → Use Case
```

### Repository Registration

The composition root registers a concrete adapter against the `ProjectBrainRepository` port:

- **Current (Sprint 1.4):** `InMemoryProjectBrainRepository` — development and test adapter
- **Future:** Persistent implementations (SQLite, PostgreSQL) registered without router changes

Only the composition root knows which adapter is active. Routers and use cases depend on the port interface alone.

### Use Case Registration

Each use case is registered with its repository dependency injected at construction time:

- `CreateProjectBrainUseCase(repository)`
- `GetProjectBrainUseCase(repository)`
- Additional write use cases (register document, record decision, etc.) are pre-wired for future endpoint exposure

### Why routers never instantiate dependencies

Direct instantiation in routers would:

- Couple HTTP handlers to concrete infrastructure choices
- Prevent test doubles from substituting adapters
- Duplicate construction logic across every endpoint
- Violate the Dependency Inversion Principle

Routers receive fully constructed use cases via `Depends(get_*_use_case)`. They remain pure coordination functions: validate input, call `execute()`, map output.

---

## Error Handling

All API errors follow a **centralized exception mapping** strategy. Routers do not catch domain exceptions or construct error JSON inline. Global handlers translate exceptions to a uniform `ErrorResponse` envelope.

### Error envelope

Every error response shares the same structure:

| Field | Purpose |
|-------|---------|
| `error` | Machine-readable error code (e.g., `validation_error`, `not_found`) |
| `message` | Human-readable summary |
| `details` | Optional structured detail list (validation field errors) |

This consistency allows clients to handle failures generically without endpoint-specific parsing.

### HTTP status mapping

| Status | Meaning | Source |
|--------|---------|--------|
| **400 Bad Request** | Domain validation failure or business rule violation | `DomainValidationError`, `BusinessRuleViolationError`, non-not-found `InvariantViolationError` |
| **404 Not Found** | Aggregate or resource not found | `InvariantViolationError` with not-found semantics |
| **422 Unprocessable Entity** | Request payload failed structural validation | FastAPI `RequestValidationError` (Pydantic) |
| **500 Internal Server Error** | Unexpected, unhandled exception | Catch-all handler; no internal details exposed |

### Centralized exception mapping

Handlers are registered once during application factory setup (`register_exception_handlers`). Domain exceptions from `shared/domain/errors` are mapped at the presentation boundary — the domain layer remains HTTP-agnostic and raises semantic exceptions only.

Design principles:

- **Fail closed on unknown errors** — Unexpected exceptions become 500 with a generic message; stack traces stay server-side.
- **Preserve domain semantics** — Status code selection interprets exception meaning; domain code never imports HTTP constants.
- **Document errors in OpenAPI** — Each route declares possible error responses so generated documentation reflects real behavior.

---

## OpenAPI

The Project Brain API is **contract-first by generation**. FastAPI derives the OpenAPI specification from route declarations, request/response models, and documented error responses.

### Swagger UI

Interactive documentation is served at `/docs`. It reflects the live route table, request schemas, and declared error responses. Swagger is the primary tool for developer exploration during Sprint 1.4.

### ReDoc

Alternative documentation UI served at `/redoc`. Same underlying OpenAPI schema; different presentation for readers who prefer ReDoc's layout.

### JSON schema

The raw OpenAPI 3.x schema is available at `/openapi.json`. This enables:

- Client SDK generation
- Contract testing in CI
- External gateway and API management integration

### Versioning

API routes are namespaced under `/api/v1`. Versioning is **URL-path based**:

- `/api/v1/project-brains` — current Project Brain resources
- `/health` — operational endpoint outside versioned namespace

Breaking changes require a new version prefix (`/api/v2`). Non-breaking additive changes (new optional fields, new endpoints) remain within the current version. The version number in `ApiSettings` tracks the documented API release, not individual domain model versions.

---

## Design Principles

The Project Brain API is governed by twelve engineering principles derived from Clean Architecture and SOLID. Each principle defines a constraint on the Presentation Layer, explains why it exists, and identifies its role in the layered model.

### Thin Controllers

Route handlers coordinate — they do not decide. A controller accepts a validated request, constructs a command or query, invokes a single use case, and maps the result to a response. It contains no business branching, no persistence logic, and no cross-use-case orchestration.

**Why it exists:** Fat controllers accumulate logic that belongs in inner layers, becoming untestable without HTTP and duplicated across endpoints. Thin controllers keep the Presentation Layer honestly thin.

**Clean Architecture relation:** Controllers sit at the outermost ring. Their only inward dependency is the Application Layer. Any logic that survives removal of FastAPI belongs in a use case or domain service — not in a router.

### Dependency Inversion

High-level modules (use cases) do not depend on low-level modules (repositories, external adapters). Both depend on abstractions — port interfaces defined by the Domain Layer. The Presentation Layer resolves abstractions through the composition root; it never references concrete adapters in route handlers.

**Why it exists:** Direct dependency on infrastructure creates vendor lock-in, prevents test substitution, and violates inward-pointing dependency flow.

**Clean Architecture relation:** Dependency Inversion is the mechanism that keeps the domain at the center. Infrastructure implements ports; the API wires them at startup. Routers depend on use case interfaces, not on storage technology.

### Framework Independence

Domain and application code must compile and test without FastAPI, Pydantic, or Starlette. Framework imports are confined to the `api/` package. Inner layers know nothing about HTTP, ASGI, or OpenAPI.

**Why it exists:** Frameworks change, evolve, and expire. Business rules that outlive any framework must not be entangled with one. Framework independence preserves the option to expose the same use cases via CLI, gRPC, or message consumers.

**Clean Architecture relation:** The framework is a detail — the outermost replaceable shell. Clean Architecture explicitly places frameworks in the Infrastructure or Presentation ring, never in Domain or Application.

### Explicit Contracts

Every endpoint declares its request schema, response schema, and possible error responses in type-annotated models. OpenAPI is generated from these declarations — not maintained separately. Clients consume a machine-readable contract that reflects actual behavior.

**Why it exists:** Implicit contracts drift from implementation. Undocumented fields, undeclared errors, and ad-hoc JSON shapes break clients silently. Explicit contracts make integration predictable and verifiable.

**Clean Architecture relation:** Contracts belong to the Presentation Layer (request/response models). They define the adapter's outward face without exposing inner layer structure. The application layer maintains its own command/query contracts independently.

### Stateless Requests

Each HTTP request is processed independently. No server-side session state, no client-scoped caches in routers, no conversation context stored between requests. Authentication (future) validates tokens per request without server-side session stores.

**Why it exists:** Stateful endpoints complicate horizontal scaling, create sticky-session dependencies, and blur the boundary between transport and business state. REST semantics assume each request carries sufficient context.

**Clean Architecture relation:** State lives in the domain aggregate and persistence layer — not in the delivery mechanism. The Presentation Layer is a stateless translator; the Application Layer loads state through ports per operation.

### DTO Isolation

Domain entities never cross the HTTP boundary. Request models, application DTOs, and response models are distinct types connected by mappers at controlled boundary points. See [DTO Isolation](#dto-isolation) for the full model taxonomy.

**Why it exists:** Collapsing model layers couples client contracts to domain internals, bypasses invariant enforcement, and prevents independent evolution of API and domain schemas.

**Clean Architecture relation:** Each layer owns its data shapes. Entities belong to Domain; DTOs belong to Application; wire models belong to Presentation. Translation at boundaries preserves layer purity — a core Clean Architecture practice.

### Composition Root

All dependency construction — repository adapters, use case wiring, container configuration — occurs in a single module at application startup. Route handlers receive resolved dependencies; they never instantiate collaborators.

**Why it exists:** Scattered construction logic produces inconsistent wiring, hidden defaults, and endpoints that behave differently because they build dependencies differently.

**Clean Architecture relation:** The composition root is the one place where the dependency rule is temporarily suspended — outer layers bind inner abstractions to outer implementations. It is the assembly point of the architecture, confined to the Presentation Layer's startup path.

### Explicit Versioning

API versions appear in the URL path (`/api/v1`). Breaking changes require a new version prefix. Non-breaking additive changes remain within the current version. Version numbers track the public contract — not internal domain or application model versions.

**Why it exists:** Clients depend on stable contracts over time. Explicit versioning provides a migration path: old clients continue on v1 while new clients adopt v2. Undocumented breaking changes destroy trust and integration stability.

**Clean Architecture relation:** Versioning applies to Presentation Layer contracts only. Domain and application models may refactor internally while v1 response models remain frozen. This decoupling is only possible when DTO isolation is enforced.

### Fail Fast Validation

Structural validation occurs at the HTTP boundary before any use case executes. Invalid payloads receive **422 Unprocessable Entity** immediately. Domain validation failures surface as **400 Bad Request** from use case execution — never mixed with structural errors.

**Why it exists:** Accepting malformed input wastes application and domain resources. Failing fast at the boundary protects inner layers from structurally invalid data and gives clients immediate, field-level feedback.

**Clean Architecture relation:** Structural validation is a Presentation Layer concern (request models). Semantic validation is a Domain Layer concern (entities, domain services). Separating these produces distinct error types at distinct lifecycle stages — preserving layer responsibility.

### Single Responsibility

Each module in the Presentation Layer owns one concern: routers map endpoints, models define schemas, mappers translate DTOs, handlers map exceptions, dependencies wire the container. No module both routes requests and constructs repositories.

**Why it exists:** Mixed responsibilities produce modules that change for unrelated reasons, violate test isolation, and become merge conflict hotspots.

**Clean Architecture relation:** Single Responsibility aligns with layer decomposition — each ring has a defined scope. Within the Presentation Layer, sub-modules mirror this discipline so the layer itself remains a cohesive adapter.

### Open/Closed Principle

The API is open for extension — new endpoints, new response fields, new use case providers — but closed for modification of existing behavior without version change. New routes are added; existing route contracts are not silently altered.

**Why it exists:** Clients integrate against published contracts. Modifying existing response shapes or status codes without versioning breaks consumers. Extension without modification preserves backward compatibility.

**Clean Architecture relation:** Open/Closed operates at the Presentation contract boundary. Inner layers may evolve freely when DTO isolation holds. External stability is achieved by adding new adapters (v2 routes, new mappers) rather than mutating existing ones.

### Dependency Injection

Dependencies are provided to route handlers — not located, constructed, or imported as singletons by handlers. FastAPI's `Depends` mechanism resolves use cases from the application container per request.

**Why it exists:** Injection enables test doubles, consistent wiring, and explicit dependency graphs. Service locators and global singletons hide dependencies and make behavior environment-dependent.

**Clean Architecture relation:** Dependency Injection implements Dependency Inversion at runtime. The composition root registers bindings; routers declare needs; the container resolves abstractions. This is the operational pattern that makes the dependency rule enforceable in practice.

---

## API Design Principles

REST and endpoint conventions that complement the [Design Principles](#design-principles) above.

### REST conventions

Project Brain endpoints follow RESTful resource naming:

| Verb | Path | Semantics |
|------|------|-----------|
| `POST` | `/api/v1/project-brains` | Create a new aggregate |
| `GET` | `/api/v1/project-brains/{project_id}` | Retrieve by identifier |

Collections use plural nouns. Identifiers appear as path parameters. Success responses use appropriate status codes (201 for creation, 200 for reads). Future write operations will follow the same resource-oriented pattern.

### Idempotency

Read operations (`GET`) are inherently idempotent. Write operations define idempotency per use case semantics:

- **Create** (`POST`) is not idempotent — repeated calls create distinct resources (future: idempotency keys via header)
- **Domain-level commands** (record decision, add constraint) enforce their own invariants against duplicate operations where business rules require it

Explicit idempotency key support is planned for mutating endpoints once persistent storage and external integrations are introduced.

---

## Future Evolution

The Sprint 1.4 API establishes the presentation foundation. Subsequent sprints extend delivery and infrastructure capabilities **outward and downward** — through the composition root, middleware, and infrastructure adapters — without altering Domain or Application responsibilities. Use cases, domain invariants, and port interfaces remain stable; what changes is how the Presentation Layer connects to the outside world.

### Evolution principle

Every planned capability follows the same rule: **extend, do not invade**.

| Layer | Changes across sprints? |
|-------|------------------------|
| **Domain** | No — entities, invariants, events, ports remain authoritative |
| **Application** | Minimal — new use cases added; existing orchestration unchanged |
| **Infrastructure** | Yes — new adapters, buses, stores, brokers |
| **Presentation** | Yes — middleware, auth providers, observability hooks, async endpoints, versioned routes |

Inner layers define *what the system does*. Outer layers define *how it is delivered, secured, observed, and scaled*.

### Current architecture (Sprint 1.4)

The baseline stack is intentionally minimal: a stateless HTTP adapter over in-memory persistence, sufficient to validate layer boundaries and REST contracts before introducing production infrastructure.

```
Client
  ↓
FastAPI (Presentation Layer)
  ↓
Application Use Cases
  ↓
Domain (Aggregate, Ports)
  ↓
InMemory Repository Adapter (Infrastructure)
```

| Component | Sprint 1.4 state |
|-----------|-----------------|
| **FastAPI** | Application factory, routers, OpenAPI, exception mapping, composition root |
| **Repository** | `InMemoryProjectBrainRepository` — development and test adapter |
| **Application** | Eight use cases wired; two exposed via REST (create, get) |
| **Domain events** | Collected on aggregate; not yet dispatched |
| **Authentication** | None — actor identity passed as request field |
| **Observability** | None — health endpoint only |
| **Async processing** | Synchronous request/response only |

---

### Sprint 2 — Persistent Repository

**Goal:** Replace in-memory storage with durable persistence without changing use cases or domain logic.

```
Client
  ↓
FastAPI
  ↓
Application Use Cases        ← unchanged
  ↓
Domain                       ← unchanged
  ↓
SQLite / PostgreSQL Adapter  ← new infrastructure binding
```

| Capability | Presentation impact | Inner layer impact |
|------------|----------------------|-------------------|
| **SQLite adapter** | Composition root registers new adapter | None — same `ProjectBrainRepository` port |
| **PostgreSQL adapter** | Environment-driven adapter selection at startup | None — port interface unchanged |
| **Migrations** | None | Infrastructure concern only |

The composition root swaps `InMemoryProjectBrainRepository` for a persistent adapter. Routers, request models, response models, and use case signatures remain identical. Integration tests gain persistent-fixture variants; unit tests continue using in-memory doubles.

---

### Sprint 3 — Domain Events and Event Bus

**Goal:** Dispatch domain events to cross-context subscribers after successful use case operations ([ADR-0013](../../adr/0013-event-driven-inter-engine-communication.md)).

```
Client
  ↓
FastAPI
  ↓
Application Use Cases  →  publishes events via port
  ↓
Domain                 →  emits events on aggregate
  ↓
Repository Adapter
  ↓
Event Bus (Infrastructure)  →  dispatches to subscribers
```

| Capability | Presentation impact | Inner layer impact |
|------------|----------------------|-------------------|
| **Event bus adapter** | None directly — wired in composition root | Application gains event dispatch after persistence |
| **In-process bus (Phase 1)** | None | Infrastructure implements `DomainEventPublisher` port |
| **Cross-engine subscribers** | None — engines subscribe via bus, not HTTP | Event handlers in other bounded contexts |

The Presentation Layer does not publish events. Use cases collect events from aggregates and dispatch through an infrastructure port. The API triggers events indirectly by calling use cases — the same path as today.

---

### Sprint 4 — Authentication and Authorization

**Goal:** Verify identity and enforce access control at the HTTP boundary before use case invocation.

```
Client (JWT / API Key)
  ↓
Auth Middleware (Presentation)  ← new
  ↓
FastAPI Routers
  ↓
Application Use Cases  ← receive verified ActorId context
  ↓
Domain                 ← unchanged — Human Actors remain domain entities
```

| Capability | Presentation impact | Inner layer impact |
|------------|----------------------|-------------------|
| **Authentication** | Middleware or `Depends` provider validates JWT/API key | Use cases receive authenticated actor context in commands |
| **Authorization** | Route-level or dependency-level policy checks | Policies may live in application layer; not in domain |
| **JWT** | Token parsing, expiry, signature validation — presentation concern | Domain authorship ([ADR-0015](../../adr/0015-human-actors-authorship-preservation.md)) remains separate from tokens |

Authentication identity and domain authorship are distinct bounded concerns. The API validates *who is calling*; the domain records *who authored* a decision. Tokens never become domain entities.

---

### Sprint 5 — Observability

**Goal:** Instrument request flow with structured logging, metrics, and distributed tracing without polluting inner layers.

```
Client
  ↓
Tracing / Metrics Middleware (Presentation)  ← new
  ↓
FastAPI
  ↓
Application Use Cases  ← emit semantic spans via abstraction
  ↓
Domain
  ↓
Repository + Event Bus
```

| Capability | Presentation impact | Inner layer impact |
|------------|----------------------|-------------------|
| **Structured logging** | Request/response logging middleware; correlation IDs | Application logs via port abstraction — no FastAPI imports |
| **Metrics** | HTTP-level counters (latency, status codes, throughput) | Use case-level metrics via infrastructure adapter |
| **Tracing** | OpenTelemetry middleware on FastAPI | Span propagation through application via context port |

Observability attaches at the outer ring. Domain and application layers emit semantic signals through port abstractions — never through framework-specific logging calls in entities or use cases.

---

### Sprint 6 — Background Jobs and Async Processing

**Goal:** Handle long-running operations asynchronously without blocking HTTP request threads.

```
Client
  ↓
FastAPI  →  202 Accepted + job reference
  ↓
Application Use Cases  ← enqueue work via port
  ↓
Message Broker (Infrastructure)  ← Redis / RabbitMQ / cloud queue
  ↓
Background Worker  →  Use Case  →  Domain  →  Repository
```

| Capability | Presentation impact | Inner layer impact |
|------------|----------------------|-------------------|
| **Background jobs** | New endpoints: job status, cancellation | Application orchestrates enqueue via port |
| **Message broker** | None directly — infrastructure adapter | Infrastructure implements task queue port |
| **Async processing** | `202 Accepted` responses; polling or webhook callbacks | Use case logic unchanged — execution context shifts from HTTP thread to worker |

Document ingestion, knowledge extraction, and bulk operations are candidates for async processing. The Presentation Layer exposes job lifecycle endpoints; orchestration and domain rules remain in the Application Layer.

---

### Future — API Versioning and Alternative Protocols

Beyond Sprint 6, the Presentation Layer may expand delivery options. Domain and Application layers remain unchanged regardless of protocol.

#### API Versioning (v2)

Breaking contract changes introduce a new URL namespace (`/api/v2`) with new request/response models. v1 routes remain frozen for existing clients. Versioning is a Presentation Layer concern enabled by [DTO Isolation](#dto-isolation) — domain refactoring does not force client migration.

#### GraphQL (optional)

A GraphQL adapter could expose the same use cases through a query/mutation schema. This would live alongside or instead of REST routes in the Presentation Layer. Use cases remain the execution boundary; GraphQL resolvers would translate — not replace — application operations. Adoption requires an ADR evaluating complexity vs. client need.

#### gRPC (optional)

A gRPC service definition could expose use cases for internal high-throughput communication between platform services. gRPC is an alternative delivery adapter — not a replacement for domain or application logic. External clients may continue on REST/OpenAPI; internal services may prefer gRPC for performance. Adoption requires an ADR.

---

### Roadmap summary

| Sprint | Capability | Primary layer affected | Domain / Application change |
|--------|-----------|----------------------|----------------------------|
| **1.4 (current)** | FastAPI + InMemory Repository | Presentation + Infrastructure | Baseline established |
| **2** | SQLite / PostgreSQL persistence | Infrastructure (composition root) | None |
| **3** | Domain Events + Event Bus | Infrastructure + Application dispatch | Event publisher port wired |
| **4** | Authentication + Authorization + JWT | Presentation (middleware) | Actor context in commands |
| **5** | Logging + Metrics + Tracing | Presentation (middleware) + Infrastructure | Observability ports |
| **6** | Background Jobs + Message Broker | Infrastructure + Presentation (async endpoints) | Task queue port |
| **Future** | v2 API, GraphQL, gRPC | Presentation (new adapters) | None |

The Domain Layer defines truth. The Application Layer defines operations. The Presentation Layer and Infrastructure Layer evolve to deliver those operations securely, observably, durably, and at scale — without rewriting what the system means.

---

## Architectural Decisions

The Project Brain API is governed by the following Architecture Decision Records:

| ADR | Relevance |
|-----|-----------|
| [ADR-0001](../../adr/0001-clean-architecture-layers.md) | Defines the four-layer structure; API layer depends on application only |
| [ADR-0003](../../adr/0003-project-brain-central-aggregate.md) | Project Brain as central aggregate — API exposes this aggregate's operations |
| [ADR-0013](../../adr/0013-event-driven-inter-engine-communication.md) | Internal engine communication via events, not REST between services |
| [ADR-0015](../../adr/0015-human-actors-authorship-preservation.md) | Actor identity in commands; future auth separated from domain authorship |
| [ADR-0017](../../adr/0017-immutable-decisions-traceability.md) | Append-only decisions — API exposes write endpoints that respect immutability |
| [ADR-0024](../../adr/0024-remove-shared-utils.md) | No generic utility packages; shared DI lives in explicit layers |
| [ADR-0025](../../adr/0025-presentation-layer.md) | Presentation Layer rules: FastAPI, DTO isolation, composition root, thin routers |
| [ADR-0027](../../adr/0027-repository-port-placement.md) | Repository ports in domain/ports/ |

### Why FastAPI

FastAPI was selected as the presentation framework ([Software Architecture Bible](../Software_Architecture_Bible.md), Chapter 19 and technology recommendations) because it:

- Generates OpenAPI specifications from type-annotated Python — contract and implementation stay synchronized
- Integrates natively with Pydantic for request/response validation
- Supports dependency injection patterns compatible with a composition root
- Provides production-ready ASGI performance without imposing domain structure
- Keeps framework imports isolated to the `api/` package

Alternatives such as Django REST Framework or Flask were not selected because they either bundle ORM-centric patterns that conflict with repository-based persistence or lack first-class OpenAPI generation.

### Why the API depends only on the Application layer

Routers call use cases — never repositories or entities directly. This ensures:

- **Testability** — Use cases are testable without HTTP; API tests verify wiring and translation only
- **Swappable delivery** — The same use cases could be exposed via CLI, gRPC, or message consumers without duplication
- **Stable inner layers** — Domain and application evolve independently of HTTP schema changes
- **Clear ownership** — Business orchestration lives in one place; presentation is a thin adapter

Infrastructure is referenced only at the composition root to bind ports — never from routers or request handlers. This is the architectural invariant that keeps PE AI Studio vendor-agnostic and framework-independent at its core.

---

## Cross References

| Document | Relationship |
|----------|--------------|
| [Domain Architecture](DOMAIN_ARCHITECTURE.md) | Business rules — never exposed over HTTP |
| [Application Architecture](APPLICATION_ARCHITECTURE.md) | Use cases invoked by routers |
| [Infrastructure Architecture](INFRASTRUCTURE_ARCHITECTURE.md) | Adapters wired at composition root |
| [Architecture Index](README.md) | Full layer documentation hub |

---

## Document History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-07-22 | Initial Project Brain API architecture (Sprint 1.4) |
| 1.1 | 2026-07-22 | Added Architectural Overview section with four-layer diagram |
| 1.2 | 2026-07-22 | Added Non-goals section documenting Presentation Layer boundaries |
| 1.3 | 2026-07-22 | Added DTO Isolation section with model comparison and recommendations |
| 1.4 | 2026-07-22 | Added Design Principles section with twelve Clean Architecture principles |
| 1.5 | 2026-07-22 | Expanded Future Evolution with sprint roadmap and architecture diagrams |
| 1.6 | 2026-07-22 | Cross-reference ADR-0025 Presentation Layer Architecture |
| 1.7 | 2026-07-22 | Cross-reference Domain, Application, Infrastructure layer docs |
