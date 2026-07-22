# PRD-002: Knowledge Model

**Version:** 1.0  
**Status:** Active  
**Bounded Context:** Knowledge Model  
**Engine:** ATLAS  
**Architecture References:** Bible Ch. 10, ADR-0005, ADR-0006, ADR-0014  

---

## 1. Overview

The Knowledge Model is the **domain-layer abstraction** for all structured project knowledge in PE AI Studio. It defines what knowledge is and how it is accessed — independent of any graph database, vector database, or AI provider.

Project Brain accesses knowledge exclusively through Knowledge Model ports. The domain layer never depends on a Knowledge Graph or Vector Database directly.

---

## 2. Goals

| # | Goal |
|---|------|
| G1 | Provide vendor-independent domain abstraction for structured project knowledge |
| G2 | Support structural relationships between knowledge items |
| G3 | Support semantic similarity queries over knowledge |
| G4 | Maintain traceability from every knowledge item to source documents |
| G5 | Flag AI-extracted knowledge with confidence scores for human review |
| G6 | Enable swappable infrastructure without domain changes |

---

## 3. Actors

| Actor | Interaction |
|-------|-------------|
| **Architect** | Reviews low-confidence extractions; confirms knowledge |
| **AI Assistant** | Extracts knowledge items from parsed documents (via infrastructure port) |
| **Project Brain** | Owns KnowledgeScope reference for each project |
| **Intent Engine** | Reads knowledge context for goal decomposition |
| **Design Critic** | Reads knowledge for evaluation evidence |
| **Infrastructure** | Implements ports; writes to graph and vector stores |

---

## 4. Domain Concepts

| Concept | Type | Description |
|---------|------|-------------|
| KnowledgeItem | Entity | Unit of knowledge: type, label, description, confidence, source refs, properties |
| KnowledgeRelation | Value Object | Typed edge between two KnowledgeItems |
| KnowledgeScope | Value Object | Collection of items and relations for one Project Brain |

### 4.1 KnowledgeItem Types (initial)

Concept, Requirement, BrandAttribute, TechnicalRule, SpatialIntent, Material, Regulation, Observation

### 4.2 Relation Types

implies, constrains, derives_from, conflicts_with, supports

---

## 5. Functional Requirements

### 5.1 Knowledge Items

| ID | Requirement |
|----|-------------|
| FR-001 | System shall add KnowledgeItems to a KnowledgeScope via KnowledgeStore port |
| FR-002 | Every KnowledgeItem shall require: ItemId, ItemType, Label, Confidence, SourceReferences |
| FR-003 | AI-extracted items shall have Confidence between 0.0 and 1.0 |
| FR-004 | Items with Confidence below configurable threshold shall be marked RequiresReview |
| FR-005 | Human-confirmed items shall update status to Confirmed with confirming Human Actor |
| FR-006 | System shall emit `KnowledgeItemAdded` on creation |

### 5.2 Knowledge Relations

| ID | Requirement |
|----|-------------|
| FR-010 | System shall create KnowledgeRelations between items in the same KnowledgeScope |
| FR-011 | Relations shall be typed (implies, constrains, derives_from, conflicts_with, supports) |
| FR-012 | System shall detect and flag conflicting relations (ConstraintValidator) |
| FR-013 | System shall emit `KnowledgeRelationAdded` on creation |

### 5.3 Queries

| ID | Requirement |
|----|-------------|
| FR-020 | KnowledgeQuery port shall support structural queries (traverse relations from item) |
| FR-021 | KnowledgeQuery port shall support semantic queries (find similar items by meaning) |
| FR-022 | KnowledgeQuery port shall support scoped queries (all items in a KnowledgeScope) |
| FR-023 | KnowledgeQuery port shall support type-filtered queries (all Constraints, all Requirements) |
| FR-024 | Semantic queries may return eventually consistent results during async indexing |

### 5.4 Extraction from Documents

