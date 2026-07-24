# PE AI Studio — Repository Release Guide

**Version:** 2.0  
**Date:** 2026-07-22  
**Status:** Active  
**Audience:** Architects, engineers, release managers, DevOps  
**Authority:** Official repository governance — post Architecture Documentation v1.3.2 approval

**Related:** [GOVERNANCE](docs/GOVERNANCE.md) · [Release Engineering Architecture](docs/engineering/RELEASE_ENGINEERING_ARCHITECTURE.md) (ENG08) · [DOCUMENTATION_GOVERNANCE](docs/DOCUMENTATION_GOVERNANCE.md) · [ARCHITECTURE_QUALITY_GATES](docs/ARCHITECTURE_QUALITY_GATES.md) · [Repository Release Report](docs/REPOSITORY_RELEASE_REPORT.md) · [Roadmap 2.0](docs/ROADMAP_2_0.md)

---

## 1. Purpose

This guide establishes **permanent repository governance** for PE AI Studio. Architecture v1.0 and Documentation v1.3.2 are approved. This sprint transitions the repository from architecture documentation mode to **production-ready release discipline**.

**Scope:** Git lifecycle, versioning, branching, merging, tagging, rollback, and release workflows. **No application code** — repository governance only.

---

## 2. Repository Lifecycle

```mermaid
flowchart LR
    subgraph init [Initialization]
        A[Scaffold] --> B[Architecture Gate]
    end
    subgraph active [Active Development]
        B --> C[Feature branches]
        C --> D[develop integration]
        D --> E[release/* stabilization]
    end
    subgraph release [Release]
        E --> F[main + tag]
        F --> G[Production baseline]
    end
    subgraph maintain [Maintenance]
        G --> H[hotfix/*]
        H --> F
        G --> I[experiment/* optional]
    end
```

| Stage                       | Description                               | Current state       |
| --------------------------- | ----------------------------------------- | ------------------- |
| **Initialization**          | Scaffold, CI, ADRs, Bible                 | Complete (Sprint 0) |
| **Architecture approval**   | Docs v1.3.2, authority reconciliation     | **Complete**        |
| **First arch release**      | `arch-v1.0.0` on `main`                   | **Pending merge**   |
| **Implementation releases** | SemVer tags on `main`                     | Phase 2+            |
| **Production**              | Protected `main`, remote, rollback policy | **Pending remote**  |

---

## 3. Versioning Strategy (SemVer)

Two **independent** version streams:

### 3.1 Architecture version

| Attribute              | Value                                          |
| ---------------------- | ---------------------------------------------- |
| **Current**            | Architecture v1.0 (Bible frozen, CTO-approved) |
| **Documentation gate** | v1.3.2 (Closure Gate GO)                       |
| **Git tag family**     | `arch-v{major}.{minor}.{patch}`                |
| **First release**      | **`arch-v1.0.0`** — Architecture Release 1.0.0 |

Architecture tags mark **documentation and governance corpus** milestones. They do not require runnable implementation beyond what validation reports describe.

### 3.2 Implementation version (SemVer)

| Tag                  | Meaning           | Example  |
| -------------------- | ----------------- | -------- |
| `vMAJOR.MINOR.PATCH` | Runnable codebase | `v1.0.0` |

| Bump      | When                                                               |
| --------- | ------------------------------------------------------------------ |
| **MAJOR** | Breaking domain/API contract; Constitution-level change → `v2.0.0` |
| **MINOR** | Roadmap phase delivery (Phase 2 = `v1.1.0`)                        |          |
| **PATCH** | Bug fix, doc correction, hotfix                                    | `v1.0.1` |

**Alignment with [Roadmap 2.0](docs/ROADMAP_2_0.md):**

| Phase                        | Tag      |
| ---------------------------- | -------- |
| 1 — Project Brain Foundation | `v1.0.0` |
| 2 — Persistence              | `v1.1.0` |
| 3 — Events                   | `v1.2.0` |
| …                            | …        |
| 7 — Production               | `v2.0.0` |

### 3.3 Documentation version

