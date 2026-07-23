# ADR-0026: No `shared/contracts/` Layer

## Status

Accepted

## Context

Sprint 0 correction drafts proposed `src/shared/contracts/` with six subpackages (`ai/`, `geometry/`, `storage/`, `events/`, `logging/`, `repositories/`) for shared port interfaces. The package was never created in code. The [Shared Contracts Architecture Review](../docs/SHARED_CONTRACTS_ARCHITECTURE_REVIEW.md) (2026-07-22) concluded five of six subpackages were incorrectly placed or premature — duplicating bounded-context domain ports or `ai_gateway/` responsibilities.

During planning, ADR number **0025** was reserved for the "eliminate shared/contracts/" decision. Before that ADR was filed, Sprint 1.4 shipped [ADR-0025](0025-presentation-layer.md) for **Presentation Layer Architecture**. Number 0025 is therefore **permanently assigned** to Presentation Layer. This ADR (**0026**) carries the shared/contracts elimination decision forward without modifying ADR-0025 history.

## Decision

1. **`src/shared/contracts/` must never be created** — no top-level layer, no subpackages.
2. **Port placement rules:**
   - Bounded-context ports → `{module}/domain/ports/`
   - AI infrastructure protocols → `ai_gateway/`
   - Cross-cutting infra implementations → `bootstrap/` or `shared/infrastructure/`
3. **Forbidden alongside** [ADR-0024](0024-remove-shared-utils.md) generic packages: `shared/contracts/`, `shared/contracts/*`
4. **Architecture validation** (`check_architecture.py`, `tests/architecture/test_layers.py`) must treat `src/shared/contracts/` as a forbidden path when implemented per [ADR-0023](0023-developer-tooling-architecture-tests.md).
5. **Documentation** must not list `contracts/` as an approved shared kernel package — see [ADR-0020](0020-shared-kernel-layer-structure.md).

## Alternatives Considered

**Implement `shared/contracts/` as planned.**
Rejected — port dumping ground; violates BC ownership and [ADR-0001](0001-clean-architecture-layers.md) domain port rule.

**Renumber ADR-0025 to free the number for this decision.**
Rejected — ADR immutability rule; ADR-0025 Presentation Layer is accepted and referenced across Sprint 1.4 documentation.

**Fold decision into ADR-0024 only.**
Rejected — ADR-0024 relocation table still references `shared/contracts/`; separate ADR clarifies without rewriting accepted ADR-0024 text.

## Consequences

**Positive:**
- Eliminates ambiguous port ownership in shared kernel.
- Aligns with C4 Level 4 intent for BC `domain/ports/`.
- Resolves semantic conflict where IMPLEMENTATION_READINESS attributed contracts removal to ADR-0025.

**Negative:**
- Bible Ch. 20, C4 §4.8, GOVERNANCE, and ADR-0024 relocation table may still mention `contracts/` until documentation sync completes.
- Documents that referenced "ADR-0025 (no shared/contracts/)" must update to ADR-0026.

**Alignment:** Software Architecture Bible, Chapter 20 (Folder Organization), Chapter 21 (Dependency Rules); [ADR-0020](0020-shared-kernel-layer-structure.md); [ADR-0024](0024-remove-shared-utils.md).

## Numbering Note

| Number | Assignment |
|--------|------------|
| ADR-0025 | Presentation Layer Architecture — **unchanged** |
| ADR-0026 | No shared/contracts/ layer — **this ADR** |

## Clarifies

The port relocation row in [ADR-0024](0024-remove-shared-utils.md) that lists `shared/contracts/{concern}/` is **superseded for port placement** by this ADR and ADR-0020. ADR-0024 text remains immutable; port targets are `{bc}/domain/ports/` instead.

## Related

- [ADR-0025](0025-presentation-layer.md) — orthogonal (HTTP presentation vs port placement)
- [Shared Contracts Architecture Review](../docs/SHARED_CONTRACTS_ARCHITECTURE_REVIEW.md) — audit basis
