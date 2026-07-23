# PRD-003: Knowledge Repository

**Version:** 1.0  
**Status:** Active  
**Bounded Context:** Knowledge Repository  
**Engine / Layer:** Platform (owned by Studio Brain)  
**Architecture References:** Bible Ch. 11, ADR-0011, ADR-0004  

---

## 1. Overview

The Knowledge Repository is the **firm's long-term memory**. It persists across projects and stores clients, brands, materials, suppliers, lessons learned, failures, best practices, and cross-project references.

Office Memory — the cross-project compounding capability — lives **inside** the Knowledge Repository, not as a separate top-level module.

---

## 2. Goals

| # | Goal |
|---|------|
| G1 | Persist firm-level knowledge that transcends individual projects |
| G2 | Enable cross-project learning through Office Memory capability |
| G3 | Provide queryable access to clients, brands, materials, suppliers, and construction systems |
| G4 | Record failures as first-class entries to promote organizational learning |
| G5 | Allow Project Brain to reference firm knowledge without duplication |
| G6 | Compound knowledge over time — nothing is forgotten |

---

## 3. Actors

| Actor | Interaction |
|-------|-------------|
| **Architect** | Creates lessons learned, best practices; reviews failure records |
| **Studio Brain** | Owns Knowledge Repository aggregate |
| **Project Brain** | References repository entries via RepositoryReferences |
| **Design Critic** | Reads manuals, best practices, past failures for evaluation |
| **Genome domains** | May reference repository entries during principle learning |
| **AI Assistant** | Suggests categorization and cross-references — never authors entries |

---

## 4. Entry Categories

| Category | Description |
|----------|-------------|
| Projects | Active and completed project references |
| Clients | Client profiles and relationship history |
| Brands | Brand guidelines and spatial brand rules |
| Fairs & Events | Exhibition venues, regulations, recurring events |
| Materials | Material catalog with performance data |
| Construction Systems | Proven construction methods and details |
| Suppliers | Supplier profiles, capabilities, reliability |
| Lessons Learned | Post-project insights |
| Failures | Documented mistakes and causes |
| Best Practices | Validated office methodologies |

---

## 5. Functional Requirements

### 5.1 Entry Management

| ID | Requirement |
|----|-------------|
| FR-001 | System shall create repository entries with: EntryId, Category, Title, Description, CreatedBy, CreatedAt |
| FR-002 | Entries shall be append-only; updates create new versions with version reference |
| FR-003 | Every entry shall require Human Actor author |
| FR-004 | Failures shall be a first-class category — never hidden or soft-deleted |
| FR-005 | System shall tag entries with relevant domains: exhibition, hospitality, retail, etc. |

### 5.2 Office Memory Capability

| ID | Requirement |
|----|-------------|
| FR-010 | On `ProjectCompleted` event, system shall trigger extraction of lessons, failures, and best practices |
| FR-011 | Extracted entries shall require human review before publication to repository |
| FR-012 | Office Memory shall index cross-project patterns (e.g., "lighting failures in exhibition projects") |
| FR-013 | System shall emit `RepositoryEntryAdded` on publication |

### 5.3 Client & Brand Catalog

| ID | Requirement |
|----|-------------|
| FR-020 | System shall maintain client profiles with relationship history and project references |
| FR-021 | System shall maintain brand profiles linkable from Project Brain Brand Information |
| FR-022 | Client and brand entries shall support search by name, industry, and project type |

### 5.4 Materials & Suppliers

| ID | Requirement |
|----|-------------|
| FR-030 | System shall maintain material catalog entries with performance attributes |
| FR-031 | System shall maintain supplier entries with capabilities and reliability notes |
| FR-032 | Material and supplier entries shall be linkable from Project Brain constraints |

### 5.5 Query & Reference

| ID | Requirement |
|----|-------------|
| FR-040 | System shall support query by category, tag, project type, and text search |
| FR-041 | System shall support linking repository entries to Project Brain via RepositoryReference |
| FR-042 | RepositoryReference shall include RelevanceNote explaining why entry applies to project |
| FR-043 | Project Brain shall never duplicate firm-level data — references only |

### 5.6 Fairs & Events

| ID | Requirement |
|----|-------------|
| FR-050 | System shall maintain fair/event entries with venue regulations and recurring constraints |
| FR-051 | Fair entries shall be linkable as constraints sources on new exhibition projects |

---

## 6. Non-Functional Requirements

| ID | Requirement |
|----|-------------|
| NFR-001 | Knowledge Repository is firm-scoped — no project-scoped entries |
| NFR-002 | No geometry or complete project files stored in repository |
| NFR-003 | Entry version history shall be queryable |
| NFR-004 | Repository shall be persistable via KnowledgeRepository port |
| NFR-005 | Domain layer independent from storage technology |

---

## 7. Domain Events

**Published:**
- `RepositoryEntryAdded`
- `RepositoryEntryVersioned`

**Consumed:**
- `ProjectCompleted` — trigger Office Memory extraction
- `ProjectBrainCreated` — optionally suggest relevant entries for new project

---

## 8. Inputs

| Input | Source |
|-------|--------|
| Lessons, failures, best practices | Post-project human review |
| Client/brand/supplier data | Human Actor or document ingestion |
| Fair/event regulations | Human Actor or document ingestion |
| Material catalog | Human Actor or supplier documentation |
| Project completion data | Project Brain via ProjectCompleted event |

---

## 9. Outputs

| Output | Consumer |
|--------|----------|
| Repository entries | Studio Brain, Project Brain references |
| Query results | Design Critic, Intent Engine, Architect |
| Cross-project insights | Office Memory, Genome learning |
| Suggested entries for new projects | Project Brain creation flow |

---

## 10. Acceptance Criteria

| # | Criterion |
|---|-----------|
| AC-001 | Lesson Learned entry can be created with author, category, and description |
| AC-002 | Failure entry is stored as first-class category and is queryable |
| AC-003 | Project Brain links to repository entry via RepositoryReference without data duplication |
| AC-004 | ProjectCompleted triggers extraction workflow; entries require human approval |
| AC-005 | Client profile can be queried and linked to new Project Brain |
| AC-006 | Entry update creates new version; previous version remains accessible |
| AC-007 | No geometry or project files stored in repository |

---

## 11. Dependencies

| Dependency | PRD / ADR |
|------------|-----------|
| Studio Brain | Bible Ch. 9 |
| Project Brain | PRD-001 |
| Workflow | PRD-007 (ProjectCompleted event) |

---

## 12. Out of Scope

- Project-scoped knowledge (PRD-002 Knowledge Model)
- Genome principle storage (Architectural Genome — future PRD)
- Document ingestion (PRD-001)
- Real-time sync with external CRM/ERP systems (future integration)
- Phase 1 implementation — deferred to Phase 8 per Bible roadmap

---

## 13. First Vertical Slice (MVP)

1. StoreLessonLearned  
2. StoreFailureRecord  
3. StoreBestPractice  
4. QueryBestPractices (by category and tag)  
5. LinkRepositoryEntryToProjectBrain  
