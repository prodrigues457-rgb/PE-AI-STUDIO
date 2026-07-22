# C4 Level 4 — Code Organization

**Parent:** [C4 Index](README.md)  
**Previous:** [Level 3 — Components](03-components.md)

---

## 1. Purpose

Level 4 describes how components map to **code organization** — folders, modules, packages, and dependency rules. This is the implementer's view: where code lives and what it may import.

This diagram answers: *How is the codebase structured, and what are the dependency boundaries?*

**Note:** This level describes planned organization per Architecture v1.0. No code has been implemented yet.

---

## 2. Repository Structure

```
PE-AI-Studio/
├── docs/                              # Architecture documentation
│   ├── Software_Architecture_Bible.md
│   ├── c4/                            # This C4 model
│   └── 04_PRD/                        # Product requirements
├── adr/                               # Architecture Decision Records
├── src/                               # All application source code
│   ├── shared/                        # Shared kernel
│   ├── platform/                      # Platform Services container
│   ├── atlas/                         # ATLAS Engine container
│   ├── design_critic/                 # Design Critic Engine container
│   ├── orion/                         # ORION Engine container
│   ├── nexus/                         # NEXUS Engine container
│   ├── lumen/                         # LUMEN Engine container
│   └── ai_gateway/                    # AI Gateway container
├── tests/                             # Test suites
│   ├── unit/
│   └── integration/
├── pyproject.toml
└── README.md
```

---

## 3. Container → Folder Mapping

| Container (Level 2) | Folder (Level 4) | Rationale |
|---------------------|-------------------|-----------|
| API Application | `src/atlas/project_brain/api/` + other `*/api/` | Each bounded context exposes its own router; composed in main app |
| ATLAS Engine | `src/atlas/` | Project Brain, Knowledge Model, Intent, Design Language, Reasoning |
| Design Critic Engine | `src/design_critic/` | Independent engine per ADR-0009 |
| ORION Engine | `src/orion/` | Parametric execution |
| NEXUS Engine | `src/nexus/` | Geometry execution adapters |
| LUMEN Engine | `src/lumen/` | Visualization |
| Platform Services | `src/platform/` | Workflow, Human Actors, Studio Brain, Knowledge Repository, Genome |
| AI Gateway | `src/ai_gateway/` | Shared AI infrastructure |
| Shared Kernel | `src/shared/` | Common types, base events, value objects |
| Event Bus | `src/shared/events/` or `src/platform/event_bus/` | Cross-container event dispatch |

---

## 4. Component → Module Mapping

### 4.1 ATLAS Engine (`src/atlas/`)

