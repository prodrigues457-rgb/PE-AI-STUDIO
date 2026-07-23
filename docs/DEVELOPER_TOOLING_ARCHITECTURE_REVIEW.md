# Developer Tooling Architecture Review

> **Historical snapshot (2026-07-22):** Pre-Sprint 1 architecture audit. **Current status:** `make ci` passes with 142 tests; Project Brain implemented. See [DEVELOPMENT.md](../DEVELOPMENT.md) and [Sprint 1.4 Validation](SPRINT_1.4_VALIDATION.md).

**Document type:** Architectural audit (no code changes)  
**Project:** PE AI Studio  
**Scope:** `scripts/`, architecture validation (`tests/architecture/` + gates), and development workflow (`DEVELOPMENT.md`, `config/`, bootstrap conventions)  
**Version:** 1.0  
**Date:** 2026-07-22  
**Reviewer:** Engineering (pre-Sprint 1 gate)  
**Final approval status:** **PENDING CTO REVIEW**

**Related:** [SHARED_CONTRACTS_ARCHITECTURE_REVIEW.md](SHARED_CONTRACTS_ARCHITECTURE_REVIEW.md)

---

## Executive summary

This audit covers the **developer experience layer** — tooling that enforces architecture without being part of the application domain. It is distinct from bounded-context code and correctly lives **outside `src/`**.

| Area | Current state | Planned (Sprint 0 correction) | Verdict |
|------|---------------|-------------------------------|---------|
| **`scripts/`** | One legacy script (`run_import_linter.py`) with stdlib `platform` hack | Four Python entrypoints + `make architecture` | **KEEP** — implement planned layout; remove legacy script |
| **Architecture validation** | Tests scattered in `tests/unit/`; no scaffold checker; no `make architecture` | `tests/architecture/` + `check_architecture.py` + shared `_paths.py` | **KEEP** — strong alignment with Bible governance |
| **Development workflow** | Root `DEVELOPMENT.md`; no `config/`; no `bootstrap/`; CI = `make ci` only | `config/*.yaml`, `PE_ENV`, bootstrap, updated docs | **KEEP pattern** — content is **stale**; implement during correction |

### Overall verdict

The **planned** developer tooling triad (`scripts/` + `tests/architecture/` + `config/`/`DEVELOPMENT.md`) is **architecturally sound** and should proceed with Sprint 0 correction. The **current** implementation is **incomplete and partially obsolete** (platform shadowing workarounds, doc drift, missing architecture gate).

**Critical cross-cutting fix:** Update `check_architecture.py` checklist to **remove** `shared/contracts/` requirements per [SHARED_CONTRACTS_ARCHITECTURE_REVIEW.md](SHARED_CONTRACTS_ARCHITECTURE_REVIEW.md) before Implementação.

---

## Current structure

### Repository today

```
scripts/
└── run_import_linter.py       # import-linter wrapper + platform stdlib hack

tests/
├── conftest.py                # platform hack + shared.di + shared.infrastructure.logging
└── unit/
    ├── test_package_imports.py
    └── test_import_linter_contracts.py

DEVELOPMENT.md                 # Root dev guide (partially stale)
Makefile                       # lint, test, import-lint, ci — no architecture target
.github/workflows/ci.yml       # Mirrors Makefile; no architecture step

config/                        # DOES NOT EXIST
tests/architecture/            # DOES NOT EXIST
src/bootstrap/                 # DOES NOT EXIST
```

### Planned (Sprint 0 correction draft)

```
scripts/
├── lint.py
├── import_linter.py
├── generate_tree.py
└── check_architecture.py

tests/
├── architecture/
│   ├── _paths.py              # Shared checklist (DRY with check_architecture.py)
│   ├── test_layers.py
│   ├── test_imports.py
│   └── test_dependencies.py
├── unit/
│   └── test_bootstrap.py      # Foundation tests (not architecture)
└── conftest.py                # Simplified after studio rename

config/
├── development.yaml
├── production.yaml
└── testing.yaml

DEVELOPMENT.md                 # Updated: studio, bootstrap, make architecture, PE_ENV
Makefile                       # + make architecture, scripts/* wiring
```

