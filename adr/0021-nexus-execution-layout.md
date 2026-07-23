# ADR-0021: NEXUS Execution Engine Layout

## Status

Accepted

## Context

NEXUS is the geometry execution engine (Rhino, Revit, Blender, Unreal adapters). Sprint 0 scaffold included `nexus/domain/`, `nexus/application/`, `nexus/api/`, and `nexus/infrastructure/adapters/` with extra adapters (Houdini, web viewer) beyond Architecture v1.0 scope.

[ADR-0012](0012-execution-engine-adapter-pattern.md) defines execution engines as adapter-only boundaries at the infrastructure edge. NEXUS requires a folder layout that keeps domain ports in the engine module and execution adapters isolated from bounded-context domain layers.

This ADR was reserved during Sprint 0 correction planning and accepted at CTO approval (2026-07-22). Filed retroactively during ADR registry cleanup v2.0.

## Decision

1. **NEXUS retains** `domain/` and `application/` for execution orchestration and port definitions (`GeometryExecutionPort` in `nexus/domain/ports/` when implemented).
2. **Rename** `infrastructure/adapters/` to `infrastructure/execution/`.
3. **Approved execution adapters** (Sprint 0+): `rhino/`, `revit/`, `blender/`, `unreal/` only.
4. **Remove from architecture:** `nexus/api/`, `houdini/`, `web_viewer/` — out of v1.0 scope.
5. **Dependency rule:** Bounded contexts invoke NEXUS through port interfaces and events — never import adapter implementations directly.

## Alternatives Considered

**Adapter-only NEXUS (no domain/application layers).**
Rejected — execution orchestration and port contracts still require explicit layers per [ADR-0001](0001-clean-architecture-layers.md).

**Keep `infrastructure/adapters/` naming.**
Rejected — `execution/` aligns with Constitution rule 4 (execution engines) and ADR-0012 vocabulary.

**Include Houdini and web viewer in v1.0 scaffold.**
Rejected — premature; add via ADR when product scope includes them.

## Consequences

**Positive:**
- Consistent execution engine layout across NEXUS and ORION.
- Clear adapter boundary for import-linter enforcement.
- Reduced scaffold surface area.

**Negative:**
- Rename and folder removal deferred until Implementação.
- C4 diagrams may show legacy `adapters/` path until updated.

**Alignment:** Software Architecture Bible, Chapters 23–26 (Execution Engines); [ADR-0012](0012-execution-engine-adapter-pattern.md).

**Implementation status:** Pending — decision accepted; folder restructure not yet applied in repository.
