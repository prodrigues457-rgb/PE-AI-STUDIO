# ADR-0019: Platform Services Container Rename

## Status

Accepted

## Context

Sprint 0 scaffold placed Platform Services under `src/platform/`. Python ships a stdlib module named `platform`, which conflicts with the package name and forces `sys.path` bootstrap workarounds in tests and import-linter tooling.

Platform Services (Studio Brain, Workflow, Human Actors, Knowledge Repository, Genome) require a stable import path that does not shadow the standard library and that reflects firm-level scope rather than generic "platform" terminology.

This decision was reserved during Sprint 0 correction planning (RFC-0001) and recorded as accepted at CTO approval before Sprint 1 implementation (2026-07-22). The ADR file was filed retroactively during ADR registry cleanup v2.0.

## Decision

1. **Rename the Platform Services container** from `src/platform/` to `src/studio/`.
2. **All Platform Service bounded contexts** live under `src/studio/`:
   - `studio_brain/`, `workflow/`, `human_actors/`, `knowledge_repository/`, `genome/`
3. **Import path** becomes `studio.*` — never `platform.*` for application code.
4. **Update tooling** (import-linter, pyproject packages, tests, documentation) when Implementação executes this ADR.
5. **Eliminate stdlib shadowing workarounds** once rename is complete.

## Alternatives Considered

**Keep `src/platform/` and retain bootstrap hacks.**
Rejected — permanent tooling complexity and confusing imports for every engineer and CI job.

**Rename to `src/platform_services/`.**
Rejected — verbose; `studio/` matches domain language (Studio Brain, firm-level services).

**Merge Platform Services into `atlas/`.**
Rejected — violates bounded context separation; Platform Services are not ATLAS cognitive engine code.

## Consequences

**Positive:**
- Removes Python stdlib `platform` naming conflict.
- Aligns folder name with Studio Brain and firm-level aggregates.
- Simplifies test bootstrap and import-linter configuration.

**Negative:**
- Requires coordinated rename across docs, tooling, and imports.
- Temporary drift until Implementação completes (code may still show `src/platform/`).

**Alignment:** Software Architecture Bible, Chapter 20 (Folder Organization).

**Implementation status:** Pending — decision accepted; rename not yet applied in repository.
