# ADR-0007: Intent Engine Bounded Context

## Status

Accepted

## Context

Architectural projects begin with human objectives: "communicate innovation," "feel welcoming," "reflect brand premium positioning." These objectives are not knowledge (facts from documents) and not geometry (physical form). They are intentions that must be translated into actionable architectural targets.

Without a dedicated context for intent, objectives either remain as unstructured text in documents or are conflated with constraints. Reasoning and planning engines cannot consume vague objectives directly — they need decomposed, categorized architectural goals.

The Architecture Review mandated Intent Engine as a separate bounded context that transforms human objectives into architectural goals.

## Decision

The **Intent Engine** is a bounded context within ATLAS with the following responsibilities:

- Accept human-declared objectives (Intent entities).
- Decompose objectives into categorized Architectural Goals:
  - Spatial
  - Circulation
  - Lighting
  - Material
  - Branding
  - Visitor Experience
- Store Intent and Goals as references on Project Brain.
- Feed decomposed goals to Reasoning & Planning.

Rules:
- Only Human Actors may declare Intent. AI may suggest intents for human review.
- AI-derived goals require human confirmation before entering the Reasoning pipeline.
- Intent Engine does not store document knowledge, generate geometry, or record decisions.
- Intent is distinct from Constraints (which come from documents and regulations).

Position in pipeline: Design Language → Intent Engine → Reasoning & Planning.

## Alternatives Considered

**Intent as unstructured metadata on Project Brain — no dedicated engine.**
Rejected because decomposition into architectural goal categories requires specialized logic (potentially AI-assisted). Embedding this in Project Brain bloats the aggregate and mixes concerns.

**Intent merged into Knowledge Model — objectives stored as KnowledgeItems.**
Rejected because intent is prescriptive (what we want to achieve) while knowledge is descriptive (what we know). Conflating them makes it impossible to distinguish client aspirations from documented facts.

**Intent handled by Design Critic — evaluate whether objectives are met.**
Rejected because Design Critic evaluates proposals against criteria. Intent Engine defines the criteria from human objectives. Evaluation and definition are separate lifecycle stages.

**Free-form tags instead of categorized goals.**
Rejected because uncategorized tags cannot be consumed by parametric strategy (ORION) or geometry execution (NEXUS). Categories enable downstream engine integration.

## Consequences

**Positive:**
- Clear separation between what the client wants (Intent) and what the project knows (Knowledge).
- Reasoning & Planning receives structured, categorized inputs.
- Design Language can inform goal interpretation (e.g., "innovation" under Exhibition Design vs Hospitality).
- Human confirmation gate prevents AI from setting project direction autonomously.

**Negative:**
- Additional bounded context to implement and maintain.
- Intent vs Knowledge boundary must be clearly documented to prevent developer confusion.
- AI-assisted goal decomposition quality depends on prompt engineering and context from Project Brain.

**Alignment:** Software Architecture Bible, Chapter 12 (Intent Engine), Chapter 7 (Cognitive Engines).
