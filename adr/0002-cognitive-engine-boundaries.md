# ADR-0002: Cognitive Engine Boundaries

## Status

Accepted

## Context

PE AI Studio requires distinct subsystems for knowledge/reasoning, parametric execution, geometry execution, visualization, and design evaluation. The Technical Blueprint defines a pipeline: ATLAS → ORION → NEXUS → LUMEN.

The platform must not become a monolithic application where document parsing, parametric algorithms, Rhino interaction, and rendering are intertwined. Each subsystem has different lifecycles, technologies, deployment constraints, and failure modes.

The Architecture Review added Design Critic as a fifth cognitive engine and defined Intent Engine and Design Language as bounded contexts within ATLAS. A clear decision on engine boundaries and responsibilities is required.

## Decision

PE AI Studio is composed of five cognitive engines and three execution-oriented engines:

**Cognitive engines:**
- **ATLAS** — Document understanding, reasoning, planning, Project Brain orchestration, decision support. Owns Project Brain, Knowledge Model, Intent Engine, Design Language, and Reasoning & Planning bounded contexts.
- **Intent Engine** — Transforms human objectives into architectural goals. Bounded context within ATLAS.
- **Design Language** — Interprets architectural styles and movements. Bounded context within ATLAS.
- **Design Critic** — Evaluates proposals against quality and compliance criteria. Independent cognitive engine.
- **ORION** — Parametric reasoning, Grasshopper execution, optimization.

**Execution engines:**
- **NEXUS** — Geometry execution via pluggable adapters.
- **LUMEN** — Visualization, rendering, presentation.

Engine pipeline: `ATLAS → ORION → NEXUS → LUMEN`. Design Critic operates orthogonally, reading from Project Brain at any post-Planning stage.

No engine may own canonical project truth outside Project Brain. No engine may import another engine's domain layer directly.

## Alternatives Considered

**Single monolithic "AI Engine" handling everything from documents to rendering.**
Rejected because it violates modular architecture, makes testing impossible, and couples unrelated failure domains. A document parsing failure would risk geometry corruption.

**Design Critic as a module within ATLAS.**
Rejected because evaluation must remain independent from reasoning. ATLAS assists design; Design Critic evaluates it. Merging them creates a conflict of interest in the architecture — the same engine would both propose and judge.

**Six separate microservices from day one.**
Rejected for initial development. Engines are bounded contexts within a modular monorepo, communicating via domain events. Physical separation is deferred until operational requirements demand it.

**Intent Engine and Design Language as platform services outside ATLAS.**
Rejected because both are reasoning capabilities tightly coupled to Project Brain and document understanding. They belong in the ATLAS domain but as separate bounded contexts with clear boundaries.

## Consequences

**Positive:**
- Each engine evolves independently with its own technology choices.
- Failure isolation — NEXUS adapter failure does not corrupt ATLAS knowledge.
- Clear ownership for engineers and AI agents working on specific engines.
- Design Critic independence ensures evaluation integrity.

**Negative:**
- Cross-engine features require event-driven coordination, adding integration complexity.
- More bounded contexts to scaffold and maintain.
- Engine boundary decisions must be revisited if new capabilities emerge (requires new ADR).

**Alignment:** Software Architecture Bible, Chapter 7 (Cognitive Engines), Chapter 5 (Domain Driven Design).