```
src/atlas/
├── project_brain/                 # Component: Project Brain
│   ├── domain/
│   │   ├── entities/              # ProjectBrain, Document, Decision, Task, Meeting, Constraint
│   │   ├── value_objects/         # BrandProfile, GeometryReference, WorkflowState, SourceReference
│   │   ├── events/                # ProjectBrainCreated, DocumentIngested, DecisionRecorded
│   │   ├── ports/                 # ProjectBrainRepository
│   │   └── services/              # ConstraintValidator
│   ├── application/
│   │   └── use_cases/             # CreateProjectBrain, IngestDocument, RecordDecision, GetProjectBrain
│   ├── infrastructure/
│   │   ├── repositories/          # SqliteProjectBrainRepository
│   │   └── parsers/               # PdfParser, PlainTextParser, DwgParser
│   └── api/
│       ├── routers/               # project_brain_router
│       └── dtos/                  # ProjectBrainResponse, CreateProjectRequest
│
├── knowledge_model/               # Component: Knowledge Model
│   ├── domain/
│   │   ├── entities/              # KnowledgeItem, KnowledgeRelation, KnowledgeScope
│   │   ├── ports/                 # KnowledgeStore, KnowledgeQuery, KnowledgeIndexer, KnowledgeExtractor
│   │   └── events/                # KnowledgeItemAdded, KnowledgeRelationAdded
│   ├── application/
│   │   └── use_cases/             # AddKnowledgeItem, ExtractKnowledgeFromDocument, QueryKnowledge
│   └── infrastructure/
│       ├── graph_store/           # GraphKnowledgeStore
│       ├── vector_index/          # VectorKnowledgeIndex
│       └── extractors/            # OpenAIKnowledgeExtractor (calls ai_gateway)
│
├── intent_engine/                 # Component: Intent Engine
│   ├── domain/
│   │   ├── entities/              # Intent, ArchitecturalGoal
│   │   ├── ports/                 # IntentRepository, IntentDecomposer
│   │   └── events/                # IntentDeclared, ArchitecturalGoalDerived
│   ├── application/
│   │   └── use_cases/             # DeclareIntent, DeriveArchitecturalGoals, ConfirmGoal
│   └── infrastructure/
│       └── decomposers/           # OpenAIIntentDecomposer (calls ai_gateway)
│
├── design_language/               # Component: Design Language
│   ├── domain/
│   │   ├── entities/              # DesignLanguageProfile, LanguageInterpretation
│   │   ├── ports/                 # DesignLanguageRepository, DesignLanguageInterpreter
│   │   └── events/                # DesignLanguageApplied
│   ├── application/
│   │   └── use_cases/             # ApplyDesignLanguage, GetGuidanceForDimension
│   └── infrastructure/
│       ├── catalog/               # Static language catalog data
│       └── interpreters/          # OpenAIDesignLanguageInterpreter
│
└── reasoning/                     # Component: Reasoning & Planning
    ├── domain/
    ├── application/
    └── infrastructure/
```

**Relationships in code:**
- `project_brain/domain/` defines the aggregate — no imports from other atlas modules' infrastructure
- `knowledge_model/domain/ports/` defines KnowledgeStore — implemented in `knowledge_model/infrastructure/`
- `intent_engine/` reads Project Brain context via application-layer query — not direct domain import
- `design_language/` → `intent_engine/` influence is via events and application-layer context passing

---

### 4.2 Platform Services (`src/platform/`)

```
src/platform/
├── studio_brain/                  # Component: Studio Brain
│   ├── domain/
│   ├── application/
│   └── infrastructure/
│
├── workflow/                      # Component: Workflow
│   ├── domain/
│   │   ├── value_objects/         # WorkflowStage, WorkflowState
│   │   ├── services/              # WorkflowGatekeeper
│   │   └── events/                # ProjectStageAdvanced, ProjectStageBlocked, ProjectCompleted
│   ├── application/
│   │   └── use_cases/             # AdvanceProjectStage, CompleteProject
│   └── infrastructure/
│
├── human_actors/                  # Component: Human Actors
│   ├── domain/
│   │   ├── entities/              # HumanActor
│   │   ├── value_objects/         # AuthorshipAttribution
│   │   └── services/              # AuthorshipGuard
│   ├── application/
│   │   └── use_cases/             # RegisterActor, AttributeAuthorship
│   └── infrastructure/
│
├── knowledge_repository/          # Component: Knowledge Repository
│   ├── domain/
│   ├── application/
│   ├── infrastructure/
│   └── office_memory/             # Component: Office Memory (capability)
│       ├── domain/
│       ├── application/
│       └── infrastructure/
│
└── genome/                        # Components: Seven Genome Domains
    ├── spatial/
    ├── material/
    ├── lighting/
    ├── composition/
    ├── experience/
    ├── construction/
    └── brand/
        # Each follows: domain/ → application/ → infrastructure/
```

---

### 4.3 Design Critic Engine (`src/design_critic/`)

```
src/design_critic/
├── domain/
│   ├── entities/                  # Critique, EvaluationFinding
│   ├── ports/                     # CritiqueRepository, CritiqueEvaluator
│   └── events/                    # CritiquePublished
├── application/
│   └── use_cases/                 # EvaluateProposal, GetCritiqueHistory
└── infrastructure/
    ├── repositories/              # SqliteCritiqueRepository
    ├── evaluators/                # OpenAICritiqueEvaluator (calls ai_gateway)
    └── dimensions/                # DimensionRegistry (exhibition, hospitality configs)
```

