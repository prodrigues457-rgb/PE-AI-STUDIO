# ADR-0012: Execution Engine Adapter Pattern

## Status

Accepted

## Context

PE AI Studio requires geometry creation and manipulation (NEXUS) and parametric execution (ORION). Rhino 8 with RhinoCommon and Grasshopper are the initial execution technologies. However, the Software Architecture Bible and product vision explicitly state that Rhino is one execution engine among many — future engines include Revit, Blender, Unreal Engine, Houdini, Web Viewer, and Cloud Services.

If Rhino APIs enter the domain or application layers, every future engine change requires rewriting business logic. The Constitution mandates that Rhino and Grasshopper are execution engines, not domain concerns.

## Decision

All external execution engines are accessed exclusively through **adapter ports** in the infrastructure layer:

**GeometryExecutionPort (NEXUS):**
- Operations: create/modify geometry, manage layers/blocks/materials/annotations, export artifacts, return metadata.
- Returns GeometryReference value objects — never raw geometry data in the domain.
- First adapter: RhinoAdapter (RhinoCommon).
- Future adapters: Revit, Blender, Unreal, Houdini, WebViewer, Cloud.

**ParametricExecutionPort (ORION):**
- Operations: execute definitions, optimize, validate, retrieve outputs.
- Returns parametric output references — never raw geometry.
- First adapter: GrasshopperAdapter.
- Future adapters as needed.

**Adapter Registry (NEXUS):**
- Maps engine identifiers to adapter implementations.
- New adapters registered at runtime without modifying domain or application code.
- Adding a new adapter requires: ADR, adapter implementation, registry registration, integration tests. Zero domain changes.

Rules:
- All Rhino/Grasshopper SDK imports exist only in adapter infrastructure folders.
- Adapters run as separate processes where possible.
- Adapter failures emit events — never crash the domain.
- All geometry operations require prior Workflow gate approval (Geometry stage).

## Alternatives Considered

**Direct RhinoCommon calls from application layer.**
Rejected because it couples use cases to Rhino. Testing requires Rhino installed. Switching to Revit requires rewriting every use case.

**Rhino as the domain model — geometry types are domain entities.**
Rejected because it violates Constitution rule 4 and makes the domain untestable without Rhino. Geometry is an execution concern, not a knowledge concern.

**Single "ExecutionService" wrapping all engines in one class.**
Rejected because different engines have different capabilities (BIM vs mesh vs real-time). A monolithic wrapper either exposes lowest-common-denominator operations or becomes a god class.

**Plugin system with dynamically loaded DLLs.**
Deferred. The adapter registry achieves the same extensibility with simpler initial implementation. Dynamic loading may be added later if deployment requirements demand it.

## Consequences

**Positive:**
- Domain and application layers are engine-agnostic.
- New execution engines added without business logic changes.
- Each adapter is independently testable with mock engines.
- Rhino failures are isolated from Project Brain integrity.

**Negative:**
- Adapter abstraction may not capture all engine-specific capabilities — lowest-common-denominator risk.
- Separate process communication adds latency for geometry operations.
- Each adapter requires ongoing maintenance as external SDKs evolve.

**Alignment:** Software Architecture Bible, Chapters 23–26 (Execution Adapters, Rhino, Grasshopper, Future Adapters).
