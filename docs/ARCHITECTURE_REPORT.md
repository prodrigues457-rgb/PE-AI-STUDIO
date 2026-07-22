# PE AI Studio — Architecture Documentation Report

**Version:** 1.0  
**Date:** 2026-07-22  
**Architecture Baseline:** Frozen v1.0 (CTO-approved)  
**Status:** Documentation complete — no production code or `src/` scaffold implemented  

---

## 1. Executive Summary

PE AI Studio is defined as an **Architectural Intelligence Platform** — not a Rhino plugin, GPT wrapper, or rendering tool. Architecture v1.0 establishes:

- **Project Brain** as the central project aggregate (15 mandatory facets)
- **Studio Brain** as the firm-level aggregate
- **Five cognitive engines:** ATLAS, Design Critic, ORION, NEXUS, LUMEN
- **Clean Architecture + DDD** with event-driven inter-engine communication
- **Knowledge before geometry** enforced by Workflow Gatekeeper
- **Human authorship preserved** on all decisions

This report inventories every architectural decision, document, ADR, PRD, planned folder, and planned module. **No application source code has been written.** The only pre-existing code artifact is `atlas-engine/main.py` (stub, to be retired).

---

## 2. Constitution — Supreme Law

**File:** [docs/00_Constitution.md](00_Constitution.md)

| # | Rule |
|---|------|
| 1 | Knowledge before geometry |
| 2 | Human authorship is preserved |
| 3 | Every decision must be traceable |
| 4 | Rhino and Grasshopper are execution engines |
| 5 | AI assists, never replaces the architect |

All architecture, ADRs, PRDs, and future implementation must comply with these five rules.

---

## 3. Architectural Decisions Summary

### 3.1 Foundational Decisions (CTO Architecture Review)

| # | Decision | Impact |
|---|----------|--------|
| D1 | **Project Brain** replaces Project Mind as central aggregate | Everything revolves around one canonical project representation |
| D2 | **Knowledge Model** (domain) separated from **Knowledge Graph** and **Vector DB** (infrastructure) | Vendor-independent domain; swappable storage |
| D3 | **Intent Engine** as bounded context | Human objectives → architectural goals (6 categories) |
| D4 | **Design Language** as bounded context | Interprets styles; independent from Genome |
| D5 | **Design Critic** as fifth cognitive engine | Evaluates proposals; never edits geometry |
| D6 | **Genome split** into 7 independent domains | Spatial, Material, Lighting, Composition, Experience, Construction, Brand |
| D7 | **Knowledge Repository** replaces Office Memory as top-level concept | Office Memory is a capability within the repository |
| D8 | **Human Actors** explicitly modeled | Client, Architect, Commercial, Supplier, Builder, Visitor, Stakeholder |
| D9 | **Studio Brain** as firm-level aggregate | Complements Project Brain for office intelligence |
| D10 | **Multi-execution-engine** adapter pattern | Rhino first; Revit, Blender, Unreal, Houdini, Web, Cloud future |

### 3.2 Structural Decisions

| # | Decision | Rationale |
|---|----------|-----------|
| D11 | Clean Architecture four-layer structure (domain, application, infrastructure, api) | Dependency inversion, testability |
| D12 | Five cognitive engines + platform services | Modular, independent evolution |
| D13 | Event-driven inter-engine communication | Loose coupling, audit trail |
| D14 | AI Gateway isolated from domain | No AI in business logic; swappable provider |
| D15 | GeometryReferences instead of domain geometry | Constitution rule 4; multi-engine readiness |
| D16 | Immutable, append-only Decisions | Constitution rule 3; full traceability |
| D17 | Mandatory 8-stage workflow pipeline with WorkflowGatekeeper | Constitution rule 1; knowledge before geometry |
| D18 | Repository Pattern + Dependency Injection throughout | Swappable infrastructure |
| D19 | Modular monolith (Phase 1) — not microservices | Simplicity; physical split deferred |
| D20 | Any architecture change requires an ADR + CTO approval | Controlled evolution of frozen v1.0 |

### 3.3 Technology Decisions (Recommended, Not Mandated)