---

## 1. Analysis: `scripts/`

### Why does it exist?

Repository-root **dev tooling entrypoints** — thin Python wrappers invoked by Makefile and CI. Keeps shell logic out of Makefiles and provides a single, testable place for path/bootstrap concerns.

### Bounded contexts / consumers

| Consumer | Usage |
|----------|-------|
| Developers | `make lint`, `make import-lint`, `make tree`, `make architecture` |
| CI (`.github/workflows/ci.yml`) | Same commands |
| Docs validation | `generate_tree.py` output vs approved tree |

**Not consumed by application code** — correct separation from DDD bounded contexts.

### Implementers

| Script | Implementation |
|--------|----------------|
| `run_import_linter.py` (today) | Manual `sys.path` + platform module eviction |
| Planned scripts | Subprocess / import-linter CLI / pathlib walks |

### Required today?

| Script | Required? | Rationale |
|--------|-----------|-----------|
| `run_import_linter.py` | **Yes (interim)** | Only way to run import-linter with current `src/platform/` shadowing |
| `lint.py` | **Optional** | Makefile and CI already invoke `ruff` directly |
| `import_linter.py` | **Yes (after rename)** | Replaces legacy script; no platform hack after `studio/` rename |
| `generate_tree.py` | **Recommended** | Supports validation reports and ADR evidence |
| `check_architecture.py` | **Yes** | Primary scaffold enforcement before Sprint 1 |

### Future sprint?

Sprint 0 correction (Implementação phase). No business-logic scripts belong here.

### Can it be eliminated?

**No** — some form of `scripts/` (or equivalent) is required for import-linter bootstrap and architecture checking. Eliminating the folder would push hacks into Makefile/CI (worse).

### Premature abstraction?

| Item | Assessment |
|------|------------|
| Four-script layout | **No** — each script has a single responsibility |
| `lint.py` wrapper | **Borderline** — thin wrapper over `ruff`; acceptable for Makefile consistency |
| `run_import_linter.py` platform hack | **Technical debt** — eliminate with `studio/` rename |

### Interface-level review

| Artifact | Real consumer? | Expected impl? | Belongs outside `src/`? | Action |
|----------|----------------|----------------|-------------------------|--------|
| `run_import_linter.py` | CI, Makefile | Yes | **Yes** | **REMOVE** after `import_linter.py` |
| `lint.py` | Makefile (planned) | subprocess → ruff | **Yes** | **KEEP** |
| `import_linter.py` | Makefile, CI | import-linter CLI | **Yes** | **KEEP** |
| `generate_tree.py` | Docs, validation | pathlib walk | **Yes** | **KEEP** |
| `check_architecture.py` | `make architecture` | path assertions | **Yes** | **KEEP** (update checklist) |

### Recommendations: `scripts/`

| Finding | Action |
|---------|--------|
| Legacy platform hack script | **REMOVE** (post–studio rename) |
| Planned four-script layout | **KEEP** |
| `lint.py` vs direct ruff in Makefile | **KEEP** — uniform `python scripts/*.py` pattern |
| Shell scripts at repo root | **REMOVE** pattern — Python only (already enforced in plan) |
| Scripts importing `src/` application modules | **FORBIDDEN** — scripts must not import domain code |

---

## 2. Analysis: Architecture validation (`tests/architecture/`)

Architecture validation is **not a folder in `src/`** — it is the combination of:

1. **`tests/architecture/`** — pytest contract tests  
2. **`scripts/check_architecture.py`** — fast path-existence gate  
3. **`import-linter`** — dependency graph contracts in `pyproject.toml`  
4. **`make architecture`** — unified entry point  

### Why does it exist?

Enforces **Architecture v1.0** structurally and at import boundaries — the mechanical guardrails for DDD/Clean Architecture without runtime business logic.

