# ADR-0004: Studio Brain as Firm-Level Aggregate

## Status

Accepted

## Context

Project Brain (ADR-0003) captures everything about a single project. However, an architectural office operates beyond individual projects. It accumulates design culture, supplier relationships, learned principles, standards, and cross-project knowledge over years.

The Software Architecture Bible introduces knowledge that spans projects: Knowledge Repository, Architectural Genome, office standards, and firm-wide Human Actors. These cannot belong to any single Project Brain without duplication and inconsistency.

A firm-level aggregate is needed to complement Project Brain.

## Decision

**Studio Brain** is the single aggregate root for all firm-scoped (office-scoped) concerns. There is exactly one Studio Brain per architectural office.

Studio Brain contains:
- Office Identity
- Knowledge Repository (owned, not referenced)
- Genome Domain references (all seven)
- Active and completed Project Brain references
- Firm-wide Human Actors roster
- Office Standards and templates
- Design Language Catalog
- Supplier Network
- Workflow Policies

Relationship rules:
- Studio Brain owns firm-level data. Project Brain references Studio Brain.
- Project Brain never receives project-specific data from Studio Brain in reverse.
- Genome learning writes to Studio Brain, not Project Brain.
- Completed projects feed Studio Brain via `ProjectCompleted` domain events.

## Alternatives Considered

**Extend Project Brain to include firm-level data as a special "office project."**
Rejected because it conflates project lifecycle with office lifecycle. An office outlives any project. Firm data would be duplicated or orphaned when projects archive.

**Knowledge Repository as the sole firm-level construct — no Studio Brain.**
Rejected because Knowledge Repository is a storage and indexing concern, not an aggregate. It does not own genome principles, office standards, workflow policies, or team composition. A repository is a facet of Studio Brain, not its replacement.

**Separate databases per concern (genome DB, repository DB, standards DB) with no unifying aggregate.**
Rejected because cross-cutting firm queries ("what does this office know about exhibition design?") would require joining multiple systems without a unifying model.

**Studio Brain as a configuration file.**
Rejected because firm intelligence is dynamic — it grows with every completed project. A static config cannot capture learned principles, lessons, or evolving standards.

## Consequences

**Positive:**
- Clear separation between project intelligence and office intelligence.
- Genome learning has a natural home with clear write boundaries.
- New projects inherit office knowledge via Studio Brain references.
- Supports the long-term vision of PE AI Studio as an operating system for architectural offices.

**Negative:**
- Two "Brain" aggregates increase conceptual complexity for new team members.
- Synchronization between Studio Brain and Project Brain must be event-driven and carefully designed.
- Studio Brain implementation is deferred to Phase 8 — early phases operate with Project Brain only.

**Alignment:** Software Architecture Bible, Chapter 9 (Studio Brain), Chapter 8 (Project Brain).
