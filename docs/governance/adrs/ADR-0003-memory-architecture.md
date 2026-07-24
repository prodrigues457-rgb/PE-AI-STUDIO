# ADR-0003: Memory Architecture

| Field                      | Value                                                                             |
| -------------------------- | --------------------------------------------------------------------------------- |
| **Document ID**            | ADR0003-PEAI-2026                                                                 |
| **Status**                 | **Accepted**                                                                      |
| **Date**                   | 2026-07-23                                                                        |
| **Parent**                 | [ADR-0001 Architecture Freeze v1.0](ADR-0001-architecture-freeze-v1.md)           |
| **Architecture alignment** | [Memory Architecture](../../architecture/MEMORY_ARCHITECTURE.md) MA · MEM01–MEM10 |

---

## Objective

Adopt **persistent semantic memory** as the official project memory model.

---

## Decision

Official memory model components:

| Component          | MEM ref       |
| ------------------ | ------------- |
| Project Memory     | MEM01         |
| Knowledge Memory   | MEM02         |
| Client Memory      | MEM03         |
| Design History     | MEM04         |
| Semantic Retrieval | MEM05 · MEM08 |
| Long-Term Memory   | MEM10         |

Cognitive memory types (MA) and knowledge graph (KGA) **complement** but do not replace project memory hierarchy.

---

## Consequences

- SPR02 implements MEM stack
- All execution engines **read/write** via MEM01 envelope
- Project memory **must survive restart** (SPR02 acceptance)

---

## Related

| Document                                                                         | Note                                         |
| -------------------------------------------------------------------------------- | -------------------------------------------- |
| [`adr/0011`](../../../adr/0011-knowledge-repository-replaces-office-memory.md)   | Historical — office memory superseded by KGR |
| [Project Memory Architecture](../../architecture/PROJECT_MEMORY_ARCHITECTURE.md) | Normative MEM01                              |

---

## Status

**Accepted**
