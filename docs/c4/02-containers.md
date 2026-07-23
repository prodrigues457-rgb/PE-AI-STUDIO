# C4 Level 2 — Containers

## Document Metadata

| Field | Value |
|-------|-------|
| **Version** | 1.0 |
| **Status** | Active |
| **Architecture Version** | 1.0 |
| **Implementation Version** | Sprint 1.4 |
| **Related Sprint** | 1.4 |
| **Related ADRs** | ADR-0013, ADR-0016 |
| **Owner** | Architecture team |
| **Last Reviewed** | 2026-07-22 |

**Parent:** [C4 Index](README.md)  
**Previous:** [Level 1 — System Context](01-system-context.md)  
**Next level:** [Level 3 — Components](03-components.md)

---

## 1. Purpose

Level 2 decomposes PE AI Studio into **containers** — deployable, runnable units that execute code and/or store data. Each container has a technology choice, a responsibility, and defined relationships with other containers.

This diagram answers: *What are the major building blocks of PE AI Studio, and how do they communicate?*

---

## 2. Container Diagram

```mermaid
flowchart TB
    subgraph users [Users]
        Architect[Architect]
    end

    subgraph peai [PE AI Studio]
        API["API Application<br/>FastAPI, Python 3.12"]
        EventBus["Event Bus<br/>In-process, future message queue"]

        subgraph engines [Cognitive and Execution Engines]
            ATLAS["ATLAS Engine<br/>Python 3.12"]
            DesignCritic["Design Critic Engine<br/>Python 3.12"]
            ORION["ORION Engine<br/>Python 3.12"]
            NEXUS["NEXUS Engine<br/>Python 3.12"]
            LUMEN["LUMEN Engine<br/>Python 3.12"]
        end

        subgraph platform [Platform Services]
            PlatformSvc["Platform Services<br/>Workflow, Human Actors,<br/>Studio Brain, Genome"]
        end

        AIGateway["AI Gateway<br/>Python 3.12"]

        subgraph data [Data Stores]
            RelDB["Relational Database<br/>SQLite dev, PostgreSQL prod"]
            KnowledgeGraph["Knowledge Graph Store<br/>In-memory dev, TBD prod"]
            VectorDB["Vector Database<br/>Chroma dev, pgvector prod"]
            FileStore["File Storage<br/>Local dev, cloud prod"]
        end
    end

    subgraph external [External Systems]
        OpenAI[OpenAI API]
        RhinoProc["Rhino Process<br/>RhinoCommon + Grasshopper"]
    end

    Architect -->|"HTTPS/JSON"| API

    API --> ATLAS
    API --> DesignCritic
    API --> ORION
    API --> NEXUS
    API --> LUMEN
    API --> PlatformSvc

    ATLAS --> EventBus
    DesignCritic --> EventBus
    ORION --> EventBus
    NEXUS --> EventBus
    LUMEN --> EventBus
    PlatformSvc --> EventBus

    ATLAS --> RelDB
    ATLAS --> KnowledgeGraph
    ATLAS --> VectorDB
    ATLAS --> FileStore
    PlatformSvc --> RelDB

    ATLAS --> AIGateway
    DesignCritic --> AIGateway
    ORION --> AIGateway

    AIGateway -->|"HTTPS"| OpenAI

    ORION -->|"JSON messages"| RhinoProc
    NEXUS -->|"JSON messages"| RhinoProc
    LUMEN -->|"JSON messages"| RhinoProc
```

---

## 3. Container Catalog

| # | Container | Technology | Responsibility |
|---|-----------|-----------|----------------|
| C1 | **API Application** | FastAPI, Python 3.12 | HTTP entry point, request routing, DTO mapping, dependency injection composition root |
| C2 | **ATLAS Engine** | Python 3.12 | Project Brain, Knowledge Model, Intent Engine, Design Language, Reasoning & Planning |
| C3 | **Design Critic Engine** | Python 3.12 | Advisory evaluation of architectural proposals |
| C4 | **ORION Engine** | Python 3.12 | Parametric reasoning, Grasshopper adapter orchestration |
| C5 | **NEXUS Engine** | Python 3.12 | Geometry execution adapter registry and orchestration |
| C6 | **LUMEN Engine** | Python 3.12 | Visualization, rendering, presentation production |
| C7 | **Platform Services** | Python 3.12 | Workflow, Human Actors, Studio Brain, Knowledge Repository, Genome domains |
| C8 | **AI Gateway** | Python 3.12 | LLM calls, embeddings, prompt management, rate limiting |
| C9 | **Event Bus** | In-process (Phase 1) | Domain event dispatch between containers |
| C10 | **Relational Database** | SQLite / PostgreSQL | Project Brain, Studio Brain, decisions, tasks, meetings, actors |
| C11 | **Knowledge Graph Store** | In-memory / TBD | Structural knowledge relationships |
| C12 | **Vector Database** | Chroma / pgvector | Semantic knowledge embeddings |
| C13 | **File Storage** | Local / cloud | Raw uploaded documents |
| C14 | **Rhino Process** | Rhino 8, RhinoCommon, Grasshopper | External geometry and parametric execution |