---

### 4.4 ORION Engine (`src/orion/`)

```
src/orion/
├── domain/
│   ├── entities/                  # ParametricDefinition, OptimizationRun
│   ├── ports/                     # ParametricExecutionPort
│   └── events/                    # ParametricExecutionCompleted
├── application/
│   └── use_cases/                 # ExecuteParametricStrategy, Optimize
└── infrastructure/
    └── adapters/
        └── grasshopper/           # GrasshopperAdapter
```

---

### 4.5 NEXUS Engine (`src/nexus/`)

```
src/nexus/
├── domain/
│   ├── value_objects/             # GeometryReference, ExecutionEngine
│   ├── ports/                     # GeometryExecutionPort
│   └── events/                    # GeometryReferenceRegistered
├── application/
│   └── use_cases/                 # ExecuteGeometry, RegisterGeometryReference
└── infrastructure/
    ├── adapters/
    │   ├── rhino/                 # RhinoAdapter (RhinoCommon — isolated)
    │   ├── revit/                 # Stub
    │   ├── blender/               # Stub
    │   ├── unreal/                # Stub
    │   ├── houdini/               # Stub
    │   └── web_viewer/            # Stub
    └── registry/                  # AdapterRegistry
```

---

### 4.6 LUMEN Engine (`src/lumen/`)

```
src/lumen/
├── domain/
│   ├── entities/                  # RenderJob, PresentationPackage
│   └── events/                    # VisualizationCompleted, PresentationGenerated
├── application/
│   └── use_cases/                 # RequestRender, GeneratePresentation
└── infrastructure/
    └── adapters/                  # RhinoRenderAdapter, future cloud render
```

---

### 4.7 AI Gateway (`src/ai_gateway/`)

```
src/ai_gateway/
├── llm/                           # LLMClient protocol + OpenAIClient
├── embeddings/                    # EmbeddingClient protocol + OpenAIEmbeddingClient
├── prompts/                       # Versioned prompt template files (.txt, .jinja2)
│   ├── knowledge_extraction/
│   ├── intent_decomposition/
│   ├── design_language/
│   └── critique_evaluation/
└── middleware/                    # RateLimiter, CostTracker, Logging
```

---

### 4.8 Shared Kernel (`src/shared/`)

```
src/shared/
├── domain/
│   ├── events/                    # DomainEvent base, publisher/subscriber ABCs
│   ├── errors/                    # Shared domain errors
│   └── types/                     # Branded IDs (ProjectId, DecisionId, …)
├── application/                   # Shared application abstractions
├── infrastructure/                # Shared infra implementations
└── contracts/                     # Port/protocol interfaces
    ├── ai/
    ├── geometry/
    ├── storage/
    ├── events/
    ├── logging/
    └── repositories/
```

**Not permitted:** `shared/utils/`, `common/`, `helpers/`, `misc/` — see [ADR-0024](../adr/0024-remove-shared-utils.md).

Legacy note: `shared/typing/` is superseded by `shared/domain/types/` and `shared/contracts/*`.

---

## 5. Layer Dependency Diagram

Every module follows the same inward dependency direction:

```mermaid
flowchart TB
    subgraph module [Any Bounded Context Module]
        API["api/"]
        APP["application/"]
        DOM["domain/"]
        INF["infrastructure/"]
    end

    API --> APP
    APP --> DOM
    INF --> DOM

    style DOM fill:none,stroke:#333
```

| Layer | May import from | Must NOT import from |
|-------|----------------|---------------------|
| `domain/` | `shared/domain/` only | application, infrastructure, api, ai_gateway, any engine |
| `application/` | domain (same module), shared | infrastructure (uses ports), api |
| `infrastructure/` | domain (same module), ai_gateway, external SDKs | application, api |
| `api/` | application (same module), shared | domain directly (uses DTOs) |

---

## 6. Cross-Module Dependency Rules

