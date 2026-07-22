# Architecture Decision Records

This directory contains the Architecture Decision Records (ADRs) for PE AI Studio.

ADRs document significant architectural decisions: their context, the decision made, alternatives considered, and consequences. They are the mechanism for evolving Architecture v1.0 beyond the [Software Architecture Bible](../docs/Software_Architecture_Bible.md).

## Rules

- No architectural change without an ADR.
- ADRs are immutable once accepted. Supersession creates a new ADR referencing the old one.
- ADRs that modify frozen v1.0 boundaries require CTO approval.
- All ADRs reference the Bible chapter they affect.

## Index

| ADR | Title | Status | Bible Chapter |
|-----|-------|--------|---------------|
| [ADR-0001](0001-clean-architecture-layers.md) | Clean Architecture Four-Layer Structure | Accepted | 19 |
| [ADR-0002](0002-cognitive-engine-boundaries.md) | Cognitive Engine Boundaries | Accepted | 7 |
| [ADR-0003](0003-project-brain-central-aggregate.md) | Project Brain as Central Project Aggregate | Accepted | 8 |
| [ADR-0004](0004-studio-brain-firm-aggregate.md) | Studio Brain as Firm-Level Aggregate | Accepted | 9 |
| [ADR-0005](0005-knowledge-model-domain-abstraction.md) | Knowledge Model as Domain Abstraction | Accepted | 10 |
| [ADR-0006](0006-knowledge-graph-vector-infrastructure.md) | Knowledge Graph and Vector Database as Infrastructure | Accepted | 10 |
| [ADR-0007](0007-intent-engine-bounded-context.md) | Intent Engine Bounded Context | Accepted | 12 |
| [ADR-0008](0008-design-language-bounded-context.md) | Design Language Bounded Context | Accepted | 13 |
| [ADR-0009](0009-design-critic-cognitive-engine.md) | Design Critic as Fifth Cognitive Engine | Accepted | 14 |
| [ADR-0010](0010-genome-seven-independent-domains.md) | Architectural Genome Split into Seven Domains | Accepted | 15 |
| [ADR-0011](0011-knowledge-repository-replaces-office-memory.md) | Knowledge Repository Replaces Office Memory | Accepted | 11 |
| [ADR-0012](0012-execution-engine-adapter-pattern.md) | Execution Engine Adapter Pattern | Accepted | 23–26 |
| [ADR-0013](0013-event-driven-inter-engine-communication.md) | Event-Driven Inter-Engine Communication | Accepted | 18 |
| [ADR-0014](0014-ai-gateway-isolation.md) | AI Gateway Isolation from Domain Layer | Accepted | 22 |
| [ADR-0015](0015-human-actors-authorship-preservation.md) | Human Actors and Authorship Preservation | Accepted | 17 |
| [ADR-0016](0016-mandatory-workflow-pipeline.md) | Mandatory Workflow Pipeline with Gatekeeper | Accepted | 16 |
| [ADR-0017](0017-immutable-decisions-traceability.md) | Immutable Decisions and Append-Only Traceability | Accepted | 28 |
| [ADR-0018](0018-geometry-references-not-domain-geometry.md) | Geometry References Instead of Domain Geometry | Accepted | 8, 23 |
| [ADR-0024](0024-remove-shared-utils.md) | Remove shared/utils Package | Accepted | 20 |

## ADR Format

Each ADR follows this structure:

- **Status** — Proposed, Accepted, Deprecated, or Superseded
- **Context** — The issue motivating the decision
- **Decision** — What was decided
- **Alternatives Considered** — Other options evaluated
- **Consequences** — What becomes easier or harder

## Document History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-07-22 | Initial ADR set derived from Software Architecture Bible v1.0 |