Aligns with:

- Bible Ch. 19 — dependency inversion enforced by import-linter  
- [GOVERNANCE.md](GOVERNANCE.md) — `make architecture` quality gate  
- ADR-0001 — Clean Architecture layers  

### Bounded contexts / consumers

| Consumer | What it validates |
|----------|-------------------|
| CI / pre-merge | Structure + imports before merge |
| Sprint gates | [SPRINT_0_VALIDATION.md](SPRINT_0_VALIDATION.md) evidence |
| Engineers | Local feedback before push |

Application bounded contexts **do not import** architecture tests — correct.

### Implementers

| Component | Status | Implements |
|-----------|--------|------------|
| `test_layers.py` | Planned | Required/forbidden path checklist |
| `test_imports.py` | Planned (replaces `test_package_imports.py`) | Package import smoke tests |
| `test_dependencies.py` | Planned (replaces `test_import_linter_contracts.py`) | import-linter config presence |
| `check_architecture.py` | Planned | Same checklist as `test_layers` via `_paths.py` |
| import-linter | **Live** | 2 forbidden contracts (Sprint 0 level) |

### Required today?

**Partially.** import-linter runs in CI. Scaffold and layer tests **do not exist** — structural drift is undetected until manual review.

### Future sprint?

| Item | Sprint |
|------|--------|
| `tests/architecture/` suite | Sprint 0 correction |
| Layer-level import-linter (domain → no ai_gateway) | Sprint 1–2 |
| `bootstrap/` forbidden from BC imports | Sprint 0 correction |

### Can it be eliminated?

**No.** Architecture validation is mandatory for a multi-context DDD codebase. Question is **organization**, not existence.

### Premature abstraction?

| Item | Assessment |
|------|------------|
| `tests/architecture/` split from `unit/` | **No** — correct test taxonomy |
| `_paths.py` shared with `check_architecture.py` | **No** — prevents checklist drift |
| `test_import_linter_contracts.py` (today) | **Weak** — only asserts strings in `pyproject.toml`; does not run import-linter |

### Architectural smells (current)

| Smell | Location | Severity |
|-------|----------|----------|
| Architecture tests in `tests/unit/` | `test_package_imports.py`, `test_import_linter_contracts.py` | Medium |
| No scaffold validation | Missing `check_architecture.py` | **High** |
| GOVERNANCE references `make architecture` | Not implemented | Medium |
| Platform in import-linter `root_packages` | `pyproject.toml` | High (fixed by studio rename) |
| `platform` excluded from ai_gateway contract sources | import-linter config | High — studio must be in contracts |
| Duplication risk | `check_architecture.py` vs `test_layers.py` | Low — mitigated by `_paths.py` |
| Weak dependency test | String match only in pyproject | Medium |

### Recommendations: architecture validation

| Finding | Action |
|---------|--------|
| `tests/architecture/` layout | **KEEP** — implement per Sprint 0 plan |
| Move import/package tests from `unit/` | **MOVE** to `tests/architecture/` |
| `tests/architecture/_paths.py` | **KEEP** — single source of truth |
| `make architecture` target | **KEEP** — wire in Makefile + CI |
| `test_dependencies.py` | **MERGE** string checks + document that import-linter runs in same gate |
| import-linter contracts | **KEEP** — expand in Sprint 1 (add `studio`, `bootstrap` rules) |
| `check_architecture.py` contracts checklist | **UPDATE** — remove `shared/contracts/` per contracts audit |
| Forbidden path: `src/shared/contracts/` | **ADD** to checklist (align with ADR-0026) |

### Proposed `make architecture` flow

```mermaid
flowchart LR
    makeArch["make architecture"]
    checkArch["check_architecture.py"]
    importLint["import_linter.py"]
    testArch["pytest tests/architecture/"]

    makeArch --> checkArch
    makeArch --> importLint
    makeArch --> testArch
```

**KEEP** this three-step gate. It separates fast filesystem checks from slower graph analysis and pytest.

---

