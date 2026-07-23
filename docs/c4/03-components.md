# C4 Level 3 — Components

## Document Metadata

| Field | Value |
|-------|-------|
| **Version** | 1.0 |
| **Status** | Active |
| **Architecture Version** | 1.0 |
| **Implementation Version** | Sprint 1.4 |
| **Related Sprint** | 1.4 |
| **Related ADRs** | ADR-0003, ADR-0015 |
| **Owner** | Architecture team |
| **Last Reviewed** | 2026-07-22 |

**Parent:** [C4 Index](README.md)  
**Previous:** [Level 2 — Containers](02-containers.md)  
**Next level:** [Level 4 — Code Organization](04-code-organization.md)

---

## 1. Purpose

Level 3 decomposes each container into **components** — logical modules with defined responsibilities. Components map directly to bounded contexts from Domain Driven Design.

This diagram answers: *What are the logical parts inside each container, and how do they interact?*

---

## 2. ATLAS Engine — Components

```mermaid
flowchart TB
    subgraph atlas [ATLAS Engine Container]
        PB["Project Brain<br/>Component"]
        KM["Knowledge Model<br/>Component"]
        IE["Intent Engine<br/>Component"]
        DL["Design Language<br/>Component"]
        RP["Reasoning and Planning<br/>Component"]
    end

    PB -->|"KnowledgeScopeRef"| KM
    DL -->|"interpretations"| IE
    IE -->|"ArchitecturalGoals"| RP
    PB -->|"constraints, decisions"| RP
    KM -->|"KnowledgeItems"| PB
    IE -->|"IntentCollectionRef"| PB
    DL -->|"DesignLanguageProfileRef"| PB
    RP -->|"plan artifacts"| PB
```

### 2.1 Component Catalog — ATLAS

| Component | Bounded Context | PRD | Responsibility |
|-----------|----------------|-----|----------------|
| **Project Brain** | Project Brain | PRD-001 | Central project aggregate: documents, constraints, decisions, tasks, meetings, references |
| **Knowledge Model** | Knowledge Model | PRD-002 | Domain abstraction for structured knowledge; ports for store, query, index |
| **Intent Engine** | Intent Engine | PRD-004 | Human objectives → architectural goals |
| **Design Language** | Design Language | PRD-005 | Style/movement interpretation into dimensional guidance |
| **Reasoning & Planning** | Reasoning & Planning | — | Decision support, plan artifacts, rationale chains |

### 2.2 ATLAS Relationships

| From | To | Relationship | Data / Mechanism |
|------|----|-------------|-----------------|
| Project Brain | Knowledge Model | Uses port | KnowledgeScopeRef → KnowledgeStore, KnowledgeQuery |
| Project Brain | Intent Engine | References | IntentCollectionRef updated via IntentDeclared event |
| Project Brain | Design Language | References | DesignLanguageProfileRef updated via DesignLanguageApplied event |
| Design Language | Intent Engine | Informs | LanguageInterpretations provide context for goal decomposition |
| Intent Engine | Reasoning & Planning | Feeds | Confirmed ArchitecturalGoals consumed for decision support |
| Knowledge Model | Project Brain | Enriches | Extracted KnowledgeItems trigger constraint extraction on Project Brain |
| Reasoning & Planning | Project Brain | Writes | Plan artifacts, suggested decisions (human must author) |

**Why Project Brain is central:** All ATLAS components contribute to or read from Project Brain. No ATLAS component bypasses it.

---

## 3. Platform Services — Components

```mermaid
flowchart TB
    subgraph platform [Platform Services Container]
        SB["Studio Brain<br/>Component"]
        KR["Knowledge Repository<br/>Component"]
        OM["Office Memory<br/>Component"]
        WF["Workflow<br/>Component"]
        HA["Human Actors<br/>Component"]
        subgraph genome [Genome Domains]
            SG[Spatial]
            MG[Material]
            LG[Lighting]
            CG[Composition]
            EG[Experience]
            CoG[Construction]
            BG[Brand]
        end
    end

    SB --> KR
    SB --> genome
    OM -->|"subset of"| KR
    WF -->|"gates"| SB
    HA -->|"authorship"| SB
    KR -->|"RepositoryReferences"| SB
```

### 3.1 Component Catalog — Platform

