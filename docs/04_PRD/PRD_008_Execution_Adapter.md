# PRD-008: Execution Adapter

**Version:** 1.0  
**Status:** Active  
**Bounded Context:** Execution Adapters (NEXUS + ORION infrastructure)  
**Engine:** NEXUS (geometry), ORION (parametric)  
**Architecture References:** Bible Ch. 23–26, ADR-0012, ADR-0018, ADR-0016  

---

## 1. Overview

Execution Adapters bridge PE AI Studio's domain to external execution engines. They implement **GeometryExecutionPort** (NEXUS) and **ParametricExecutionPort** (ORION), allowing the platform to create and manipulate geometry and parametric definitions without coupling the domain to any specific engine.

Rhino and Grasshopper are the **first** adapters. The architecture requires support for future engines (Revit, Blender, Unreal, Houdini, Web Viewer, Cloud) without domain changes.

---

## 2. Goals

| # | Goal |
|---|------|
| G1 | Execute geometry operations via pluggable adapters |
| G2 | Execute parametric definitions via Grasshopper adapter |
| G3 | Return GeometryReferences — never raw geometry to domain |
| G4 | Register geometry artifacts on Project Brain via events |
| G5 | Enforce Workflow gates before any execution |
| G6 | Enable future engine addition with zero domain changes |

---

## 3. Actors

| Actor | Interaction |
|-------|-------------|
| **Architect** | Triggers execution via approved workflow stage |
| **ORION** | Calls ParametricExecutionPort |
| **NEXUS** | Calls GeometryExecutionPort; manages adapter registry |
| **Rhino Adapter** | First GeometryExecutionPort implementation |
| **Grasshopper Adapter** | First ParametricExecutionPort implementation |
| **Project Brain** | Receives GeometryReferences via events |
| **Design Critic** | Reads geometry metadata via adapter (optional) |

---

## 4. Port Definitions

### 4.1 GeometryExecutionPort (NEXUS)

| Operation | Description |
|-----------|-------------|
| create_geometry | Generate geometry from parametric definition or specification |
| modify_geometry | Update existing geometry artifact |
| register_layers | Create/manage layer structure |
| register_blocks | Create/manage block definitions |
| apply_materials | Assign materials to geometry |
| add_annotations | Add dimensions, text, labels |
| export_artifact | Produce exportable file in engine-native format |
| get_artifact_metadata | Return metadata for GeometryReference creation |
| delete_artifact | Remove geometry artifact from engine storage |

### 4.2 ParametricExecutionPort (ORION)

| Operation | Description |
|-----------|-------------|
| execute_definition | Run a parametric definition with input parameters |
| optimize | Run optimization against criteria from Project Brain |
| validate | Check parametric definition integrity |
| get_outputs | Retrieve parametric output references |
| list_definitions | List available parametric definitions for project |

---

## 5. Functional Requirements

### 5.1 Adapter Registry

| ID | Requirement |
|----|-------------|
| FR-001 | NEXUS shall maintain adapter registry mapping engine IDs to adapter implementations |
| FR-002 | Initial registry shall include: rhino (active), revit/blender/unreal/houdini/web_viewer/cloud (stub) |
| FR-003 | New adapters shall be registrable at runtime without domain code changes |
| FR-004 | Adapter registration shall require ADR approval |

### 5.2 Rhino Adapter

| ID | Requirement |
|----|-------------|
| FR-010 | RhinoAdapter shall implement GeometryExecutionPort using RhinoCommon |
| FR-011 | All RhinoCommon imports shall exist only in `nexus/infrastructure/adapters/rhino/` |
| FR-012 | RhinoAdapter shall run as separate process where possible |
| FR-013 | RhinoAdapter shall communicate via structured messages (JSON) across process boundary |
| FR-014 | RhinoAdapter failures shall emit error events — never crash domain |
| FR-015 | RhinoAdapter shall return artifact metadata, not mesh data, to NEXUS application layer |

### 5.3 Grasshopper Adapter

| ID | Requirement |
|----|-------------|
| FR-020 | GrasshopperAdapter shall implement ParametricExecutionPort |
| FR-021 | All Grasshopper SDK imports shall exist only in `orion/infrastructure/` |
| FR-022 | GrasshopperAdapter shall execute definitions inside Rhino process |
| FR-023 | Parametric outputs shall be references and data structures — not domain geometry |
| FR-024 | Optimization criteria shall come from Project Brain constraints and intent goals |

### 5.4 Geometry Reference Registration

| ID | Requirement |
|----|-------------|
| FR-030 | Successful geometry execution shall produce GeometryReference value object |
| FR-031 | GeometryReference shall include: ExecutionEngine, ArtifactRef, Version, CreatedAt, CreatedBy |
| FR-032 | NEXUS shall emit `GeometryReferenceRegistered` event |
| FR-033 | Project Brain shall append GeometryReference via event handler |
| FR-034 | No geometry data shall cross the domain boundary (ADR-0018) |

