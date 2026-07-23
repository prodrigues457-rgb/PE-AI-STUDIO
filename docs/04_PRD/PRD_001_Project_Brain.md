# PRD-001: Project Brain

**Version:** 1.0  
**Status:** Active  
**Bounded Context:** Project Brain  
**Engine:** ATLAS  
**Architecture References:** Bible Ch. 8, ADR-0003, ADR-0017, ADR-0018  
**Supersedes:** PRD_001_Project_Mind.md  

---

## 1. Overview

Project Brain is the **central aggregate** of PE AI Studio. It is the canonical representation of every architectural project. All engines, services, and human actors interact with project truth through Project Brain.

Without Project Brain, project knowledge fragments across CAD files, emails, AI sessions, and spreadsheets. Project Brain ensures a single, structured, traceable understanding of each project.

---

## 2. Goals

| # | Goal |
|---|------|
| G1 | Provide one canonical aggregate per project containing all project intelligence |
| G2 | Enable ingestion and indexing of all project documentation |
| G3 | Capture constraints, decisions, tasks, and meetings with full traceability |
| G4 | Reference — never duplicate — knowledge from other bounded contexts |
| G5 | Support the mandatory workflow pipeline via Workflow State facet |
| G6 | Preserve human authorship on all creative and strategic records |

---

## 3. Actors

| Actor | Interaction |
|-------|-------------|
| **Architect** | Creates Project Brain, records decisions, manages tasks, uploads documents |
| **Client** | Referenced as project client; may declare intent (via PRD-004) |
| **Commercial Team** | Provides budget/schedule data; referenced as Human Actor |
| **AI Assistant** | Extracts knowledge suggestions, never authors decisions |
| **Other engines** | Contribute via domain events and port references |

---

## 4. Mandatory Facets

Project Brain must expose all 15 facets:

1. Client  
2. Project (identity, budget, schedule, event context)  
3. Knowledge (via Knowledge Model reference — PRD-002)  
4. Intent (via Intent Engine reference — PRD-004)  
5. Constraints  
6. Decisions (immutable, append-only)  
7. Tasks  
8. Meetings  
9. Documents  
10. Geometry References (pointers only — ADR-0018)  
11. Brand Information  
12. Workflow State (via PRD-007)  
13. Knowledge Repository References (via PRD-003)  
14. Genome References  
15. Human Actors (via Human Actors context)  
16. Design Language (via PRD-005)  

---

## 5. Functional Requirements

### 5.1 Project Lifecycle

| ID | Requirement |
|----|-------------|
| FR-001 | System shall allow creation of a new Project Brain with project name, client reference, and creating Human Actor |
| FR-002 | System shall assign a unique ProjectBrainId to every project |
| FR-003 | System shall emit `ProjectBrainCreated` domain event on creation |
| FR-004 | System shall register Project Brain reference on Studio Brain upon creation |
| FR-005 | System shall support retrieval of full canonical Project Brain view (`GetProjectBrain`) |

### 5.2 Documents

| ID | Requirement |
|----|-------------|
| FR-010 | System shall accept document ingestion for types: Briefing, Manual, Brandbook, DWG, Image, PDF, Excel, Email, Notes |
| FR-011 | System shall record UploadedBy (Human Actor), IngestedAt, and IngestionStatus for every document |
| FR-012 | System shall store raw content reference and parsed content reference separately |
| FR-013 | System shall emit `DocumentIngested` on successful ingestion |
| FR-014 | System shall trigger Knowledge Model processing after document parsing (PRD-002) |
| FR-015 | System shall support ingestion status: Pending, Parsing, Parsed, Failed, RequiresReview |

### 5.3 Constraints

| ID | Requirement |
|----|-------------|
| FR-020 | System shall support constraint categories: Technical, Budget, Schedule, Brand, Construction, Regulatory |
| FR-021 | Every constraint shall carry SourceReferences linking to originating documents |
| FR-022 | Every constraint shall have Severity: Hard or Soft |
| FR-023 | Constraint waiver shall require a linked human Decision (Constitution rule 3) |
| FR-024 | System shall emit `ConstraintAdded` on creation |

### 5.4 Decisions

| ID | Requirement |
|----|-------------|
| FR-030 | System shall record Decisions as immutable, append-only records |
| FR-031 | Every Decision shall require Human Actor author (AuthorshipGuard — ADR-0015) |
| FR-032 | Every Decision shall include: Question, Rationale, AlternativesConsidered, Outcome, Timestamp |
| FR-033 | Decision corrections shall create a superseding Decision referencing the original |
| FR-034 | System shall emit `DecisionRecorded` on creation |
| FR-035 | AI assistance shall be flagged via AssistedByAI — never as author |

### 5.5 Tasks

| ID | Requirement |
|----|-------------|
| FR-040 | System shall create Tasks derived from Decisions or Constraints |
| FR-041 | Every Task shall have Assignee (Human Actor), Stage, Status, and optional BlockedBy references |
| FR-042 | System shall emit `TaskCreated` on creation |

### 5.6 Meetings

