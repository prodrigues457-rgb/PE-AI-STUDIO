# Domain Architecture

## Document Metadata

| Field | Value |
|-------|-------|
| **Version** | 1.0 |
| **Status** | Active |
| **Architecture Version** | 1.0 |
| **Implementation Version** | Sprint 1.4 |
| **Related Sprint** | 1.4 |
| **Related ADRs** | ADR-0001, ADR-0003, ADR-0013, ADR-0015, ADR-0016, ADR-0017, ADR-0018, ADR-0027 |
| **Owner** | Domain architecture team |
| **Last Reviewed** | 2026-07-22 |

**Document type:** Official architecture reference  
**Scope:** Domain Layer — Project Brain bounded context (Sprint 1.4)  
**Audience:** Senior engineers, architects, technical leads  
**Parent references:** [Software Architecture Bible](../Software_Architecture_Bible.md), [C4 Level 3 — Components](../c4/03-components.md), [C4 Level 4 — Code Organization](../c4/04-code-organization.md), [ADR-0001](../../adr/0001-clean-architecture-layers.md), [ADR-0003](../../adr/0003-project-brain-central-aggregate.md)

---

## Purpose

The Domain Layer is the **center of gravity** of a bounded context. For Project Brain, it defines what is true about an architectural project — its entities, invariants, lifecycle rules, and the facts the system records.

Its sole responsibility is to **model business truth and enforce business rules**:

- Define the aggregate root and owned entities
- Encode invariants that must never be violated
- Emit domain events when meaningful state changes occur
- Provide domain services for cross-entity rules that do not belong on a single entity
- Express ubiquitous language from PRD-001 in code

The Domain Layer has **no awareness** of HTTP, databases, frameworks, AI providers, or execution engines. It raises semantic exceptions when rules are violated; outer layers decide how to surface those failures.

If a change requires knowing how data is stored, serialized to JSON, or delivered over HTTP, it does not belong here.

---

## Non-goals

### Know about persistence technology

The domain must not import SQLite, ORM libraries, file paths, or repository implementations. Persistence is an infrastructure concern accessed through ports defined outside the domain package.

**Why elsewhere:** Dependency Inversion. The domain declares what persistence must do; infrastructure fulfills it.

### Import presentation or application frameworks

No FastAPI, Pydantic, Starlette, or HTTP constants. No use case classes or command DTOs.

**Why elsewhere:** Frameworks are delivery and orchestration details. Domain logic must run in unit tests without any outer layer present.

### Call external services

No AI gateway, Rhino SDK, email APIs, or message queues. External integration belongs in infrastructure adapters invoked by use cases.

**Why elsewhere:** [ADR-0014](../../adr/0014-ai-gateway-isolation.md) — vendor and network concerns stay at the system boundary.

### Serialize for HTTP clients

Domain entities and value objects must not appear in API response bodies or OpenAPI schemas.