## 3. Analysis: Development workflow (`development/`)

There is **no `development/` directory** in the repository. "Development" here means the **developer onboarding and environment contract**:

| Artifact | Role |
|----------|------|
| [`DEVELOPMENT.md`](../DEVELOPMENT.md) | Human-readable dev guide |
| `config/development.yaml` (planned) | Default local settings |
| `config/production.yaml` (planned) | Production defaults |
| `config/testing.yaml` (planned) | Pytest/CI settings |
| `PE_ENV` env var (planned) | Selects config file |
| `src/bootstrap/` (planned) | Composition root — settings, logging, DI |
| `Makefile` | Command surface |
| `.pre-commit-config.yaml` | Local hooks |
| `.github/workflows/ci.yml` | Remote CI |

### Why does it exist?

Provides a **repeatable, documented path** from clone → install → validate → contribute, without coupling application domain to environment details.

### Bounded contexts / consumers

| Consumer | Usage |
|----------|-------|
| Engineers | Setup, commands, conventions |
| CI | Implicit via Makefile (no `PE_ENV` today) |
| Bootstrap (planned) | Loads `config/{env}.yaml` |

Bounded contexts **must not** read YAML directly — only `bootstrap/settings.py` (Clean Architecture composition root). **Correct.**

### Required today?

| Item | Status | Required? |
|------|--------|-----------|
| `DEVELOPMENT.md` | Exists, stale | **Yes** — update during correction |
| `config/*.yaml` | Missing | **Yes** for bootstrap pattern |
| `bootstrap/` | Missing | **Yes** — replaces `shared/di`, `shared/infrastructure/logging` |
| `PE_ENV` | Not implemented | **Yes** — standard env selection |
| pre-commit | Exists | **KEEP** |
| `make ci` | Exists | **KEEP** — extend with `architecture` |

### Future sprint?

Bootstrap + config: Sprint 0 correction. Secrets management: later sprints (env vars only in Sprint 0 YAML).

### Can it be eliminated?

| Item | Eliminate? |
|------|------------|
| `DEVELOPMENT.md` | **No** — standard OSS/convention at repo root |
| `docs/development/` subfolder | **Not needed** — avoid doc fragmentation unless content grows large |
| `config/` YAML files | **No** — required for bootstrap/settings pattern |

### Premature abstraction?

| Item | Assessment |
|------|------------|
| Three YAML env files | **No** — minimal Sprint 0 schema (app + logging only) |
| Pydantic for settings | **Correctly postponed** — dataclasses + PyYAML in Sprint 0 |
| `docs/development/` as separate tree | **Premature** — keep single `DEVELOPMENT.md` |

### DEVELOPMENT.md drift (current vs planned)

| Topic | DEVELOPMENT.md today | Planned / Bible | Action |
|-------|------------------------|-----------------|--------|
| Platform folder | `src/platform/` | `src/studio/` | **UPDATE** |
| DI import | `from shared.di import Container` | `from bootstrap.container import ...` | **UPDATE** |
| Logging import | `shared.infrastructure.logging` | `bootstrap.logging` | **UPDATE** |
| `make architecture` | Not documented | Required gate | **ADD** |
| `PE_ENV` / config | Not documented | `config/{env}.yaml` | **ADD** |
| Platform stdlib hack | Documented | Removed after rename | **REMOVE** section |
| `scripts/` layout | Only `run_import_linter.py` | Four scripts | **UPDATE** |

### Architectural smells (development)

| Smell | Severity |
|-------|----------|
| Docs describe obsolete structure | **High** |
| GOVERNANCE says `make architecture` — not available | **High** |
| CI omits architecture gate | **High** |
| No environment config files | Medium (planned) |
| `conftest.py` duplicates platform hack + uses legacy shared paths | Medium |
| pre-commit runs full pytest on every commit | Low (acceptable Sprint 0) |
| Bible Ch. 20 omits `scripts/`, `config/`, `bootstrap/` | Medium — doc sync needed |

