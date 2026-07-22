# ADR-0010: Architectural Genome Split into Seven Independent Domains

## Status

Accepted

## Context

Every architectural office develops a design DNA over time — proportions, materiality, lighting philosophy, construction logic, and more. PE AI Studio must capture this DNA as learned principles, not copied projects or geometry.

The Architecture Review rejected a single Genome module and mandated seven independent domains: Spatial, Material, Lighting, Composition, Experience, Construction, and Brand. Each domain learns principles specific to its design dimension.

Additionally, Design Language (ADR-0008) interprets universal styles while Genome learns office-specific principles. These must remain independent.

## Decision

The Architectural Genome is split into **seven independent bounded contexts**, each owning principles for one design dimension:

| Domain | Learns |
|--------|--------|
| Spatial Genome | Proportions, spatial hierarchy, room relationships |
| Material Genome | Materiality preferences, texture logic, finish strategies |
| Lighting Genome | Lighting philosophy, mood strategies, fixture logic |
| Composition Genome | Compositional rules, rhythm, balance, focal strategies |
| Experience Genome | Visitor journey, engagement patterns, emotional sequencing |
| Construction Genome | Detailing philosophy, assembly logic, joint strategies |
| Brand Genome | Brand-spatial integration, identity expression in space |

Each domain:
- Stores GenomePrinciple entities (statement, rationale, confidence, learned-from project reference).
- Never stores geometry, drawings, mesh data, or complete project copies.
- Requires human approval before principles enter Studio Brain.
- Is independently deployable and evolvable.

Genome learning pipeline:
1. Project reaches completion → `ProjectCompleted` event.
2. Each domain extracts candidate principles from decisions, constraints, and outcomes — never from geometry copies.
3. Human architect reviews and approves.
4. Approved principles stored in Studio Brain under the relevant domain.
5. Future Project Brains reference applicable principles via GenomeReferences.

## Alternatives Considered

**Single unified Genome module with tagged principles.**
Rejected because a monolithic module becomes a dumping ground. Spatial principles have different learning triggers, validation rules, and consumers than Brand principles. Independent domains enable focused evolution.

**Genome as a machine learning model trained on project geometry.**
Rejected because it violates Constitution rules 2 and 5, and the explicit mandate to never copy geometry. ML on geometry produces form copying, not principle learning. Genome stores human-readable, architect-approved principles.

**Genome merged with Design Language — office learns languages from projects.**
Rejected (see ADR-0008). Universal interpretation and office-specific learning are fundamentally different operations with different lifecycles and consumers.

**Flat list of principles without domain separation.**
Rejected because unconstrained principle lists cannot be efficiently queried by context. A lighting design decision needs Lighting Genome principles, not construction detailing principles.

## Consequences

**Positive:**
- Each genome domain evolves independently without affecting others.
- Phase 1 can implement Spatial + Brand genomes; others follow on demand.
- Principles are human-readable, reviewable, and traceable.
- Clear separation from Design Language prevents conceptual overlap.

**Negative:**
- Seven bounded contexts increases initial scaffolding complexity.
- Cross-domain principles (e.g., a principle affecting both spatial and lighting) must be stored in each relevant domain or referenced across domains via events.
- Learning pipeline must run seven extractors — mitigated by shared infrastructure with domain-specific logic.

**Alignment:** Software Architecture Bible, Chapter 15 (Architectural Genome), Chapter 9 (Studio Brain).