| Document class           | Version field | Authority         |
| ------------------------ | ------------- | ----------------- |
| Bible                    | 1.0 (frozen)  | CTO               |
| GOVERNANCE               | 2.1           | Chief architect   |
| DOCUMENTATION_GOVERNANCE | 1.0           | Chief architect   |
| Layer docs               | Per metadata  | Architecture team |
| Closure Gate             | v1.3.2        | Audit record      |

**Implementation Version registry:** [IMPLEMENTATION_VERSION.md](docs/IMPLEMENTATION_VERSION.md) — updated at every sprint close.

---

## 4. Branch Model

PE AI Studio adopts **GitFlow-adapted** branching: `main` for releases, `develop` for integration.

```mermaid
gitGraph
    commit id: "main baseline"
    branch develop
    checkout develop
    commit id: "integrate"
    branch feature/s2-sqlite
    checkout feature/s2-sqlite
    commit id: "adapter"
    checkout develop
    merge feature/s2-sqlite
    branch release/v1.1.0
    checkout release/v1.1.0
    commit id: "stabilize"
    checkout main
    merge release/v1.1.0 tag: "v1.1.0"
    checkout develop
    merge release/v1.1.0
```

### 4.1 `main`

| Rule           | Detail                                                    |
| -------------- | --------------------------------------------------------- |
| **Purpose**    | Production-ready, tagged release history                  |
| **Protection** | No direct push; PR or release merge only                  |
| **CI**         | `make ci` required; `make docs-check` required at release |
| **Contents**   | Only merged, validated work                               |

Every commit on `main` must be releasable or immediately followed by a release tag.

### 4.2 `develop`

| Rule             | Detail                                         |
| ---------------- | ---------------------------------------------- |
| **Purpose**      | Integration branch for next release            |
| **Created from** | `main` at Architecture Release 1.0.0 bootstrap |
| **Merge target** | `feature/*`, `experiment/*` (if promoted)      |
| **Merge source** | `release/*` back-merge after release           |
| **CI**           | `make ci` required on merge                    |

`develop` may be temporarily ahead of `main` during active phase delivery.

### 4.3 `feature/*`

| Rule             | Detail                            |
| ---------------- | --------------------------------- |
| **Purpose**      | Sprint stories, cohesive features |
| **Created from** | `develop`                         |
| **Merged to**    | `develop` via PR                  |
| **Lifetime**     | Delete after merge                |

**Naming:**

```
feature/{scope}-{short-slug}
sprint-{N}/{story}-{short-slug}    # legacy — migrate to feature/*
```

**Examples:**

- `feature/persistence-sqlite-adapter`
- `feature/sprint-2-sqlite-repository`
- `feature/api-expose-record-decision`

**Rules:**

- One cohesive story per branch
- Rebase on `develop` before PR if behind
- Conventional Commits required

### 4.4 `release/*`

| Rule                | Detail                                                             |
| ------------------- | ------------------------------------------------------------------ |
| **Purpose**         | Stabilize version before tag                                       |
| **Created from**    | `develop`                                                          |
| **Merged to**       | `main` **and** `develop`                                           |
| **Allowed changes** | Bug fixes, release notes, version bumps only — **no new features** |

**Naming:**

```
release/v{major}.{minor}.{patch}
release/arch-v{major}.{minor}.{patch}
```

**Examples:**

- `release/arch-v1.0.0` — Architecture Release 1.0.0
- `release/v1.1.0` — Phase 2 persistence

### 4.5 `hotfix/*`

| Rule             | Detail                         |
| ---------------- | ------------------------------ |
| **Purpose**      | Urgent fix on released version |
| **Created from** | Tag on `main` (e.g. `v1.0.0`)  |
| **Merged to**    | `main` **and** `develop`       |
| **Tag**          | Patch bump (`v1.0.1`)          |

**Naming:** `hotfix/{short-slug}`

**Example:** `hotfix/import-linter-platform-shadow`

### 4.6 `experiment/*`

| Rule             | Detail                                                    |
| ---------------- | --------------------------------------------------------- |
| **Purpose**      | Spikes, prototypes, ADR feasibility — **may never merge** |
| **Created from** | `develop`                                                 |
| **Merged to**    | `develop` only if promoted via ADR + PR                   |
| **Lifetime**     | Delete after 30 days if abandoned                         |

