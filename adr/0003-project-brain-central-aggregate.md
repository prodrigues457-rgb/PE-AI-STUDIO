# ADR-0003: Project Brain as Central Project Aggregate

## Status

Accepted

## Context

PE AI Studio must maintain a canonical representation of every architectural project. Without a single source of truth, project knowledge fragments across CAD files, emails, AI chat sessions, spreadsheets, and rendering outputs.

The original PRD-001 referred to "Project Mind." The Architecture Review renamed this to "Project Brain" and expanded its scope to include 15 mandatory facets: Client, Project, Knowledge, Intent, Constraints, Decisions, Tasks, Meetings, Documents, Geometry References, Brand Information, Workflow State, Knowledge Repository References, Genome References, Human Actors, and Design Language.

A decision is required on whether project truth is distributed across engines or centralized in one aggregate.

## Decision

**Project Brain** is the single aggregate root for all project-scoped concerns. There is exactly one Project Brain per project.

Project Brain contains all 15 mandatory facets as defined in the Software Architecture Bible, Chapter 8. No other bounded context may claim canonical project state.

Other contexts contribute to Project Brain through:
- Domain events (e.g., `IntentDeclared`, `CritiquePublished`)
- Port interfaces (e.g., Knowledge Model ports)
- References (e.g., GeometryReference, GenomeReference, RepositoryReference)

Project Brain never stores raw geometry, graph database objects, or vector embeddings. It stores references and structured domain entities.

The deprecated term "Project Mind" is replaced by "Project Brain" across all documentation and code.

## Alternatives Considered

**Distributed project state across engines — each engine owns its slice.**
Rejected because no engine would have the complete project picture. Cross-engine queries would require orchestration for every read. The "canonical representation" requirement from PRD-001 would be unfulfilled.

**Project Brain as a thin index with data stored in engine-specific databases.**
Rejected because it reduces Project Brain to a pointer registry rather than a true aggregate. Business invariants (e.g., "no geometry without knowledge") cannot be enforced on an index alone.

**CAD file (Rhino .3dm) as the canonical project representation.**
Rejected because it violates Constitution rules 1 and 4. Geometry files are execution artifacts, not knowledge representations. They cannot store decisions, intent, constraints, or traceability.

**Project Brain as a document store (folder of PDFs and files).**
Rejected because unstructured files cannot enforce workflow gates, authorship rules, or structured knowledge relationships.

## Consequences

**Positive:**
- Every engine, agent, and human works from the same project understanding.
- Business invariants are enforceable on a single aggregate.
- API surface is clear: `GetProjectBrain` returns the full canonical view.
- PRD-001 deliverables map directly to Project Brain facets.

**Negative:**
- Project Brain aggregate is large — requires facet references and lazy loading to avoid performance issues.
- Risk of Project Brain becoming a god object if boundaries between facets are not maintained via ports and events.
- PRD-001 and cursor rules must be updated to reflect the rename from Project Mind.

**Alignment:** Software Architecture Bible, Chapter 8 (Project Brain), Chapter 6 (Ubiquitous Language).
