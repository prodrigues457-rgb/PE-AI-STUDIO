# Architecture Quality Gates

**Version:** 2.0  
**Date:** 2026-07-22  
**Status:** Active  
**Audience:** Architects, engineers, release managers, reviewers  
**Owner:** Chief architect

Permanent quality gates for PE AI Studio. Each gate defines **Purpose, Owner, Frequency, Inputs, Outputs, and Blocking Criteria**. Gates are mandatory by tier — no merge or release without satisfying applicable gates.

**Related:** [GOVERNANCE](GOVERNANCE.md) · [ENGINEERING_MANUAL](ENGINEERING_MANUAL.md) · [QUALITY_GATES_REGISTRY](governance/QUALITY_GATES_REGISTRY.md) · [DOCUMENTATION_GOVERNANCE](DOCUMENTATION_GOVERNANCE.md) · [TESTING_STRATEGY](testing/TESTING_STRATEGY.md) · [Quality Gates Report](QUALITY_GATES_REPORT.md) · [ADR-0023](../adr/0023-developer-tooling-architecture-tests.md) · [Repository Release Guide](../REPOSITORY_RELEASE_GUIDE.md)

---

## Document Metadata

| Field                      | Value                                  |
| -------------------------- | -------------------------------------- |
| **Version**                | 2.0                                    |
| **Status**                 | Active                                 |
| **Architecture Version**   | 1.0                                    |
| **Implementation Version** | Sprint 1.4                             |
| **Related Sprint**         | 1.4                                    |
| **Related ADRs**           | ADR-0001, ADR-0023, ADR-0026, ADR-0027 |
| **Owner**                  | Chief architect                        |
| **Last Reviewed**          | 2026-07-22                             |

---

## 1. Gate System Overview

```mermaid
flowchart TB
    subgraph change [Every Change]
        ADR[ADR Gate]
        CI[CI Gate]
    end
    subgraph ci_children [CI Gate composes]
        DEP[Dependency Rule Gate]
        IMP[Import Linter Gate]
        ARCH[Architecture Tests Gate]
        COV[Coverage Gate]
    end
    subgraph sprint [Sprint Close]
        DOC[Documentation Gate]
    end
    subgraph release [Release]
        REL[Release Gate]
    end
    ADR --> CI
    CI --> DEP
    CI --> IMP
    CI --> ARCH
    CI --> COV
    DOC --> REL
    CI --> REL
```

| Tier                   | Gates                                                               | Trigger                        |
| ---------------------- | ------------------------------------------------------------------- | ------------------------------ |
| **Pre-implementation** | ADR Gate                                                            | Before architectural code      |
| **Every merge**        | CI Gate (+ Dependency, Import Linter, Architecture Tests, Coverage) | PR / push                      |
| **Docs / sprint**      | Documentation Gate                                                  | PR touching docs; sprint close |
| **Release**            | Release Gate                                                        | Tag + merge to `main`          |

---

## 2. Gate Definitions

### 2.1 ADR Gate

| Attribute             | Definition                                                                                                                                                                                                                                                                                                                                         |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Purpose**           | Ensure every architectural or structural change is decided, recorded, and traceable **before** implementation                                                                                                                                                                                                                                      |
| **Owner**             | Engineering architecture (ADR author); chief architect approves frozen-boundary ADRs                                                                                                                                                                                                                                                               |
| **Frequency**         | Before implementation starts; verified on every architecture-impacting PR                                                                                                                                                                                                                                                                          |
| **Inputs**            | Change proposal; affected Bible chapters; existing ADR registry; GOVERNANCE §6 checklist                                                                                                                                                                                                                                                           |
| **Outputs**           | Accepted ADR in `adr/`; entry in `adr/README.md`; updated `Related ADRs` in Tier-1 docs                                                                                                                                                                                                                                                            |
| **Blocking criteria** | **Block** merge if PR changes layer structure, BC boundaries, port placement, forbidden packages, or frozen v1.0 scope without Accepted ADR. **Block** if accepted ADR decision text is edited (supersede with new ADR). **Block** if frozen Bible boundary changed without CTO approval. **Allow** docs-only PR implementing already-Accepted ADR |

