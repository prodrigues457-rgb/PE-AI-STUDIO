# Architecture Decision Records

This directory contains the Architecture Decision Records (ADRs) for PE AI Studio.

ADRs document significant architectural decisions: their context, the decision made, alternatives considered, and consequences. They are the mechanism for evolving Architecture v1.0 beyond the [Software Architecture Bible](../docs/Software_Architecture_Bible.md).

## Rules

- No architectural change without an ADR.
- ADRs are immutable once accepted. Supersession creates a new ADR referencing the old one.
- ADRs that modify frozen v1.0 boundaries require CTO approval.
- All ADRs reference the Bible chapter they affect.

## Architecture Baseline ADRs (PEAI-2026)

**Architecture freeze** and platform strategy ADRs live in [`docs/governance/adrs/`](../docs/governance/adrs/README.md) — **ADR0001–ADR0005**. These declare the frozen DOC · INT · DES · DEC · KRN · MEM · AUT · ENG · SPR baseline.

**Change control:** [RFC process](../docs/governance/rfc/README.md) — RFC0001–RFC0004.

The [`adr/`](adr/) directory retains **implementation ADRs** (Clean Architecture, Project Brain, etc.) — append-only 0001–0028 per GOVERNANCE §6.

## Index

| ADR                                                             | Title                                                 | Status   | Bible Chapter |
| --------------------------------------------------------------- | ----------------------------------------------------- | -------- | ------------- |
| [ADR-0001](0001-clean-architecture-layers.md)                   | Clean Architecture Four-Layer Structure               | Accepted | 19            |
| [ADR-0002](0002-cognitive-engine-boundaries.md)                 | Cognitive Engine Boundaries                           | Accepted | 7             |
| [ADR-0003](0003-project-brain-central-aggregate.md)             | Project Brain as Central Project Aggregate            | Accepted | 8             |
| [ADR-0004](0004-studio-brain-firm-aggregate.md)                 | Studio Brain as Firm-Level Aggregate                  | Accepted | 9             |
| [ADR-0005](0005-knowledge-model-domain-abstraction.md)          | Knowledge Model as Domain Abstraction                 | Accepted | 10            |
| [ADR-0006](0006-knowledge-graph-vector-infrastructure.md)       | Knowledge Graph and Vector Database as Infrastructure | Accepted | 10            |
| [ADR-0007](0007-intent-engine-bounded-context.md)               | Intent Engine Bounded Context                         | Accepted | 12            |
| [ADR-0008](0008-design-language-bounded-context.md)             | Design Language Bounded Context                       | Accepted | 13            |
| [ADR-0009](0009-design-critic-cognitive-engine.md)              | Design Critic as Fifth Cognitive Engine               | Accepted | 14            |
| [ADR-0010](0010-genome-seven-independent-domains.md)            | Architectural Genome Split into Seven Domains         | Accepted | 15            |
| [ADR-0011](0011-knowledge-repository-replaces-office-memory.md) | Knowledge Repository Replaces Office Memory           | Accepted | 11            |
| [ADR-0012](0012-execution-engine-adapter-pattern.md)            | Execution Engine Adapter Pattern                      | Accepted | 23–26         |
| [ADR-0013](0013-event-driven-inter-engine-communication.md)     | Event-Driven Inter-Engine Communication               | Accepted | 18            |
| [ADR-0014](0014-ai-gateway-isolation.md)                        | AI Gateway Isolation from Domain Layer                | Accepted | 22            |
| [ADR-0015](0015-human-actors-authorship-preservation.md)        | Human Actors and Authorship Preservation              | Accepted | 17            |
| [ADR-0016](0016-mandatory-workflow-pipeline.md)                 | Mandatory Workflow Pipeline with Gatekeeper           | Accepted | 16            |
| [ADR-0017](0017-immutable-decisions-traceability.md)            | Immutable Decisions and Append-Only Traceability      | Accepted | 28            |
| [ADR-0018](0018-geometry-references-not-domain-geometry.md)     | Geometry References Instead of Domain Geometry        | Accepted | 8, 23         |
| [ADR-0019](0019-platform-services-rename.md)                    | Platform Services Container Rename                    | Accepted | 20            |
| [ADR-0020](0020-shared-kernel-layer-structure.md)               | Shared Kernel Layer Structure                         | Accepted | 20            |
| [ADR-0021](0021-nexus-execution-layout.md)                      | NEXUS Execution Engine Layout                         | Accepted | 23–26         |
| [ADR-0022](0022-bootstrap-composition-root.md)                  | Bootstrap Composition Root and Environment Config     | Accepted | 19, 20        |
| [ADR-0023](0023-developer-tooling-architecture-tests.md)        | Developer Tooling and Architecture Test Suite         | Accepted | 21            |
| [ADR-0024](0024-remove-shared-utils.md)                         | Remove shared/utils Package                           | Accepted | 20            |
| [ADR-0025](0025-presentation-layer.md)                          | Presentation Layer Architecture                       | Accepted | 19, 21        |
| [ADR-0026](0026-no-shared-contracts-layer.md)                   | No shared/contracts Layer                             | Accepted | 20, 21        |
| [ADR-0027](0027-repository-port-placement.md)                   | Repository Port Placement in Domain Layer             | Accepted | 19, 21        |
| [ADR-0028](0028-project-brain-persistence.md)                   | Project Brain Persistence Technology                  | Accepted | 19, 21        |

## ADR Format

Each ADR follows this structure:

- **Status** — Proposed, Accepted, Deprecated, or Superseded
- **Context** — The issue motivating the decision
- **Decision** — What was decided
- **Alternatives Considered** — Other options evaluated
- **Consequences** — What becomes easier or harder

## EDR (Engineering Decision Records)

Architectural decisions live here (ADRs). **Engineering implementation decisions** — libraries, tooling, providers, CI/CD — are documented as **EDRs** in [`edr/`](../edr/README.md).

> **ADR ≠ EDR.** See [EDR Standard](../docs/governance/EDR_STANDARD.md).

## Document History

| Version | Date       | Changes                                                       |
| ------- | ---------- | ------------------------------------------------------------- |
| 1.0     | 2026-07-22 | Initial ADR set derived from Software Architecture Bible v1.0 |
| 1.1     | 2026-07-22 | Added ADR-0025 Presentation Layer Architecture                |
| 1.2     | 2026-07-22 | ADR registry cleanup v2.0: ADR-0019–0023, ADR-0026            |
| 1.3     | 2026-07-22 | Added ADR-0027 Repository Port Placement                      |
| 1.4     | 2026-07-22 | Added ADR-0028 Project Brain Persistence (Sprint 2)           |
