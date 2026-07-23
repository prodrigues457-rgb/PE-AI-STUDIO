# PRD-006: Design Critic

**Version:** 1.0  
**Status:** Active  
**Bounded Context:** Design Critic  
**Engine:** Design Critic (fifth cognitive engine)  
**Architecture References:** Bible Ch. 14, ADR-0009, ADR-0015  

---

## 1. Overview

Design Critic is the **evaluation engine** of PE AI Studio. It assesses architectural proposals against quality, compliance, and coherence criteria. It is an advisor — never an editor, never a decision-maker.

Design Critic operates independently from ATLAS to ensure evaluation integrity: the engine that reasons must not be the engine that judges.

---

## 2. Goals

| # | Goal |
|---|------|
| G1 | Evaluate proposals against defined architectural quality dimensions |
| G2 | Produce advisory Critiques with scored findings and evidence |
| G3 | Support compliance checking against manuals, regulations, and best practices |
| G4 | Maintain evaluation history on Project Brain for traceability |
| G5 | Never edit geometry, mutate Project Brain directly, or record Decisions |
| G6 | Preserve human judgment as final authority |

---

## 3. Actors

| Actor | Interaction |
|-------|-------------|
| **Architect** | Triggers evaluation, reviews critiques, decides whether to act |
| **AI Assistant** | Assists scoring and evidence gathering — never decides |
| **Project Brain** | Source of constraints, intent, knowledge; receives CritiqueReferences |
| **Knowledge Repository** | Source of manuals, best practices, past failures |
| **NEXUS** | Optional geometry access via adapters for spatial evaluation |

---

## 4. Domain Concepts

| Concept | Description |
|---------|-------------|
| Critique | Evaluation record: target, findings, scores, evaluator, timestamp |
| EvaluationFinding | Scored finding on one dimension with evidence and recommendation |

### 4.1 Evaluation Dimensions (initial)

Circulation, VisualHierarchy, Accessibility, ManualCompliance, Constructability, Lighting, Branding, Budget, VisitorFlow, TechnicalRestrictions

---

## 5. Functional Requirements

### 5.1 Evaluation Trigger

| ID | Requirement |
|----|-------------|
| FR-001 | Human Actor shall trigger evaluation of a proposal, plan artifact, or geometry reference |
| FR-002 | Evaluation shall require ProjectBrainId and TargetRef |
| FR-003 | System shall determine applicable dimensions based on project type (exhibition, hospitality, etc.) |
| FR-004 | AI may suggest evaluation — human Actor must trigger or approve |

### 5.2 Scoring & Findings

| ID | Requirement |
|----|-------------|
| FR-010 | Each dimension shall produce an EvaluationFinding with Score (0–100), Severity, Evidence, Recommendation |
| FR-011 | Severity levels: Info, Warning, Critical |
| FR-012 | Recommendations shall be advisory text — never binding commands |
| FR-013 | Critique shall include optional OverallScore (aggregate) |
| FR-014 | CritiqueEvaluator port shall use AI Gateway for assisted scoring |

### 5.3 Evidence Sources

| ID | Requirement |
|----|-------------|
| FR-020 | Evaluation shall read constraints from Project Brain |
| FR-021 | Evaluation shall read intent and goals from Project Brain |
| FR-022 | Evaluation shall read relevant Knowledge Repository entries (manuals, failures, best practices) |
| FR-023 | Evaluation may read geometry metadata via NEXUS adapter (not domain geometry) |
| FR-024 | Every finding shall cite evidence sources |

### 5.4 Critique Publication

| ID | Requirement |
|----|-------------|
| FR-030 | System shall emit `CritiquePublished` on completion |
| FR-031 | CritiqueReference shall be appended to Project Brain via event |
| FR-032 | Design Critic shall never mutate Project Brain state directly |
| FR-033 | Critiques shall be append-only — re-evaluation creates new Critique |

### 5.5 Dimension Configuration

| ID | Requirement |
|----|-------------|
| FR-040 | Evaluation dimensions shall be configurable per project type |
| FR-041 | Exhibition projects shall include ManualCompliance and VisitorFlow by default |
| FR-042 | Custom dimensions may be added via ADR-approved configuration |

---

## 6. Non-Functional Requirements

| ID | Requirement |
|----|-------------|
| NFR-001 | Design Critic shall have read-only access to Project Brain and Knowledge Repository |
| NFR-002 | Evaluation shall complete within 60 seconds for standard proposals (AI-dependent) |
| NFR-003 | Critiques shall be persistable via CritiqueRepository port |
| NFR-004 | Design Critic domain shall not import NEXUS, Rhino, or geometry libraries |

---

## 7. Domain Events

**Published:**
- `CritiquePublished`

**Consumed:**
- None required (evaluations are triggered on demand)

---

## 8. Inputs

| Input | Source |
|-------|--------|
| Proposal / plan artifact | Architect or Reasoning engine |
| Geometry reference | NEXUS (optional) |
| Constraints, intent, knowledge | Project Brain |
| Manuals, best practices, failures | Knowledge Repository |
| Project type configuration | Studio Brain / Workflow |

---

## 9. Outputs

| Output | Consumer |
|--------|----------|
| Critique with EvaluationFindings | Project Brain (via CritiqueReference) |
| Advisory recommendations | Architect |
| Compliance reports | Architect, Commercial Team |

---

## 10. Acceptance Criteria

| # | Criterion |
|---|-----------|
| AC-001 | Architect triggers evaluation; CritiquePublished event emitted |
| AC-002 | Critique contains findings for all applicable dimensions with scores and evidence |
| AC-003 | Design Critic does not modify geometry or Project Brain directly |
| AC-004 | ManualCompliance finding references exhibition manual from Knowledge Repository |
| AC-005 | Recommendations are advisory — no automatic Decision or Constraint created |
| AC-006 | Re-evaluation produces new Critique; previous critique remains accessible |
| AC-007 | Design Critic cannot record Decisions — attempt rejected |

---

## 11. Dependencies

| Dependency | PRD / ADR |
|------------|-----------|
| Project Brain | PRD-001 |
| Knowledge Repository | PRD-003 |
| Execution Adapter | PRD-008 (optional geometry metadata) |
| AI Gateway | ADR-0014 |
| Human Actors | ADR-0015 |

---

## 12. Out of Scope

- Geometry editing or creation
- Decision recording
- Workflow stage advancement
- Automated pass/fail gates that block pipeline
- Real-time continuous evaluation during modeling (future enhancement)
- Phase 1 implementation — deferred to Phase 10 per Bible roadmap

---

## 13. First Vertical Slice (MVP)

1. EvaluateProposal (triggered by Architect)  
2. PublishCritique (event + CritiqueReference on Project Brain)  
3. GetCritiqueHistory for Project Brain  