### 5.5 Workflow Integration

| ID | Requirement |
|----|-------------|
| FR-040 | Geometry execution shall require Project Brain at Geometry stage (PRD-007) |
| FR-041 | Parametric execution shall require Project Brain at Parametric Strategy stage |
| FR-042 | Attempt to execute before approved stage shall be rejected |
| FR-043 | Execution operations shall record CreatedBy Human Actor |

### 5.6 Execution Chain

| ID | Requirement |
|----|-------------|
| FR-050 | Standard chain: ORION (parametric) → NEXUS (geometry) → LUMEN (visualization) |
| FR-051 | ORION outputs feed NEXUS as parametric strategy inputs |
| FR-052 | NEXUS outputs feed LUMEN as geometry references for rendering |

---

## 6. Non-Functional Requirements

| ID | Requirement |
|----|-------------|
| NFR-001 | Adapter failure shall not corrupt Project Brain state |
| NFR-002 | Geometry operations may take minutes — async execution with status polling |
| NFR-003 | Adapter processes shall be restartable without domain state loss |
| NFR-004 | All adapter communication shall be logged for debugging |
| NFR-005 | Rhino adapter integration tests may require Rhino installed — domain tests shall not |

---

## 7. Domain Events

**Published:**
- `GeometryReferenceRegistered`
- `GeometryExecutionStarted`
- `GeometryExecutionCompleted`
- `GeometryExecutionFailed`
- `ParametricExecutionStarted`
- `ParametricExecutionCompleted`
- `ParametricExecutionFailed`

**Consumed:**
- `ProjectStageAdvanced` — enable/disable execution based on stage

---

## 8. Inputs

| Input | Source |
|-------|--------|
| Parametric strategy | ORION application layer |
| Parametric definitions | ORION domain / Grasshopper files |
| Optimization criteria | Project Brain (constraints, intent goals) |
| Layer/block/material specifications | Reasoning & Planning outputs |
| Workflow stage | Project Brain WorkflowState |
| Human Actor (creator) | Human Actors context |

---

## 9. Outputs

| Output | Consumer |
|--------|----------|
| GeometryReference | Project Brain |
| Parametric output references | NEXUS (for geometry creation) |
| Exported artifacts | File storage (infrastructure) |
| Artifact metadata | Design Critic, LUMEN |
| Execution status events | Workflow, UI/API |

---

## 10. Acceptance Criteria

| # | Criterion |
|---|-----------|
| AC-001 | RhinoAdapter implements all GeometryExecutionPort operations |
| AC-002 | Geometry execution at Knowledge stage is rejected by workflow guard |
| AC-003 | Successful execution emits GeometryReferenceRegistered with metadata only |
| AC-004 | Project Brain contains GeometryReference — no mesh/brep data in domain |
| AC-005 | GrasshopperAdapter executes definition and returns output references |
| AC-006 | RhinoAdapter failure emits GeometryExecutionFailed — Project Brain unchanged |
| AC-007 | Stub Revit adapter is registrable without modifying domain or application code |
| AC-008 | Domain unit tests pass without Rhino installed |

---

## 11. Dependencies

| Dependency | PRD / ADR |
|------------|-----------|
| Project Brain | PRD-001 |
| Workflow | PRD-007 |
| Human Actors | ADR-0015 |
| Geometry References | ADR-0018 |
| ORION | Future PRD (parametric domain) |
| LUMEN | Future PRD (visualization) |

---

## 12. Out of Scope

- Domain geometry calculations
- Rhino plugin UI development
- Grasshopper definition authoring tools
- Real-time collaborative modeling
- Revit/Blender/Unreal adapter implementation (future ADRs)
- Cloud rendering infrastructure
- Phase 1 implementation — deferred to Phases 11–12 per Bible roadmap

---

## 13. First Vertical Slice (MVP)

1. GeometryExecutionPort protocol definition (domain/infrastructure boundary)  
2. RhinoAdapter stub that returns mock GeometryReference  
3. RegisterGeometryReference on Project Brain via event  
4. Workflow gate rejection before Geometry stage  
5. GrasshopperAdapter stub that returns mock parametric outputs  

---

## 14. Future Adapters (Planned)

| Engine | Port | Status |
|--------|------|--------|
| Rhino 8 | GeometryExecutionPort | Primary |
| Grasshopper | ParametricExecutionPort | Primary |
| Revit | GeometryExecutionPort | Planned (ADR required) |
| Blender | GeometryExecutionPort | Planned (ADR required) |
| Unreal Engine | GeometryExecutionPort | Planned (ADR required) |
| Houdini | GeometryExecutionPort | Planned (ADR required) |
| Web Viewer | GeometryExecutionPort | Planned (ADR required) |
| Cloud Services | Both ports | Planned (ADR required) |
