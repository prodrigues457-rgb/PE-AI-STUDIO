# ADR-0018: Geometry References Instead of Domain Geometry Storage

## Status

Accepted

## Context

PE AI Studio interacts with geometry through execution engines (Rhino, future adapters). Geometry data — meshes, NURBS surfaces, breps — is large, engine-specific, and mutable. The domain layer must remain pure, testable, and engine-agnostic.

The Constitution rule 4 states: "Rhino and Grasshopper are execution engines." Constitution rule 1 states: "Knowledge before geometry." Together, these mean geometry is never the source of truth and never belongs in the domain.

Project Brain must acknowledge that geometry exists without owning it.

## Decision

The domain layer **never stores geometry data**. Instead, it stores **GeometryReference** value objects:

- `ExecutionEngine` — which adapter created the artifact (Rhino, Revit, Blender, Unreal, Houdini, WebViewer, Cloud)
- `ArtifactRef` — opaque pointer to the artifact in the execution engine's storage
- `Version` — artifact version for change tracking
- `CreatedAt` — timestamp
- `CreatedBy` — HumanActorId

Geometry lifecycle:
1. Workflow gate approves Geometry stage.
2. ORION produces parametric strategy.
3. NEXUS adapter executes geometry in the external engine.
4. Adapter returns artifact metadata (not geometry data).
5. NEXUS emits `GeometryReferenceRegistered` event.
6. Project Brain stores the GeometryReference.

Rules:
- No mesh, NURBS, or brep data in domain entities, value objects, or events.
- No Rhino file (.3dm) is the canonical project representation.
- Geometry operations require prior Workflow gate approval.
- Adapter failures do not corrupt Project Brain state.
- Design Critic may read geometry via adapter for evaluation — results are Critiques, not geometry mutations.

## Alternatives Considered

**Store simplified geometry (bounding boxes, volumes) in the domain for spatial reasoning.**
Deferred, not rejected. Spatial summaries (gross area, footprint polygon) may be stored as KnowledgeItems in the Knowledge Model if needed for reasoning. Raw geometry remains in execution engines. A future ADR will address spatial summary extraction if required.

**Store geometry as domain entities with RhinoCommon types.**
Rejected because it imports Rhino into the domain, violates Constitution rule 4, makes tests require Rhino, and prevents multi-engine support.

**Store geometry files (.3dm, .rvt) as Document entities in Project Brain.**
Rejected because files are documents, not live geometry. A .3dm file is a snapshot, not the working geometry state. Conflating files with geometry references creates versioning confusion.

**No geometry tracking in Project Brain — geometry exists only in Rhino.**
Rejected because Project Brain would have no awareness of what geometry exists, who created it, or which stage it belongs to. Workflow gates for Documentation and Presentation require geometry references.

## Consequences

**Positive:**
- Domain remains pure, testable, and engine-agnostic.
- Multi-engine support is natural — each adapter registers references the same way.
- Project Brain stays lightweight — no large binary data in the aggregate.
- Clear boundary: domain knows geometry exists; execution engines know what it looks like.

**Negative:**
- Domain cannot perform geometric calculations directly — must delegate to NEXUS adapters.
- GeometryReference resolution requires adapter availability — offline access limited.
- Two sources of truth for geometry (adapter storage + Project Brain references) require synchronization via events.

**Alignment:** Software Architecture Bible, Chapter 8 (Project Brain), Chapters 23–26 (Execution Adapters), Chapter 3 (Constitution).
