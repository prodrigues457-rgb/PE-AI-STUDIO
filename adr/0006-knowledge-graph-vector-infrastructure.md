# ADR-0006: Knowledge Graph and Vector Database as Infrastructure

## Status

Accepted

## Context

ADR-0005 establishes the Knowledge Model as a domain abstraction with ports for storage, query, and indexing. The platform still requires concrete storage technologies for structural relationships and semantic similarity.

Structural knowledge (constraints derive from requirements, materials relate to brand guidelines) benefits from graph storage. Semantic knowledge (find concepts similar to "innovative material expression") benefits from vector embeddings.

Technology choices must remain at the infrastructure layer and be swappable without domain impact.

## Decision

Knowledge persistence is split across two infrastructure implementations, both behind Knowledge Model ports:

**Knowledge Graph (structural storage):**
- Implements `KnowledgeStore` port for items and relations.
- Stores graph topology: nodes, edges, properties.
- Development: in-memory graph or lightweight graph library.
- Production: TBD via future ADR (candidates: Neo4j, PostgreSQL with graph extension, networkx-backed persistence).

**Vector Database (semantic storage):**
- Implements `KnowledgeQuery` semantic search and `KnowledgeIndexer` indexing.
- Stores embeddings of KnowledgeItem descriptions and labels.
- Development: Chroma or equivalent.
- Production: TBD via future ADR (candidates: pgvector, Pinecone, Qdrant).

Integration pattern:
1. Application layer calls Knowledge Model ports.
2. Domain emits `KnowledgeItemAdded` and `KnowledgeRelationAdded` events.
3. Infrastructure event handlers write to graph store (synchronous or near-sync).
4. Infrastructure event handlers write to vector index (asynchronous).
5. Structural queries use graph store. Semantic queries use vector store. Both return domain KnowledgeItem objects.

## Alternatives Considered

**Single database for both structural and semantic storage (e.g., PostgreSQL with pgvector and adjacency lists).**
Deferred, not rejected. Viable for production but may limit graph query expressiveness. Will be evaluated in a future ADR when production technology is selected. Domain ports remain unchanged regardless.

**Vector-only storage — no graph, rely on embedding similarity for all queries.**
Rejected because structural relationships (constraint conflicts with requirement) require explicit typed edges, not similarity approximation. Semantic search complements but does not replace structural knowledge.

**Graph-only storage — no vectors, rely on graph traversal for all queries.**
Rejected because semantic similarity ("find concepts related to sustainability") is not efficiently expressible as graph traversal. Vector search is required for natural language knowledge discovery.

**Document store (MongoDB) for knowledge items.**
Rejected because document stores lack native relationship querying. Knowledge relations would be simulated with embedded arrays, losing graph traversal capabilities.

## Consequences

**Positive:**
- Optimal storage technology for each query pattern.
- Async vector indexing does not block knowledge ingestion.
- Both stores can be replaced independently via ADR.
- Development can start with simple in-memory implementations.

**Negative:**
- Dual-write complexity — consistency between graph and vector stores must be managed.
- Eventual consistency for semantic queries until vector indexing completes.
- Two infrastructure components to deploy, monitor, and backup in production.

**Alignment:** Software Architecture Bible, Chapter 10 (Knowledge Model), ADR-0005.