---

## 4. Relationship Catalog

### C1 ↔ Users: API Application

| Field | Value |
|-------|-------|
| **From** | Architect (and future: Client, Commercial Team) |
| **To** | API Application |
| **Protocol** | HTTPS / JSON |
| **Purpose** | All user-facing operations: create projects, upload documents, record decisions, trigger evaluations |
| **Why** | Single entry point enforces authentication, authorization, and request validation before reaching engines |

---

### C1 → C2: API → ATLAS

| Field | Value |
|-------|-------|
| **Protocol** | In-process function calls (DI) |
| **Purpose** | Route project intelligence operations to ATLAS use cases |
| **Data** | Commands (CreateProjectBrain, IngestDocument, RecordDecision) and queries (GetProjectBrain) |
| **Why** | ATLAS owns the central aggregate and all knowledge/reasoning bounded contexts |

---

### C1 → C3: API → Design Critic

| Field | Value |
|-------|-------|
| **Protocol** | In-process function calls (DI) |
| **Purpose** | Trigger evaluation requests |
| **Data** | EvaluateProposal command with ProjectBrainId and TargetRef |
| **Why** | Design Critic is an independent engine — accessed directly for evaluation, not through ATLAS |

---

### C1 → C4/C5/C6: API → ORION / NEXUS / LUMEN

| Field | Value |
|-------|-------|
| **Protocol** | In-process function calls (DI) |
| **Purpose** | Trigger execution operations (parametric, geometry, visualization) |
| **Constraint** | Workflow gate must approve stage before execution proceeds |
| **Why** | Execution engines are downstream of knowledge and planning |

---

### C1 → C7: API → Platform Services

| Field | Value |
|-------|-------|
| **Protocol** | In-process function calls (DI) |
| **Purpose** | Workflow transitions, actor registration, Studio Brain operations |
| **Why** | Platform services are cross-cutting — accessed by API and all engines |

---

### C2 ↔ C9: ATLAS ↔ Event Bus

| Field | Value |
|-------|-------|
| **Direction** | Bidirectional (publish and subscribe) |
| **Publishes** | ProjectBrainCreated, DocumentIngested, KnowledgeItemAdded, IntentDeclared, DecisionRecorded |
| **Subscribes** | DesignLanguageApplied, ProjectStageAdvanced, CritiquePublished, GeometryReferenceRegistered |
| **Why** | ATLAS is the central hub — most events originate or terminate here (ADR-0013) |

---

### C3 ↔ C9: Design Critic ↔ Event Bus

| Field | Value |
|-------|-------|
| **Publishes** | CritiquePublished |
| **Subscribes** | None required (evaluations are on-demand) |
| **Reads via** | Query ports to ATLAS (Project Brain) and Platform (Knowledge Repository) |
| **Why** | Design Critic emits results via events; reads are query-only (ADR-0009) |

---

### C4 ↔ C9: ORION ↔ Event Bus

| Field | Value |
|-------|-------|
| **Publishes** | ParametricExecutionStarted, ParametricExecutionCompleted, ParametricExecutionFailed |
| **Subscribes** | ProjectStageAdvanced (enable parametric stage) |
| **Why** | ORION announces execution results; workflow gates control when it may run |

---

### C5 ↔ C9: NEXUS ↔ Event Bus

| Field | Value |
|-------|-------|
| **Publishes** | GeometryReferenceRegistered, GeometryExecutionStarted/Completed/Failed |
| **Subscribes** | ProjectStageAdvanced, ParametricExecutionCompleted |
| **Why** | NEXUS registers geometry references on Project Brain via events; triggered after parametric strategy |

---

### C6 ↔ C9: LUMEN ↔ Event Bus

| Field | Value |
|-------|-------|
| **Publishes** | VisualizationCompleted, PresentationGenerated |
| **Subscribes** | GeometryReferenceRegistered (trigger rendering) |
| **Why** | LUMEN consumes geometry references for visualization — never owns geometry |

---

### C7 ↔ C9: Platform ↔ Event Bus

| Field | Value |
|-------|-------|
| **Publishes** | ProjectStageAdvanced, ProjectStageBlocked, ProjectCompleted |
| **Subscribes** | ProjectBrainCreated, DecisionRecorded, DocumentIngested, GeometryReferenceRegistered |
| **Why** | Workflow orchestration reacts to project state changes to enforce pipeline gates (ADR-0016) |

---

### C2 → C10: ATLAS → Relational Database