### Recommendations: development workflow

| Finding | Action |
|---------|--------|
| Root `DEVELOPMENT.md` | **KEEP** at repository root |
| `docs/development/` folder | **REMOVE** idea — not needed Sprint 0 |
| `config/{development,production,testing}.yaml` | **KEEP** — implement in Sprint 0 correction |
| `PE_ENV` default `development` | **KEEP** |
| Pytest sets `PE_ENV=testing` in conftest | **KEEP** |
| Bootstrap as sole config loader | **KEEP** — BCs must not import bootstrap (import-linter) |
| CI includes `make architecture` | **KEEP** — add when gate exists |
| Secrets in YAML | **FORBIDDEN** — keep env-var rule |

---

## Cross-cutting: Alignment with architecture principles

### DDD

Developer tooling is **not part of any bounded context**. It validates context boundaries — correct placement outside `src/`.

### Clean Architecture

| Layer | Tooling touchpoint |
|-------|-------------------|
| Domain | Must not import scripts, bootstrap, or config |
| Application | Same |
| Infrastructure | Same |
| Composition root | `bootstrap/` loads config — **only** wiring layer |
| Frameworks/drivers | Ruff, MyPy, pytest, import-linter — dev dependencies only |

### Hexagonal Architecture

Scripts and architecture tests are **meta-adapters** — they verify port/adapter boundaries (import-linter) and folder hexagon layout (check_architecture). They are not application ports.

### PE AI Studio Architecture Bible

| Bible rule | Tooling compliance |
|------------|-------------------|
| Ch. 19 — DI at composition root | Planned `bootstrap/` — **compliant when implemented** |
| Ch. 20 — folder organization | `check_architecture.py` enforces — **compliant when implemented** |
| ADR-0024 — no generic dump packages | Scripts are explicit, not catch-all — **compliant** |
| Governance — quality gates | **Partial** — `make ci` yes, `make architecture` no |

---

## Risks

| Risk | Impact | Mitigation |
|------|--------|------------|
| Sprint 0 correction not executed | Docs promise structure code lacks | Complete RFC → ADR → Implementação |
| `check_architecture.py` enforces obsolete `shared/contracts/` | False PASS on wrong architecture | Update checklist per contracts audit **before** Implementação |
| DEVELOPMENT.md drift | Engineers follow wrong imports | Update in same PR as bootstrap migration |
| Architecture gate missing from CI | Structural regressions merge | Add `make architecture` to CI with correction |
| Platform rename delayed | Platform hack persists in 3 files | Prioritize `studio/` rename |
| Duplicate checklist without `_paths.py` | test_layers vs check_architecture drift | **KEEP** shared `_paths.py` |
| Over-reliance on string-matching tests | import-linter config typos undetected | Run import-linter in `make architecture`, not only string asserts |

---

## Recommendations summary

