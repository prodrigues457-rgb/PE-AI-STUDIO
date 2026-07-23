# ADR-0016: Mandatory Workflow Pipeline with Gatekeeper

## Status

Accepted

## Context

The Constitution rule 1 states: "Knowledge before geometry." The product philosophy defines a mandatory design sequence: Client → Knowledge → Understanding → Planning → Architecture → Parametric Strategy → Geometry → Documentation → Presentation.

Without enforcement, developers and AI agents will inevitably create shortcuts — generating geometry before documents are ingested, running parametric optimization before plans are approved. The platform would become the very thing it was designed to prevent: a tool that draws before it thinks.

A mechanism is needed to enforce the workflow invariant at the domain level, not as UI policy alone.

## Decision

PE AI Studio enforces a **mandatory workflow pipeline** with nine stages, never invertible:

1. Knowledge
2. Understanding
3. Planning
4. Architecture
5. Parametric Strategy
6. Geometry
7. Documentation
8. Presentation

The **WorkflowGatekeeper** is a domain service that validates stage transitions on Project Brain:

| Transition | Prerequisite |
|-----------|-------------|
| → Understanding | At least one document ingested |
| → Planning | Knowledge Model populated; constraints extracted |
| → Architecture | Intent declared; goals derived |
| → Parametric Strategy | Architectural plan approved (human Decision) |
| → Geometry | Parametric strategy approved |
| → Documentation | Geometry references registered |
| → Presentation | Documentation complete |

Violations emit `ProjectStageBlocked` events with explicit reasons. Successful transitions emit `ProjectStageAdvanced`.

Workflow state is stored as a facet on Project Brain (WorkflowState value object).

## Alternatives Considered

**Workflow as UI-only enforcement — disable buttons until prerequisites met.**
Rejected because API consumers, AI agents, and engine integrations bypass UI. Domain-level enforcement is the only reliable gate.

**Soft warnings instead of hard blocks — allow override with confirmation.**
Rejected for geometry-before-knowledge scenarios. The Constitution rule 1 is absolute. Soft warnings erode under delivery pressure. Hard blocks with explicit `ProjectStageBlocked` events create auditable records of attempted violations.

**Flexible workflow — offices customize stage order.**
Rejected because the core invariant (knowledge before geometry) is non-negotiable. Studio Brain may configure additional sub-stages or approval requirements within the fixed pipeline, but cannot reorder Knowledge and Geometry.

**No workflow — trust architects to follow the process.**
Rejected because the platform's value proposition IS process enforcement. Without it, PE AI Studio is just another CAD tool with AI features.

## Consequences

**Positive:**
- Constitution rule 1 is mechanically enforced, not aspirational.
- Attempted violations are auditable via ProjectStageBlocked events.
- Every engine knows the project's current stage and can adapt behavior.
- Prevents AI agents from generating geometry prematurely.

**Negative:**
- Rigidity may frustrate experienced architects who want to sketch early.
- Edge cases (emergency redesigns, partial documentation) require explicit human Decisions to advance.
- WorkflowGatekeeper adds validation logic to every stage transition operation.

**Alignment:** Software Architecture Bible, Chapter 16 (Workflow), Chapter 3 (Constitution).