| Concern | Development | Production (future) |
|---------|------------|---------------------|
| Language | Python 3.12 | Python 3.12+ |
| API | FastAPI | FastAPI |
| Database | SQLite | PostgreSQL |
| Graph storage | In-memory / lightweight | TBD via ADR |
| Vector storage | Chroma | pgvector or TBD via ADR |
| AI provider | OpenAI API | Multi-provider via AI Gateway |
| Geometry engine | Rhino 8 | Rhino + future adapters |
| Parametric engine | Grasshopper | Grasshopper |
| Event bus | In-process | Message queue (future) |

---

## 4. Cognitive Engines

| Engine | Responsibility | Must Never |
|--------|---------------|------------|
| **ATLAS** | Document understanding, reasoning, Project Brain orchestration, Knowledge Model, Intent, Design Language | Generate geometry; own truth outside Project Brain |
| **Design Critic** | Evaluate proposals (10 dimensions); advisory critiques | Edit geometry; record decisions |
| **ORION** | Parametric reasoning, Grasshopper execution, optimization | Own project knowledge |
| **NEXUS** | Geometry execution via pluggable adapters | Store canonical project state |
| **LUMEN** | Visualization, rendering, presentation | Own project knowledge |

**Pipeline:** ATLAS → ORION → NEXUS → LUMEN  
**Orthogonal:** Design Critic evaluates at any post-Planning stage

---

## 5. Bounded Contexts and Aggregates

| Bounded Context | Aggregate Root | Scope |
|-----------------|---------------|-------|
| Project Brain | ProjectBrain | Project |
| Studio Brain | StudioBrain | Firm / Office |
| Knowledge Model | KnowledgeScope | Project (via port) |
| Intent Engine | Intent | Project |
| Design Language | DesignLanguageProfile | Universal catalog |
| Knowledge Repository | KnowledgeRepository | Firm |
| Office Memory | (capability within KR) | Firm |
| Workflow | WorkflowState (on Project Brain) | Project |
| Human Actors | HumanActor | Project + Firm |
| Design Critic | Critique | Project |
| Spatial Genome | GenomePrinciple | Firm |
| Material Genome | GenomePrinciple | Firm |
| Lighting Genome | GenomePrinciple | Firm |
| Composition Genome | GenomePrinciple | Firm |
| Experience Genome | GenomePrinciple | Firm |
| Construction Genome | GenomePrinciple | Firm |
| Brand Genome | GenomePrinciple | Firm |
| Parametric Strategy | ParametricDefinition | Project (ORION) |
| Geometry Execution | GeometryReference | Project (NEXUS) |
| Visualization | RenderJob / PresentationPackage | Project (LUMEN) |

---

## 6. Folders Created

### 6.1 Documentation Folders (Created)

| Folder | Purpose | Files |
|--------|---------|-------|
| `docs/` | Core vision, constitution, bible | 6 files (+ bible) |
| `docs/04_PRD/` | Product Requirement Documents | 10 files |
| `docs/c4/` | C4 Model (Levels 1–4) | 5 files |
| `adr/` | Architecture Decision Records | 19 files |

### 6.2 Pre-Existing (Unchanged)

| Folder / File | Status |
|---------------|--------|
| `.cursor/rules/` | 5 agent rule files (atlas, architecture, grasshopper, rhino, python) |
| `atlas-engine/main.py` | Stub — planned for retirement |
| `README.md`, `LICENSE`, `.gitignore` | Project root files |

### 6.3 Planned Application Folders (Not Created — Documented Only)

Per Architecture Bible Ch. 20 and C4 Level 4. **No `src/` directory exists yet.**