| Component | Bounded Context | PRD | Responsibility |
|-----------|----------------|-----|----------------|
| **Studio Brain** | Studio Brain | — | Firm-level aggregate: office identity, project index, standards |
| **Knowledge Repository** | Knowledge Repository | PRD-003 | Firm long-term memory: clients, brands, materials, lessons, failures |
| **Office Memory** | Office Memory (within KR) | PRD-003 | Cross-project compounding capability |
| **Workflow** | Workflow Orchestration | PRD-007 | Pipeline stage enforcement via WorkflowGatekeeper |
| **Human Actors** | Human Actors & Authorship | ADR-0015 | People modeling, AuthorshipGuard |
| **Spatial Genome** | Spatial Genome | — | Spatial design principles |
| **Material Genome** | Material Genome | — | Materiality principles |
| **Lighting Genome** | Lighting Genome | — | Lighting principles |
| **Composition Genome** | Composition Genome | — | Composition principles |
| **Experience Genome** | Experience Genome | — | Experience principles |
| **Construction Genome** | Construction Genome | — | Construction principles |
| **Brand Genome** | Brand Genome | — | Brand-spatial principles |

### 3.2 Platform Relationships

| From | To | Relationship | Why |
|------|----|-------------|-----|
| Studio Brain | Knowledge Repository | Owns | Repository is a facet of firm-level intelligence |
| Office Memory | Knowledge Repository | Capability within | Cross-project learning is one repository function |
| Studio Brain | Genome Domains | Owns | Genome principles belong to the office, not a project |
| Workflow | Studio Brain | Reads policies | Office-specific workflow configurations |
| Workflow | Project Brain (ATLAS) | Gates transitions | Validates prerequisites on Project Brain facets |
| Human Actors | All write operations | Guards authorship | AuthorshipGuard rejects AI as author |
| Knowledge Repository | Project Brain | Referenced by | RepositoryReferences — no data duplication |
| Genome Domains | Project Brain | Referenced by | GenomeReferences — applicable principles per project |
| Studio Brain | Project Brain | Indexes | Active and completed project references |

---

## 4. Design Critic Engine — Components

```mermaid
flowchart TB
    subgraph critic [Design Critic Engine Container]
        CE["Critique Evaluator<br/>Component"]
        CR["Critique Repository<br/>Component"]
        DM["Dimension Registry<br/>Component"]
    end

    CE --> CR
    DM --> CE
```

### 4.1 Component Catalog — Design Critic

| Component | Responsibility |
|-----------|---------------|
| **Critique Evaluator** | Orchestrates evaluation across dimensions; calls CritiqueEvaluator port |
| **Critique Repository** | Persists Critique and EvaluationFinding entities |
| **Dimension Registry** | Configures applicable evaluation dimensions per project type |

### 4.2 Design Critic Relationships

| From | To | Relationship | Why |
|------|----|-------------|-----|
| Critique Evaluator | Project Brain (ATLAS) | Reads | Constraints, intent, knowledge for evaluation context |
| Critique Evaluator | Knowledge Repository | Reads | Manuals, best practices, past failures |
| Critique Evaluator | NEXUS (optional) | Reads metadata | Geometry artifact metadata via adapter — not geometry |
| Critique Evaluator | AI Gateway | Uses | AI-assisted scoring via infrastructure port |
| Critique Evaluator | Event Bus | Publishes | CritiquePublished → Project Brain appends CritiqueReference |
| Dimension Registry | Critique Evaluator | Configures | Exhibition projects get ManualCompliance; hospitality gets Accessibility |

**Constraint:** Design Critic has **read-only** access to all other components. It never writes to Project Brain directly — only via events.

---

## 5. ORION Engine — Components

```mermaid
flowchart TB
    subgraph orion [ORION Engine Container]
        PS["Parametric Strategy<br/>Component"]
        PA["Parametric Adapter<br/>Component"]
        OR["Optimization Runner<br/>Component"]
    end

    PS --> PA
    PS --> OR
    OR --> PA
```

### 5.1 Component Catalog — ORION

| Component | Responsibility |
|-----------|---------------|
| **Parametric Strategy** | Domain logic for parametric definitions, input mapping, output handling |
| **Parametric Adapter** | Implements ParametricExecutionPort; wraps Grasshopper Adapter |
| **Optimization Runner** | Runs optimization loops against criteria from Project Brain |

### 5.2 ORION Relationships

| From | To | Relationship | Why |
|------|----|-------------|-----|
| Parametric Strategy | Project Brain | Reads | Constraints, intent goals as optimization criteria |
| Parametric Strategy | Workflow | Checks stage | Must be at Parametric Strategy stage |
| Parametric Adapter | Rhino Process | Executes | Grasshopper definitions run inside Rhino |
| Optimization Runner | Parametric Adapter | Drives | Iterative execution with varied parameters |
| Parametric Strategy | Event Bus | Publishes | ParametricExecutionCompleted → NEXUS may proceed |
| Parametric Strategy | NEXUS | Feeds outputs | Parametric output references become geometry inputs |

