# ADR-0020: Shared Kernel Layer Structure

## Status

Accepted

## Context

The shared kernel (`src/shared/`) requires an explicit layer structure so cross-cutting domain primitives, infrastructure, and application abstractions have defined homes. Sprint 0 correction drafts initially proposed a `shared/contracts/` top-level package for port interfaces. The [Shared Contracts Architecture Review](../docs/SHARED_CONTRACTS_ARCHITECTURE_REVIEW.md) concluded that layer would become a port dumping ground — the same failure mode as removed `shared/utils/` ([ADR-0024](0024-remove-shared-utils.md)).

This ADR records the **accepted shared kernel structure without `contracts/`**. It supersedes any draft plan that included `shared/contracts/` subpackages. Filed retroactively during ADR registry cleanup v2.0; accepted at CTO approval (2026-07-22).

## Decision

1. **Approved top-level packages** under `src/shared/`:
   ```
   shared/
   ├── domain/           # Branded types, errors, events base, AggregateRoot
   ├── application/      # Shared application abstractions (when needed)
   └── infrastructure/   # Shared infrastructure implementations (when needed)
   ```
2. **No `shared/contracts/`** top-level layer — see [ADR-0026](0026-no-shared-contracts-layer.md).
3. **Port interfaces** belong in bounded-context `domain/ports/` or module infrastructure (`ai_gateway/`, `bootstrap/`), not in the shared kernel.
4. **Legacy paths** (`shared/di/`, `shared/typing/`) are transitional — planned migration to `bootstrap/` per [ADR-0022](0022-bootstrap-composition-root.md).
5. **Forbidden packages** extend [ADR-0024](0024-remove-shared-utils.md): no `utils/`, `common/`, `helpers/`, `misc/`, or `contracts/`.

## Alternatives Considered

**Keep `shared/contracts/` with six concern subpackages (ai, geometry, storage, events, logging, repositories).**
Rejected — duplicates bounded-context domain ports; violates Dependency Inversion at BC boundaries.

**Single flat `shared/` without layer subpackages.**
Rejected — no enforcement of placement; reverts to dump-package risk.

**Move all ports to `ai_gateway/` only.**
Rejected — only AI infrastructure ports belong there; persistence and execution ports are BC-owned.

## Consequences

**Positive:**
- Minimal shared kernel aligned with DDD shared kernel practice.
- Clear rule: shared kernel holds primitives, not BC port definitions.
- Resolves documentation drift from obsolete contracts draft.

**Negative:**
- Draft documentation (Bible Ch. 20, C4 §4.8) may still reference `contracts/` until synchronized.
- Legacy `shared/di/` remains until bootstrap migration.

**Alignment:** Software Architecture Bible, Chapter 20 (Folder Organization); [ADR-0024](0024-remove-shared-utils.md); [ADR-0026](0026-no-shared-contracts-layer.md).

**Related:** Clarifies alignment reference in ADR-0024. ADR-0024 relocation table row for `shared/contracts/` is superseded by ADR-0020 and ADR-0026 for port placement.

**Implementation status:** Partial — `shared/domain/` implemented; full layer structure and legacy migration pending.