```
src/
├── shared/
├── platform/
│   ├── studio_brain/
│   ├── workflow/
│   ├── human_actors/
│   ├── knowledge_repository/
│   │   └── office_memory/
│   └── genome/
│       ├── spatial/
│       ├── material/
│       ├── lighting/
│       ├── composition/
│       ├── experience/
│       ├── construction/
│       └── brand/
├── atlas/
│   ├── project_brain/
│   ├── knowledge_model/
│   ├── intent_engine/
│   ├── design_language/
│   └── reasoning/
├── design_critic/
├── orion/
├── nexus/
│   └── infrastructure/adapters/
│       ├── rhino/
│       ├── revit/
│       ├── blender/
│       ├── unreal/
│       ├── houdini/
│       └── web_viewer/
├── lumen/
└── ai_gateway/
    ├── llm/
    ├── embeddings/
    └── prompts/
tests/
├── unit/
└── integration/
```

---

## 7. Planned Modules

Each module follows: `domain/` → `application/` → `infrastructure/` → `api/`

### 7.1 Shared Kernel (`src/shared/`)

| Module | Responsibility |
|--------|---------------|
| `domain/events/` | DomainEvent base, publisher/subscriber ABCs |
| `domain/errors/` | Shared domain error types |
| `domain/types/` | Branded IDs (ProjectId, DecisionId, DocumentId, GeometryId, ActorId) |
| `application/` | Shared application abstractions |
| `infrastructure/` | Shared infrastructure implementations |
| `contracts/*` | Port/protocol interfaces by concern (ai, geometry, storage, events, logging, repositories) |

**Forbidden:** `shared/utils/` and generic packages (`common`, `helpers`, `misc`) — [ADR-0024](../adr/0024-remove-shared-utils.md).

### 7.2 ATLAS Engine (`src/atlas/`)

| Module | Bounded Context | Key Use Cases |
|--------|----------------|---------------|
| `project_brain/` | Project Brain | CreateProjectBrain, IngestDocument, RecordDecision, GetProjectBrain |
| `knowledge_model/` | Knowledge Model | AddKnowledgeItem, ExtractKnowledgeFromDocument, QueryKnowledge |
| `intent_engine/` | Intent Engine | DeclareIntent, DeriveArchitecturalGoals, ConfirmGoal |
| `design_language/` | Design Language | ApplyDesignLanguage, GetGuidanceForDimension |
| `reasoning/` | Reasoning & Planning | Decision support, plan artifacts |

### 7.3 Platform Services (`src/platform/`)

| Module | Bounded Context | Key Use Cases |
|--------|----------------|---------------|
| `studio_brain/` | Studio Brain | Firm aggregate management |
| `workflow/` | Workflow | AdvanceProjectStage, CompleteProject |
| `human_actors/` | Human Actors | RegisterActor, AuthorshipGuard |
| `knowledge_repository/` | Knowledge Repository | StoreLessonLearned, QueryBestPractices |
| `knowledge_repository/office_memory/` | Office Memory | Cross-project compounding |
| `genome/spatial/` | Spatial Genome | LearnSpatialPrinciple |
| `genome/material/` | Material Genome | LearnMaterialPrinciple |
| `genome/lighting/` | Lighting Genome | LearnLightingPrinciple |
| `genome/composition/` | Composition Genome | LearnCompositionPrinciple |
| `genome/experience/` | Experience Genome | LearnExperiencePrinciple |
| `genome/construction/` | Construction Genome | LearnConstructionPrinciple |
| `genome/brand/` | Brand Genome | LearnBrandPrinciple |

### 7.4 Other Engines

| Module | Engine | Key Use Cases |
|--------|--------|---------------|
| `design_critic/` | Design Critic | EvaluateProposal, GetCritiqueHistory |
| `orion/` | ORION | ExecuteParametricStrategy, Optimize |
| `nexus/` | NEXUS | ExecuteGeometry, RegisterGeometryReference |
| `lumen/` | LUMEN | RequestRender, GeneratePresentation |
| `ai_gateway/` | Infrastructure | LLMClient, EmbeddingClient, PromptManager, RateLimiter |

### 7.5 NEXUS Adapters (`src/nexus/infrastructure/adapters/`)

| Adapter | Status |
|---------|--------|
| `rhino/` | Primary (Phase 12) |
| `revit/` | Stub |
| `blender/` | Stub |
| `unreal/` | Stub |
| `houdini/` | Stub |
| `web_viewer/` | Stub |