**Naming:** `experiment/{topic}`

**Examples:**

- `experiment/sqlalchemy-async-session`
- `experiment/graphql-presentation-layer`

**Rules:**

- No release tags from experiment branches
- CI encouraged but not blocking
- Document outcome in ADR or close as "abandoned"

### 4.7 Legacy branches (retire at Architecture Release 1.0.0)

| Branch                                   | Action                                       |
| ---------------------------------------- | -------------------------------------------- |
| `sprint-1-approved`                      | Delete after merge (duplicate of old `main`) |
| `sprint-1/1.1a-shared-domain-foundation` | Merge to `main` + `develop`; delete          |

---

## 5. Merge Strategy

| Branch type                     | Merge method                                 | Rationale                           |
| ------------------------------- | -------------------------------------------- | ----------------------------------- |
| `feature/*` → `develop`         | **Squash merge** (preferred) or merge commit | Clean history; one commit per story |
| `experiment/*` → `develop`      | Merge commit                                 | Preserve spike history if promoted  |
| `release/*` → `main`            | **Merge commit**                             | Preserve release boundary           |
| `release/*` → `develop`         | Merge commit                                 | Back-merge fixes                    |
| `hotfix/*` → `main` + `develop` | Merge commit                                 | Traceable patch lineage             |

**Forbidden:**

- Force push to `main` or `develop`
- Rebase shared branches (`main`, `develop`)
- Merge to `main` without CI green

**PR requirements:**

- 1 approval (architecture-impacting: architect approval)
- `make ci` green
- `make docs-check` if `docs/` or `adr/` touched
- ADR Gate satisfied for structural changes

---

## 6. Tag Strategy

### 6.1 Annotated tags only

```bash
git tag -a arch-v1.0.0 -m "Architecture Release 1.0.0 — Documentation v1.3.2 Gate GO"
git tag -a v1.0.0 -m "Phase 1 — Project Brain four-layer stack (142 tests)"
```

Never use lightweight tags for releases.

### 6.2 Tag families

| Family         | Example             | When                                          |
| -------------- | ------------------- | --------------------------------------------- |
| Architecture   | `arch-v1.0.0`       | Documentation closure; Bible/ADR/C4 milestone |
| Implementation | `v1.0.0`            | Runnable sprint/phase close                   |
| Legacy sprint  | `sprint-1-complete` | **Historical only** — do not create new       |

### 6.3 Tag signing (recommended)

Sign release tags when GPG configured:

```bash
git tag -s arch-v1.0.0 -m "Architecture Release 1.0.0"
```

---

## 7. Rollback Strategy

### 7.1 Implementation rollback

| Scenario              | Action                                                                |
| --------------------- | --------------------------------------------------------------------- |
| Bad release on `main` | Create `hotfix/*` from previous tag; or revert merge commit on `main` |
| Bad tag (not pushed)  | `git tag -d v1.0.1`; fix; re-tag                                      |
| Bad tag (pushed)      | **Never delete public tags** — release `v1.0.2` hotfix forward        |

### 7.2 Documentation rollback

Architecture docs are version-controlled. Rollback = revert commit on `main` + patch tag `arch-v1.0.1`.

### 7.3 Emergency bypass

CTO-approved bypass of CI gate permitted for production incident only. Requirements:

1. Document in incident report
2. Follow-up PR within 24 hours
3. Post-incident `make ci` green

### 7.4 Never do

- `git push --force` to `main` or `develop`
- `git reset --hard` on shared branches
- Amend published release tags

---

## 8. Release Strategy

| Release type       | Branch                          | Tag           | Validation                       |
| ------------------ | ------------------------------- | ------------- | -------------------------------- |
| **Architecture**   | `release/arch-v*` → `main`      | `arch-v*.*.*` | Closure Gate + `make docs-check` |
| **Implementation** | `release/v*` → `main`           | `v*.*.*`      | Sprint validation + `make ci`    |
| **Hotfix**         | `hotfix/*` → `main` + `develop` | Patch tag     | CI + targeted tests              |

