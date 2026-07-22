# ADR-0013: Event-Driven Inter-Engine Communication

## Status

Accepted

## Context

PE AI Studio has five cognitive engines and multiple platform bounded contexts. These subsystems must communicate: document ingestion triggers knowledge indexing, intent declaration updates Project Brain, project completion triggers genome learning, geometry creation registers references.

Direct method calls between engines create tight coupling. If ORION imports ATLAS domain classes, neither can evolve independently. Shared mutable state across contexts leads to race conditions and untestable integrations.

The Software Architecture Bible mandates event-driven communication and the Constitution requires every decision to be traceable — an event log naturally serves as an audit trail.

## Decision

All communication between bounded contexts and cognitive engines is **event-driven**:

- Contexts publish **domain events** (immutable facts, past-tense naming).
- Contexts subscribe to events they care about via an event bus.
- No direct imports between engine domain layers.
- Anti-corruption layers translate external event payloads at boundaries.

Event bus phases:
- **Phase 1 (development):** In-process event bus with synchronous dispatch.
- **Future:** Message queue (Redis, RabbitMQ, cloud pub/sub) for distributed deployment.

Key events include: `ProjectBrainCreated`, `DocumentIngested`, `KnowledgeItemAdded`, `IntentDeclared`, `DecisionRecorded`, `ProjectStageAdvanced`, `CritiquePublished`, `GenomePrincipleLearned`, `GeometryReferenceRegistered`, `ProjectCompleted`.

Rules:
- Events carry minimal payloads — identifiers and changed data, not full aggregates.
- Event handlers must be idempotent where possible.
- Failed event processing must be retried or dead-lettered — events are never silently dropped.
- The domain layer defines events. Infrastructure provides the bus. Domain never depends on bus technology.

## Alternatives Considered

**Direct synchronous method calls between engine services.**
Rejected because it creates compile-time coupling. Changing ATLAS domain events requires recompiling ORION, NEXUS, and all downstream consumers.

**Shared database as integration point — engines read/write shared tables.**
Rejected because shared mutable state is the anti-pattern DDD explicitly avoids. No context owns the data. Invariants cannot be enforced. Race conditions are inevitable.

**REST API calls between engines.**
Rejected for Phase 1 internal communication. Adds network latency, serialization overhead, and failure modes for in-process operations. May be reconsidered when engines are physically distributed via future ADR.

**No formal communication — engines poll Project Brain on timer.**
Rejected because polling is inefficient, introduces stale data, and provides no audit trail of what triggered what.

## Consequences

**Positive:**
- Engines evolve and deploy independently.
- Event log serves as audit trail (Constitution rule 3).
- Contexts are testable in isolation by asserting emitted events.
- Async processing enables non-blocking knowledge indexing and genome learning.

**Negative:**
- Eventual consistency — subscribers may process events after the publisher continues.
- Event schema evolution requires versioning discipline.
- Debugging event chains is harder than following synchronous call stacks.
- In-process bus does not survive process crash — mitigated by future persistent queue.

**Alignment:** Software Architecture Bible, Chapter 18 (Event Driven Architecture), Chapter 21 (Dependency Rules).