| Area | Item | Action |
|------|------|--------|
| **scripts/** | Planned 4-script layout | **KEEP** |
| **scripts/** | `run_import_linter.py` | **REMOVE** (after `import_linter.py`) |
| **scripts/** | `check_architecture.py` checklist | **UPDATE** (no `shared/contracts/`) |
| **architecture** | `tests/architecture/` | **KEEP** — create |
| **architecture** | `tests/unit/test_package_imports.py` | **MOVE** → `test_imports.py` |
| **architecture** | `tests/unit/test_import_linter_contracts.py` | **MOVE** → `test_dependencies.py` |
| **architecture** | `tests/architecture/_paths.py` | **KEEP** |
| **architecture** | `make architecture` | **KEEP** — implement + CI |
| **architecture** | import-linter: add `studio`, forbid `bootstrap` from BCs | **POSTPONE** details to ADR-0023 |
| **development** | `DEVELOPMENT.md` at root | **KEEP** |
| **development** | `config/*.yaml` | **KEEP** — implement |
| **development** | `docs/development/` folder | **REMOVE** idea |
| **development** | Bootstrap migration | **KEEP** — per Sprint 0 plan |
| **development** | CI = `make ci` only | **MERGE** architecture into ci after gate exists |

---

## Proposed final structure

```
PE-AI-Studio/
├── DEVELOPMENT.md                 # Dev guide (updated)
├── Makefile                       # install, lint, test, architecture, ci
├── config/
│   ├── development.yaml
│   ├── production.yaml
│   └── testing.yaml
├── scripts/
│   ├── lint.py
│   ├── import_linter.py
│   ├── generate_tree.py
│   └── check_architecture.py
├── tests/
│   ├── architecture/
│   │   ├── _paths.py
│   │   ├── test_layers.py
│   │   ├── test_imports.py
│   │   └── test_dependencies.py
│   ├── unit/
│   │   └── test_bootstrap.py
│   ├── integration/
│   └── conftest.py
├── .github/workflows/ci.yml       # includes make architecture
└── src/
    └── bootstrap/                 # settings, logging, container, startup
```

### `check_architecture.py` checklist updates (required)

**Remove from required paths** (per contracts audit):

- `src/shared/contracts/` and all subpackages

**Add to forbidden paths:**

- `src/shared/contracts/`

**Update required paths:**

- `src/studio/` (not `src/platform/`)
- `src/bootstrap/`
- `src/shared/domain/events/{base,publisher,subscriber}.py`
- `src/shared/domain/types/ids.py`
- No `src/shared/contracts/`

---

## Migration plan

### Phase 1 — Documentation (no code)

| Step | Action |
|------|--------|
| 1 | CTO approves this review + shared contracts review |
| 2 | Update Sprint 0 correction plan: `check_architecture` checklist, remove contracts scaffold |
| 3 | ADR-0023: scripts + architecture test suite |
| 4 | ADR-0022: bootstrap + config (already planned) |

### Phase 2 — Implementação (Sprint 0 correction)

| Step | Action |
|------|--------|
| 1 | Rename `platform` → `studio` |
| 2 | Create `bootstrap/`, `config/*.yaml` |
| 3 | Create four scripts; remove `run_import_linter.py` |
| 4 | Create `tests/architecture/` + `_paths.py`; remove moved unit tests |
| 5 | Wire `make architecture`; extend `make ci` |
| 6 | Update CI workflow |
| 7 | Refresh `DEVELOPMENT.md`, `GOVERNANCE.md`, Bible Ch. 20 |
| 8 | Run `make architecture` + `make ci`; update `SPRINT_0_VALIDATION.md` |

### Phase 3 — Sprint 1

| Step | Action |
|------|--------|
| 1 | Expand import-linter layer contracts for `project_brain/domain` |
| 2 | Add domain isolation contract per IMPLEMENTATION_READINESS_REPORT D-10 |

---

## Validation performed

| Check | Result |
|-------|--------|
| `scripts/` file count | 1 (`run_import_linter.py`) |
| `tests/architecture/` exists | **No** |
| `config/` exists | **No** |
| `make architecture` in Makefile | **No** |
| CI architecture step | **No** |
| Source code modified | **No** (audit only) |

---

## Final approval status

| Item | Status |
|------|--------|
| Architectural audit complete | **Yes** |
| Planned `scripts/` layout approved | **Recommended KEEP** |
| Planned `tests/architecture/` approved | **Recommended KEEP** |
| Planned `config/` + bootstrap dev workflow | **Recommended KEEP** |
| `docs/development/` folder | **Not recommended** |
| Update Sprint 0 plan checklists | **Required before Implementação** |
| **CTO approval** | **PENDING** |
| **Proceed to Sprint 0 Implementação** | **Blocked until ADRs + this review approved** |

---

## Document history

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-07-22 | Initial audit: scripts/, architecture validation, development workflow |

---

**Approval**

| Role | Decision | Name | Date |
|------|----------|------|------|
| CTO | ☐ Approve developer tooling plan | | |
| CTO | ☐ Request changes | | |
| Engineering Lead | Audit complete | | 2026-07-22 |
