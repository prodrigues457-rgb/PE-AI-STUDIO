# PE AI Studio — Software Architecture Bible

**Version:** 1.0  
**Status:** Official Engineering Reference  
**Architecture Baseline:** Frozen v1.0 (CTO-approved, 2026-07-22)  
**Document Type:** Implementation-independent architectural specification  
**Audience:** Software engineers, architects, technical leads, AI agents  

---

## About This Document

This document is the **single source of truth** for PE AI Studio. Every future implementation, design discussion, and architectural change must align with this Bible.

**Rules of use:**

- Implementation must follow this document unless an approved Architecture Decision Record (ADR) explicitly supersedes a section.
- This document contains **no production code**. It describes concepts, boundaries, responsibilities, and rules.
- All technology choices referenced here are **recommendations**, not mandates, unless stated as architectural invariants.
- When in doubt, consult the Constitution (Chapter 3) first.

---

## Table of Contents

1. [Vision](#chapter-1-vision)
2. [Product Philosophy](#chapter-2-product-philosophy)
3. [Constitution](#chapter-3-constitution)
4. [Business Domain](#chapter-4-business-domain)
5. [Domain Driven Design](#chapter-5-domain-driven-design)
6. [Ubiquitous Language](#chapter-6-ubiquitous-language)
7. [Cognitive Engines](#chapter-7-cognitive-engines)
8. [Project Brain](#chapter-8-project-brain)
9. [Studio Brain](#chapter-9-studio-brain)
10. [Knowledge Model](#chapter-10-knowledge-model)
11. [Knowledge Repository](#chapter-11-knowledge-repository)
12. [Intent Engine](#chapter-12-intent-engine)
13. [Design Language](#chapter-13-design-language)
14. [Design Critic](#chapter-14-design-critic)
15. [Architectural Genome](#chapter-15-architectural-genome)
16. [Workflow](#chapter-16-workflow)
17. [Human Actors](#chapter-17-human-actors)
18. [Event Driven Architecture](#chapter-18-event-driven-architecture)
19. [Clean Architecture](#chapter-19-clean-architecture)
20. [Folder Organization](#chapter-20-folder-organization)
21. [Dependency Rules](#chapter-21-dependency-rules)
22. [AI Gateway](#chapter-22-ai-gateway)
23. [Execution Adapters](#chapter-23-execution-adapters)
24. [Rhino Adapter](#chapter-24-rhino-adapter)
25. [Grasshopper Adapter](#chapter-25-grasshopper-adapter)
26. [Future Adapters](#chapter-26-future-adapters)
27. [Security](#chapter-27-security)
28. [Traceability](#chapter-28-traceability)
29. [Architecture Decision Records](#chapter-29-architecture-decision-records)
30. [Roadmap](#chapter-30-roadmap)

---

## Chapter 1: Vision

### 1.1 Mission

PE AI Studio exists to create the world's most intelligent AI platform dedicated to architecture, exhibition design, interior design, and architectural visualization.

The platform must **understand a project before generating any geometry**.

### 1.2 What PE AI Studio Is

PE AI Studio is an **Architectural Intelligence Platform**. It is:

- A knowledge engine
- An architectural reasoning engine
- A project intelligence platform
- A design assistant
- An office memory system

### 1.3 What PE AI Studio Is Not

PE AI Studio is explicitly **not**:

- A rendering software
- A Rhino plugin
- A GPT wrapper
- A prompt generator

Rhino, Grasshopper, and other tools are **execution engines** — subordinate to project intelligence, never its center.

### 1.4 Long-Term Goal

PE AI Studio must become an **operating system for architectural offices**. Its mission is to preserve and amplify architectural intelligence — not replace architects, but make every architect exponentially more capable.

### 1.5 Architectural Invariant

> The software must think before it models.  
> Knowledge always comes before geometry.  
> The architect always remains the author.

---

## Chapter 2: Product Philosophy

### 2.1 Knowledge First

An architect does not begin by drawing. An architect begins by understanding.

PE AI Studio will never generate geometry before understanding:

- The briefing
- The client
- The event
- The brand
- The manual
- Technical restrictions
- Construction constraints
- Budget
- Schedule
- Project history

Only after this understanding can geometry exist. **Knowledge precedes design.**

Every project begins with knowledge acquisition. The software must read and understand every available source: PDFs, briefings, exhibition manuals, brandbooks, CAD drawings, images, spreadsheets, emails, and meeting notes. These documents become structured knowledge. Project documentation is never ignored.

### 2.2 Human First

The architect is always the author.

- The AI never owns ideas.
- The AI never decides aesthetics.
- The AI never invents architecture without explicit request.
- The AI's responsibility is to assist reasoning.

### 2.3 Parametric Native

Architecture in this platform is expressed through parametric thinking. Grasshopper is the parametric execution layer. Parametric strategy follows planning — never precedes it.

### 2.4 Modular Architecture

Every module must be independent. Business logic must never depend on Rhino, Grasshopper, or any specific AI vendor. Engines communicate through defined boundaries. Components are replaceable without rewriting the domain.

---

## Chapter 3: Constitution

The Constitution is the supreme law of PE AI Studio. No architectural or implementation decision may violate it.

| # | Rule | Meaning |
|---|------|---------|
| 1 | **Knowledge before geometry** | No geometry execution without prior project understanding recorded in Project Brain |
| 2 | **Human authorship is preserved** | Every creative and strategic decision is attributed to a human actor |
| 3 | **Every decision must be traceable** | Decisions are immutable records with rationale, author, and source references |
| 4 | **Rhino and Grasshopper are execution engines** | They execute; they do not own project truth |
| 5 | **AI assists, never replaces the architect** | AI may extract, suggest, evaluate, and decompose — never author or decide |

**Enforcement:** The Workflow Gatekeeper (Chapter 16) and Authorship Guard (Chapter 17) are the primary domain mechanisms that enforce the Constitution at runtime.

---

## Chapter 4: Business Domain

### 4.1 Domain Overview

PE AI Studio operates in the domain of **architectural practice intelligence** — the capture, structuring, reasoning, evaluation, and execution of architectural design knowledge across the lifecycle of projects and offices.

### 4.2 Core Business Capabilities

| Capability | Description |
|------------|-------------|
| **Project Intelligence** | Canonical representation of every project via Project Brain |
| **Office Intelligence** | Firm-level memory, genome, and standards via Studio Brain |
| **Knowledge Acquisition** | Ingestion and structuring of all project documentation |
| **Intent Translation** | Conversion of human objectives into architectural goals |
| **Design Interpretation** | Translation of architectural languages into actionable guidance |
| **Reasoning & Planning** | Decision support with full traceability |
| **Design Evaluation** | Advisory critique of architectural proposals |
| **Parametric Execution** | Algorithmic and Grasshopper-based design strategies |
| **Geometry Execution** | Pluggable CAD/3D engine interaction |
| **Visualization & Presentation** | Rendering, storytelling, and deliverable production |

### 4.3 Primary Actors

| Actor | Role in the domain |
|-------|-------------------|
| **Architect** | Author of design decisions; primary user |
| **Client** | Source of requirements and objectives |
| **Commercial Team** | Business constraints, budget, schedule |
| **Supplier / Builder** | Construction and material realities |
| **Visitor / Stakeholder** | Experience and accessibility perspective |
| **AI Assistant** | Extracts, suggests, evaluates — never authors |

### 4.4 Domain Boundaries

The business domain ends where execution begins. Rhino files, Grasshopper definitions, render outputs, and vector embeddings are **artifacts** — not domain truth. Domain truth lives in Project Brain, Studio Brain, and their associated knowledge structures.

---

## Chapter 5: Domain Driven Design

### 5.1 Strategic Design

PE AI Studio is decomposed into **bounded contexts**, each with explicit ownership, ubiquitous language, and integration boundaries. Contexts map to cognitive engines, platform services, and the two Brain aggregates.

**Design decisions:**

- **Project Brain** is the aggregate root for project-scoped concerns.
- **Studio Brain** is the aggregate root for firm-scoped concerns.
- Each cognitive engine owns its bounded context and communicates via domain events.
- Anti-corruption layers protect domain purity at every engine boundary.

### 5.2 Tactical Design

Within each bounded context, standard DDD patterns apply:

| Pattern | Usage |
|---------|-------|
| **Aggregate** | Project Brain, Studio Brain, Intent, Critique, Knowledge Repository |
| **Entity** | Document, Decision, Task, Meeting, HumanActor, GenomePrinciple |
| **Value Object** | SourceReference, AuthorshipAttribution, GeometryReference, WorkflowState |
| **Domain Event** | ProjectBrainCreated, DecisionRecorded, CritiquePublished |
| **Domain Service** | WorkflowGatekeeper, AuthorshipGuard, ConstraintValidator |
| **Repository (port)** | ProjectBrainRepository, KnowledgeStore, StudioBrainRepository |
| **Factory** | Used sparingly for complex aggregate creation |

### 5.3 Context Map Summary

```mermaid
flowchart TB
    StudioBrain[StudioBrain]
    ProjectBrain[ProjectBrain]
    KnowledgeModel[KnowledgeModel]
    IntentEngine[IntentEngine]
    DesignLanguage[DesignLanguage]
    KnowledgeRepo[KnowledgeRepository]
    Genomes[SevenGenomeDomains]
    Reasoning[ReasoningAndPlanning]
    DesignCritic[DesignCritic]
    Orion[ORION]
    Nexus[NEXUS]
    Lumen[LUMEN]

    StudioBrain --> KnowledgeRepo
    StudioBrain --> Genomes
    StudioBrain --> ProjectBrain

    ProjectBrain --> KnowledgeModel
    DesignLanguage --> IntentEngine
    IntentEngine --> Reasoning
    KnowledgeRepo --> ProjectBrain
    Genomes --> ProjectBrain
    Reasoning --> Orion
    Orion --> Nexus
    Nexus --> Lumen
    DesignCritic --> ProjectBrain
```

### 5.4 Why DDD

Architectural practice is inherently complex, vocabulary-rich, and lifecycle-bound. DDD ensures that software structure mirrors how architects actually think and work — not how CAD files are organized on disk.

---

## Chapter 6: Ubiquitous Language

All engineers, agents, and documentation must use these terms consistently. Deviations require ADR approval.

| Term | Definition |
|------|------------|
| **Project Brain** | Canonical aggregate representing one architectural project |
| **Studio Brain** | Canonical aggregate representing one architectural office/firm |
| **Knowledge Model** | Domain abstraction for structured knowledge — vendor-independent |
| **Knowledge Graph** | Infrastructure implementation of structural knowledge storage |
| **Knowledge Repository** | Firm long-term memory across all projects |
| **Intent** | Human-stated objective requiring architectural translation |
| **Architectural Goal** | Decomposed, actionable target derived from Intent |
| **Design Language** | Named architectural style or movement (e.g., Minimalism, Exhibition Design) |
| **Language Interpretation** | Actionable guidance derived from a Design Language |
| **Genome Principle** | Office-specific learned design principle — never a copied project |
| **Constraint** | Binding rule derived from documents, manuals, or decisions |
| **Decision** | Immutable human-authored record of a choice with rationale |
| **Critique** | Advisory evaluation of a proposal — never a decision |
| **Geometry Reference** | Pointer to an execution artifact — not geometry itself |
| **Execution Adapter** | Pluggable bridge to an external engine (Rhino, Revit, etc.) |
| **Human Actor** | A person with a defined role in the project or office |
| **Workflow Stage** | A phase in the mandatory design pipeline |
| **Cognitive Engine** | A major reasoning or execution subsystem (ATLAS, ORION, etc.) |
| **Office Memory** | Cross-project compounding capability within Knowledge Repository |

**Deprecated terms (do not use):**

| Deprecated | Replace with |
|------------|--------------|
| Project Mind | Project Brain |
| Office Memory (as top-level concept) | Knowledge Repository |
| Knowledge Graph (in domain layer) | Knowledge Model |

---

## Chapter 7: Cognitive Engines

PE AI Studio is composed of **five cognitive engines** and **three execution engines**, plus platform services.

### 7.1 ATLAS — Reasoning & Knowledge Engine

**Responsibility:**

- Document understanding
- Reasoning and planning
- Project Brain orchestration
- Decision support
- Knowledge Model management

**Bounded contexts owned:** Project Brain, Knowledge Model, Intent Engine, Design Language, Reasoning & Planning

**Must never:** Generate geometry, store geometry as canonical truth, or bypass Project Brain

### 7.2 Intent Engine — Objective Translation

**Responsibility:** Transform human objectives into architectural goals.

**Position:** Within ATLAS, upstream of Reasoning & Planning.

**Must never:** Store document knowledge, generate geometry, or record decisions.

*(Full specification: Chapter 12)*

### 7.3 Design Language — Style Interpretation

**Responsibility:** Interpret named architectural languages into actionable design guidance.

**Position:** Within ATLAS, upstream of Intent Engine.

**Must never:** Learn office DNA (that is Genome), edit geometry, or make decisions.

*(Full specification: Chapter 13)*

### 7.4 Design Critic — Evaluation Engine

**Responsibility:** Evaluate architectural proposals against quality, compliance, and coherence criteria.

**Position:** Independent cognitive engine. Reads from Project Brain; emits critiques.

**Must never:** Edit geometry, mutate Project Brain state directly, or author decisions.

*(Full specification: Chapter 14)*

### 7.5 ORION — Parametric Engine

**Responsibility:**

- Parametric reasoning
- Grasshopper execution
- Optimization and algorithms

**Must never:** Own project knowledge or bypass Workflow gates.

### 7.6 NEXUS — Geometry Execution Engine

**Responsibility:**

- Geometry creation and manipulation via pluggable adapters
- Layer, block, material, and annotation management
- Geometry reference registration on Project Brain

**Must never:** Store canonical project state or be imported by domain layer.

*(Full specification: Chapters 23–26)*

### 7.7 LUMEN — Visualization Engine

**Responsibility:**

- Rendering and image generation
- Presentation and storytelling
- Visual deliverable production

**Must never:** Own project knowledge or precede geometry in the workflow.

### 7.8 Engine Pipeline

The mandatory engine sequence:

```
ATLAS → Design Critic (evaluates at any stage after Planning)
ATLAS → ORION → NEXUS → LUMEN
```

Design Critic operates orthogonally — it evaluates but does not block or advance the pipeline unless integrated with Workflow gates via human review.

---

## Chapter 8: Project Brain

### 8.1 Definition

**Project Brain** is the central aggregate of PE AI Studio. It is the canonical representation of every architectural project. Everything in the platform revolves around Project Brain.

There is exactly one Project Brain per project. It is the single source of truth for that project's intelligence.

### 8.2 Mandatory Facets

Project Brain must contain:

| Facet | Description |
|-------|-------------|
| **Client** | Reference to the commissioning client |
| **Project** | Core identity: name, description, budget, schedule, event context |
| **Knowledge** | Reference to Knowledge Model scope for this project |
| **Intent** | Reference to declared intents and derived architectural goals |
| **Constraints** | Binding rules from documents, manuals, and decisions |
| **Decisions** | Immutable log of human-authored choices |
| **Tasks** | Action items derived from decisions and constraints |
| **Meetings** | Recorded meetings with participants, summaries, and action items |
| **Documents** | All ingested project documentation |
| **Geometry References** | Pointers to execution artifacts — never geometry itself |
| **Brand Information** | Brand profile, guidelines, and spatial brand rules |
| **Workflow State** | Current stage in the mandatory pipeline |
| **Knowledge Repository References** | Links to firm-level memory entries |
| **Genome References** | Links to applicable office genome principles |
| **Human Actors** | All people involved in this project |
| **Design Language** | Applied design language profile and interpretations |

### 8.3 Aggregate Rules

1. **Project Brain is the only project-scoped aggregate root.** No other context may claim canonical project state.
2. **Facets are accessed through references and ports**, not direct cross-context mutation.
3. **Decisions and Meetings are append-only.** Corrections create new records; old records are never deleted.
4. **Geometry References are opaque pointers.** Project Brain stores metadata (engine, version, author, timestamp) — not mesh data.
5. **All AI contributions enter Project Brain as suggestions or extractions**, flagged with confidence and source references, pending human review when required.

### 8.4 Relationship to Other Concepts

```mermaid
flowchart TD
    subgraph pb [ProjectBrain]
        direction TB
        P[Project]
        K[KnowledgeRef]
        I[IntentRef]
        D[Documents]
        C[Constraints]
        Dec[Decisions]
    end

    K --> KM[KnowledgeModel]
    I --> IE[IntentEngine]
    D --> KM
    Dec --> HA[HumanActors]
    pb --> SB[StudioBrain]
    pb --> KR[KnowledgeRepository]
```

### 8.5 Why Project Brain

Without a single canonical aggregate, project knowledge fragments across files, emails, CAD models, and AI chat sessions. Project Brain ensures that every engine, every agent, and every human works from the same structured understanding.

---

## Chapter 9: Studio Brain

### 9.1 Definition

**Studio Brain** is the firm-level counterpart to Project Brain. While Project Brain represents one project, Studio Brain represents one architectural office.

Studio Brain is the canonical aggregate for everything that transcends a single project: office memory, design DNA, team composition, standards, and cross-project intelligence.

### 9.2 Mandatory Facets

| Facet | Description |
|-------|-------------|
| **Office Identity** | Firm name, profile, specializations, markets |
| **Knowledge Repository** | Firm long-term memory (projects, clients, brands, materials, lessons) |
| **Genome Domains** | References to all seven genome principle collections |
| **Active Projects** | References to all active Project Brain instances |
| **Completed Projects** | Archive references for genome learning and office memory |
| **Human Actors** | Firm-wide team roster and role assignments |
| **Office Standards** | Templates, naming conventions, workflow policies |
| **Design Language Catalog** | Office-preferred and supported design languages |
| **Supplier Network** | Firm-level supplier and builder relationships |
| **Workflow Policies** | Office-specific workflow gate configurations |

### 9.3 Studio Brain vs Project Brain

| Dimension | Project Brain | Studio Brain |
|-----------|--------------|--------------|
| **Scope** | One project | One office/firm |
| **Lifecycle** | Created per project; archived on completion | Persistent; evolves continuously |
| **Primary question** | "What is this project?" | "What does this office know and how does it design?" |
| **Genome relationship** | References applicable principles | Owns and learns principles |
| **Knowledge Repository** | References entries | Owns the repository |

### 9.4 Aggregate Rules

1. **Studio Brain is the only firm-scoped aggregate root.**
2. **Genome learning writes to Studio Brain**, never to Project Brain directly.
3. **Completed projects feed Studio Brain** via domain events — triggering genome learning and knowledge repository updates.
4. **Project Brain references Studio Brain** for genome principles, office standards, and repository entries — never the reverse for project-specific data.
5. **Studio Brain never stores geometry or complete project copies.**

### 9.5 Why Studio Brain

An architectural office is more than the sum of its projects. It has a design culture, accumulated wisdom, supplier relationships, and evolving standards. Studio Brain captures this intelligence so that every new Project Brain starts with the full weight of the office's experience.

---

## Chapter 10: Knowledge Model

### 10.1 Definition

The **Knowledge Model** is the domain-layer abstraction for all structured project knowledge. It is the interface through which Project Brain accesses knowledge — without ever depending on a specific graph database, vector database, or storage technology.

### 10.2 Architectural Layering

This separation is mandatory:

```
Project Brain
    ↓
Knowledge Model          ← DOMAIN (ports, entities, value objects)
    ↓
Knowledge Graph          ← INFRASTRUCTURE (one implementation)
    ↓
Vector Database          ← INFRASTRUCTURE (semantic index)
```

**Why this layering exists:**

- The domain must remain vendor-independent.
- Graph technology may change (in-memory, Neo4j, PostgreSQL with graph extension).
- Vector technology may change (Chroma, pgvector, Pinecone).
- The Knowledge Model defines *what* knowledge is; infrastructure defines *how* it is stored.

### 10.3 Domain Concepts

| Concept | Type | Description |
|---------|------|-------------|
| **KnowledgeItem** | Entity | A unit of structured knowledge with type, label, description, confidence, and source references |
| **KnowledgeRelation** | Value Object | A typed relationship between two KnowledgeItems |
| **KnowledgeScope** | Value Object | The set of items and relations belonging to one Project Brain |

### 10.4 Domain Ports

| Port | Responsibility |
|------|---------------|
| **KnowledgeStore** | Add, update, and query KnowledgeItems and Relations |
| **KnowledgeQuery** | Structural and semantic queries over a KnowledgeScope |
| **KnowledgeIndexer** | Emit indexing events for infrastructure to persist to graph and vector stores |

### 10.5 Infrastructure Implementations

| Implementation | Technology Role |
|---------------|----------------|
| **GraphKnowledgeStore** | Persists structural relationships (Knowledge Graph) |
| **VectorKnowledgeIndex** | Persists semantic embeddings for similarity search (Vector Database) |

Infrastructure listens to domain events (`KnowledgeItemAdded`, `KnowledgeRelationAdded`) and writes asynchronously to both stores.

### 10.6 Rules

1. **The domain layer must never import graph or vector libraries.**
2. **KnowledgeItems must always carry SourceReferences** linking back to originating documents.
3. **Confidence scores are mandatory** on AI-extracted items.
4. **Low-confidence items require human review** before entering canonical Project Brain knowledge.

---

## Chapter 11: Knowledge Repository

### 11.1 Definition

The **Knowledge Repository** is the firm's long-term memory. It persists across projects and is owned by Studio Brain. It replaces the concept of "Office Memory" as a top-level module — Office Memory is now a **capability within** the Knowledge Repository.

### 11.2 What It Stores

| Category | Examples |
|----------|---------|
| **Projects** | Completed and active project references |
| **Clients** | Client profiles and relationship history |
| **Brands** | Brand guidelines and spatial brand rules |
| **Fairs & Events** | Exhibition venues, regulations, recurring events |
| **Materials** | Material catalog with performance data |
| **Construction Systems** | Proven construction methods and details |
| **Suppliers** | Supplier profiles, capabilities, reliability |
| **Lessons Learned** | Post-project insights |
| **Failures** | Documented mistakes and their causes |
| **Best Practices** | Validated office methodologies |

### 11.3 Office Memory Capability

Office Memory is the cross-project compounding mechanism within the Knowledge Repository. When a project completes:

1. Lessons, failures, and best practices are extracted.
2. Entries are indexed in the Knowledge Repository.
3. Future Project Brains reference relevant entries during knowledge acquisition.

**Nothing is forgotten. Knowledge compounds over time.**

### 11.4 Integration with Project Brain

Project Brain holds **RepositoryReferences** — lightweight pointers to Knowledge Repository entries with a relevance note. Project Brain never duplicates firm-level data; it references it.

### 11.5 Rules

1. **Knowledge Repository is firm-scoped, not project-scoped.**
2. **Entries are append-only.** Updates create new versions.
3. **Failures are first-class entries.** An office that hides failures cannot learn.
4. **No geometry or complete project files** are stored in the Knowledge Repository.

---

## Chapter 12: Intent Engine

### 12.1 Definition

The **Intent Engine** transforms human objectives into architectural goals. Intent is fundamentally different from knowledge and from geometry.

- **Knowledge** answers: "What do we know about this project?"
- **Intent** answers: "What does the client want to achieve?"
- **Geometry** answers: "What form does the design take?"

### 12.2 Example

**Human objective:**
> "I want the stand to communicate innovation."

**Derived architectural goals:**

| Category | Goal |
|----------|------|
| Spatial | Open, forward-leaning spatial configuration with visible technology integration points |
| Circulation | Flow that encourages exploration and discovery |
| Lighting | Dynamic, programmable lighting suggesting change and progress |
| Material | Contemporary materials with visible technological elements |
| Branding | Brand presence integrated into spatial experience, not applied as graphics |
| Visitor Experience | Interactive moments that demonstrate innovation physically |

### 12.3 Domain Concepts

| Concept | Description |
|---------|-------------|
| **Intent** | A human-stated objective with author, timestamp, and raw text |
| **ArchitecturalGoal** | A decomposed, categorized, actionable target derived from an Intent |

**Goal categories:** Spatial, Circulation, Lighting, Material, Branding, Visitor Experience.

### 12.4 Position in the Pipeline

```
Human Actor declares Intent
    → Intent Engine derives Architectural Goals
    → Goals stored on Project Brain
    → Reasoning & Planning consumes goals
    → Design Language may inform goal interpretation
```

### 12.5 Rules

1. **Only Human Actors may declare Intent.** AI may suggest intents for review — never declare them autonomously.
2. **AI-derived goals require human confirmation** before entering the Reasoning pipeline.
3. **Intent Engine does not store document knowledge.** It reads context from Project Brain but owns only Intent and Goals.
4. **Goals are advisory inputs to Reasoning**, not binding constraints. Constraints come from documents and decisions.

---

## Chapter 13: Design Language

### 13.1 Definition

**Design Language** is the bounded context responsible for **interpreting** architectural language — named styles, movements, and design approaches — into actionable guidance for the current project.

### 13.2 Supported Languages (non-exhaustive)

- Silent Luxury
- Minimalism
- Biomimicry
- Jacobsen
- Contemporary Retail
- Exhibition Design
- Hospitality
- Custom (office-defined)

### 13.3 Domain Concepts

| Concept | Description |
|---------|-------------|
| **DesignLanguageProfile** | A named language with its interpretation set |
| **LanguageInterpretation** | Guidance for a specific dimension: spatial, material, lighting, composition, experience, construction, brand |

Each interpretation includes: guidance text, positive examples, and anti-patterns.

### 13.4 Design Language vs Genome

This separation is architecturally mandatory:

| | Design Language | Genome |
|---|----------------|--------|
| **Verb** | Interprets | Learns |
| **Scope** | Universal styles and movements | Office-specific principles |
| **Question** | "What does Minimalism mean?" | "How does *our office* express minimalism?" |
| **Source** | Curated architectural knowledge | Completed projects and office experience |
| **Stored in** | Design Language context | Studio Brain genome domains |

Design Language output is referenced on Project Brain. Genome references complement it with office-specific learning.

### 13.5 Rules

1. **Design Language never learns from projects.** It interprets known languages.
2. **Design Language never edits geometry.**
3. **Design Language is upstream of Intent Engine** — it informs how objectives are translated into goals.
4. **Offices may extend the language catalog** via Studio Brain configuration.

---

## Chapter 14: Design Critic

### 14.1 Definition

The **Design Critic** is the fifth cognitive engine. It evaluates architectural proposals against quality, compliance, and coherence criteria. It is an advisor — never an editor, never a decision-maker.

### 14.2 Evaluation Dimensions

| Dimension | What it evaluates |
|-----------|------------------|
| **Circulation Quality** | Flow, bottlenecks, egress |
| **Visual Hierarchy** | Focal points, spatial reading, scale |
| **Accessibility** | Universal design compliance |
| **Manual Compliance** | Exhibition manual, venue rules, regulations |
| **Constructability** | Build feasibility, assembly logic |
| **Lighting Quality** | Illumination levels, mood, energy |
| **Branding Consistency** | Alignment with brand guidelines |
| **Budget Coherence** | Cost alignment with constraints |
| **Visitor Flow** | Experience sequence and engagement |
| **Technical Restrictions** | Structural, MEP, fire safety compliance |

### 14.3 Domain Concepts

| Concept | Description |
|---------|-------------|
| **Critique** | An evaluation record with findings, scores, and recommendations |
| **EvaluationFinding** | A scored finding on one dimension with evidence and advisory recommendation |

### 14.4 Inputs and Outputs

**Reads from:**
- Project Brain (constraints, intent, knowledge)
- Knowledge Repository (manuals, best practices, past failures)
- Geometry References (optional — via NEXUS adapters)

**Emits:**
- `CritiquePublished` domain event
- Critique references appended to Project Brain

**Never:**
- Edits geometry
- Mutates Project Brain state directly (only via events)
- Records Decisions
- Overrides human judgment

### 14.5 Rules

1. **All critiques are advisory.** The architect decides whether to act on them.
2. **Critiques require a target** — a proposal, plan artifact, or geometry reference.
3. **Evaluation dimensions may be extended** per project type (exhibition vs hospitality) via configuration.
4. **AI assists evaluation; Human Actors may trigger, review, and annotate critiques.**

---

## Chapter 15: Architectural Genome

### 15.1 Definition

The **Architectural Genome** represents an office's design DNA — not as copied projects, but as learned **principles** that describe how the office thinks about design.

Every office has a design language. The Genome captures it as reasoning, not form.

### 15.2 Seven Independent Domains

Genome is **not a single module**. It is split into seven independent bounded contexts, each owning principles for one design dimension:

| Domain | What it learns |
|--------|---------------|
| **Spatial Genome** | Proportions, spatial hierarchy, room relationships |
| **Material Genome** | Materiality preferences, texture logic, finish strategies |
| **Lighting Genome** | Lighting philosophy, mood strategies, fixture logic |
| **Composition Genome** | Compositional rules, rhythm, balance, focal strategies |
| **Experience Genome** | Visitor journey, engagement patterns, emotional sequencing |
| **Construction Genome** | Detailing philosophy, assembly logic, joint strategies |
| **Brand Genome** | Brand-spatial integration, identity expression in space |

### 15.3 Domain Concept

**GenomePrinciple** — the core entity in each domain:

- Principle statement (text)
- Rationale (why this principle exists)
- Learned-from project reference (optional)
- Confidence score
- Domain identifier

**GenomePrinciple never contains:** geometry, drawings, mesh data, complete project files, or copied forms.

### 15.4 Learning Pipeline

```mermaid
flowchart LR
    ProjectComplete[ProjectCompleted]
    Extract[ExtractPrinciples]
    Review[HumanReview]
    Store[StoreInStudioBrain]
    Reference[AvailableToProjectBrain]

    ProjectComplete --> Extract
    Extract --> Review
    Review --> Store
    Store --> Reference
```

1. A project reaches completion stage.
2. Each genome domain extracts candidate principles from project decisions, constraints, and outcomes — **never from geometry copies**.
3. Human architect reviews and approves principles.
4. Approved principles are stored in Studio Brain under the relevant genome domain.
5. Future Project Brains reference applicable principles via GenomeReferences.

### 15.5 Rules

1. **Genome learns. Design Language interprets.** These must never merge.
2. **Never store complete architectural projects** in any genome domain.
3. **Never learn by copying geometry.**
4. **Every principle requires human approval** before entering Studio Brain.
5. **Each genome domain is independently deployable and evolvable.**

---

## Chapter 16: Workflow

### 16.1 The Mandatory Pipeline

PE AI Studio enforces a single workflow sequence. This sequence must **never be inverted**.

```
Client
  ↓
Knowledge
  ↓
Understanding
  ↓
Planning
  ↓
Architecture
  ↓
Parametric Strategy
  ↓
Geometry
  ↓
Documentation
  ↓
Presentation
```

### 16.2 Workflow Stages

| Stage | Entry Condition | Primary Engine |
|-------|----------------|---------------|
| **Knowledge** | Project Brain created; documents ingested | ATLAS |
| **Understanding** | Knowledge Model populated; constraints extracted | ATLAS |
| **Planning** | Intent declared; goals derived; decisions recorded | ATLAS |
| **Architecture** | Plan approved by human architect | ATLAS + Design Critic |
| **Parametric Strategy** | Architectural concept approved | ORION |
| **Geometry** | Parametric strategy approved | NEXUS |
| **Documentation** | Geometry references registered | NEXUS + ATLAS |
| **Presentation** | Documentation complete | LUMEN |

### 16.3 Workflow Gatekeeper

The **WorkflowGatekeeper** is a domain service that enforces stage transitions.

**Rules enforced:**

- No advance to Understanding without at least one ingested document.
- No advance to Planning without extracted constraints.
- No advance to Parametric Strategy without an approved architectural plan (human Decision).
- No advance to Geometry without an approved parametric strategy.
- No advance to Presentation without registered geometry references.
- **At no stage may geometry exist before Knowledge is established.**

Violations emit `ProjectStageBlocked` events with explicit reasons.

### 16.4 Why a Rigid Workflow

The workflow is not bureaucracy. It is the software embodiment of the Constitution's first rule: **Knowledge before geometry.** A flexible workflow would allow the platform to become the very thing it was designed to prevent — a tool that draws before it thinks.

---

## Chapter 17: Human Actors

### 17.1 Definition

**Human Actors** are all people who participate in a project or office. They are first-class domain entities — not user accounts, not API tokens, not AI personas.

### 17.2 Actor Roles

| Role | Description |
|------|-------------|
| **Client** | Commissioning party; source of requirements |
| **Architect** | Design author; decision-maker |
| **Commercial Team** | Budget, schedule, business development |
| **Supplier** | Material and product providers |
| **Builder** | Construction and fabrication |
| **Visitor** | End user of the designed space |
| **Stakeholder** | Any other party with legitimate project interest |

### 17.3 Authorship Rules

These rules enforce Constitution rules 2 and 5:

1. **Every Decision must have a HumanActor as author.** AI cannot be listed as author.
2. **AI assistance is recorded** via `AssistedByAI: true` on AuthorshipAttribution — never as authorship itself.
3. **Documents record who uploaded them** (`UploadedBy: HumanActorId`).
4. **Meetings record participants** as HumanActor references.
5. **Geometry References record who created them** (`CreatedBy: HumanActorId`).
6. **Intent must be declared by a Human Actor.** AI may suggest; humans declare.
7. **Genome principles must be approved by a Human Actor** before entering Studio Brain.

### 17.4 Authorship Guard

The **AuthorshipGuard** is a domain service that rejects any operation attempting to attribute authorship to a non-human entity. It is invoked on every Decision, Intent declaration, and Genome principle approval.

### 17.5 Project vs Office Scope

- **Project Brain** contains the Human Actors involved in that specific project.
- **Studio Brain** contains the firm-wide team roster.
- An actor may exist in both scopes with potentially different roles.

---

## Chapter 18: Event Driven Architecture

### 18.1 Principle

All communication between bounded contexts and cognitive engines is **event-driven**. Contexts do not call each other's internals directly. They publish domain events and subscribe to events they care about.

### 18.2 Why Events

- **Loose coupling** — engines evolve independently
- **Traceability** — the event log is an audit trail (Constitution rule 3)
- **Scalability** — events can be processed asynchronously
- **Testability** — contexts are tested in isolation by asserting emitted events

### 18.3 Domain Events Catalog

| Event | Publisher | Typical Subscribers |
|-------|-----------|-------------------|
| `ProjectBrainCreated` | Project Brain | Studio Brain, Workflow |
| `DocumentIngested` | Project Brain | Knowledge Model |
| `KnowledgeItemAdded` | Knowledge Model | Graph store, Vector index |
| `KnowledgeRelationAdded` | Knowledge Model | Graph store |
| `IntentDeclared` | Intent Engine | Project Brain, Reasoning |
| `ArchitecturalGoalDerived` | Intent Engine | Project Brain, Reasoning |
| `DesignLanguageApplied` | Design Language | Project Brain, Intent Engine |
| `ConstraintAdded` | Project Brain | Reasoning, Design Critic |
| `DecisionRecorded` | Project Brain | Workflow, Traceability |
| `TaskCreated` | Project Brain | Workflow |
| `MeetingRecorded` | Project Brain | Knowledge Model |
| `ProjectStageAdvanced` | Workflow | All engines |
| `ProjectStageBlocked` | Workflow | Project Brain, UI |
| `CritiquePublished` | Design Critic | Project Brain |
| `GenomePrincipleLearned` | Genome domain | Studio Brain |
| `GeometryReferenceRegistered` | NEXUS | Project Brain |
| `ProjectCompleted` | Workflow | Studio Brain, Genome domains, Knowledge Repository |

### 18.4 Event Bus

**Phase 1 (development):** In-process event bus with synchronous dispatch.

**Future:** Message queue (e.g., Redis, RabbitMQ, cloud pub/sub) for distributed engine deployment.

The domain layer defines events. Infrastructure provides the bus implementation. The domain never depends on the bus technology.

### 18.5 Rules

1. **Events are immutable facts** — past tense naming (`DecisionRecorded`, not `RecordDecision`).
2. **Events carry minimal payloads** — identifiers and changed data, not full aggregates.
3. **Event handlers must be idempotent** where possible.
4. **Failed event processing must be retried or dead-lettered** — events are never silently dropped.

---

## Chapter 19: Clean Architecture

### 19.1 Layer Model

Every bounded context follows the same four-layer structure:

```
┌─────────────────────────────────┐
│           API Layer             │  HTTP routes, DTOs, DI wiring
├─────────────────────────────────┤
│       Application Layer         │  Use cases, orchestration
├─────────────────────────────────┤
│         Domain Layer            │  Entities, value objects, ports, events
├─────────────────────────────────┤
│      Infrastructure Layer       │  Repositories, adapters, AI, DB, engines
└─────────────────────────────────┘
```

**Dependency direction:** Always inward. Outer layers depend on inner layers. The domain layer depends on nothing external.

### 19.2 Layer Responsibilities

| Layer | Contains | Must NOT contain |
|-------|----------|-----------------|
| **Domain** | Entities, value objects, domain events, domain services, port interfaces | Framework imports, DB queries, HTTP, AI calls, Rhino |
| **Application** | Use cases, command/query handlers, transaction boundaries | Direct infrastructure calls (uses ports) |
| **Infrastructure** | Repository implementations, parsers, AI clients, engine adapters | Business rules |
| **API** | FastAPI routers, request/response DTOs, dependency injection | Business logic |

### 19.3 SOLID Application

| Principle | Application in PE AI Studio |
|-----------|---------------------------|
| **Single Responsibility** | Each bounded context owns one concern |
| **Open/Closed** | New execution adapters, parsers, genome domains added without modifying domain |
| **Liskov Substitution** | All port implementations are interchangeable |
| **Interface Segregation** | Small, focused ports (KnowledgeStore, KnowledgeQuery, KnowledgeIndexer — not one mega-interface) |
| **Dependency Inversion** | Domain defines ports; infrastructure implements them |

### 19.4 Repository Pattern

All persistence access goes through repository interfaces defined in the domain layer. Implementations live in infrastructure. No ORM entities leak into the domain.

### 19.5 Dependency Injection

All dependencies are injected. No service locators, no global singletons, no hard-coded infrastructure in application or domain layers. A composition root (API layer or dedicated DI module) wires everything.

---

## Chapter 20: Folder Organization

### 20.1 Repository Structure

The following folder organization reflects Architecture v1.0. **Project Brain (`src/atlas/project_brain/`) is implemented through Sprint 1.4** with all four Clean Architecture layers. All other bounded contexts retain scaffold-only packages. See [Sprint 1.4 Validation](SPRINT_1.4_VALIDATION.md) and [C4 Level 4](c4/04-code-organization.md).

```
PE-AI-Studio/
├── docs/
│   ├── Software_Architecture_Bible.md    ← this document
│   ├── 00_Constitution.md
│   ├── 01_Vision.md
│   ├── 02_Product_Principles.md
│   ├── 03_Technical_Blueprint.md
│   └── 04_PRD/
├── adr/                                   ← Architecture Decision Records
├── src/
│   ├── shared/                            ← Shared kernel
│   │   ├── domain/
│   │   │   ├── events/
│   │   │   ├── errors/
│   │   │   └── types/
│   │   ├── application/
│   │   └── infrastructure/
│   ├── platform/
│   │   ├── studio_brain/
│   │   ├── workflow/
│   │   ├── human_actors/
│   │   ├── knowledge_repository/
│   │   │   └── office_memory/
│   │   └── genome/
│   │       ├── spatial/
│   │       ├── material/
│   │       ├── lighting/
│   │       ├── composition/
│   │       ├── experience/
│   │       ├── construction/
│   │       └── brand/
│   ├── atlas/
│   │   ├── project_brain/
│   │   ├── knowledge_model/
│   │   ├── intent_engine/
│   │   ├── design_language/
│   │   └── reasoning/
│   ├── design_critic/
│   ├── orion/
│   ├── nexus/
│   │   └── infrastructure/
│   │       └── adapters/
│   │           ├── rhino/
│   │           ├── revit/
│   │           ├── blender/
│   │           ├── unreal/
│   │           ├── houdini/
│   │           └── web_viewer/
│   ├── lumen/
│   └── ai_gateway/
├── tests/
│   ├── unit/
│   └── integration/
└── README.md
```

Shared kernel per [ADR-0020](../adr/0020-shared-kernel-layer-structure.md): `domain/`, `application/`, `infrastructure/` only. **`shared/contracts/` is forbidden** ([ADR-0026](../adr/0026-no-shared-contracts-layer.md)). Legacy transitional paths (`shared/di/`, `shared/typing/`) exist in the repository pending bootstrap migration ([ADR-0022](../adr/0022-bootstrap-composition-root.md)). Repository ports belong in `{module}/domain/ports/` ([ADR-0027](../adr/0027-repository-port-placement.md)).

### 20.2 Module-to-Context Mapping

| Folder | Bounded Context / Engine |
|--------|------------------------|
| `platform/studio_brain/` | Studio Brain aggregate |
| `platform/knowledge_repository/` | Knowledge Repository |
| `platform/genome/*` | Seven Genome domains |
| `platform/human_actors/` | Human Actors & Authorship |
| `platform/workflow/` | Workflow Orchestration |
| `atlas/project_brain/` | Project Brain aggregate |
| `atlas/knowledge_model/` | Knowledge Model (domain ports) |
| `atlas/intent_engine/` | Intent Engine |
| `atlas/design_language/` | Design Language |
| `atlas/reasoning/` | Reasoning & Planning |
| `design_critic/` | Design Critic engine |
| `orion/` | ORION parametric engine |
| `nexus/` | NEXUS geometry execution |
| `lumen/` | LUMEN visualization |
| `ai_gateway/` | AI infrastructure (not a bounded context) |

### 20.3 Standard Layer Structure

Every module under `src/` follows:

```
module_name/
├── domain/
│   └── ports/        # Repository and outbound port interfaces (ADR-0027)
├── application/
├── infrastructure/
└── api/              (where applicable)
```

Infrastructure implements ports defined in `domain/ports/`. Application imports ports from domain; it does not define them.

### 20.4 Forbidden Generic Packages

The shared kernel and the repository must **not** include generic catch-all packages:

- `shared/utils/`, `shared/common/`, `shared/helpers/`, `shared/misc/`
- **`shared/contracts/`** and all subpackages ([ADR-0026](../adr/0026-no-shared-contracts-layer.md))

Port interfaces belong in `{module}/domain/ports/`, not the shared kernel ([ADR-0027](../adr/0027-repository-port-placement.md)). Reusable code belongs in an explicit layer (`domain/`, `application/`, `infrastructure/`) or in a bounded context. See [ADR-0024](../adr/0024-remove-shared-utils.md), [ADR-0020](../adr/0020-shared-kernel-layer-structure.md).

---

## Chapter 21: Dependency Rules

### 21.1 Allowed Dependencies

```
API → Application → Domain ← Infrastructure
```

Infrastructure implements domain ports. Application orchestrates domain logic. API exposes use cases.

### 21.2 Cross-Module Dependencies

| From | May depend on | Via |
|------|--------------|-----|
| Any engine | `shared/` | Direct import |
| Any engine | Another engine's **domain events** | Event bus only |
| Any engine | Another engine's **domain layer** | **Never** |
| `atlas/` | `platform/` | Events and port interfaces only |
| `orion/` | `atlas/` | Events only |
| `nexus/` | `orion/` | Events and GeometryExecutionPort |
| `lumen/` | `nexus/` | Events and artifact references |
| `design_critic/` | `atlas/`, `platform/` | Read-only via events and queries |
| Any module | `ai_gateway/` | Infrastructure layer only |

### 21.3 Forbidden Dependencies

These import paths are **architecturally forbidden** and must be blocked by CI:

| Forbidden Import | Reason |
|-----------------|--------|
| `domain/` → `infrastructure/` | Violates dependency inversion |
| `domain/` → `ai_gateway/` | AI must not enter domain |
| `domain/` → `rhino`, `RhinoCommon` | Execution engine in domain |
| `domain/` → any graph/vector library | Vendor lock-in in domain |
| `atlas/` → `nexus/` (direct) | Engines must communicate via events |
| `application/` → `api/` | Inward dependency violation |
| Any layer → `api/` (except API itself) | Presentation isolation |

### 21.4 Import Boundary Enforcement

Import boundaries must be enforced automatically:

- **import-linter** or equivalent tool in CI
- Custom pytest checks for forbidden import paths
- Pre-commit hooks blocking violations

Any exception requires an ADR.

---

## Chapter 22: AI Gateway

### 22.1 Definition

The **AI Gateway** is an infrastructure module that isolates all AI/LLM interactions from the domain and application layers. It is not a cognitive engine and not a bounded context.

### 22.2 Responsibilities

| Responsibility | Description |
|---------------|-------------|
| **LLM Client** | Send prompts and receive completions |
| **Embedding Client** | Generate vector embeddings |
| **Prompt Management** | Versioned, testable prompt templates |
| **Rate Limiting** | Prevent runaway API costs |
| **Logging & Cost Tracking** | Audit every AI call |
| **Model Routing** | Select appropriate model per task |

### 22.3 Architectural Rules

1. **No AI calls inside the domain layer.** Ever.
2. **No AI calls inside application use cases directly.** Application calls domain ports; infrastructure implements those ports using the AI Gateway.
3. **Prompt templates are infrastructure assets**, stored as files in `ai_gateway/prompts/`. They contain no business logic.
4. **All AI outputs enter the domain as suggestions** with confidence scores and source references.
5. **The AI Gateway is swappable.** OpenAI is the initial provider; the port interface allows future providers.

### 22.4 AI Gateway Port Interfaces (Infrastructure)

These are **infrastructure-level** protocols, not domain ports:

- `LLMClient` — text completion and structured output
- `EmbeddingClient` — vector generation
- `PromptTemplate` — parameterized prompt rendering

Domain ports that *use* AI (e.g., `KnowledgeExtractor`, `IntentDecomposer`, `CritiqueEvaluator`) are defined in the domain. Their implementations live in infrastructure and call the AI Gateway internally.

### 22.5 Why Isolation Matters

Without the AI Gateway boundary, AI vendor SDKs leak into business logic. Tests become dependent on network calls. Switching providers requires rewriting domain code. The Gateway ensures AI is a **tool the platform uses**, not a **foundation the platform depends on**.

---

## Chapter 23: Execution Adapters

### 23.1 Definition

**Execution Adapters** are infrastructure components that bridge PE AI Studio's domain to external execution engines. They implement the **GeometryExecutionPort** (for NEXUS) and **ParametricExecutionPort** (for ORION).

### 23.2 Architectural Principle

> Rhino is the first execution engine. It is not the only execution engine.

The domain and application layers must never know which engine is executing. They interact exclusively through port interfaces.

### 23.3 GeometryExecutionPort

The core port for NEXUS adapters:

| Operation | Description |
|-----------|-------------|
| `create_geometry` | Generate geometry from parametric definition |
| `modify_geometry` | Update existing geometry artifact |
| `register_layers` | Create/manage layer structure |
| `register_blocks` | Create/manage block definitions |
| `apply_materials` | Assign materials to geometry |
| `add_annotations` | Add dimensions, text, labels |
| `export_artifact` | Produce exportable file |
| `get_artifact_metadata` | Return metadata for GeometryReference |

Each operation returns a **GeometryReference** — never raw geometry data in the domain.

### 23.4 ParametricExecutionPort

The core port for ORION adapters:

| Operation | Description |
|-----------|-------------|
| `execute_definition` | Run a parametric definition |
| `optimize` | Run optimization against criteria |
| `validate` | Check parametric definition integrity |
| `get_outputs` | Retrieve parametric outputs as references |

### 23.5 Adapter Registry

NEXUS maintains an **adapter registry** that maps engine identifiers to adapter implementations:

| Engine ID | Adapter | Status |
|-----------|---------|--------|
| `rhino` | RhinoAdapter | Primary (Phase 1) |
| `revit` | RevitAdapter | Planned |
| `blender` | BlenderAdapter | Planned |
| `unreal` | UnrealAdapter | Planned |
| `houdini` | HoudiniAdapter | Planned |
| `web_viewer` | WebViewerAdapter | Planned |
| `cloud` | CloudAdapter | Planned |

New adapters are registered at runtime without modifying domain or application code.

### 23.6 Rules

1. **Adapters live exclusively in `infrastructure/adapters/`.**
2. **Adapters implement ports — they do not define business rules.**
3. **Adapter failures emit events**, never crash the domain.
4. **Each adapter is independently testable** with mock execution engines.

---

## Chapter 24: Rhino Adapter

### 24.1 Role

The **Rhino Adapter** is the first implementation of GeometryExecutionPort. It bridges NEXUS to Rhino 8 via RhinoCommon.

### 24.2 Scope

| In scope | Out of scope |
|----------|-------------|
| Geometry creation and modification | Business logic |
| Layer management | Project knowledge |
| Block management | Decision recording |
| Material assignment | Workflow enforcement |
| Annotation | AI operations |
| Artifact export | Parametric definition authoring |
| Metadata extraction for GeometryReference | Direct Project Brain mutation |

### 24.3 Isolation Requirements

- All RhinoCommon imports exist **only** in `nexus/infrastructure/adapters/rhino/`.
- The adapter runs as a **separate process or service** where possible — not in-process with the domain.
- Communication between NEXUS application layer and Rhino Adapter uses structured messages (JSON or equivalent), not shared memory or direct API calls across the domain boundary.

### 24.4 GeometryReference Flow

```
ORION produces parametric strategy
  → NEXUS application calls GeometryExecutionPort
  → Rhino Adapter executes in Rhino
  → Adapter returns artifact metadata
  → NEXUS emits GeometryReferenceRegistered event
  → Project Brain stores GeometryReference (pointer only)
```

### 24.5 Rules

1. **Rhino is an execution engine, not a data store.**
2. **No Rhino file is the canonical project representation.**
3. **Rhino Adapter failures do not corrupt Project Brain state.**
4. **All geometry operations require prior Workflow gate approval** (Geometry stage).

---

## Chapter 25: Grasshopper Adapter

### 25.1 Role

The **Grasshopper Adapter** is the parametric execution bridge for ORION. It executes Grasshopper definitions and returns parametric outputs.

### 25.2 Scope

| In scope | Out of scope |
|----------|-------------|
| Grasshopper definition execution | Business logic |
| Parameter input/output mapping | Project knowledge |
| Optimization loop driving | Decision recording |
| Definition validation | Geometry storage |
| Output reference generation | Direct NEXUS geometry creation |

### 25.3 Relationship to Rhino Adapter

Grasshopper runs inside Rhino. The execution chain is:

```
ORION application
  → ParametricExecutionPort
  → Grasshopper Adapter (runs GH definition in Rhino)
  → Outputs parametric results
  → ORION passes results to NEXUS
  → NEXUS uses Rhino Adapter for geometry creation
```

Grasshopper Adapter and Rhino Adapter are sibling infrastructure components. Neither imports the other at the domain level.

### 25.4 Isolation Requirements

- All Grasshopper SDK imports exist **only** in `orion/infrastructure/`.
- Grasshopper execution runs as a **separate process** where possible.
- Parametric outputs are references and data structures — never raw geometry in the ORION domain.

### 25.5 Rules

1. **Grasshopper is a parametric execution engine, not a design authority.**
2. **Parametric strategies require approved architectural plans** (Workflow gate).
3. **Grasshopper definitions are execution artifacts**, referenced but not owned by ORION domain.
4. **Optimization criteria come from Project Brain** (constraints, intent, goals) — never hard-coded in definitions.

---

## Chapter 26: Future Adapters

### 26.1 Principle

The architecture must remain **execution-engine agnostic**. Adding a new engine requires:

1. An ADR documenting the engine, its scope, and integration approach
2. A new adapter implementing GeometryExecutionPort and/or ParametricExecutionPort
3. Registration in the adapter registry
4. Integration tests against the new adapter
5. **Zero changes to domain or application layers**

### 26.2 Planned Engines

| Engine | Domain | Adapter Role |
|--------|--------|-------------|
| **Revit** | BIM / construction documentation | BIM model creation, sheet generation |
| **Blender** | Organic modeling, complex geometry | Mesh modeling, procedural geometry |
| **Unreal Engine** | Real-time visualization, VR walkthrough | Immersive experience production |
| **Houdini** | Procedural complex geometry | Advanced procedural modeling |
| **Web Viewer** | Browser-based project review | Lightweight geometry and knowledge viewing |
| **Cloud Services** | Distributed rendering, compute | Offloaded execution for heavy workloads |

### 26.3 Adapter Contract

Every future adapter must:

- Implement the standard port interface completely
- Return GeometryReferences, never raw geometry to the domain
- Emit `GeometryReferenceRegistered` events
- Handle failures gracefully with structured error events
- Be independently deployable and testable
- Document its capabilities and limitations in an ADR

### 26.4 What Does Not Change

When a new adapter is added:

- Project Brain schema — unchanged
- Workflow gates — unchanged
- Domain entities — unchanged
- Application use cases — unchanged
- Other adapters — unchanged

This is the test of a well-designed adapter architecture.

---

## Chapter 27: Security

### 27.1 Security Principles

| Principle | Application |
|-----------|------------|
| **Least privilege** | Actors access only what their role requires |
| **Authorship integrity** | AuthorshipGuard prevents AI attribution fraud |
| **Data isolation** | Project Brain data is project-scoped; Studio Brain data is firm-scoped |
| **Secrets isolation** | API keys and credentials exist only in infrastructure configuration — never in domain, never in version control |
| **Input validation** | All document ingestion validates file types, sizes, and content |
| **Audit trail** | All state changes emit domain events; events are the security audit log |

### 27.2 Authentication & Authorization

**Phase 1:** Role-based access tied to HumanActor roles.

| Role | Can read | Can write |
|------|----------|-----------|
| Architect | Full Project Brain | Decisions, Intent, Tasks, Documents |
| Client | Project Brain (limited) | Intent declarations |
| Commercial Team | Budget, schedule, constraints | Constraints (budget/schedule) |
| Supplier / Builder | Relevant constraints, materials | None (read-only) |
| AI Assistant | Context for extraction/evaluation | Suggestions only (never Decisions) |

**Future:** OAuth 2.0 / OpenID Connect integration for enterprise SSO.

### 27.3 AI Security

- All AI outputs are treated as **untrusted input** until validated by a human or confidence threshold.
- Prompt injection defenses in the AI Gateway: input sanitization, output validation, context isolation.
- AI API keys stored in environment variables or secret management service — never in code or domain.
- Cost limits and rate limiting prevent abuse.

### 27.4 Document Security

- Ingested documents stored with access controls matching project scope.
- PII detection and flagging during document ingestion (future).
- Document retention policies configurable per office via Studio Brain.

---

## Chapter 28: Traceability

### 28.1 Constitutional Requirement

> Every decision must be traceable. (Constitution, rule 3)

Traceability is not a feature. It is a foundational architectural requirement.

### 28.2 What Is Traced

| Action | Trace mechanism |
|--------|----------------|
| **Decision recorded** | Immutable Decision entity with author, rationale, alternatives, timestamp |
| **Constraint added** | SourceReferences linking to originating documents |
| **Knowledge extracted** | SourceReferences + confidence on every KnowledgeItem |
| **Intent declared** | HumanActor author + timestamp on Intent |
| **Document ingested** | UploadedBy + IngestedAt + ingestion status |
| **Meeting recorded** | Participants + summary + timestamp |
| **Workflow stage change** | ProjectStageAdvanced/Blocked events |
| **Geometry created** | GeometryReference with CreatedBy + timestamp |
| **Critique published** | Critique with evaluator + evidence |
| **Genome principle learned** | Principle with LearnedFromProjectRef + approving author |
| **AI assistance** | AssistedByAI flag on AuthorshipAttribution |

### 28.3 Trace Record Structure

Every traceable action produces a **TraceRecord**:

- `ActionType` — what happened
- `ActorId` — who did it (Human Actor or SystemAssist)
- `Timestamp` — when
- `EntityRef` — what was affected
- `Rationale` — why (when applicable)
- `SourceRefs` — originating evidence
- `AssistedByAI` — whether AI participated

### 28.4 Immutability

- **Decisions are append-only.** Corrections create superseding Decisions referencing the original.
- **Domain events are never deleted.** The event log is the audit trail.
- **TraceRecords are immutable** once written.

### 28.5 Querying Traceability

The platform must support:

- "Who decided X and why?"
- "What documents support constraint Y?"
- "What was the state of Project Brain at stage Z?"
- "Which AI suggestions were accepted vs rejected?"

These queries are served from the event log and immutable entity records — not from mutable state.

---

## Chapter 29: Architecture Decision Records

### 29.1 Purpose

An **Architecture Decision Record (ADR)** documents a significant architectural decision: its context, the decision made, and its consequences. ADRs are the mechanism for evolving Architecture v1.0.

### 29.2 When an ADR Is Required

| Trigger | Example |
|---------|---------|
| Changing a bounded context boundary | Merging Intent Engine into Reasoning |
| Adding a new cognitive engine | A sixth engine for cost estimation |
| Changing the domain model | Adding a new Project Brain facet |
| Selecting a technology | Choosing PostgreSQL over SQLite for production |
| Modifying dependency rules | Allowing a new cross-module import |
| Adding a new execution adapter | Revit adapter implementation |
| Changing the workflow pipeline | Adding a new stage |
| Renaming a ubiquitous language term | Any deprecated term replacement |

### 29.3 ADR Format

Each ADR follows this template:

```
# ADR-NNNN: Title

## Status
Proposed | Accepted | Deprecated | Superseded by ADR-XXXX

## Context
What is the issue that we're seeing that is motivating this decision?

## Decision
What is the change that we're proposing and/or doing?

## Consequences
What becomes easier or harder as a result of this decision?

## Alignment
How does this align with or deviate from the Architecture Bible?
```

### 29.4 ADR Index (Planned)

| ADR | Title | Status |
|-----|-------|--------|
| [ADR-0001](../adr/0001-clean-architecture-layers.md) | Clean Architecture Four-Layer Structure | Accepted |
| [ADR-0002](../adr/0002-cognitive-engine-boundaries.md) | Cognitive Engine Boundaries | Accepted |
| [ADR-0003](../adr/0003-project-brain-central-aggregate.md) | Project Brain as Central Project Aggregate | Accepted |
| [ADR-0004](../adr/0004-studio-brain-firm-aggregate.md) | Studio Brain as Firm-Level Aggregate | Accepted |
| [ADR-0005](../adr/0005-knowledge-model-domain-abstraction.md) | Knowledge Model as Domain Abstraction | Accepted |
| [ADR-0006](../adr/0006-knowledge-graph-vector-infrastructure.md) | Knowledge Graph and Vector Database as Infrastructure | Accepted |
| [ADR-0007](../adr/0007-intent-engine-bounded-context.md) | Intent Engine Bounded Context | Accepted |
| [ADR-0008](../adr/0008-design-language-bounded-context.md) | Design Language Bounded Context | Accepted |
| [ADR-0009](../adr/0009-design-critic-cognitive-engine.md) | Design Critic as Fifth Cognitive Engine | Accepted |
| [ADR-0010](../adr/0010-genome-seven-independent-domains.md) | Architectural Genome Split into Seven Domains | Accepted |
| [ADR-0011](../adr/0011-knowledge-repository-replaces-office-memory.md) | Knowledge Repository Replaces Office Memory | Accepted |
| [ADR-0012](../adr/0012-execution-engine-adapter-pattern.md) | Execution Engine Adapter Pattern | Accepted |
| [ADR-0013](../adr/0013-event-driven-inter-engine-communication.md) | Event-Driven Inter-Engine Communication | Accepted |
| [ADR-0014](../adr/0014-ai-gateway-isolation.md) | AI Gateway Isolation from Domain Layer | Accepted |
| [ADR-0015](../adr/0015-human-actors-authorship-preservation.md) | Human Actors and Authorship Preservation | Accepted |
| [ADR-0016](../adr/0016-mandatory-workflow-pipeline.md) | Mandatory Workflow Pipeline with Gatekeeper | Accepted |
| [ADR-0017](../adr/0017-immutable-decisions-traceability.md) | Immutable Decisions and Append-Only Traceability | Accepted |
| [ADR-0018](../adr/0018-geometry-references-not-domain-geometry.md) | Geometry References Instead of Domain Geometry | Accepted |
| [ADR-0019](../adr/0019-platform-services-rename.md) | Platform Services Container Rename | Accepted |
| [ADR-0020](../adr/0020-shared-kernel-layer-structure.md) | Shared Kernel Layer Structure | Accepted |
| [ADR-0021](../adr/0021-nexus-execution-layout.md) | NEXUS Execution Engine Layout | Accepted |
| [ADR-0022](../adr/0022-bootstrap-composition-root.md) | Bootstrap Composition Root and Environment Config | Accepted |
| [ADR-0023](../adr/0023-developer-tooling-architecture-tests.md) | Developer Tooling and Architecture Test Suite | Accepted |
| [ADR-0024](../adr/0024-remove-shared-utils.md) | Remove shared/utils Package | Accepted |
| [ADR-0025](../adr/0025-presentation-layer.md) | Presentation Layer Architecture | Accepted |
| [ADR-0026](../adr/0026-no-shared-contracts-layer.md) | No shared/contracts Layer | Accepted |
| [ADR-0027](../adr/0027-repository-port-placement.md) | Repository Port Placement in Domain Layer | Accepted |

### 29.5 Rules

1. **No architectural change without an ADR.**
2. **ADRs are immutable once accepted.** Supersession creates a new ADR.
3. **ADRs live in `adr/` at the repository root.**
4. **ADRs reference the Bible chapter** they affect.
5. **CTO approval required** for ADRs that modify frozen v1.0 boundaries.

---

## Chapter 30: Roadmap

### 30.1 Implementation Phases

Implementation follows the phased roadmap below. **No phase begins without explicit approval.** Each phase produces a working vertical slice validated against the Constitution.

| Phase | Scope | Exit Criteria |
|-------|-------|---------------|
| **0 — Foundation** | Repository scaffold, ADRs 0001–0007, import linting, CI | Structure compiles; boundaries enforced |
| **1 — Project Brain Core** | Project Brain aggregate, Human Actors, unit tests | Aggregate complete without I/O |
| **2 — Knowledge Model** | Domain ports, graph/vector infra adapters | Knowledge queryable; zero graph imports in domain |
| **3 — Document Ingestion** | Documents, Meetings, parsing | Briefing ingested into Project Brain |
| **4 — Intent Engine** | DeclareIntent, DeriveArchitecturalGoals | Objective → goals on Project Brain |
| **5 — Design Language** | ApplyDesignLanguage, interpretations | Language profile on Project Brain |
| **6 — Decisions & Traceability** | RecordDecision, Tasks, API | Full PRD-001 outputs via GetProjectBrain |
| **7 — Workflow Gates** | WorkflowGatekeeper state machine | Constitution sequence enforced |
| **8 — Studio Brain** | Studio Brain aggregate, Knowledge Repository | Firm memory operational |
| **9 — Genome (Spatial + Brand)** | First two genome domains | Principles learned and referenced |
| **10 — Design Critic** | Evaluation engine, critique dimensions | Advisory critiques on proposals |
| **11 — ORION + Grasshopper** | Parametric execution adapter | Parametric strategy execution |
| **12 — NEXUS + Rhino** | Geometry execution adapter | Geometry references on Project Brain |
| **13 — LUMEN** | Visualization and presentation | Render/presentation outputs |
| **14+ — Future Adapters** | Revit, Blender, Unreal, etc. | Per ADR |

### 30.2 First Vertical Slice

The first proof of architecture is an end-to-end flow:

```
Create Project Brain
  → Register Human Actors
  → Ingest PDF briefing
  → Populate Knowledge Model
  → Declare Intent
  → Derive Architectural Goals
  → Record human Decision
  → Return canonical Project Brain
```

This slice validates: aggregate design, Knowledge Model layering, Intent Engine, authorship rules, and event flow — before any geometry, Grasshopper, or Rhino integration.

### 30.3 Technology Roadmap

| Concern | Development | Production (future) |
|---------|------------|-------------------|
| **Language** | Python 3.12 | Python 3.12+ |
| **API** | FastAPI | FastAPI |
| **Database** | SQLite | PostgreSQL |
| **Graph storage** | In-memory / lightweight | TBD via ADR |
| **Vector storage** | Chroma (dev) | pgvector or TBD via ADR |
| **AI provider** | OpenAI API | Multi-provider via AI Gateway |
| **Geometry engine** | Rhino 8 | Rhino + future adapters |
| **Parametric engine** | Grasshopper | Grasshopper |
| **Version control** | Git / GitHub | Git / GitHub |
| **CI/CD** | GitHub Actions | GitHub Actions |

### 30.4 Success Criteria

PE AI Studio Architecture v1.0 is successful when:

1. A briefing is ingested and becomes structured knowledge without any geometry being created.
2. An architect declares intent and receives decomposed architectural goals.
3. Every decision is traceable to a human author with rationale.
4. The Workflow Gatekeeper prevents geometry before knowledge.
5. A new execution adapter can be added without domain changes.
6. The AI Gateway can be swapped without domain changes.
7. Studio Brain compounds office knowledge across projects.
8. Design Critic evaluates proposals without editing them.

---

## Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-07-22 | PE AI Studio Engineering | Initial Software Architecture Bible. Incorporates frozen Architecture v1.0 and all CTO mandatory decisions. Introduces Studio Brain as firm-level aggregate. |
| 1.0.1 | 2026-07-22 | Architecture team | Ch. 20 authority reconciliation — remove `shared/contracts/`; add `domain/ports/`; align with ADR-0020, ADR-0026, ADR-0027 |

---

## References

- [Constitution](00_Constitution.md)
- [Vision](01_Vision.md)
- [Product Principles](02_Product_Principles.md)
- [Technical Blueprint](03_Technical_Blueprint.md)
- [PRD-001 Project Brain](04_PRD/PRD_001_Project_Brain.md)
- [C4 Model](c4/README.md)

---

*This document is the official engineering reference for PE AI Studio. All implementations must align with it. All deviations require an ADR and CTO approval.*