| ID | Requirement |
|----|-------------|
| FR-050 | System shall record Meetings with Date, Participants, Summary, and ActionItems |
| FR-051 | Meetings shall be append-only |
| FR-052 | System shall emit `MeetingRecorded` on creation |

### 5.7 References (External Contexts)

| ID | Requirement |
|----|-------------|
| FR-060 | System shall store GeometryReferences (ExecutionEngine, ArtifactRef, Version, CreatedBy) — never geometry data |
| FR-061 | System shall store KnowledgeRepositoryReferences with EntryType and RelevanceNote |
| FR-062 | System shall store GenomeReferences per domain with PrincipleIds |
| FR-063 | System shall store DesignLanguageProfileRef from Design Language context |
| FR-064 | System shall store KnowledgeScopeRef from Knowledge Model context |
| FR-065 | System shall store IntentCollectionRef from Intent Engine context |

### 5.8 Brand Information

| ID | Requirement |
|----|-------------|
| FR-070 | System shall store BrandProfile: brand name, color palette, typography, tone of voice, spatial guidelines |
| FR-071 | Brand information may reference Knowledge Repository brand entries |

---

## 6. Non-Functional Requirements

| ID | Requirement |
|----|-------------|
| NFR-001 | Project Brain domain layer shall have zero imports from infrastructure, AI, Rhino, graph, or vector libraries |
| NFR-002 | GetProjectBrain shall return a denormalized read model suitable for API consumption |
| NFR-003 | Aggregate shall support lazy loading of facets via references to avoid loading entire project on every query |
| NFR-004 | All write operations shall produce TraceRecords (ADR-0017) |
| NFR-005 | Project Brain shall be persistable via ProjectBrainRepository port |

---

## 7. Domain Events (Published)

- `ProjectBrainCreated`
- `DocumentIngested`
- `MeetingRecorded`
- `ConstraintAdded`
- `DecisionRecorded`
- `TaskCreated`

## 8. Domain Events (Consumed)

- `KnowledgeItemAdded` — update KnowledgeScopeRef
- `IntentDeclared` — update IntentCollectionRef
- `ArchitecturalGoalDerived` — update IntentCollectionRef
- `DesignLanguageApplied` — update DesignLanguageProfileRef
- `ProjectStageAdvanced` / `ProjectStageBlocked` — update WorkflowState
- `CritiquePublished` — append CritiqueReference
- `GeometryReferenceRegistered` — append GeometryReference

---

## 9. Inputs

| Input | Source |
|-------|--------|
| Briefing, Manual, Brandbook, DWG, Images, PDF, Excel, Email, Notes | Human Actor upload |
| Client information | Human Actor or Knowledge Repository |
| Budget, schedule | Commercial Team / Human Actor |
| Constraints | Document extraction (Knowledge Model) or Human Actor |
| Decisions, tasks, meetings | Human Actors |
| References | Other bounded contexts via events |

---

## 10. Outputs

| Output | Consumer |
|--------|----------|
| Canonical Project Brain view | API, all engines, Design Critic |
| Structured knowledge scope reference | Knowledge Model |
| Constraint set | Reasoning, Design Critic, Workflow |
| Decision log | Traceability, Workflow |
| Document index | Knowledge Model, Intent Engine |
| Geometry reference registry | NEXUS, Design Critic, LUMEN |

---

## 11. Acceptance Criteria

| # | Criterion |
|---|-----------|
| AC-001 | A Project Brain can be created with client, project name, and architect actor |
| AC-002 | A PDF briefing can be ingested, parsed, and linked to the Project Brain |
| AC-003 | Constraints extracted from documents appear on Project Brain with source references |
| AC-004 | A human Decision is recorded with author, rationale, and is immutable |
| AC-005 | Attempt to record Decision with AI as author is rejected by AuthorshipGuard |
| AC-006 | GetProjectBrain returns all 15 facets in a single canonical view |
| AC-007 | GeometryReference can be registered without storing geometry in domain |
| AC-008 | Superseding Decision references original; original remains queryable |
| AC-009 | No geometry exists on Project Brain before Workflow Knowledge stage is satisfied |

---

## 12. Dependencies

| Dependency | PRD / ADR |
|------------|-----------|
| Knowledge Model | PRD-002 |
| Intent Engine | PRD-004 |
| Design Language | PRD-005 |
| Workflow | PRD-007 |
| Human Actors | ADR-0015 |
| Studio Brain | Bible Ch. 9 (future PRD) |

---

## 13. Out of Scope

- Geometry creation or storage (PRD-008, ADR-0018)
- Knowledge graph or vector storage (PRD-002)
- Intent decomposition logic (PRD-004)
- Design evaluation (PRD-006)
- Firm-level memory (PRD-003)
- Workflow gate enforcement logic (PRD-007 — consumed, not owned)
- UI/frontend presentation

---

## 14. First Vertical Slice (MVP)

Minimum deliverable for PRD-001:

1. CreateProjectBrain  
2. RegisterHumanActor  
3. IngestDocument (PDF/text)  
4. RecordDecision (human author)  
5. CreateTask  
6. GetProjectBrain (canonical JSON view)