| ID | Requirement |
|----|-------------|
| FR-030 | System shall extract KnowledgeItems from parsed document content via KnowledgeExtractor port |
| FR-031 | KnowledgeExtractor implementation shall use AI Gateway — never domain layer (ADR-0014) |
| FR-032 | Every extracted item shall link to SourceReference (document, page, excerpt) |
| FR-033 | Extraction shall support Briefing, Manual, Brandbook, and general PDF/text documents |
| FR-034 | Extraction from DWG and Image documents is deferred to future PRD revision |

### 5.5 Indexing

| ID | Requirement |
|----|-------------|
| FR-040 | KnowledgeIndexer port shall emit indexing events for infrastructure persistence |
| FR-041 | Infrastructure shall write structural data to Knowledge Graph implementation |
| FR-042 | Infrastructure shall write semantic embeddings to Vector Database implementation |
| FR-043 | Vector indexing shall be asynchronous and not block item creation |

---

## 6. Domain Ports

| Port | Responsibility |
|------|---------------|
| KnowledgeStore | Add/query items and relations |
| KnowledgeQuery | Structural and semantic queries |
| KnowledgeIndexer | Emit indexing events |
| KnowledgeExtractor | Extract items from parsed documents (implemented in infrastructure) |

---

## 7. Non-Functional Requirements

| ID | Requirement |
|----|-------------|
| NFR-001 | Domain layer shall have zero imports from graph libraries, vector libraries, or AI SDKs |
| NFR-002 | In-memory KnowledgeStore implementation shall exist for unit tests |
| NFR-003 | Graph and vector infrastructure implementations shall be swappable via DI |
| NFR-004 | KnowledgeScope for a project with 10,000 items shall support query response under 2 seconds (production target) |

---

## 8. Domain Events

**Published:**
- `KnowledgeItemAdded`
- `KnowledgeRelationAdded`

**Consumed:**
- `DocumentIngested` — trigger extraction pipeline
- `MeetingRecorded` — extract knowledge from meeting summary

---

## 9. Inputs

| Input | Source |
|-------|--------|
| Parsed document content | Project Brain (Document entity) |
| Meeting summaries | Project Brain (Meeting entity) |
| Human-confirmed extractions | Architect review queue |
| Manual knowledge entries | Human Actor |

---

## 10. Outputs

| Output | Consumer |
|--------|----------|
| KnowledgeScope | Project Brain (reference) |
| KnowledgeItems | Constraint extraction, Intent Engine, Design Critic |
| Conflict reports | Project Brain, Architect notification |
| Semantic search results | Reasoning, Design Critic |

---

## 11. Acceptance Criteria

| # | Criterion |
|---|-----------|
| AC-001 | KnowledgeItem can be added via KnowledgeStore port without any graph/vector library in domain |
| AC-002 | Extracted item from briefing PDF has SourceReference to document and page |
| AC-003 | Low-confidence item is flagged RequiresReview and excluded from canonical scope until confirmed |
| AC-004 | Structural query returns related items via relation traversal |
| AC-005 | Semantic query returns semantically similar items after vector indexing completes |
| AC-006 | Conflicting relations are detected and reported |
| AC-007 | Domain unit tests pass with in-memory KnowledgeStore — no network, no DB |

---

## 12. Dependencies

| Dependency | PRD / ADR |
|------------|-----------|
| Project Brain | PRD-001 (Document ingestion triggers extraction) |
| AI Gateway | ADR-0014 |
| Knowledge Graph infra | ADR-0006 |
| Vector DB infra | ADR-0006 |

---

## 13. Out of Scope

- Document parsing (owned by Project Brain)
- Intent decomposition (PRD-004)
- Firm-level knowledge (PRD-003)
- Knowledge graph technology selection for production (future ADR)
- Vector database technology selection for production (future ADR)
- DWG/image extraction (future revision)

---

## 14. First Vertical Slice (MVP)

1. AddKnowledgeItem (manual + extracted)  
2. AddKnowledgeRelation  
3. QueryKnowledgeScope (structural)  
4. ExtractKnowledgeFromDocument (PDF/text via KnowledgeExtractor)  
5. In-memory KnowledgeStore for tests  
