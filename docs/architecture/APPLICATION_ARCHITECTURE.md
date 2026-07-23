# Application Architecture

## Document Metadata

| Field | Value |
|-------|-------|
| **Version** | 1.0 |
| **Status** | Active |
| **Architecture Version** | 1.0 |
| **Implementation Version** | Sprint 1.4 |
| **Related Sprint** | 1.4 |
| **Related ADRs** | ADR-0001, ADR-0003, ADR-0013, ADR-0016, ADR-0025, ADR-0027 |
| **Owner** | Application architecture team |
| **Last Reviewed** | 2026-07-22 |

**Document type:** Official architecture reference  
**Scope:** Application Layer — Project Brain bounded context (Sprint 1.4)  
**Audience:** Senior engineers, architects, technical leads  
**Parent references:** [Software Architecture Bible](../Software_Architecture_Bible.md), [C4 Level 4 — Code Organization](../c4/04-code-organization.md), [ADR-0001](../../adr/0001-clean-architecture-layers.md)

---

## Purpose

The Application Layer is the **orchestration ring** of a bounded context. For Project Brain, it coordinates what the system is asked to do — loading aggregates, invoking domain behavior, persisting changes, projecting results, and collecting domain events.

Its sole responsibility is to **execute application operations**:

- Accept commands and queries as explicit intent objects
- Load and persist aggregates through repository ports
- Invoke domain methods in the correct sequence
- Map aggregate state to application DTOs for outer layers
- Collect domain events after successful operations
- Define transaction boundaries (one use case = one operation)

The Application Layer **does not contain business invariants**. If a rule defines what is true about a project regardless of delivery mechanism, it belongs in the Domain Layer. Use cases orchestrate; the domain decides.

This separation allows the same use cases to be invoked from HTTP, CLI, event handlers, or batch jobs without duplication.

---

## Non-goals

### Encode business invariants

Use cases must not duplicate domain rules — workflow gates, authorship checks, decision immutability. They call domain methods that enforce invariants internally.

**Why elsewhere:** [Domain Architecture](DOMAIN_ARCHITECTURE.md) — single source of business truth.

### Import HTTP frameworks

No FastAPI, Pydantic route models, or status codes. Application code must not know whether the caller is HTTP or a test fixture.

**Why elsewhere:** [API Architecture](API_ARCHITECTURE.md) — presentation is a separate adapter.

### Instantiate infrastructure adapters

Use cases receive repository ports via constructor injection. They must not construct `InMemoryProjectBrainRepository` or future SQLite adapters.

**Why elsewhere:** Composition root in Presentation Layer ([ADR-0025](../../adr/0025-presentation-layer.md)).

### Expose domain entities to outer layers

Use cases return DTOs — never `ProjectBrain` entities. Presentation mappers translate DTOs to HTTP response models.

