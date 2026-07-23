# C4 Level 1 — System Context

## Document Metadata

| Field | Value |
|-------|-------|
| **Version** | 1.0 |
| **Status** | Active |
| **Architecture Version** | 1.0 |
| **Implementation Version** | Sprint 1.4 |
| **Related Sprint** | 1.4 |
| **Related ADRs** | ADR-0012, ADR-0014 |
| **Owner** | Architecture team |
| **Last Reviewed** | 2026-07-22 |

**Parent:** [C4 Index](README.md)  
**Next level:** [Level 2 — Containers](02-containers.md)

---

## 1. Purpose

Level 1 shows PE AI Studio as a single system in its environment: who uses it, what external systems it integrates with, and why those integrations exist.

This diagram answers: *What is PE AI Studio, and who/what does it interact with at the highest level?*

---

## 2. System Context Diagram

```mermaid
flowchart TB
    subgraph people [People]
        Architect[Architect]
        Client[Client]
        CommercialTeam[Commercial Team]
        Supplier[Supplier / Builder]
    end

    PEAIStudio["PE AI Studio<br/>Architectural Intelligence Platform"]

    subgraph external [External Systems]
        OpenAI[OpenAI API]
        Rhino[Rhino 8]
        Grasshopper[Grasshopper]
        FutureEngines[Future Execution Engines<br/>Revit, Blender, Unreal, Houdini]
        FileStorage[Document Storage]
    end

    Architect -->|"Creates projects, records decisions,<br/>declares intent, reviews AI suggestions"| PEAIStudio
    Client -->|"Provides briefings, objectives,<br/>brand requirements"| PEAIStudio
    CommercialTeam -->|"Provides budget, schedule,<br/>business constraints"| PEAIStudio
    Supplier -->|"Provides material and<br/>construction information"| PEAIStudio

    PEAIStudio -->|"LLM completions,<br/>embeddings"| OpenAI
    PEAIStudio -->|"Geometry execution,<br/>layer/block management"| Rhino
    PEAIStudio -->|"Parametric execution,<br/>optimization"| Grasshopper
    PEAIStudio -->|"Future geometry and<br/>visualization execution"| FutureEngines
    PEAIStudio -->|"Stores and retrieves<br/>project documents"| FileStorage

    Grasshopper -.->|"Runs inside"| Rhino
```

---

## 3. Central System

### PE AI Studio

| Attribute | Description |
|-----------|-------------|
| **Type** | Architectural Intelligence Platform |
| **Purpose** | Understand architectural projects before generating geometry; assist reasoning while preserving human authorship |
| **Not** | A Rhino plugin, rendering tool, GPT wrapper, or prompt generator |
| **Owns** | Project intelligence, office memory, design reasoning, workflow enforcement |
| **Does not own** | Geometry files, CAD models, or AI models |

---

## 4. People

| Person | Role | Relationship to PE AI Studio |
|--------|------|------------------------------|
| **Architect** | Primary user and author of all design decisions | Creates and manages Project Brain; ingests documents; declares intent; records decisions; triggers evaluations and execution; always remains the author |
| **Client** | Commissioning party | Provides briefings, brand requirements, and objectives; may declare intent with architect facilitation |
| **Commercial Team** | Business operations | Provides budget, schedule, and commercial constraints; read-only access to business facets |
| **Supplier / Builder** | Construction and material reality | Provides material specifications and construction feedback; read-only access to relevant constraints |

**Relationship principle:** All people are modeled as Human Actors inside the system. The system never replaces the architect as author (Constitution rules 2 and 5).

---

## 5. External Systems

| External System | Relationship | Direction | Why |
|----------------|-------------|-----------|-----|
| **OpenAI API** | AI provider | PE AI Studio → OpenAI | Document understanding, knowledge extraction, intent decomposition, design language interpretation, critique evaluation. Accessed exclusively via AI Gateway — never from domain logic (ADR-0014) |
| **Rhino 8** | Geometry execution engine | PE AI Studio → Rhino | Creates and manipulates geometry, layers, blocks, materials, annotations. Rhino is an execution engine — not the source of project truth (Constitution rule 4, ADR-0012) |
| **Grasshopper** | Parametric execution engine | PE AI Studio → Grasshopper | Executes parametric definitions, optimization loops. Runs inside Rhino. Outputs feed geometry execution (ADR-0012) |
| **Future Execution Engines** | Planned geometry/visualization engines | PE AI Studio → Engines | Revit, Blender, Unreal, Houdini, Web Viewer, Cloud Services. Same adapter pattern as Rhino — domain unchanged (ADR-0012) |
| **Document Storage** | File persistence | Bidirectional | Stores raw uploaded documents (PDFs, DWGs, images, emails). PE AI Studio stores references and parsed content — not necessarily the raw files in domain |

