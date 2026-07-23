# ADR-0009: Design Critic as Fifth Cognitive Engine

## Status

Accepted

## Context

Architectural design requires continuous evaluation: circulation quality, accessibility, manual compliance, constructability, branding consistency, budget coherence, and more. Currently, this evaluation happens informally — in design reviews, redline sessions, and senior architect judgment.

PE AI Studio must support this evaluation systematically without replacing the architect's judgment. The Architecture Review mandated Design Critic as a new cognitive engine that evaluates proposals but never edits geometry or makes decisions.

Design Critic must remain independent from ATLAS (which reasons and plans) to avoid the conflict of interest where the same system both proposes and judges.

## Decision

**Design Critic** is the fifth cognitive engine of PE AI Studio, independent from ATLAS.

Responsibilities:
- Evaluate architectural proposals against defined dimensions: Circulation, Visual Hierarchy, Accessibility, Manual Compliance, Constructability, Lighting, Branding, Budget, Visitor Flow, Technical Restrictions.
- Produce Critique entities with scored EvaluationFindings, evidence, and advisory recommendations.
- Read from Project Brain (constraints, intent, knowledge), Knowledge Repository (manuals, best practices), and optional Geometry References from NEXUS.
- Emit `CritiquePublished` events. Critique references are appended to Project Brain.

Rules:
- Design Critic never edits geometry.
- Design Critic never mutates Project Brain state directly — only via events.
- Design Critic never records Decisions.
- All critiques are advisory. The architect decides whether to act.
- AI assists evaluation; Human Actors trigger, review, and annotate critiques.

Position: Operates orthogonally to the main pipeline (ATLAS → ORION → NEXUS → LUMEN). Available after Planning stage.

## Alternatives Considered

**Design Critic as a module within ATLAS.**
Rejected because ATLAS owns reasoning and planning — it generates proposals. An evaluator must be independent from the proposer. Same-engine evaluation creates architectural bias.

**Design Critic as a feature of the UI — checklist panel.**
Rejected because evaluation must be available to all engines and recorded in Project Brain for traceability. A UI-only checklist is not auditable or consumable by other systems.

**Automated pass/fail gates that block workflow progression.**
Rejected because it violates Human First and Constitution rule 5. Critiques are advisory. Workflow gates enforce stage prerequisites (knowledge before geometry), not design quality judgments.

**External tool integration (e.g., third-party compliance checker).**
Deferred as a future adapter within Design Critic. The engine boundary is established now; specific evaluation tools can be added via infrastructure adapters later.

## Consequences

**Positive:**
- Systematic, repeatable evaluation across all projects.
- Evaluation history is traceable in Project Brain.
- Independent engine ensures evaluation integrity.
- Evaluation dimensions are extensible per project type (exhibition vs hospitality).

**Negative:**
- AI-assisted evaluation quality depends on context completeness and prompt engineering.
- Risk of architects over-relying on critique scores — mitigated by advisory-only rule.
- Additional engine to implement, test, and maintain.

**Alignment:** Software Architecture Bible, Chapter 14 (Design Critic), Chapter 7 (Cognitive Engines).
