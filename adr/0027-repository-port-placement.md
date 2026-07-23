# ADR-0027: Repository Port Placement in Domain Layer

## Status

Accepted

## Context

Sprint 1.4 implemented `ProjectBrainRepository` in `application/ports/`, while [ADR-0001](0001-clean-architecture-layers.md), the Software Architecture Bible (§19.4), and C4 Level 4 scaffolds for other bounded contexts place port interfaces in `domain/ports/`.

Two locations were in play:

| Location | Argument |
|----------|----------|
| `application/ports/` | Use cases are the primary consumers of repository ports |
| `domain/ports/` | Repository mediates aggregate persistence in domain language; infrastructure must depend inward on domain only |

Without an explicit ADR, layer documentation carried reconciliation footnotes and infrastructure docs authorized `infrastructure/ → application/ports/`, which violates the inward dependency rule in C4 §5.

## Decision

1. **All repository and outbound integration port interfaces** live in `{bounded_context}/domain/ports/`.
2. **Application layer** imports ports from `domain.ports` — it does not define them.
3. **Infrastructure layer** implements ports; imports from `domain/` only (including `domain/ports/`), not from `application/`.
4. **Presentation layer** never imports port interfaces directly except at the composition root for DI type hints.
5. **Sprint 1.4 migration:** Move `ProjectBrainRepository` from `application/ports/` to `domain/ports/`.

This applies to all bounded contexts: `atlas/project_brain/`, `knowledge_model/`, `nexus/`, `orion/`, and future modules.

## Alternatives Considered

**Keep ports in `application/ports/` (Sprint 1.4 implementation).**
Rejected — creates `infrastructure → application` dependency pressure; contradicts ADR-0001 ("Domain Layer — port interfaces"; "Infrastructure — implements domain ports"); splits convention across BCs (C4 scaffolds use `domain/ports/`).

**Shared kernel port folder (`shared/contracts/`).**
Rejected — see [ADR-0026](0026-no-shared-contracts-layer.md); ports are BC-owned.

**Separate `ports/` at module root (outside domain/application).**
Rejected — breaks four-layer folder mapping; no inward dependency anchor.

## Consequences

**Positive:**
- Single canonical rule across all documentation and bounded contexts.
- Clean dependency flow: `Infrastructure → Domain ← Application`.
- Aligns with DDD (repository as domain concept), Hexagonal (outbound ports on domain side), and ADR-0001.
- import-linter and architecture tests can enforce one pattern.

**Negative:**
- One-time import path migration for Project Brain (14 import sites).
- Engineers familiar with application-owned ports must adopt domain placement.

**Alignment:** Software Architecture Bible, Chapter 19 (Clean Architecture, §19.4 Repository Pattern), Chapter 21 (Dependency Rules); [ADR-0001](0001-clean-architecture-layers.md); [ADR-0020](0020-shared-kernel-layer-structure.md).

**Related:** [ADR-0026](0026-no-shared-contracts-layer.md) (port placement in BC domain, not shared kernel).

**Supersedes:** Sprint 1.4 convention of `application/ports/` for Project Brain — implementation migrated, not ADR-0001 text.
