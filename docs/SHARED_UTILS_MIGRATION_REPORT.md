# Migration Report — Remove `shared/utils/`

> **Historical snapshot (2026-07-22):** Governance migration record. `shared/utils/` was never created. **Current status:** ADR-0024 accepted; Project Brain implemented through Sprint 1.4.

**Date:** 2026-07-22  
**ADR:** [ADR-0024](../adr/0024-remove-shared-utils.md)  
**Status:** Complete

---

## Objective

Remove `src/shared/utils/` from the architecture to prevent a generic dumping ground for miscellaneous code.

---

## 1. Files moved

| Source | Target | Action |
|--------|--------|--------|
| `src/shared/utils/` | — | **Did not exist** — no files to relocate |

The package was planned in Sprint 0 correction drafts but never created in the repository. No Python modules required relocation.

### Relocation rules (for future code)

| Code type | Correct location |
|-----------|------------------|
| Domain primitives | `shared/domain/` |
| Infrastructure | `shared/infrastructure/` or bounded-context `infrastructure/` |
| Application services | `shared/application/` or bounded-context `application/` |
| Ports / protocols | `shared/contracts/{concern}/` |
| Bounded-context logic | `atlas/`, `studio/`, `nexus/`, etc. |
| Composition root | `bootstrap/` |

---

## 2. Imports updated

| Scope | Changes |
|-------|---------|
| Python source (`src/`, `tests/`) | **None** — no `shared.utils` imports existed |
| Scripts | **None** |

Verification:

```bash
rg 'shared\.utils|shared/utils' --glob '!**/.venv/**' .
# (no matches)
```

---

## 3. Documentation updated

| Document | Change |
|----------|--------|
| [adr/0024-remove-shared-utils.md](../adr/0024-remove-shared-utils.md) | **Created** — decision and relocation rules |
| [adr/README.md](../adr/README.md) | Added ADR-0024 index entry |
| [docs/GOVERNANCE.md](GOVERNANCE.md) | **Created** — governance process + forbidden packages |
| [docs/Software_Architecture_Bible.md](Software_Architecture_Bible.md) | Ch. 20 shared tree updated (no `utils/`) |
| [docs/c4/04-code-organization.md](c4/04-code-organization.md) | §4.8 Shared Kernel updated |
| [docs/ARCHITECTURE_REPORT.md](ARCHITECTURE_REPORT.md) | §7.1 Shared Kernel updated |
| [.cursor/plans/rename_platform_to_studio_8cadb9c5.plan.md](../.cursor/plans/rename_platform_to_studio_8cadb9c5.plan.md) | Removed all `shared/utils/` references |

---

## 4. Validation results

Run from repository root with virtualenv active:

```bash
source .venv/bin/activate
make ci
```

| Step | Result |
|------|--------|
| Ruff | PASS |
| MyPy | PASS |
| Pytest | PASS |
| import-linter | PASS |

**Architecture tests (`make architecture`):** Not yet implemented — will include forbidden-path check for `src/shared/utils/` in Sprint 0 correction (see plan Decision 6).

**Reference scan:**

```bash
rg 'shared/utils|shared\.utils' --glob '!**/.venv/**' .
```

Expected: **zero matches** in source and docs (plan file updated to remove references).

---

## 5. Forbidden replacements

Do **not** create:

- `shared/common/`
- `shared/helpers/`
- `shared/misc/`
- Root-level `utils/`, `common/`, `helpers/`

---

## 6. Approval

This migration is documentation and governance only. Sprint 0 correction implementation will enforce the forbidden path in `scripts/check_architecture.py` and `tests/architecture/test_layers.py`.

| Role | Status |
|------|--------|
| ADR-0024 | Accepted |
| Code impact | None (package never existed) |