**Cadence:** Per [Roadmap 2.0](docs/ROADMAP_2_0.md) phases. Architecture releases as needed (rare).

---

## 9. Commit Standard — Conventional Commits

Format:

```
{type}({scope}): {description}

[optional body]

[optional footer]
```

### 9.1 Types

| Type       | Use                |
| ---------- | ------------------ |
| `feat`     | New feature        |
| `fix`      | Bug fix            |
| `docs`     | Documentation only |
| `test`     | Tests only         |
| `refactor` | No behavior change |
| `chore`    | Tooling, CI, deps  |
| `style`    | Formatting         |
| `perf`     | Performance        |

### 9.2 Scopes

`domain`, `application`, `infrastructure`, `api`, `shared`, `adr`, `docs`, `ci`, `release`

### 9.3 Examples

```
feat(infrastructure): add SQLite Project Brain repository adapter
fix(api): return 404 when project brain not found
docs: reconcile architecture authority
docs(release): add Architecture Release 1.0.0 checklist
test(domain): add BrandProfile mutability edge cases
chore(ci): promote docs-check to blocking step
feat(api)!: rename endpoint prefix to /api/v1

BREAKING CHANGE: clients must update base URL.
```

### 9.4 Breaking changes

Require `!` after type/scope and `BREAKING CHANGE:` footer. Require ADR before merge.

---

## 10. Architecture Release 1.0.0

**Official name:** Architecture Release 1.0.0  
**Git tag:** `arch-v1.0.0`  
**Architecture version:** 1.0  
**Documentation gate:** v1.3.2 (GO)

### 10.1 What this release includes

| Component                   | Version / state                       |
| --------------------------- | ------------------------------------- |
| Software Architecture Bible | v1.0 (+ Ch. 20 reconciliation v1.0.1) |
| ADR registry                | 0001–0027 continuous                  |
| C4 Model                    | Reconciled (§4.8 v1.2)                |
| Layer architecture docs     | Complete (4 layers + Index)           |
| GOVERNANCE                  | v2.1                                  |
| DOCUMENTATION_GOVERNANCE    | v1.0                                  |
| Quality Gates               | v1.0 defined                          |
| Closure Gate                | v1.3.2 GO                             |
| Implementation Readiness    | v4.0 reconciled                       |

### 10.2 What this release does not require

- Full Sprint 1.4 code on `main` (implementation tag `v1.0.0` is separate)
- PostgreSQL / production deployment
- Remote repository (recommended but not blocking local tag)

---

## 11. Release Checklist — Architecture Release 1.0.0

### Pre-merge

- [ ] Closure Gate v1.3.2 GO documented
- [ ] `make docs-check` — 0 errors, 0 warnings
- [ ] Authority reconciliation committed (`9e00f1c`)
- [ ] Readiness reconciliation committed (`248c682`)
- [ ] Documentation corpus committed (`c528110`)
- [ ] ADR index 0001–0027 complete
- [ ] No `shared/contracts/` in repo or living docs
- [ ] [REPOSITORY_RELEASE_GUIDE.md](REPOSITORY_RELEASE_GUIDE.md) v2.0 committed
- [ ] [REPOSITORY_RELEASE_REPORT.md](docs/REPOSITORY_RELEASE_REPORT.md) committed

### Merge execution

- [ ] Create `release/arch-v1.0.0` from integration branch
- [ ] Run final `make docs-check` on release branch
- [ ] Merge to `main` (merge commit)
- [ ] Bootstrap `develop` from `main` if not exists
- [ ] Merge to `develop`
- [ ] Tag `arch-v1.0.0` on `main`

### Post-release

- [ ] Delete legacy branches (`sprint-1-approved`, feature branch)
- [ ] Configure `origin` remote
- [ ] Push `main`, `develop`, tags
- [ ] Enable branch protection on `main` and `develop`
- [ ] Update GOVERNANCE §13 with Architecture Release 1.0.0 date
- [ ] Announce: architecture approved; implementation Phase 2 authorized

---