**Why elsewhere:** [DTO Isolation in API Architecture](API_ARCHITECTURE.md#dto-isolation) — presentation models control the wire contract.

### Duplicate rules at outer layers

Business validation performed in routers or use cases that duplicates domain invariants creates drift. Outer layers orchestrate; the domain authorizes.

**Why elsewhere:** Single source of truth for business meaning. See [Application Architecture](APPLICATION_ARCHITECTURE.md).

### Store raw geometry or binary document content

Project Brain stores metadata, references, and structured facets — never mesh data, PDF bytes, or CAD objects ([ADR-0018](../../adr/0018-geometry-references-not-domain-geometry.md)).

**Why elsewhere:** Geometry and files are execution and storage artifacts, not domain truth.

---

## Position inside Clean Architecture

The Domain Layer sits at the **innermost ring**. All other layers depend on it; it depends on nothing external except the shared kernel.

```
Presentation Layer
        ↓
Application Layer
        ↓
Domain Layer          ← you are here
        ↑
Infrastructure Layer (implements ports declared for use by application)
```

Within `atlas/project_brain/domain/`:

```
domain/
├── entities/         # Aggregate root and owned entities
├── value_objects/    # Immutable typed values and enums
├── events/           # Domain events (past-tense facts)
└── services/         # Stateless domain services
```

The Domain Layer answers: *What is true about a project, and what rules must never be broken?*

---

## Responsibilities

| Responsibility | Owner in domain |
|----------------|-----------------|
| Aggregate consistency | `ProjectBrain` aggregate root |
| Entity lifecycle | Document, Decision, Task, Meeting, Constraint |
| Typed identifiers | Value objects wrapping shared kernel branded IDs |
| Invariant enforcement | Entity methods, aggregate methods, domain services |
| Domain events | Emitted on aggregate after state transitions |
| Authorship rules | `AuthorshipGuard` domain service |
| Workflow semantics | `WorkflowState`, `WorkflowStage` value objects |
| External context references | Immutable reference value objects (not foreign aggregates) |

| Must NOT contain |
|------------------|
| Repository implementations |
| Use case orchestration |
| HTTP or OpenAPI models |
| Database queries or ORM mappings |
| AI or execution engine calls |

---

## Dependency Rules

### Allowed dependencies

```
domain/  →  shared/domain/  (types, errors, events base, AggregateRoot)
```

| From | May import |
|------|------------|
| `domain/entities/` | `domain/value_objects/`, `domain/events/`, `domain/services/`, `shared/domain/` |
| `domain/value_objects/` | `shared/domain/` |
| `domain/events/` | `shared/domain/events/` |
| `domain/services/` | `domain/value_objects/`, `shared/domain/errors/` |

Pure Python only. No third-party packages beyond the standard library and shared kernel.

### Forbidden dependencies

| Import | Reason |
|--------|--------|
| `domain/` → `application/` | Inward dependency violation |
| `domain/` → `infrastructure/` | Dependency inversion violation |
| `domain/` → `api/` | Framework pollution |
| `domain/` → `ai_gateway/` | [ADR-0014](../../adr/0014-ai-gateway-isolation.md) |
| `domain/` → another bounded context | Cross-context coupling — use events |
| `domain/` → graph/vector/Rhino libraries | Vendor lock-in |

Import boundaries are enforced in CI via import-linter.

---

## Execution Flow

Domain logic executes when the Application Layer invokes aggregate behavior — never directly from HTTP.

```
Command / Query (application)
        ↓
Use Case loads aggregate via port
        ↓
Aggregate method invoked
        ↓
Entities / value objects validate input
        ↓
Domain service applies cross-entity rule (if needed)
        ↓
State mutation on aggregate
        ↓
Domain event recorded on aggregate
        ↓
Aggregate returned to use case
        ↓
Use Case persists via repository port
```

### Stage descriptions

1. **Use case invokes aggregate** — Application calls `ProjectBrain.create(...)`, `record_decision(...)`, or similar factory/mutation methods.

2. **Value object construction** — Branded IDs and references validate at construction (`ProjectId`, `ActorId`, `ClientReference`).

3. **Invariant enforcement** — Aggregate and entity methods reject illegal transitions (e.g., immutable decisions, workflow prerequisites).

4. **Domain service** — `AuthorshipGuard` ensures human authorship before a decision is recorded ([ADR-0015](../../adr/0015-human-actors-authorship-preservation.md)).

5. **Event emission** — Aggregate records events (`ProjectBrainCreated`, `DecisionRecorded`, etc.) in an internal collection.

6. **Event pull** — Application layer extracts events via `EventCollector` after persistence (Sprint 1.4 — collection only; bus dispatch deferred).

The Domain Layer participates in steps 2–5. Steps 1 and 6 belong to the Application Layer.

---

## Internal Components

### Aggregate root

**`ProjectBrain`** — single aggregate root per architectural project ([ADR-0003](../../adr/0003-project-brain-central-aggregate.md)). Owns all project-scoped facets: documents, constraints, decisions, tasks, meetings, workflow state, brand profile, and references to external contexts.

One aggregate instance = one project. All mutations flow through the aggregate root.

### Entities

| Entity | Role | Mutability |
|--------|------|------------|
| **Document** | Registered document metadata | Status transitions |
| **Decision** | Human-authored choice record | Immutable ([ADR-0017](../../adr/0017-immutable-decisions-traceability.md)) |
| **Constraint** | Binding project rule | Append-only |
| **Task** | Action item | Status transitions |
| **Meeting** | Recorded meeting | Append-only |

### Value objects

Typed, immutable values: `ProjectIdentity`, `ClientReference`, `GeometryReference`, `WorkflowState`, `AuthorshipAttribution`, `SourceReference`, branded IDs, and domain enums (`WorkflowStage`, `ConstraintSeverity`, `DocumentType`, etc.).

Value objects validate at construction and have no identity lifecycle separate from the aggregate.

### Domain events

Past-tense facts emitted by the aggregate:

| Event | Meaning |
|-------|---------|
| `ProjectBrainCreated` | New project aggregate initialized |
| `DocumentRegistered` | Document metadata added |
| `DecisionRecorded` | Decision appended (immutable) |
| `ConstraintAdded` | Constraint appended |
| `TaskCreated` | Task added |
| `MeetingRecorded` | Meeting recorded |
| `WorkflowAdvanced` | Workflow stage progressed |
| `GeometryReferenceRegistered` | Geometry reference pointer added |
| `ProjectStageBlocked` | Workflow transition rejected |

Events carry minimal payloads — identifiers and changed data, not full aggregate snapshots ([ADR-0013](../../adr/0013-event-driven-inter-engine-communication.md)).

### Domain services

| Service | Responsibility |
|---------|----------------|
| **AuthorshipGuard** | Enforces human authorship; rejects AI as author |

Additional domain services (`WorkflowGatekeeper`, `ConstraintValidator`) are specified in PRD-001 and enforced partially through aggregate methods; dedicated services may be extracted as rules grow.

---

## Ports

Repository and outbound integration port interfaces live in **`domain/ports/`** per [ADR-0027](../../adr/0027-repository-port-placement.md) and [ADR-0001](../../adr/0001-clean-architecture-layers.md).

| Port | File | Role |
|------|------|------|
| `ProjectBrainRepository` | `domain/ports/project_brain_repository.py` | Aggregate persistence |

Use cases import ports from `domain.ports`. Infrastructure adapters implement port protocols via structural subtyping.

The domain also exposes its contract through:

- **Aggregate public API** — methods on `ProjectBrain` and entities
- **Domain events** — facts for downstream consumers
- **Semantic exceptions** — `DomainValidationError`, `InvariantViolationError`, `BusinessRuleViolationError` from `shared/domain/errors`

Future ports (Human Actor lookup, event publisher) are added under `domain/ports/` via ADR — not as generic shared contracts.

---

## Extension Points

| Extension | Mechanism |
|-----------|-----------|
| New facet on aggregate | Add entity/value object + aggregate method + domain event |
| New invariant | Entity or aggregate method; domain service if cross-entity |
| New domain event | Dataclass in `domain/events/`; emit from aggregate |
| New enum / value object | Add to `domain/value_objects/` |
| Authorship rule | Extend `AuthorshipGuard` or new domain service |
| Workflow rule | Extend `WorkflowState` transitions on aggregate |

All extensions remain pure domain — no new imports from outer layers.

---

## Future Evolution

| Sprint | Domain evolution |
|--------|------------------|
| **Current (1.4)** | Full Project Brain aggregate; events collected, not dispatched |
| **2** | No domain changes for persistence — same aggregate |
| **3** | Event bus consumes existing domain events — no event schema change required |
| **4+** | Human Actor entity enrichment; WorkflowGatekeeper as dedicated service |
| **Future** | Additional facets (KnowledgeScopeRef mutations via events from Knowledge Model) |

Domain changes require PRD alignment and ADR when crossing bounded context boundaries.

---

## Design Principles

### Aggregate as single entry point

All state changes to owned entities pass through `ProjectBrain`. No external code mutates `Decision` or `Document` directly.

**Clean Architecture relation:** The aggregate is the consistency boundary — the domain's unit of transactional integrity.

### Ubiquitous language

Code names match PRD-001 and Bible Chapter 8: Project Brain, Decision, Constraint, Geometry Reference — not generic CRUD names.

### Immutability where truth must not change

Decisions are append-only and immutable ([ADR-0017](../../adr/0017-immutable-decisions-traceability.md)). Corrections create new records; history is preserved.

### Fail with domain semantics

Raise domain exceptions with business meaning. Never return HTTP status codes or error JSON shapes.

### Events as facts

Domain events describe what **happened** — past tense, immutable, minimal payload.

### Pure domain

Zero framework imports. Every domain test runs without infrastructure, HTTP, or AI.

### References, not copies

External bounded contexts appear as reference value objects updated via events — never as embedded foreign aggregates.

---

## Cross References

| Document | Relationship |
|----------|--------------|
| [Application Architecture](APPLICATION_ARCHITECTURE.md) | Orchestrates domain via use cases |
| [Infrastructure Architecture](INFRASTRUCTURE_ARCHITECTURE.md) | Persists aggregates through repository adapter |
| [API Architecture](API_ARCHITECTURE.md) | Never exposes domain entities over HTTP |
| [PRD-001 Project Brain](../04_PRD/PRD_001_Project_Brain.md) | Product requirements source |
| [Sprint 1.4 Validation](../SPRINT_1.4_VALIDATION.md) | Implementation status |

---

## Related ADRs

| ADR | Relevance |
|-----|-----------|
| [ADR-0001](../../adr/0001-clean-architecture-layers.md) | Domain as innermost layer |
| [ADR-0003](../../adr/0003-project-brain-central-aggregate.md) | Project Brain as central aggregate |
| [ADR-0013](../../adr/0013-event-driven-inter-engine-communication.md) | Domain event rules |
| [ADR-0015](../../adr/0015-human-actors-authorship-preservation.md) | AuthorshipGuard, ActorId |
| [ADR-0016](../../adr/0016-mandatory-workflow-pipeline.md) | WorkflowState, stage gates |
| [ADR-0017](../../adr/0017-immutable-decisions-traceability.md) | Decision immutability |
| [ADR-0018](../../adr/0018-geometry-references-not-domain-geometry.md) | GeometryReference metadata only |
| [ADR-0027](../../adr/0027-repository-port-placement.md) | Repository ports in domain/ports/ |

---

## Related C4 Diagrams

| C4 Level | Document | Relevance |
|----------|----------|-----------|
| Level 3 | [03-components.md](../c4/03-components.md) | Project Brain as central ATLAS component |
| Level 4 | [04-code-organization.md](../c4/04-code-organization.md) | `domain/` package structure |

---

## Document History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-07-22 | Initial Project Brain Domain Layer architecture (Sprint 1.4) |
