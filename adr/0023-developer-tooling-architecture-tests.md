# ADR-0023: Developer Tooling and Architecture Test Suite

## Status

Accepted

## Context

Architecture v1.0 requires automated enforcement of layer boundaries and folder structure — not convention alone. Sprint 0 delivered import-linter contracts and `make ci`, but architecture validation was scattered across `tests/unit/` with no scaffold checker, no shared path manifest, and no dedicated `make architecture` gate.

The [Developer Tooling Architecture Review](../docs/DEVELOPER_TOOLING_ARCHITECTURE_REVIEW.md) recommended a four-script `scripts/` layout and a `tests/architecture/` suite with shared `_paths.py`.

This ADR was reserved during Sprint 0 correction planning and accepted at CTO approval (2026-07-22). Filed retroactively during ADR registry cleanup v2.0.

## Decision

1. **`scripts/` layout** (Python entrypoints):
   - `lint.py`, `import_linter.py`, `generate_tree.py`, `check_architecture.py`
   - Remove legacy `run_import_linter.py` after migration
2. **`tests/architecture/`** suite:
   - `_paths.py` — shared expected paths (single source for scripts and tests)
   - `test_layers.py` — folder scaffold matches approved structure
   - `test_imports.py` — package import smoke tests
   - `test_dependencies.py` — import-linter contract verification
3. **`make architecture`** — runs scaffold checker + architecture tests; merged into `make ci` when gate is stable.
4. **`check_architecture.py` forbidden paths** must include:
   - `src/shared/utils/` ([ADR-0024](0024-remove-shared-utils.md))
   - `src/shared/contracts/` ([ADR-0026](0026-no-shared-contracts-layer.md))
5. **Checklist must not require** `shared/contracts/` — align with [ADR-0020](0020-shared-kernel-layer-structure.md).

## Alternatives Considered

**Import-linter only — no filesystem scaffold tests.**
Rejected — import-linter does not detect forbidden folders or missing expected structure.

**Shell scripts instead of Python entrypoints.**
Rejected — Python aligns with project tooling stack and enables shared `_paths.py` import.

**Keep architecture tests in `tests/unit/`.**
Rejected — separates architectural contracts from unit tests; clearer CI reporting.

## Consequences

**Positive:**
- Structural regressions caught before merge.
- Single manifest prevents drift between script and test checklists.
- Supports Sprint 0 correction verification.

**Negative:**
- Implementation effort before gate is active.
- CI runtime increases when `make architecture` joins `make ci`.

**Alignment:** Software Architecture Bible, Chapter 21 (Dependency Rules); [ADR-0001](0001-clean-architecture-layers.md).

**Implementation status:** Pending — only `scripts/run_import_linter.py` exists today; full layout not yet implemented.