---

## 6. NEXUS Engine — Components

```mermaid
flowchart TB
    subgraph nexus [NEXUS Engine Container]
        GE["Geometry Execution<br/>Component"]
        AR["Adapter Registry<br/>Component"]
        RA["Rhino Adapter<br/>Component"]
        FA["Future Adapters<br/>Component"]
    end

    GE --> AR
    AR --> RA
    AR --> FA
```

### 6.1 Component Catalog — NEXUS

| Component | Responsibility |
|-----------|---------------|
| **Geometry Execution** | Orchestrates geometry operations; maps domain commands to adapter calls |
| **Adapter Registry** | Maps engine IDs (rhino, revit, blender…) to adapter implementations |
| **Rhino Adapter** | GeometryExecutionPort implementation via RhinoCommon |
| **Future Adapters** | Stub implementations for Revit, Blender, Unreal, Houdini, WebViewer, Cloud |

### 6.2 NEXUS Relationships

| From | To | Relationship | Why |
|------|----|-------------|-----|
| Geometry Execution | Workflow | Checks stage | Must be at Geometry stage |
| Geometry Execution | ORION | Reads outputs | Parametric strategy results as geometry input |
| Geometry Execution | Adapter Registry | Resolves | Selects adapter by engine ID |
| Rhino Adapter | Rhino Process | Executes | Creates/modifies geometry, layers, blocks, materials |
| Geometry Execution | Event Bus | Publishes | GeometryReferenceRegistered → Project Brain |
| Geometry Execution | LUMEN | Feeds | Geometry references for visualization |
| Future Adapters | External engines | Executes | Same port contract, different engine (ADR-0012) |

---

## 7. LUMEN Engine — Components

```mermaid
flowchart TB
    subgraph lumen [LUMEN Engine Container]
        VS["Visualization Service<br/>Component"]
        PS["Presentation Service<br/>Component"]
        RA["Render Adapter<br/>Component"]
    end

    VS --> RA
    PS --> VS
```

### 7.1 Component Catalog — LUMEN

| Component | Responsibility |
|-----------|---------------|
| **Visualization Service** | Manages render jobs, image generation requests |
| **Presentation Service** | Assembles presentation packages, storytelling sequences |
| **Render Adapter** | Interfaces with rendering engine (Rhino render, future Unreal/cloud) |

### 7.2 LUMEN Relationships

| From | To | Relationship | Why |
|------|----|-------------|-----|
| Visualization Service | NEXUS | Reads references | GeometryReferences — not geometry itself |
| Visualization Service | Project Brain | Reads | Brand information, constraints for render settings |
| Visualization Service | Workflow | Checks stage | Must be at Presentation stage |
| Render Adapter | Rhino Process / Cloud | Executes | Actual rendering computation |
| Presentation Service | Visualization Service | Consumes | Rendered images for presentation assembly |
| Presentation Service | Event Bus | Publishes | PresentationGenerated |

---

## 8. AI Gateway — Components

```mermaid
flowchart TB
    subgraph aigw [AI Gateway Container]
        LLM["LLM Client<br/>Component"]
        EMB["Embedding Client<br/>Component"]
        PM["Prompt Manager<br/>Component"]
        RL["Rate Limiter<br/>Component"]
    end

    PM --> LLM
    PM --> EMB
    RL --> LLM
    RL --> EMB
```

### 8.1 Component Catalog — AI Gateway

| Component | Responsibility |
|-----------|---------------|
| **LLM Client** | Sends prompts, receives completions (OpenAI initial) |
| **Embedding Client** | Generates vector embeddings |
| **Prompt Manager** | Loads, renders, versions prompt templates |
| **Rate Limiter** | Prevents runaway API costs; enforces usage limits |

### 8.2 AI Gateway Relationships

| From | To | Relationship | Why |
|------|----|-------------|-----|
| ATLAS infrastructure | LLM Client | Calls | KnowledgeExtractor, IntentDecomposer implementations |
| ATLAS infrastructure | Embedding Client | Calls | VectorKnowledgeIndex indexing |
| Design Critic infrastructure | LLM Client | Calls | CritiqueEvaluator scoring |
| Prompt Manager | LLM/Embedding Client | Provides | Rendered prompts from template files |
| Rate Limiter | LLM/Embedding Client | Guards | Cost control on every call |
| LLM Client | OpenAI API | HTTPS | External provider (swappable) |

