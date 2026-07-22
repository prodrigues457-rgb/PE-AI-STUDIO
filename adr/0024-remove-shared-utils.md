# ADR-0024: Remove `shared/utils/` Package

## Status

Accepted

## Context

During Sprint 0 structural review, `src/shared/utils/` was proposed as an empty placeholder for shared utilities. Generic `utils`, `common`, `helpers`, or `misc` packages inevitably become dumping grounds for code that lacks an explicit architectural home. This erodes Clean Architecture boundaries and makes import-linter enforcement meaningless.

PE AI Studio requires every reusable component to belong to a well-defined layer or bounded context.

## Decision

1. **`src/shared/utils/` is removed from the architecture** and must never be created.
2. **Forbidden generic packages** (at any level): `utils/`, `common/`, `helpers/`, `misc/`, `shared/helpers/`, etc.
3. **Relocation rules** when reusable code is needed:

| Kind of code | Target location |
|--------------|-----------------|
| Domain primitives (IDs, value objects, errors, events) | `shared/domain/` |
| Port / protocol interfaces | `shared/contracts/{concern}/` |
| Infrastructure implementations | `shared/infrastructure/` or bounded-context `infrastructure/` |
| Application orchestration | `shared/application/` or bounded-context `application/` |
| Engine-specific logic | Respective bounded context (`atlas/`, `studio/`, `nexus/`, etc.) |
| Composition root wiring | `bootstrap/` |

4. Architecture validation (`make architecture` / `check_architecture.py`) must treat `src/shared/utils/` as a **forbidden path** if implemented in Sprint 0 correction.

## Alternatives Considered

**Keep `shared/utils/` for small cross-cutting helpers.**
Rejected — experience shows unbounded growth; no enforcement of placement rules.

**Rename to `shared/kernel/` or `shared/common/`.**
Rejected — same dumping-ground problem under a different name.

**Allow utils only for pure functions with no domain meaning.**
Rejected — "no domain meaning" is subjective; such functions belong in `shared/domain/types/` or a named submodule under an explicit layer.

## Consequences

**Positive:**
- Forces explicit architectural placement for every module.
- Shared kernel stays four top-level packages: `domain/`, `application/`, `infrastructure/`, `contracts/`.
- Aligns with Constitution modularity principle.

**Negative:**
- Developers must think longer before adding "just a helper."
- Slightly more folders for small functions.

**Alignment:** Software Architecture Bible, Chapter 20 (Folder Organization); ADR-0020 (Shared Kernel Layer Structure).

## Supersedes

Any draft or plan reference to `shared/utils/` as an approved Sprint 0 package.
