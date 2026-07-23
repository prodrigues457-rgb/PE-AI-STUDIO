# PRD-007: Workflow

**Version:** 1.0  
**Status:** Active  
**Bounded Context:** Workflow Orchestration  
**Engine / Layer:** Platform  
**Architecture References:** Bible Ch. 16, ADR-0016, ADR-0015  

---

## 1. Overview

Workflow Orchestration enforces the **mandatory design pipeline** of PE AI Studio. The sequence Client → Knowledge → Understanding → Planning → Architecture → Parametric Strategy → Geometry → Documentation → Presentation must never be inverted.

The WorkflowGatekeeper domain service validates every stage transition on Project Brain, embodying Constitution rule 1: **Knowledge before geometry**.

---

## 2. Goals

| # | Goal |
|---|------|
| G1 | Enforce the nine-stage mandatory pipeline on every project |
| G2 | Prevent geometry before knowledge is established |
| G3 | Require human Decision approval before parametric and geometry stages |
| G4 | Emit auditable events for all transitions and blocked attempts |
| G5 | Support office-specific workflow policy configuration via Studio Brain |
| G6 | Provide clear stage status to all engines and actors |

---

## 3. Actors

| Actor | Interaction |
|-------|-------------|
| **Architect** | Requests stage advancement; records approval Decisions |
| **WorkflowGatekeeper** | Domain service validating transitions |
| **All engines** | Read current stage; adapt behavior accordingly |
| **Project Brain** | Stores WorkflowState facet |
| **Studio Brain** | Configures office-specific workflow policies |

---

## 4. Workflow Stages

| Stage | Order | Primary Engine |
|-------|-------|---------------|
| Knowledge | 1 | ATLAS |
| Understanding | 2 | ATLAS |
| Planning | 3 | ATLAS |
| Architecture | 4 | ATLAS + Design Critic |
| Parametric Strategy | 5 | ORION |
| Geometry | 6 | NEXUS |
| Documentation | 7 | NEXUS + ATLAS |
| Presentation | 8 | LUMEN |

Note: Stage 0 (implicit) is Project Brain creation. "Client" in the pipeline diagram represents project initiation, not a workflow stage enum.

---

## 5. Functional Requirements

### 5.1 Stage Transitions

| ID | Requirement |
|----|-------------|
| FR-001 | System shall track current WorkflowStage on Project Brain as WorkflowState value object |
| FR-002 | System shall only allow forward transitions by one stage at a time |
| FR-003 | Backward transitions require human Decision with rationale (e.g., redesign) |
| FR-004 | System shall emit `ProjectStageAdvanced` on successful transition |
| FR-005 | System shall emit `ProjectStageBlocked` with reason on failed transition |

### 5.2 Transition Guards

| ID | Transition | Prerequisite |
|----|-----------|-------------|
| FR-010 | → Understanding | At least one document ingested with Parsed status |
| FR-011 | → Planning | KnowledgeScope populated; at least one constraint extracted |
| FR-012 | → Architecture | Intent declared; at least one Architectural Goal confirmed |
| FR-013 | → Parametric Strategy | Human Decision approving architectural plan |
| FR-014 | → Geometry | Human Decision approving parametric strategy |
| FR-015 | → Documentation | At least one GeometryReference registered |
| FR-016 | → Presentation | Documentation stage requirements met (configurable per office) |
| FR-017 | → Completed | Presentation delivered; triggers ProjectCompleted |

### 5.3 Blocked Attempts

| ID | Requirement |
|----|-------------|
| FR-020 | Attempt to skip stages shall be rejected with explicit reason |
| FR-021 | Attempt to reach Geometry before Knowledge shall be rejected (Constitution rule 1) |
| FR-022 | Attempt to reach Parametric Strategy without approved plan shall be rejected |
| FR-023 | Blocked attempts shall be traceable via ProjectStageBlocked events |

### 5.4 Office Policy Configuration

| ID | Requirement |
|----|-------------|
| FR-030 | Studio Brain may configure additional sub-approval requirements within stages |
| FR-031 | Office policies shall not alter stage order or remove core guards |
| FR-032 | Office policies may add optional review checkpoints |

### 5.5 Project Completion

| ID | Requirement |
|----|-------------|
| FR-040 | Transition to Completed shall emit `ProjectCompleted` event |
| FR-041 | ProjectCompleted shall trigger Knowledge Repository extraction (PRD-003) |
| FR-042 | ProjectCompleted shall trigger Genome learning pipeline (future) |
| FR-043 | Completed Project Brain shall move to Studio Brain archive references |

---

## 6. Non-Functional Requirements

| ID | Requirement |
|----|-------------|
| NFR-001 | WorkflowGatekeeper shall be a domain service — enforceable without UI |
| NFR-002 | Stage validation shall complete in under 100ms (no external calls in guard) |
| NFR-003 | Workflow state shall survive system restarts via persistence |
| NFR-004 | All engines shall query current stage before executing stage-gated operations |

---

## 7. Domain Events

**Published:**
- `ProjectStageAdvanced`
- `ProjectStageBlocked`
- `ProjectCompleted`

**Consumed:**
- `DocumentIngested` — may satisfy Understanding guard
- `KnowledgeItemAdded` — may satisfy Planning guard
- `IntentDeclared` — may satisfy Architecture guard
- `DecisionRecorded` — may satisfy Parametric/Geometry guards
- `GeometryReferenceRegistered` — may satisfy Documentation guard

---

## 8. Inputs

| Input | Source |
|-------|--------|
| Stage advancement request | Architect or engine (via use case) |
| Approval Decisions | Project Brain |
| Document/knowledge/intent/geometry status | Project Brain facets |
| Office workflow policies | Studio Brain |

---

## 9. Outputs

| Output | Consumer |
|--------|----------|
| Updated WorkflowState | Project Brain |
| Stage advancement/blocked events | All engines, traceability |
| ProjectCompleted | Knowledge Repository, Genome, Studio Brain |

---

## 10. Acceptance Criteria

| # | Criterion |
|---|-----------|
| AC-001 | New Project Brain starts at Knowledge stage |
| AC-002 | Cannot advance to Understanding without ingested document |
| AC-003 | Cannot advance to Geometry without approved parametric strategy Decision |
| AC-004 | Attempt to jump from Knowledge to Geometry is blocked with ProjectStageBlocked |
| AC-005 | Successful advancement emits ProjectStageAdvanced with from/to stages |
| AC-006 | Backward transition requires Decision with rationale |
| AC-007 | ProjectCompleted triggers downstream events for repository and genome |

---

## 11. Dependencies

| Dependency | PRD / ADR |
|------------|-----------|
| Project Brain | PRD-001 |
| Studio Brain | Bible Ch. 9 (policy config) |
| Human Actors / Decisions | ADR-0015, ADR-0017 |
| Execution Adapter | PRD-008 (geometry gate) |

---

## 12. Out of Scope

- UI workflow visualization (frontend)
- Parallel workflows or branching pipelines
- Custom stage ordering per office
- Automatic stage advancement without human approval (except Knowledge → Understanding when guards satisfied)
- Time-based SLA enforcement on stages (future enhancement)

---

## 13. First Vertical Slice (MVP)

1. InitializeProjectBrain at Knowledge stage  
2. AdvanceProjectStage (with guard validation)  
3. BlockInvalidTransition (e.g., Knowledge → Geometry)  
4. CompleteProject (emit ProjectCompleted)  