**Constraint:** No component in AI Gateway contains business logic. It is pure infrastructure.

---

## 9. API Application — Components

```mermaid
flowchart TB
    subgraph api [API Application Container]
        R["Routers<br/>Component"]
        DTO["DTOs<br/>Component"]
        DI["DI Composition Root<br/>Component"]
        AUTH["Auth Middleware<br/>Component"]
    end

    AUTH --> R
    R --> DTO
    DI --> R
```

### 9.1 Component Catalog — API

| Component | Responsibility |
|-----------|---------------|
| **Routers** | FastAPI route definitions per bounded context |
| **DTOs** | Request/response data transfer objects |
| **DI Composition Root** | Wires dependencies: ports → implementations |
| **Auth Middleware** | Authentication, role-based authorization |

### 9.2 API Relationships

| From | To | Relationship | Why |
|------|----|-------------|-----|
| Routers | Engine use cases | Dispatches | HTTP → application layer commands/queries |
| DTOs | Domain entities | Maps | External representation ≠ domain model |
| DI Composition Root | All infrastructure | Wires | Single place where ports meet implementations |
| Auth Middleware | Human Actors | Validates | Role-based access before request reaches engines |

---

## 10. Cross-Container Component Interaction Map

```mermaid
flowchart LR
    API[API Routers]
    PB[Project Brain]
    KM[Knowledge Model]
    IE[Intent Engine]
    DL[Design Language]
    WF[Workflow]
    DC[Critique Evaluator]
    KR[Knowledge Repository]
    OR[Parametric Strategy]
    NX[Geometry Execution]
    LM[Visualization Service]
    AI[AI Gateway]

    API --> PB
    API --> DC
    API --> WF

    PB --> KM
    DL --> IE
    IE --> PB
    WF --> PB

    DC --> PB
    DC --> KR
    DC --> AI

    KM --> AI
    IE --> AI

    OR --> NX
    NX --> LM
    WF --> OR
    WF --> NX
    WF --> LM
```

---

## 11. Event Flow Between Components

Key event chains that define component interaction:

### Chain 1: Document Ingestion
```
API Router → Project Brain (IngestDocument)
  → Event: DocumentIngested
  → Knowledge Model (ExtractKnowledge)
  → Event: KnowledgeItemAdded
  → Knowledge Graph Store + Vector DB (async index)
  → Project Brain (ExtractConstraints)
  → Workflow (check Understanding guard)
```

### Chain 2: Intent Declaration
```
API Router → Intent Engine (DeclareIntent)
  → Event: IntentDeclared
  → Intent Engine (DeriveGoals, uses Design Language context)
  → Event: ArchitecturalGoalDerived
  → Project Brain (update IntentCollectionRef)
  → Workflow (check Planning guard)
```

### Chain 3: Geometry Execution
```
Workflow (approve Geometry stage)
  → ORION Parametric Strategy (execute via Grasshopper Adapter)
  → Event: ParametricExecutionCompleted
  → NEXUS Geometry Execution (create via Rhino Adapter)
  → Event: GeometryReferenceRegistered
  → Project Brain (append GeometryReference)
  → LUMEN Visualization Service (render)
```

### Chain 4: Design Evaluation
```
API Router → Design Critic Critique Evaluator
  → Reads: Project Brain, Knowledge Repository
  → AI Gateway (assisted scoring)
  → Event: CritiquePublished
  → Project Brain (append CritiqueReference)
```

### Chain 5: Project Completion
```
Workflow (CompleteProject)
  → Event: ProjectCompleted
  → Knowledge Repository / Office Memory (extract lessons)
  → Genome Domains (extract principles)
  → Studio Brain (archive project reference)
```

---

## 12. Component Layer Structure

Every component follows Clean Architecture layers internally:

| Layer | Contains | Example (Project Brain) |
|-------|----------|------------------------|
| **domain/** | Entities, value objects, ports, events | ProjectBrain, Decision, ProjectBrainRepository |
| **application/** | Use cases | CreateProjectBrain, RecordDecision |
| **infrastructure/** | Repositories, parsers, adapters | SqliteProjectBrainRepository, PdfParser |
| **api/** | Routers, DTOs (if exposed directly) | project_brain_router |

Components communicate across container boundaries via **events** and **query ports** — never via direct domain imports.