**Validation:** Manual PR checklist ([GOVERNANCE §7](GOVERNANCE.md#7-architecture-review-workflow)). No automated ADR linter today.

---

### 2.2 Documentation Gate

| Attribute             | Definition                                                                                                                                                                                                                                     |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Purpose**           | Prevent architecture documentation drift; enforce metadata, link integrity, and ADR traceability on Tier-1 living documents                                                                                                                    |
| **Owner**             | Architecture team / document owner per [DOCUMENTATION_GOVERNANCE §4](DOCUMENTATION_GOVERNANCE.md#4-documentation-ownership)                                                                                                                    |
| **Frequency**         | Every PR touching `docs/` or `adr/`; **mandatory** at sprint close                                                                                                                                                                             |
| **Inputs**            | [DOCUMENTATION_MANIFEST.yaml](DOCUMENTATION_MANIFEST.yaml); [IMPLEMENTATION_VERSION.md](IMPLEMENTATION_VERSION.md); Tier-1 doc set; ADR index                                                                                                  |
| **Outputs**           | Pass/fail report from checker; warnings for stale implementation claims                                                                                                                                                                        |
| **Blocking criteria** | **Block** on errors: missing metadata, broken internal links, Implementation Version mismatch (Active docs), missing ADR files, invalid Status enum. **Block at sprint close** on any warning. **CI today:** warn-only until Phase 2 promotion |

**Command:**

```bash
make docs-check
```

---

### 2.3 Import Linter Gate

| Attribute             | Definition                                                                                                                                                                                                                                           |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Purpose**           | Machine-enforce bounded-context and cross-engine **package-level** import boundaries                                                                                                                                                                 |
| **Owner**             | Architecture team; CI pipeline                                                                                                                                                                                                                       |
| **Frequency**         | Every PR; every CI run                                                                                                                                                                                                                               |
| **Inputs**            | `[tool.importlinter]` in `pyproject.toml`; `scripts/run_import_linter.py`                                                                                                                                                                            |
| **Outputs**           | Pass/fail per contract; zero forbidden import paths                                                                                                                                                                                                  |
| **Blocking criteria** | **Block** if any import-linter contract fails. Current contracts: (1) BCs must not import `ai_gateway`; (2) `atlas` must not import `design_critic` directly. **Block** when new contracts added (e.g. `project_brain/domain` isolation) if violated |

**Command:**

```bash
make import-lint
```

---

### 2.4 Architecture Tests Gate

| Attribute             | Definition                                                                                                                                                                                                                                                                             |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Purpose**           | Verify repository **structure**, forbidden paths, and scaffold integrity beyond import-linter — filesystem and smoke tests per [ADR-0023](../adr/0023-developer-tooling-architecture-tests.md)                                                                                         |
| **Owner**             | Architecture team                                                                                                                                                                                                                                                                      |
| **Frequency**         | Every PR once gate is active; every CI run when in `make ci`                                                                                                                                                                                                                           |
| **Inputs**            | `tests/architecture/` suite; `scripts/check_architecture.py`; shared path manifest (`_paths.py`)                                                                                                                                                                                       |
| **Outputs**           | pytest pass/fail for architecture tests; forbidden-path scan result                                                                                                                                                                                                                    |
| **Blocking criteria** | **Block** if any architecture test fails. **Block** if forbidden paths exist: `src/shared/contracts/`, `src/shared/utils/`, etc. per ADR-0026/0024. **Today:** gate **not active** — ADR-0023 Implementação pending; partial coverage via `tests/unit/test_import_linter_contracts.py` |

**Command (planned):**

```bash
make architecture
# check_architecture.py + pytest tests/architecture/
```

**Planned tests ([ADR-0023](../adr/0023-developer-tooling-architecture-tests.md)):**

| Test module            | Validates                     |
| ---------------------- | ----------------------------- |
| `test_layers.py`       | Required folder scaffold      |
| `test_imports.py`      | Package import smoke          |
| `test_dependencies.py` | Import-linter config presence |

---

### 2.5 Coverage Gate

| Attribute             | Definition                                                                                                                                                                                                                                                      |
| --------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Purpose**           | Maintain regression safety; enforce minimum test discipline on domain and application code                                                                                                                                                                      |
| **Owner**             | Engineering / tech lead                                                                                                                                                                                                                                         |
| **Frequency**         | Every CI run; evaluated at sprint close                                                                                                                                                                                                                         |
| **Inputs**            | `tests/` suite; `pytest` + `pytest-cov`; `[tool.coverage]` in `pyproject.toml`                                                                                                                                                                                  |
| **Outputs**           | Test pass/fail; coverage report when `--cov` enabled                                                                                                                                                                                                            |
| **Blocking criteria** | **Block** if any test fails. **Block** (PR review) if new domain/application code lacks tests. **Threshold:** `[tool.coverage.report] fail_under` — **0 today (advisory)**; target ≥90% domain lines per Sprint 1 readiness; promote incrementally post Phase 2 |

**Command:**

```bash
make test
pytest --cov=src --cov-report=term-missing   # explicit coverage
```

**Baseline:** 142 tests passing (Sprint 1.4).

---

### 2.6 Dependency Rule Gate

| Attribute             | Definition                                                                                                                                                                                                                                                  |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Purpose**           | Enforce Clean Architecture **dependency direction** — dependencies point inward; domain remains framework-free                                                                                                                                              |
| **Owner**             | CI pipeline; architecture reviewer                                                                                                                                                                                                                          |
| **Frequency**         | Every PR; every CI run                                                                                                                                                                                                                                      |
| **Inputs**            | `src/` package graph; [ADR-0001](../adr/0001-clean-architecture-layers.md); layer documentation dependency rules                                                                                                                                            |
| **Outputs**           | MyPy strict pass; future layer-specific import-linter contracts                                                                                                                                                                                             |
| **Blocking criteria** | **Block** on MyPy errors in `src/`. **Block** (review) if domain imports infrastructure, FastAPI, ORM, or other BCs. **Block** (review) if presentation imports persistence/ORM directly. **Block** when domain isolation import contract added if violated |

**Command:**

```bash
make typecheck
```

---

### 2.7 CI Gate

| Attribute             | Definition                                                                                                                                                                                                                                                |
| --------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Purpose**           | Single mandatory pre-merge aggregate — all automated code quality gates must pass together                                                                                                                                                                |
| **Owner**             | Engineering / DevOps                                                                                                                                                                                                                                      |
| **Frequency**         | Every PR; every push to `main`/`develop`; local before push                                                                                                                                                                                               |
| **Inputs**            | Source tree; dev dependencies; all child gate configs                                                                                                                                                                                                     |
| **Outputs**           | Green or red pipeline                                                                                                                                                                                                                                     |
| **Blocking criteria** | **Block merge** if any step fails. **Current `make ci`:** lint (Ruff), format check, typecheck (MyPy), test (pytest), import-lint. **Planned:** + architecture tests, + docs-check (blocking). **Block** when Documentation Gate promoted to CI hard fail |

**Command:**

```bash
make ci
```

**GitHub Actions:** mirrors `make ci`; Documentation Gate runs warn-only ([`.github/workflows/ci.yml`](../.github/workflows/ci.yml)).

---

### 2.8 Release Gate

| Attribute             | Definition                                                                                                                                                                                                                                                                                                                   |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Purpose**           | Ensure tagged releases meet architecture, documentation, validation, and quality standards                                                                                                                                                                                                                                   |
| **Owner**             | Tech lead + chief architect                                                                                                                                                                                                                                                                                                  |
| **Frequency**         | Architecture releases (`arch-v*.*.*`); implementation releases (`v*.*.*`); sprint close                                                                                                                                                                                                                                      |
| **Inputs**            | Sprint validation report; release checklists; all upstream gates green on release commit                                                                                                                                                                                                                                     |
| **Outputs**           | Annotated git tag; updated IMPLEMENTATION_VERSION; release notes (when CHANGELOG adopted)                                                                                                                                                                                                                                    |
| **Blocking criteria** | **Block tag** if CI Gate not green. **Block** if Documentation Gate errors. **Block** if sprint validation report missing. **Block** if ADR Gate violations in release diff. **Architecture release (`arch-v*`)** requires Closure Gate criteria. **Implementation release (`v*`)** requires phase/sprint Definition of Done |

**Checklists:** [Repository Release Guide §11–13](../REPOSITORY_RELEASE_GUIDE.md)

---

## 3. Gate Matrix

| Gate               | Command / process    | PR block     | Sprint block | Release block | Automated |
| ------------------ | -------------------- | ------------ | ------------ | ------------- | --------- |
| ADR                | Checklist            | Yes (arch)   | —            | Yes           | No        |
| Documentation      | `make docs-check`    | Errors yes   | Yes          | Yes           | Yes       |
| Import Linter      | `make import-lint`   | Yes          | —            | Yes           | Yes       |
| Architecture Tests | `make architecture`* | Yes*         | —            | Yes*          | Planned   |
| Coverage           | `make test`          | Failures yes | Advisory     | Yes           | Partial   |
| Dependency Rule    | `make typecheck`     | Yes          | —            | Yes           | Yes       |
| CI                 | `make ci`            | Yes          | Yes          | Yes           | Yes       |
| Release            | Checklist + tag      | —            | —            | Yes           | No        |

\* Not active until ADR-0023 Implementação

---

## 4. CI Composition (target state)

```bash
make ci:
  lint              # Ruff
  format-check      # Ruff
  typecheck         # Dependency Rule Gate
  test              # Coverage Gate (pass/fail)
  import-lint       # Import Linter Gate
  architecture      # Architecture Tests Gate (planned)
  docs-check        # Documentation Gate (Phase 2 — blocking)
```

---

## 5. Promotion Roadmap

| Phase                 | Gate change                                                                                      | Target                   |
| --------------------- | ------------------------------------------------------------------------------------------------ | ------------------------ |
| **Phase 1 (current)** | Documentation Gate local; CI warn-only                                                           | Sprint 1.4               |
| **Phase 2**           | Documentation Gate blocking in CI; add to `make ci`                                              | Sprint 2 close           |
| **Phase 3**           | Architecture Tests Gate active ([ADR-0023](../adr/0023-developer-tooling-architecture-tests.md)) | Phase 7 / tooling sprint |
| **Phase 4**           | Coverage `fail_under` ≥ 80% on `atlas/project_brain/domain`                                      | Post Phase 2             |
| **Phase 5**           | ADR presence check (PR bot or script)                                                            | Future                   |

---

## 6. Escalation

| Situation                        | Action                                                       |
| -------------------------------- | ------------------------------------------------------------ |
| Gate failure + urgent hotfix     | CTO-approved bypass; follow-up PR within 24h                 |
| ADR Gate + frozen Bible conflict | CTO approval required                                        |
| Documentation false positive     | Update manifest stale patterns; document in freshness report |
| CI infrastructure failure        | Retry; attach local `make ci` evidence to PR                 |

Permanent gate bypass requires governance version bump or ADR.

---

## References

- [QUALITY_GATES_REPORT.md](QUALITY_GATES_REPORT.md)
- [DOCUMENTATION_GOVERNANCE.md](DOCUMENTATION_GOVERNANCE.md)
- [GOVERNANCE.md](GOVERNANCE.md) §12

---

## Document History

| Version | Date       | Changes                                                            |
| ------- | ---------- | ------------------------------------------------------------------ |
| 1.0     | 2026-07-22 | Initial eight gates                                                |
| 2.0     | 2026-07-22 | Architecture Tests as distinct gate; standardized attribute tables |