## 12. Merge Checklist — Feature → develop → main

### Feature → develop (every PR)

- [ ] Branch named `feature/*` or `sprint-*/*`
- [ ] Conventional Commits on branch
- [ ] `make ci` green
- [ ] ADR Gate satisfied (if architecture impact)
- [ ] `make docs-check` if docs touched
- [ ] PR approved
- [ ] Squash merge to `develop`
- [ ] Delete feature branch

### Release → main (phase/sprint close)

- [ ] Sprint validation report published
- [ ] IMPLEMENTATION_VERSION.md updated
- [ ] Tier-1 metadata refreshed
- [ ] `release/v*` or `release/arch-v*` branch created
- [ ] Only stabilization commits on release branch
- [ ] `make ci` + `make docs-check` green
- [ ] Merge commit to `main`
- [ ] Back-merge to `develop`
- [ ] Annotated tag applied
- [ ] Release notes (CHANGELOG when adopted)

---

## 13. Release Workflow

### 13.1 Architecture Release 1.0.0 (this sprint)

```bash
# 1. Ensure integration branch is current (feature branch or develop)
git checkout sprint-1/1.1a-shared-domain-foundation   # or develop once bootstrapped
make docs-check
make ci

# 2. Create release branch
git checkout -b release/arch-v1.0.0

# 3. Final validation
make docs-check   # must pass, 0 warnings

# 4. Merge to main
git checkout main
git merge --no-ff release/arch-v1.0.0 -m "release: Architecture Release 1.0.0"

# 5. Tag
git tag -a arch-v1.0.0 -m "Architecture Release 1.0.0 — Documentation v1.3.2 Gate GO"

# 6. Bootstrap develop
git checkout -b develop main   # if develop does not exist
# OR merge main into existing develop

# 7. Cleanup
git branch -d release/arch-v1.0.0
git branch -d sprint-1-approved
git branch -d sprint-1/1.1a-shared-domain-foundation

# 8. Remote (when configured)
git remote add origin <url>
git push -u origin main develop
git push origin arch-v1.0.0
```

### 13.2 Implementation release (Phase 2+ template)

```bash
git checkout develop
git pull origin develop
git checkout -b release/v1.1.0
# stabilization only
make ci && make docs-check
git checkout main
git merge --no-ff release/v1.1.0 -m "release: v1.1.0 Phase 2 Persistence"
git tag -a v1.1.0 -m "Phase 2 — SQLite/PostgreSQL persistence"
git checkout develop
git merge --no-ff release/v1.1.0
git push origin main develop --tags
```

### 13.3 Hotfix workflow

```bash
git checkout -b hotfix/critical-fix v1.0.0
# fix + tests
make ci
git checkout main
git merge --no-ff hotfix/critical-fix
git tag -a v1.0.1 -m "Hotfix: critical fix description"
git checkout develop
git merge --no-ff hotfix/critical-fix
git push origin main develop --tags
```

---

## 14. Remote and Protection (first-time setup)

```bash
git remote add origin <repository-url>
git push -u origin main
git push -u origin develop
git push origin --tags
```

**Branch protection rules (GitHub):**

| Branch    | Rules                                                                           |
| --------- | ------------------------------------------------------------------------------- |
| `main`    | Require PR; require `CI` status; no force push; require linear history optional |
| `develop` | Require PR; require `CI` status; no force push                                  |

---

## 15. Related Documents

- [Repository Release Report](docs/REPOSITORY_RELEASE_REPORT.md)
- [Roadmap 2.0](docs/ROADMAP_2_0.md)
- [Architecture Quality Gates](docs/ARCHITECTURE_QUALITY_GATES.md)
- [Implementation Version Registry](docs/IMPLEMENTATION_VERSION.md)

---

## Document History

| Version | Date       | Changes                                                                                               |
| ------- | ---------- | ----------------------------------------------------------------------------------------------------- |
| 1.0     | 2026-07-22 | Initial guide — mainline + sprint branches                                                            |
| 2.0     | 2026-07-22 | Production-ready governance; GitFlow model; Architecture Release 1.0.0; rollback; experiment branches |
