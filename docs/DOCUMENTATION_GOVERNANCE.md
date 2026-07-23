# Documentation Governance

**Version:** 1.0  
**Date:** 2026-07-22  
**Status:** Official documentation freshness authority  
**Audience:** Architects, senior engineers, technical leads, reviewers

This document is the **authoritative reference for documentation freshness** at PE AI Studio. It complements [GOVERNANCE.md](GOVERNANCE.md) (process and hierarchy) with metadata standards, review workflows, and the Documentation Gate.

**Related:** [IMPLEMENTATION_VERSION.md](IMPLEMENTATION_VERSION.md) · [DOCUMENTATION_MANIFEST.yaml](DOCUMENTATION_MANIFEST.yaml) · [Architecture Index](architecture/README.md)

---

## Document Metadata

| Field | Value |
|-------|-------|
| **Version** | 1.0 |
| **Status** | Active |
| **Architecture Version** | 1.0 |
| **Implementation Version** | Sprint 1.4 |
| **Related Sprint** | 1.4 |
| **Related ADRs** | ADR-0020, ADR-0023, ADR-0026 |
| **Owner** | Architecture team |
| **Last Reviewed** | 2026-07-22 |

---

## 1. Purpose

Prevent architecture documentation from drifting from implementation. Every Tier-1 living architecture document carries **Document Metadata** that is machine-validated by `make docs-check`.

**Scope:** Tier-1 documents listed in [DOCUMENTATION_MANIFEST.yaml](DOCUMENTATION_MANIFEST.yaml). Tier-2 frozen specs (Bible, Constitution) and historical audits follow reduced rules (see §3).

---

## 2. Document Metadata Standard

Insert immediately after the `# Title` heading:

```markdown
## Document Metadata

| Field | Value |
|-------|-------|
| **Version** | 1.0 |
| **Status** | Active |
| **Architecture Version** | 1.0 |
| **Implementation Version** | Sprint 1.4 |
| **Related Sprint** | 1.4 |
| **Related ADRs** | ADR-0001, ADR-0025 |
| **Owner** | Architecture team |
| **Last Reviewed** | 2026-07-22 |
```

### Required fields (Tier-1)

| Field | Rule |
|-------|------|
| **Version** | Document revision; bump on substantive edit |
| **Status** | See §2.1 |
| **Architecture Version** | Platform spec version (currently `1.0`) |
| **Implementation Version** | Must match [IMPLEMENTATION_VERSION.md](IMPLEMENTATION_VERSION.md) when Status = Active |
| **Related Sprint** | Sprint that last validated the doc against code |
| **Related ADRs** | Comma-separated ADR IDs cited by this document |
| **Owner** | Team or role accountable for freshness |
| **Last Reviewed** | ISO date (`YYYY-MM-DD`) of last accuracy review |

### 2.1 Status enum

| Status | Meaning | Implementation Version sync |
|--------|---------|----------------------------|
| **Active** | Current living reference | Required |
| **Approved** | Gate or authorization record | Optional |
| **Historical** | Audit snapshot — do not update content | No |
| **Superseded** | Replaced — link to successor | No |
| **Draft** | In review | No |

---

## 3. Document tiers

| Tier | Documents | Metadata |
|------|-----------|----------|
| **T1 — Living architecture** | `docs/architecture/*.md`, `docs/c4/*.md`, `GOVERNANCE.md`, this document | All 8 fields |
| **T2 — Frozen specification** | Bible, Constitution | Version, Status, Architecture Version, Last Reviewed |
| **T3 — Gate / sprint reports** | `SPRINT_*_VALIDATION.md`, `IMPLEMENTATION_READINESS_REPORT.md` | Version, Status, Implementation Version, Related Sprint |
| **T4 — Historical audits** | `*_ARCHITECTURE_REVIEW.md`, `*_MIGRATION_REPORT.md` | Status: Historical only |
| **T5 — ADRs** | `adr/*.md` | Existing ADR format |

---

## 4. Documentation Ownership

| Document class | Owner | Update trigger |
|----------------|-------|----------------|
| Tier-1 layer docs | Layer owner (see [GOVERNANCE.md](GOVERNANCE.md) §9) | ADR acceptance; code structure change |
| C4 Model | Architecture team | Structural ADR; sprint close |
| GOVERNANCE | Chief architect | Governance version bump |
| DOCUMENTATION_GOVERNANCE | Chief architect | Freshness policy change |
| IMPLEMENTATION_VERSION | Tech lead | Sprint close |
| ADRs | Decision author | RFC → acceptance workflow |
| Sprint validation | Tech lead | Sprint close |