### 7.6 ORION Adapters (`src/orion/infrastructure/adapters/`)

| Adapter | Status |
|---------|--------|
| `grasshopper/` | Primary (Phase 11) |

---

## 8. Architecture Decision Records (ADRs)

**Index:** [adr/README.md](../adr/README.md)  
**Status:** All 18 ADRs accepted

| ADR | Title | Key Decision |
|-----|-------|-------------|
| [0001](../adr/0001-clean-architecture-layers.md) | Clean Architecture Four-Layer Structure | domain → application → infrastructure → api; dependency inversion |
| [0002](../adr/0002-cognitive-engine-boundaries.md) | Cognitive Engine Boundaries | ATLAS, Design Critic, ORION, NEXUS, LUMEN; pipeline order |
| [0003](../adr/0003-project-brain-central-aggregate.md) | Project Brain as Central Aggregate | Single project aggregate root; 15 facets; replaces Project Mind |
| [0004](../adr/0004-studio-brain-firm-aggregate.md) | Studio Brain as Firm-Level Aggregate | Firm counterpart to Project Brain |
| [0005](../adr/0005-knowledge-model-domain-abstraction.md) | Knowledge Model as Domain Abstraction | Ports: KnowledgeStore, KnowledgeQuery, KnowledgeIndexer |
| [0006](../adr/0006-knowledge-graph-vector-infrastructure.md) | Knowledge Graph + Vector DB as Infrastructure | Dual storage; async vector indexing |
| [0007](../adr/0007-intent-engine-bounded-context.md) | Intent Engine Bounded Context | Objectives → 6 goal categories; human declaration required |
| [0008](../adr/0008-design-language-bounded-context.md) | Design Language Bounded Context | Interprets styles; never learns from projects |
| [0009](../adr/0009-design-critic-cognitive-engine.md) | Design Critic as Fifth Engine | Advisory evaluation; read-only; independent from ATLAS |
| [0010](../adr/0010-genome-seven-independent-domains.md) | Genome Split into Seven Domains | Principles only; never geometry copies |
| [0011](../adr/0011-knowledge-repository-replaces-office-memory.md) | Knowledge Repository Replaces Office Memory | Firm long-term memory; Office Memory as capability |
| [0012](../adr/0012-execution-engine-adapter-pattern.md) | Execution Engine Adapter Pattern | GeometryExecutionPort, ParametricExecutionPort; adapter registry |
| [0013](../adr/0013-event-driven-inter-engine-communication.md) | Event-Driven Communication | Domain events; no direct cross-engine domain imports |
| [0014](../adr/0014-ai-gateway-isolation.md) | AI Gateway Isolation | No AI calls in domain; swappable provider |
| [0015](../adr/0015-human-actors-authorship-preservation.md) | Human Actors & Authorship | AuthorshipGuard; AI never author |
| [0016](../adr/0016-mandatory-workflow-pipeline.md) | Mandatory Workflow Pipeline | 8 stages; WorkflowGatekeeper; never invert |
| [0017](../adr/0017-immutable-decisions-traceability.md) | Immutable Decisions | Append-only; superseding pattern |
| [0018](../adr/0018-geometry-references-not-domain-geometry.md) | Geometry References | No geometry in domain; opaque pointers only |

---

## 9. Product Requirement Documents (PRDs)

**Index:** [docs/04_PRD/README.md](04_PRD/README.md)  
**Status:** 8 active PRDs

| PRD | Bounded Context | MVP Vertical Slice |
|-----|----------------|-------------------|
| [PRD-001](04_PRD/PRD_001_Project_Brain.md) | Project Brain | Create → Ingest → Decide → GetProjectBrain |
| [PRD-002](04_PRD/PRD_002_Knowledge_Model.md) | Knowledge Model | AddItem → ExtractFromDocument → Query |
| [PRD-003](04_PRD/PRD_003_Knowledge_Repository.md) | Knowledge Repository | StoreLesson → Query → LinkToProjectBrain |
| [PRD-004](04_PRD/PRD_004_Intent_Engine.md) | Intent Engine | Declare → DeriveGoals → Confirm |
| [PRD-005](04_PRD/PRD_005_Design_Language.md) | Design Language | LoadCatalog → Apply → GetGuidance |
| [PRD-006](04_PRD/PRD_006_Design_Critic.md) | Design Critic | Evaluate → PublishCritique → History |
| [PRD-007](04_PRD/PRD_007_Workflow.md) | Workflow | AdvanceStage → BlockInvalid → Complete |
| [PRD-008](04_PRD/PRD_008_Execution_Adapter.md) | Execution Adapters | Port definition → Rhino stub → RegisterReference |