**Why elsewhere:** [DTO Isolation](API_ARCHITECTURE.md#dto-isolation).

### Publish domain events directly to a bus

Sprint 1.4 collects events via `EventCollector` after operations. Event bus dispatch is deferred to Sprint 3 — and will flow through an infrastructure port, not ad-hoc imports.

**Why elsewhere:** [ADR-0013](../../adr/0013-event-driven-inter-engine-communication.md).

### Call AI or external APIs

No direct ai_gateway, HTTP client, or execution engine imports. External calls belong in infrastructure adapters behind ports.

**Why elsewhere:** [ADR-0014](../../adr/0014-ai-gateway-isolation.md), [Infrastructure Architecture](INFRASTRUCTURE_ARCHITECTURE.md).

### Coordinate cross-bounded-context writes

Use cases operate within Project Brain only. Cross-context integration happens via domain events consumed elsewhere.

**Why elsewhere:** Bounded context isolation ([Software Architecture Bible](../Software_Architecture_Bible.md) Chapter 21).

---

## Position inside Clean Architecture

The Application Layer sits **between Presentation and Domain** — depending inward on domain abstractions, consumed outward by presentation adapters.

```
Presentation Layer
        ↓  (invokes use cases)
Application Layer     ← you are here
        ↓  (invokes aggregate + ports)
Domain Layer
        ↑
Infrastructure Layer (implements repository ports)
```

Within `atlas/project_brain/application/`:

```
application/
├── commands/       # Write intent objects
├── queries/        # Read intent objects
├── use_cases/      # Operation orchestrators
├── dto/            # Outward projections (read models)
└── services/       # Application helpers (mapping, event collection)
```

Use cases import repository ports from `domain/ports/` ([ADR-0027](../../adr/0027-repository-port-placement.md)).

The Application Layer answers: *What operation is being requested, and in what order?*

---

## Responsibilities

| Responsibility | Application artifact |
|----------------|---------------------|
| Operation orchestration | Use case classes |
| Write intent | Commands |
| Read intent | Queries |
| Outward data projection | DTOs |
| Persistence contract | `ProjectBrainRepository` port (defined in `domain/ports/`) |
| Event extraction | `EventCollector` service |
| Aggregate → DTO mapping | `ProjectBrainMapper` service |
| Command structural validation | Command dataclass construction (not business rules) |

| Must NOT contain |
|------------------|
| HTTP routes or response models |
| Repository implementations |
| Domain invariant logic duplicated from entities |
| Framework-specific code |

---

## Dependency Rules

### Allowed dependencies

```
application/  →  domain/  +  shared/domain/
```

| From | May import |
|------|------------|
| `use_cases/` | `commands/`, `queries/`, `dto/`, `services/`, `domain/`, `domain/ports/` |
| `commands/`, `queries/` | `domain/value_objects/` (branded IDs), `shared/domain/types` |
| `dto/` | Domain types for mapping input only — not for exposing entities outward |
| `services/` | `domain/`, `dto/` |

Use cases depend on **port interfaces**, not concrete repository classes.

### Forbidden dependencies

| Import | Reason |
|--------|--------|
| `application/` → `api/` | Inward dependency violation |
| `application/` → `infrastructure/` | Use ports; infrastructure implements them |
| `application/` → `ai_gateway/` | External integration via infrastructure |
| `application/` → FastAPI / Pydantic (HTTP) | Framework isolation |
| `use_cases/` → concrete repository adapter | Dependency inversion violation |

---

## Execution Flow

Every application operation follows the same orchestration pattern.

```
Command or Query
        ↓
Use Case.execute()
        ↓
Load aggregate (repository.get_by_id) — reads only
        ↓
Invoke domain behavior (aggregate methods)
        ↓
Persist aggregate (repository.save) — writes
        ↓
Collect domain events (EventCollector)
        ↓
Map to DTO (ProjectBrainMapper)
        ↓
Return DTO to caller
```

### Write operation example

```
CreateProjectBrainCommand
        ↓
CreateProjectBrainUseCase.execute()
        ↓
ProjectBrain.create(...)          → domain factory
        ↓
repository.save(aggregate)
        ↓
EventCollector.collect(aggregate)
        ↓
ProjectBrainMapper.to_project_brain_dto(aggregate)
        ↓
ProjectBrainDTO
```

### Read operation example

```
GetProjectBrainByIdQuery
        ↓
GetProjectBrainUseCase.execute()
        ↓
repository.get_by_id(project_id)
        ↓
ProjectBrainMapper.to_project_brain_dto(aggregate)
        ↓
ProjectBrainDTO
```

Presentation Layer maps `ProjectBrainDTO` → `ProjectBrainResponse`. Domain entities never leave this flow at the application boundary.

---

## Internal Components

### Commands (write intent)

Explicit dataclasses expressing mutation intent: `CreateProjectBrainCommand`, `RecordDecisionCommand`, `RegisterDocumentCommand`, `AddConstraintCommand`, `AdvanceWorkflowStageCommand`, `ScheduleMeetingCommand`, `CompleteTaskCommand`.

Commands carry domain value types (`ActorId`, `ProjectId`) — not HTTP field names.

### Queries (read intent)

Read-only intent objects: `GetProjectBrainByIdQuery`. Future queries follow the same pattern.

### Use cases

| Use Case | Operation |
|----------|-----------|
| `CreateProjectBrainUseCase` | Instantiate and persist new aggregate |
| `GetProjectBrainUseCase` | Load and project aggregate |
| `RegisterDocumentUseCase` | Add document metadata to aggregate |
| `RecordDecisionUseCase` | Append immutable decision |
| `AddConstraintUseCase` | Append constraint |
| `AdvanceWorkflowStageUseCase` | Progress workflow |
| `ScheduleMeetingUseCase` | Record meeting |
| `CompleteTaskUseCase` | Complete task |

Each use case: one public `execute()` method, one repository dependency, returns a DTO.

### DTOs

Application read models: `ProjectBrainDTO` and facet DTOs (document, decision, task, meeting, constraint, workflow). Flat, serializable data structures with no behavior.

### Application services

| Service | Role |
|---------|------|
| **ProjectBrainMapper** | Aggregate → DTO projection |
| **EventCollector** | Extract and clear events from aggregate after mutation |

### Ports

| Port | Location | Implemented by |
|------|----------|----------------|
| `ProjectBrainRepository` | `domain/ports/` | `InMemoryProjectBrainRepository` (Sprint 1.4) |

---

## Ports

### ProjectBrainRepository

The primary application port for aggregate persistence:

| Method | Semantics |
|--------|-----------|
| `save(aggregate)` | Persist or update aggregate state |
| `get_by_id(project_id)` | Load by id; `None` if missing |
| `exists(project_id)` | Existence check |
| `list()` | Return all aggregates (development/testing) |
| `delete(project_id)` | Remove aggregate |

Defined as a Python `Protocol` in `domain/ports/`. Infrastructure adapters implement this contract without the application layer importing concrete classes.

Use cases depend on the port interface imported from the domain layer — never on repository adapter classes.

---

## Extension Points

| Extension | Steps |
|-----------|-------|
| New use case | Add command/query → use case → register in composition root |
| New operation on existing aggregate | Add domain method first, then use case calling it |
| New DTO field | Extend DTO + mapper; domain change if new facet |
| New port | Define Protocol in `domain/ports/`; implement in infrastructure |
| Event dispatch | Add publisher port (Sprint 3); call from use case after `EventCollector` |
| Transaction scope | Wrap use case `execute()` in infrastructure unit-of-work (Sprint 2+) |

---

## Future Evolution

| Sprint | Application evolution |
|--------|----------------------|
| **Current (1.4)** | 8 use cases; 2 exposed via REST; events collected only |
| **2** | Same use cases; persistent repository injected at composition root |
| **3** | `DomainEventPublisher` port; dispatch after `EventCollector` |
| **4** | Authenticated actor context injected into commands |
| **Future** | Additional use cases exposed via REST; saga orchestration if needed |

Use case signatures remain stable across infrastructure and presentation changes — that stability is the architectural goal.

---

## Design Principles

### One use case, one operation

Each use case class maps to one application capability. No multi-operation service classes.

**Clean Architecture relation:** Application services in the use case sense — not anemic domain wrappers.

### Commands and queries separated

Writes use commands; reads use queries. No generic "handle" methods mixing intent types (CQRS-lite).

### Constructor injection

Use cases receive ports via `__init__`. Dependencies are explicit and testable with fakes.

### DTOs at the boundary

Application returns DTOs. Presentation and domain remain decoupled from each other's shapes.

### Thin orchestration

If `execute()` grows beyond load → domain call → save → map, extract domain logic downward — not presentation logic upward.

### Port-based persistence

Use cases call `ProjectBrainRepository` — never SQL, never ORM, never file I/O.

### Testability without HTTP

Every use case is unit-testable with an in-memory repository fake and no FastAPI.

---

## Cross References

| Document | Relationship |
|----------|--------------|
| [Domain Architecture](DOMAIN_ARCHITECTURE.md) | Business rules and aggregate behavior |
| [Infrastructure Architecture](INFRASTRUCTURE_ARCHITECTURE.md) | Repository adapter implementations |
| [API Architecture](API_ARCHITECTURE.md) | Maps HTTP to commands/queries; invokes use cases |
| [DTO Isolation](API_ARCHITECTURE.md#dto-isolation) | DTO vs HTTP model separation |
| [Sprint 1.4 Validation](../SPRINT_1.4_VALIDATION.md) | Deliverable checklist |

---

## Related ADRs

| ADR | Relevance |
|-----|-----------|
| [ADR-0001](../../adr/0001-clean-architecture-layers.md) | Application layer position |
| [ADR-0003](../../adr/0003-project-brain-central-aggregate.md) | Use cases operate on ProjectBrain aggregate |
| [ADR-0013](../../adr/0013-event-driven-inter-engine-communication.md) | Event collection; future dispatch |
| [ADR-0016](../../adr/0016-mandatory-workflow-pipeline.md) | AdvanceWorkflowStageUseCase |
| [ADR-0025](../../adr/0025-presentation-layer.md) | Use cases invoked by presentation only |
| [ADR-0027](../../adr/0027-repository-port-placement.md) | Repository ports in domain/ports/ |

---

## Related C4 Diagrams

| C4 Level | Document | Relevance |
|----------|----------|-----------|
| Level 3 | [03-components.md](../c4/03-components.md) | Project Brain use case responsibilities |
| Level 4 | [04-code-organization.md](../c4/04-code-organization.md) | `application/` package structure |

---

## Document History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-07-22 | Initial Project Brain Application Layer architecture (Sprint 1.4) |