```mermaid
flowchart TB
    shared[shared]
    platform[platform]
    atlas[atlas]
    critic[design_critic]
    orion[orion]
    nexus[nexus]
    lumen[lumen]
    aigw[ai_gateway]

    atlas --> shared
    platform --> shared
    critic --> shared
    orion --> shared
    nexus --> shared
    lumen --> shared

    atlas -.->|"events only"| platform
    atlas -.->|"events only"| critic
    orion -.->|"events only"| atlas
    nexus -.->|"events only"| orion
    lumen -.->|"events only"| nexus
    critic -.->|"read queries"| atlas
    critic -.->|"read queries"| platform

    atlas --> aigw
    critic --> aigw

    style aigw fill:none,stroke:#999
```

### 6.1 Allowed Cross-Module Imports

| From | To | Mechanism |
|------|----|-----------|
| Any module | `shared/` | Direct import of base types |
| Any engine | Another engine | Domain events via Event Bus only |
| `infrastructure/` | `ai_gateway/` | Direct import (infrastructure layer only) |
| `nexus/infrastructure/adapters/rhino/` | RhinoCommon SDK | Direct import (adapter isolation) |
| `orion/infrastructure/adapters/grasshopper/` | Grasshopper SDK | Direct import (adapter isolation) |

### 6.2 Forbidden Cross-Module Imports

| Forbidden | Reason | Enforcement |
|-----------|--------|-------------|
| `atlas/domain/` → `nexus/` | Engines communicate via events | import-linter CI |
| `atlas/domain/` → `ai_gateway/` | AI isolated from domain (ADR-0014) | import-linter CI |
| `atlas/domain/` → `rhino` / `RhinoCommon` | Execution isolated (ADR-0012) | import-linter CI |
| `domain/` → `infrastructure/` (same module) | Dependency inversion violation | import-linter CI |
| `application/` → `api/` | Inward dependency violation | import-linter CI |
| Any `domain/` → graph/vector libraries | Vendor lock-in (ADR-0005) | import-linter CI |

---

## 7. Component → Code Entity Mapping

| Component | Domain Entities | Key Ports | Key Use Cases |
|-----------|----------------|-----------|---------------|
| Project Brain | ProjectBrain, Document, Decision, Task, Meeting, Constraint | ProjectBrainRepository | CreateProjectBrain, IngestDocument, RecordDecision, GetProjectBrain |
| Knowledge Model | KnowledgeItem, KnowledgeRelation, KnowledgeScope | KnowledgeStore, KnowledgeQuery, KnowledgeIndexer | AddKnowledgeItem, ExtractKnowledgeFromDocument, QueryKnowledge |
| Intent Engine | Intent, ArchitecturalGoal | IntentRepository, IntentDecomposer | DeclareIntent, DeriveArchitecturalGoals, ConfirmGoal |
| Design Language | DesignLanguageProfile, LanguageInterpretation | DesignLanguageRepository | ApplyDesignLanguage, GetGuidanceForDimension |
| Workflow | WorkflowState, WorkflowStage | — (domain service) | AdvanceProjectStage, CompleteProject |
| Human Actors | HumanActor, AuthorshipAttribution | HumanActorRepository | RegisterActor, AttributeAuthorship |
| Knowledge Repository | RepositoryEntry, LessonLearned, FailureRecord | KnowledgeRepositoryPort | StoreLessonLearned, QueryBestPractices |
| Design Critic | Critique, EvaluationFinding | CritiqueRepository, CritiqueEvaluator | EvaluateProposal, GetCritiqueHistory |
| Geometry Execution | GeometryReference | GeometryExecutionPort | ExecuteGeometry, RegisterGeometryReference |
| Parametric Strategy | ParametricDefinition | ParametricExecutionPort | ExecuteParametricStrategy, Optimize |

---

## 8. Test Organization

```
tests/
├── unit/
│   ├── atlas/
│   │   ├── project_brain/         # Domain + application tests (no I/O)
│   │   ├── knowledge_model/       # In-memory KnowledgeStore tests
│   │   ├── intent_engine/
│   │   └── design_language/
│   ├── platform/
│   │   ├── workflow/              # WorkflowGatekeeper guard tests
│   │   └── human_actors/          # AuthorshipGuard tests
│   └── design_critic/
├── integration/
│   ├── atlas/                     # Repository + parser tests
│   ├── api/                       # FastAPI endpoint tests
│   └── ai_gateway/                # Prompt rendering tests (mocked LLM)
└── conftest.py                    # Shared fixtures
```

