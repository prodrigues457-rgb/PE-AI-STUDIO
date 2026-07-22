# ADR-0008: Design Language Bounded Context

## Status

Accepted

## Context

Architectural design operates within named languages and movements: Minimalism, Silent Luxury, Exhibition Design, Hospitality, Biomimicry, Jacobsen, Contemporary Retail, and others. When a client or architect references a design language, the platform must interpret what that language means in spatial, material, lighting, and experiential terms.

Separately, each office develops its own design DNA over time (handled by Genome — ADR-0010). The platform must distinguish between universal style interpretation and office-specific learned principles.

The Architecture Review mandated Design Language as an independent bounded context with the responsibility to interpret — never to learn.

## Decision

**Design Language** is a bounded context within ATLAS with the following responsibilities:

- Maintain a catalog of named architectural languages and movements.
- Produce Language Interpretations across dimensions: Spatial, Material, Lighting, Composition, Experience, Construction, Brand.
- Each interpretation includes guidance, positive examples, and anti-patterns.
- Apply a Design Language Profile to a Project Brain, producing a reference that informs Intent Engine and Reasoning.

Rules:
- Design Language interprets. It never learns from projects.
- Design Language never edits geometry or makes decisions.
- Design Language is upstream of Intent Engine in the pipeline.
- Offices may extend the language catalog via Studio Brain configuration.
- Design Language and Genome remain strictly independent (see ADR-0010).

## Alternatives Considered

**Design languages as static prompt templates in the AI Gateway.**
Rejected because design language interpretation is a domain concept with structure (dimensions, examples, anti-patterns), not a one-shot prompt. Prompts may assist interpretation but the domain model owns the catalog and interpretations.

**Design Language merged into Genome — office learns languages from projects.**
Rejected because it conflates universal interpretation ("what is Minimalism?") with office-specific expression ("how does our office do Minimalism?"). A new office would have no language catalog until it completes projects.

**Design Language as a UI-only concern — dropdown in the frontend.**
Rejected because language interpretation must be available to all engines (Intent, Reasoning, Design Critic) via Project Brain references, not just the UI layer.

**No formal Design Language — rely on architect's implicit knowledge.**
Rejected because the platform's mission is to assist reasoning. Ignoring design language forces every interpretation to happen in the architect's head, reducing the platform's value.

## Consequences

**Positive:**
- Consistent interpretation of design languages across projects and team members.
- Intent Engine receives language-informed context for goal decomposition.
- Clear separation from Genome prevents office learning from corrupting universal definitions.
- Extensible catalog supports office-specific and custom languages.

**Negative:**
- Curating language interpretations requires architectural domain expertise.
- Initial catalog will be incomplete — must grow over time.
- Risk of oversimplification if interpretations are too generic.

**Alignment:** Software Architecture Bible, Chapter 13 (Design Language), Chapter 15 (Architectural Genome).