**Deprecated:** [PRD_001_Project_Mind.md](04_PRD/PRD_001_Project_Mind.md) → superseded by PRD-001 Project Brain

---

## 10. Documents Generated

### 10.1 Master Reference

| Document | Path | Description |
|----------|------|-------------|
| **Software Architecture Bible** | [docs/Software_Architecture_Bible.md](Software_Architecture_Bible.md) | Single source of truth — 30 chapters covering entire architecture |

### 10.2 Vision & Principles (Pre-Existing + Bible)

| Document | Path | Description |
|----------|------|-------------|
| Constitution | [docs/00_Constitution.md](00_Constitution.md) | 5 supreme rules |
| Vision | [docs/01_Vision.md](01_Vision.md) | Product vision (summary) |
| Product Principles | [docs/02_Product_Principles.md](02_Product_Principles.md) | Human First, Knowledge First, Parametric Native, Modular |
| Technical Blueprint | [docs/03_Technical_Blueprint.md](03_Technical_Blueprint.md) | ATLAS → ORION → NEXUS → LUMEN |

### 10.3 C4 Model

| Document | Path | Level |
|----------|------|-------|
| C4 Index | [docs/c4/README.md](c4/README.md) | Overview |
| System Context | [docs/c4/01-system-context.md](c4/01-system-context.md) | Level 1 — PE AI Studio vs people and external systems |
| Containers | [docs/c4/02-containers.md](c4/02-containers.md) | Level 2 — 14 deployable containers |
| Components | [docs/c4/03-components.md](c4/03-components.md) | Level 3 — bounded context components + event chains |
| Code Organization | [docs/c4/04-code-organization.md](c4/04-code-organization.md) | Level 4 — folders, modules, dependency rules |

### 10.4 Agent Rules (Pre-Existing)

| File | Rule |
|------|------|
| `.cursor/rules/architecture.mdc` | Read docs; Clean Architecture; typed Python |
| `.cursor/rules/atlas.mdc` | ATLAS = reasoning and document understanding |
| `.cursor/rules/grasshopper.mdc` | Grasshopper = parametric execution layer |
| `.cursor/rules/rhino.mdc` | RhinoCommon abstractions; Rhino isolated from domain |
| `.cursor/rules/python.mdc` | Python 3.12, type hints, logging, tests |

### 10.5 Plan Document (Cursor Internal)

| Document | Path | Description |
|----------|------|-------------|
| Architecture Plan v1.0 | `.cursor/plans/pe_ai_studio_architecture_8f2e944f.plan.md` | Frozen architecture spec + phase tracking |

### 10.6 This Report

| Document | Path | Description |
|----------|------|-------------|
| Architecture Documentation Report | [docs/ARCHITECTURE_REPORT.md](ARCHITECTURE_REPORT.md) | This file — complete inventory |

---

## 11. Document Hierarchy

```
Constitution (supreme law)
    ↓
Software Architecture Bible (single source of truth)
    ↓
├── ADRs (decision rationale — 18 records)
├── PRDs (behavior requirements — 8 active)
├── C4 Model (structural views — 4 levels)
└── Architecture Report (this inventory)
```

**Reading order for new engineers:**
1. Constitution → Vision → Bible Ch. 1–3
2. Bible Ch. 8 (Project Brain) → Ch. 9 (Studio Brain)
3. Relevant PRD for assigned bounded context
4. Relevant ADR for architectural context
5. C4 Model for structural orientation

---

## 12. Key Relationships (Cross-Document)

