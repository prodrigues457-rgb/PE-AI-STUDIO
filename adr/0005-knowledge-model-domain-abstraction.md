# ADR-0005: Knowledge Model as Domain Abstraction

## Status

Accepted

## Context

PE AI Studio must store structured project knowledge — facts extracted from briefings, manuals, brandbooks, and meetings. Knowledge must be queryable both structurally (relationships between concepts) and semantically (similarity search).

Graph databases and vector databases are natural technologies for these needs. However, placing graph or vector technology directly in the domain layer creates vendor lock-in. Changing from Neo4j to PostgreSQL with graph extensions, or from Chroma to pgvector, would require rewriting business logic.

The Architecture Review explicitly mandated: "The domain layer must never depend directly on a Knowledge Graph."

## Decision

The **Knowledge Model** is a domain-layer abstraction that defines what structured knowledge is — independent of any storage technology.

Domain concepts:
- **KnowledgeItem** — a unit of structured knowledge with type, label, description, confidence, and source references.
- **KnowledgeRelation** — a typed relationship between two KnowledgeItems.
- **KnowledgeScope** — the collection of items and relations belonging to one Project Brain.

Domain ports (interfaces):
- **KnowledgeStore** — add and query items and relations.
- **KnowledgeQuery** — structural and semantic queries over a KnowledgeScope.
- **KnowledgeIndexer** — emit indexing events for infrastructure persistence.

The domain layer defines these concepts and ports. It never imports graph libraries, vector libraries, or any storage SDK.

Project Brain accesses knowledge exclusively through the Knowledge Model ports — never through a graph or vector database directly.

## Alternatives Considered

**Knowledge Graph as the domain model — graph nodes and edges are domain entities.**
Rejected because it couples the domain to graph topology semantics. Business concepts like "constraint derived from briefing page 3" become graph-native rather than domain-native. Vendor migration requires domain rewrite.

**Relational tables as the domain model — KnowledgeItem maps to SQL rows.**
Rejected as the domain abstraction for the same reason. While less exotic than a graph, SQL-specific concepts (joins, foreign keys) would leak into domain services. The port pattern is still required.

**Unstructured text blobs with full-text search only.**
Rejected because architectural knowledge has structure — relationships, hierarchies, conflicts. Full-text search alone cannot express "this constraint contradicts that requirement."

**Single combined storage port (KnowledgeStore handles both graph and vector).**
Rejected because structural and semantic storage have different consistency models and scaling characteristics. Separate ports (KnowledgeStore, KnowledgeQuery, KnowledgeIndexer) follow Interface Segregation.

## Consequences

**Positive:**
- Graph and vector technologies are swappable without domain changes.
- Domain unit tests use in-memory KnowledgeStore implementations.
- Knowledge concepts are expressed in architectural language, not database language.
- Supports dual-write pattern: events trigger async indexing to graph and vector stores.

**Negative:**
- Additional abstraction layer between domain and storage.
- Mapping between domain KnowledgeItems and graph/vector representations requires infrastructure effort.
- Semantic queries may have different freshness than structural queries due to async indexing.

**Alignment:** Software Architecture Bible, Chapter 10 (Knowledge Model), Chapter 21 (Dependency Rules).