---

## 5. Review workflows

### 5.1 Architecture Review

**Trigger:** PR touching `src/` or `tests/`

| Step | Action |
|------|--------|
| 1 | Verify ADR exists for architectural change |
| 2 | Run `make ci` |
| 3 | Confirm layer boundaries and port placement ([ADR-0027](../adr/0027-repository-port-placement.md)) |
| 4 | Update affected Tier-1 docs if structure changed |

**Gate:** `make ci`

### 5.2 Documentation Review

**Trigger:** PR touching `docs/` or `adr/`

| Step | Action |
|------|--------|
| 1 | Run `make docs-check` |
| 2 | Update metadata `Last Reviewed` and `Version` when content changes |
| 3 | Add new ADR IDs to `Related ADRs` when ADR accepted |
| 4 | Verify links and sprint references |

**Gate:** `make docs-check`

### 5.3 Sprint Closing Review

**Trigger:** Sprint close

| Step | Action |
|------|--------|
| 1 | Update [IMPLEMENTATION_VERSION.md](IMPLEMENTATION_VERSION.md) |
| 2 | Refresh `Last Reviewed` on all Active Tier-1 documents |
| 3 | Run `make docs-check` — resolve errors before sprint sign-off |
| 4 | Publish sprint validation report |
| 5 | Write freshness phase report if governance changed |

**Gate:** `make docs-check` (mandatory at sprint close)

### 5.4 ADR Review

**Trigger:** ADR acceptance

| Step | Action |
|------|--------|
| 1 | Add entry to [adr/README.md](../adr/README.md) |
| 2 | Update `Related ADRs` in affected Tier-1 documents |
| 3 | Update Bible/C4/layer content in same or follow-up PR |
| 4 | Never edit accepted ADR decision text — supersede with new ADR |

### 5.5 Documentation Gate

**Question:** Does documentation accurately describe implementation and link integrity?

```bash
make docs-check
```

| Check | Detects |
|-------|---------|
| Metadata block | Missing or incomplete headers |
| Implementation Version | Mismatch with registry |
| Related ADRs | Missing files or index gaps |
| Markdown links | Broken internal references |
| Stale markers | False implementation claims (warnings) |
| Obsolete sprint refs | Outdated sprint statements (warnings) |

**Phase 1:** Local + sprint-close gate; optional CI warning (`continue-on-error: true`). **Not blocking** GitHub Actions yet.

---

## 6. Architecture Gate vs Documentation Gate

| Gate | Command | Validates |
|------|---------|-----------|
| **Architecture Gate** | `make ci` | Code boundaries, tests, import-linter |
| **Documentation Gate** | `make docs-check` | Doc metadata, links, ADR refs, drift markers |

Future: `make architecture` joins Architecture Gate per [ADR-0023](../adr/0023-developer-tooling-architecture-tests.md).

---

## 7. Review cadence

| Event | Action | Owner |
|-------|--------|-------|
| Every PR (architecture impact) | Update affected Tier-1 docs + `Last Reviewed` | Author |
| ADR accepted | `Related ADRs` + affected doc content | ADR author |
| Sprint close | Full Tier-1 metadata refresh + `IMPLEMENTATION_VERSION` | Tech lead |
| Quarterly | T2 frozen docs — link audit only | Architect |
| Historical docs | Never updated — Status remains Historical | — |

### Anti-drift PR rule

If a PR changes `src/` structure, layer boundaries, ports, or public API, it **must** include updates to affected Tier-1 documentation in the same PR or be blocked at Documentation Review.

---

## 8. ADR–documentation sync

```mermaid
flowchart TD
    adr[ADR Accepted]
    index[Update adr/README.md]
    t1[Update Tier-1 Related ADRs]
    content[Update layer/C4 content]
    gate[make docs-check]
    adr --> index
    adr --> t1
    adr --> content
    t1 --> gate
    content --> gate
```

---

## 9. Phase 1 rollout

| Rule | Phase 1 |
|------|---------|
| Local execution | `make docs-check` before doc PRs |
| Sprint closing | Mandatory full pass |
| CI | Optional warning step only |
| Blocking CI | Phase 2 (future) |

---

## Document History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-07-22 | Initial documentation freshness authority — Phase 1 |