| Field | Value |
|-------|-------|
| **Purpose** | Persist Project Brain aggregate, documents, decisions, tasks, meetings |
| **Via** | ProjectBrainRepository (port → infrastructure) |
| **Why** | Structured project data with ACID guarantees |

---

### C2 → C11: ATLAS → Knowledge Graph Store

| Field | Value |
|-------|-------|
| **Purpose** | Persist structural knowledge relationships |
| **Via** | KnowledgeStore port → GraphKnowledgeStore infrastructure |
| **Why** | Graph topology for constraint conflicts, derivation chains (ADR-0006) |

---

### C2 → C12: ATLAS → Vector Database

| Field | Value |
|-------|-------|
| **Purpose** | Persist semantic embeddings for similarity search |
| **Via** | KnowledgeIndexer port → VectorKnowledgeIndex infrastructure |
| **Pattern** | Async write after KnowledgeItemAdded event |
| **Why** | Semantic discovery of related concepts (ADR-0006) |

---

### C2 → C13: ATLAS → File Storage

| Field | Value |
|-------|-------|
| **Purpose** | Store raw uploaded documents |
| **Via** | Document storage adapter in infrastructure |
| **Why** | Project Brain stores references — raw files in dedicated storage |

---

### C7 → C10: Platform → Relational Database

| Field | Value |
|-------|-------|
| **Purpose** | Persist Studio Brain, Human Actors, Knowledge Repository, Workflow state, Genome principles |
| **Why** | Firm-scoped data with relational integrity |

---

### C2/C3/C4 → C8: Engines → AI Gateway

| Field | Value |
|-------|-------|
| **Purpose** | LLM completions and embeddings for extraction, decomposition, interpretation, evaluation |
| **Via** | Domain ports implemented in infrastructure calling AI Gateway |
| **Constraint** | No engine domain layer calls AI Gateway directly (ADR-0014) |
| **Why** | Centralized AI access with rate limiting, logging, cost tracking |

---

### C8 → OpenAI: AI Gateway → OpenAI API

| Field | Value |
|-------|-------|
| **Protocol** | HTTPS |
| **Purpose** | External AI provider |
| **Why** | Swappable — AI Gateway port allows future providers without engine changes |

---

### C4/C5/C6 → C14: Execution Engines → Rhino Process

| Field | Value |
|-------|-------|
| **Protocol** | JSON messages (inter-process) |
| **Purpose** | Parametric and geometry execution |
| **Via** | Grasshopper Adapter (ORION), Rhino Adapter (NEXUS) |
| **Returns** | Artifact metadata and references — never raw geometry to Python domain |
| **Why** | Rhino is an external execution engine isolated from domain (ADR-0012, ADR-0018) |

---

## 5. Deployment View (Phase 1)

Phase 1 deploys all Python containers as a **single process** (modular monolith):

```
┌─────────────────────────────────────────────────┐
│  Python Process (PE AI Studio)                  │
│  ┌─────────┐  ┌────────┐  ┌──────────────────┐  │
│  │   API   │→ │ Engines │→ │   AI Gateway    │  │
│  └─────────┘  └────────┘  └──────────────────┘  │
│       ↓            ↓                             │
│  ┌─────────┐  ┌──────────┐                      │
│  │Event Bus│  │Platform  │                      │
│  └─────────┘  └──────────┘                      │
│       ↓                                          │
│  ┌────────┐ ┌───────┐ ┌────────┐ ┌───────────┐  │
│  │ SQLite │ │ Graph │ │ Vector │ │File Store │  │
│  └────────┘ └───────┘ └────────┘ └───────────┘  │
└─────────────────────────────────────────────────┘
         ↕ JSON                    ↕ HTTPS
┌─────────────────┐         ┌──────────────┐
│  Rhino Process  │         │  OpenAI API  │
└─────────────────┘         └──────────────┘
```

Future phases may split engines into separate processes connected by message queue (Event Bus evolution).

---

## 6. Communication Patterns Summary

| Pattern | Used between | Why |
|---------|-------------|-----|
| **Synchronous calls (DI)** | API → Engines | Request/response operations (commands, queries) |
| **Domain events (async)** | Engine ↔ Engine | Loose coupling, audit trail, stage reactions |
| **Port/adapter** | Engine → Data stores | Vendor independence, testability |
| **Port/adapter** | Engine → AI Gateway | Provider independence |
| **Inter-process messages** | Engine → Rhino Process | Execution engine isolation |
| **HTTPS** | AI Gateway → OpenAI | External API access |

---

## 7. Constraints on Container Interactions

1. **No container imports another container's domain layer directly** — only events and query ports.
2. **No engine stores canonical project state** except ATLAS (Project Brain) and Platform (Studio Brain).
3. **Rhino Process is always external** — never embedded in Python domain.
4. **AI Gateway is infrastructure** — never called from domain layer.
5. **Workflow gates apply to all execution containers** — ORION, NEXUS, LUMEN check stage before acting.