| From | To | Mechanism | Documented In |
|------|----|-----------|--------------|
| Project Brain | Knowledge Model | Port (KnowledgeStore) | Bible Ch. 10, ADR-0005, PRD-002 |
| Project Brain | Intent Engine | Reference + events | Bible Ch. 12, ADR-0007, PRD-004 |
| Project Brain | Design Language | Reference + events | Bible Ch. 13, ADR-0008, PRD-005 |
| Project Brain | Knowledge Repository | RepositoryReference | Bible Ch. 11, ADR-0011, PRD-003 |
| Project Brain | Studio Brain | Project index | Bible Ch. 9, ADR-0004 |
| Design Language | Intent Engine | Interpretation context | ADR-0008, C4 L3 |
| Intent Engine | Reasoning | Architectural Goals | Bible Ch. 12, PRD-004 |
| Design Critic | Project Brain | Read-only + CritiquePublished | ADR-0009, PRD-006 |
| Workflow | All engines | Stage gates | ADR-0016, PRD-007 |
| ORION | NEXUS | Parametric outputs → geometry | ADR-0012, PRD-008 |
| All engines | AI Gateway | Infrastructure ports | ADR-0014 |
| All engines | Event Bus | Domain events | ADR-0013, Bible Ch. 18 |

---

## 13. Workflow Pipeline

```
Knowledge → Understanding → Planning → Architecture
  → Parametric Strategy → Geometry → Documentation → Presentation
```

Enforced by WorkflowGatekeeper (ADR-0016, PRD-007). Constitution rule 1: **never invert**.

---

## 14. Implementation Roadmap (Documented, Not Started)

| Phase | Scope | Status |
|-------|-------|--------|
| 0 | Scaffold, import linting, CI | Blocked — awaiting go-ahead |
| 1 | Project Brain domain + tests | Blocked |
| 2 | Knowledge Model ports + adapters | Blocked |
| 3 | Document ingestion | Blocked |
| 4 | Intent Engine | Blocked |
| 5 | Design Language | Blocked |
| 6 | Decisions + API | Blocked |
| 7 | Workflow gates | Blocked |
| 8 | Studio Brain + Knowledge Repository | Blocked |
| 9 | Genome (Spatial + Brand) | Blocked |
| 10 | Design Critic | Blocked |
| 11 | ORION + Grasshopper | Blocked |
| 12 | NEXUS + Rhino | Blocked |
| 13 | LUMEN | Blocked |
| 14+ | Future adapters | Blocked |

---

## 15. What Has NOT Been Created

Explicitly absent per architecture freeze:

- No `src/` directory or application modules
- No `pyproject.toml` or dependency configuration
- No production code, scaffolding, or tests
- No CI/CD configuration
- No database schemas or migrations
- No API server implementation
- No Rhino or Grasshopper integration code

The only code file in the repository is `atlas-engine/main.py` — a pre-existing stub unrelated to Architecture v1.0.

---

## 16. Document Count Summary

| Category | Count |
|----------|-------|
| Architecture Decision Records | 18 + index |
| Product Requirement Documents | 8 active + 1 deprecated + index |
| C4 Model documents | 4 levels + index |
| Bible chapters | 30 (single file) |
| Vision / Constitution / Principles | 4 |
| Agent rules | 5 |
| Architecture Report | 1 (this file) |
| **Total documentation files** | **42** (excluding plan, README, LICENSE, stub code) |

---

## 17. Approval Record

| Milestone | Date | Status |
|-----------|------|--------|
| Architecture v1.0 approved | 2026-07-22 | Frozen |
| Software Architecture Bible | 2026-07-22 | Complete |
| ADRs 0001–0018 | 2026-07-22 | Accepted |
| PRDs 001–008 | 2026-07-22 | Active |
| C4 Model Levels 1–4 | 2026-07-22 | Complete |
| Implementation | — | Not started |

---

*This report is the inventory of all architectural documentation for PE AI Studio v1.0. For implementation, begin with Constitution compliance, then PRD-001 (Project Brain) Phase 1, following the roadmap in Bible Chapter 30.*