**Test principles:**
- Domain tests use in-memory ports — no database, no network, no Rhino
- Integration tests may use SQLite, mocked AI Gateway
- Rhino adapter tests require Rhino installed — tagged separately
- Import boundary tests run on every CI build

---

## 9. Entry Points

| Entry Point | Location | Purpose |
|-------------|----------|---------|
| **API Server** | `src/main.py` or `src/atlas/project_brain/api/app.py` | FastAPI application startup, DI wiring |
| **CLI** | `src/cli.py` | Development commands, migrations |
| **Event Bus** | Wired in DI composition root | Subscribes all event handlers at startup |

---

## 10. Configuration

| Config | Location | Contains |
|--------|----------|----------|
| Application settings | Environment variables / `.env` | Database URL, OpenAI API key, file storage path |
| Prompt templates | `src/ai_gateway/prompts/` | Versioned prompt files |
| Design Language catalog | `src/atlas/design_language/infrastructure/catalog/` | Language profiles and interpretations |
| Workflow policies | Studio Brain configuration (database) | Office-specific gate configurations |
| Dimension registry | `src/design_critic/infrastructure/dimensions/` | Evaluation dimension configs per project type |

**Rule:** Secrets (API keys) exist only in environment variables — never in code, domain, or version control.

---

## 11. Relationship Summary — Code Level

| Relationship | Code Mechanism | Example |
|-------------|---------------|---------|
| Component → same module domain | Direct import within `domain/` | `Decision` imports `HumanActorId` from value_objects |
| Component → shared kernel | Import from `shared/` | `ProjectBrainCreated(DomainEvent)` |
| Component → another component (write) | Domain event publish | `DecisionRecorded` → Workflow handler |
| Component → another component (read) | Query port via application layer | Design Critic queries ProjectBrainRepository |
| Component → AI | Infrastructure port → ai_gateway | `OpenAIKnowledgeExtractor` → `LLMClient` |
| Component → database | Infrastructure repository | `SqliteProjectBrainRepository` → SQLite |
| Component → execution engine | Infrastructure adapter (inter-process) | `RhinoAdapter` → JSON → Rhino Process |
| API → use case | DI-injected application service | Router → `CreateProjectBrainHandler` |

---

## 12. Evolution Path

| Phase | Code Organization Change |
|-------|--------------------------|
| Phase 0 | Create folder scaffold, shared kernel, import-linter config |
| Phase 1 | `atlas/project_brain/domain/` — full aggregate, unit tests |
| Phase 2 | `atlas/knowledge_model/` — ports + in-memory + graph/vector infra |
| Phase 3–6 | Remaining ATLAS components + platform/workflow + platform/human_actors |
| Phase 8+ | `platform/studio_brain/`, `platform/knowledge_repository/`, `platform/genome/` |
| Phase 10+ | `design_critic/` |
| Phase 11–12 | `orion/`, `nexus/infrastructure/adapters/rhino/` |
| Phase 13+ | `lumen/` |
| Future | Split containers into separate processes; Event Bus → message queue |

Each phase adds modules without restructuring existing ones — Open/Closed Principle at the repository level.

---

## 13. References

- [Software Architecture Bible — Ch. 20 Folder Organization](../Software_Architecture_Bible.md)
- [Software Architecture Bible — Ch. 21 Dependency Rules](../Software_Architecture_Bible.md)
- [ADR-0001 Clean Architecture Layers](../../adr/0001-clean-architecture-layers.md)
- [ADR-0012 Execution Engine Adapter Pattern](../../adr/0012-execution-engine-adapter-pattern.md)
- [ADR-0013 Event-Driven Communication](../../adr/0013-event-driven-inter-engine-communication.md)
- [ADR-0014 AI Gateway Isolation](../../adr/0014-ai-gateway-isolation.md)
