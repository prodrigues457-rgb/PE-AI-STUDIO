# ADR-0011: Knowledge Repository Replaces Office Memory

## Status

Accepted

## Context

PE AI Studio must compound knowledge across projects. An office that completes 200 exhibition stands should be smarter on project 201 than on project 1. The original architecture referred to "Office Memory" as a top-level concept for this compounding knowledge.

The Architecture Review replaced Office Memory with **Knowledge Repository** — a broader firm long-term memory that stores not only cross-project learnings but also clients, brands, fairs, materials, construction systems, suppliers, lessons learned, failures, and best practices. Office Memory becomes one capability within Knowledge Repository.

## Decision

**Knowledge Repository** is the firm-scoped bounded context for all long-term office memory. It is owned by Studio Brain (ADR-0004).

Knowledge Repository stores:
- Projects (references), Clients, Brands, Fairs & Events
- Materials, Construction Systems, Suppliers
- Lessons Learned, Failures, Best Practices

**Office Memory** is a capability (sub-module) within Knowledge Repository responsible for cross-project compounding — indexing completed project insights for future reference.

Integration with Project Brain:
- Project Brain holds RepositoryReferences (pointers with relevance notes).
- Project Brain never duplicates firm-level data.
- When a project completes, `ProjectCompleted` event triggers extraction of lessons, failures, and best practices into Knowledge Repository.

Rules:
- Entries are append-only. Updates create new versions.
- Failures are first-class entries — an office that hides failures cannot learn.
- No geometry or complete project files stored in Knowledge Repository.

The deprecated term "Office Memory" as a top-level module is replaced by Knowledge Repository. "Office Memory" remains valid as a named capability within it.

## Alternatives Considered

**Keep Office Memory as the top-level concept — no Knowledge Repository.**
Rejected because office memory is broader than cross-project compounding. Clients, suppliers, materials, and construction systems are firm assets, not "memories." A repository more accurately describes the storage and indexing model.

**External knowledge base (Notion, Confluence) as the Knowledge Repository.**
Rejected for domain integration. External tools cannot emit domain events, enforce Project Brain references, or participate in the workflow pipeline. External tools may serve as ingestion sources via document parsers.

**Per-project archive folders as the repository.**
Rejected because unstructured folders cannot support structured queries ("show all failures related to lighting in exhibition projects"), cross-referencing, or event-driven integration with Genome learning.

**Knowledge Repository as part of Project Brain — each project carries all firm knowledge.**
Rejected because it duplicates firm data across every project, creates consistency nightmares, and violates aggregate scope boundaries.

## Consequences

**Positive:**
- Unified firm memory with structured categories and query capabilities.
- Office Memory compounding is one capability among many, not the entire model.
- Project Brain stays lean — references instead of duplicates.
- Failures as first-class entries promote a learning culture.

**Negative:**
- Knowledge Repository scope must be carefully managed to avoid becoming a second monolith.
- Initial implementation (Phase 8) deferred — early phases operate without firm memory.
- Migration path needed if any early prototypes used "Office Memory" terminology in code.

**Alignment:** Software Architecture Bible, Chapter 11 (Knowledge Repository), Chapter 9 (Studio Brain).