---

## 6. Relationship Catalog

### R1: Architect → PE AI Studio

| Field | Value |
|-------|-------|
| **Description** | Primary interaction — project creation, knowledge management, decision recording |
| **Data exchanged** | Project Brain operations, document uploads, intent declarations, decisions, task management |
| **Protocol** | HTTPS / API (future UI) |
| **Constraint** | Architect is always the author; AI assists only |

### R2: Client → PE AI Studio

| Field | Value |
|-------|-------|
| **Description** | Provides project requirements and objectives |
| **Data exchanged** | Briefings, brand guidelines, stated objectives (Intent) |
| **Constraint** | Client objectives enter via Intent Engine — not directly as geometry |

### R3: Commercial Team → PE AI Studio

| Field | Value |
|-------|-------|
| **Description** | Provides business constraints |
| **Data exchanged** | Budget, schedule, commercial constraints |
| **Access** | Business facets of Project Brain |

### R4: Supplier / Builder → PE AI Studio

| Field | Value |
|-------|-------|
| **Description** | Provides construction and material reality |
| **Data exchanged** | Material specs, construction feedback, supplier catalog entries |
| **Access** | Read-only on relevant constraints; entries in Knowledge Repository |

### R5: PE AI Studio → OpenAI API

| Field | Value |
|-------|-------|
| **Description** | AI-assisted understanding and evaluation |
| **Data exchanged** | Prompts (document content, context), completions, embeddings |
| **Constraint** | All calls via AI Gateway; AI outputs enter domain as suggestions with confidence scores |
| **Not exchanged** | Business rules, domain entities, geometry data |

### R6: PE AI Studio → Rhino 8

| Field | Value |
|-------|-------|
| **Description** | Geometry execution |
| **Data exchanged** | Parametric strategy inputs → geometry artifact metadata (not domain geometry) |
| **Constraint** | Only after Workflow Geometry stage approval; returns GeometryReferences |
| **Protocol** | Structured messages (JSON) via Rhino Adapter process |

### R7: PE AI Studio → Grasshopper

| Field | Value |
|-------|-------|
| **Description** | Parametric execution |
| **Data exchanged** | Parametric definitions + parameters → output references |
| **Constraint** | Only after Workflow Parametric Strategy stage approval |
| **Protocol** | Via Grasshopper Adapter inside Rhino process |

### R8: PE AI Studio → Future Execution Engines

| Field | Value |
|-------|-------|
| **Description** | Future geometry and visualization execution |
| **Data exchanged** | Same adapter port contract as Rhino |
| **Constraint** | Added via ADR + adapter registration — zero domain changes |

### R9: PE AI Studio ↔ Document Storage

| Field | Value |
|-------|-------|
| **Description** | Raw document persistence |
| **Data exchanged** | Uploaded files (PDF, DWG, images) ↔ storage references |
| **Constraint** | Project Brain stores references — not file content in domain |

---

## 7. Key System Boundaries

What is **inside** PE AI Studio:
- Project Brain, Studio Brain, all cognitive engines
- Knowledge Model, Intent, Design Language, Design Critic
- Workflow enforcement, Human Actors, traceability
- AI Gateway (infrastructure)

What is **outside** PE AI Studio:
- Rhino, Grasshopper, future CAD/3D engines
- OpenAI (and future AI providers)
- Raw file storage
- Human judgment (the architect decides — the system advises)

---

## 8. Workflow Context

At the system level, the mandatory pipeline governs all interactions:

```
Client requirements → PE AI Studio (Knowledge → Understanding → Planning → Architecture)
  → Parametric execution (Grasshopper) → Geometry execution (Rhino) → Documentation → Presentation
```

External systems are only invoked at the appropriate workflow stage. PE AI Studio never calls Rhino before project knowledge is established.
