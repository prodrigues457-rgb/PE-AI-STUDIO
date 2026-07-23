# Release Execution Plan — v1.1.0

**Document type:** Git execution runbook  
**Release:** `v1.1.0` — Phase 2 Persistence  
**Date:** 2026-07-22  
**Role:** Release Manager  
**Status:** **PLAN ONLY — DO NOT EXECUTE FROM THIS DOCUMENT WITHOUT PRE-FLIGHT**

**Authority:** [REPOSITORY_RELEASE_GUIDE.md](../REPOSITORY_RELEASE_GUIDE.md) §13.2 · [RELEASE_STABILIZATION_REPORT.md](RELEASE_STABILIZATION_REPORT.md) · [RELEASE_MANIFEST_v1.1.0.md](RELEASE_MANIFEST_v1.1.0.md)

> **This document generates commands only. No Git operations have been executed.**

---

## Repository State (snapshot 2026-07-22)

| Item | Value |
|------|-------|
| **Repository path** | `/Users/paulohenriquerodrigues/Downloads/PE-AI-Studio` |
| **Current branch** | `sprint-1/1.1a-shared-domain-foundation` |
| **HEAD commit** | `83362e9` — `chore(release): finalize v1.1.0 release artifacts` |
| **Working tree** | **Dirty** — see pre-flight |
| **Package version** | `1.1.0` (`pyproject.toml`) |

### Existing branches

| Branch | Commit | Tracking | Notes |
|--------|--------|----------|-------|
| `main` | `ec7cfa1` | — | Stale — Sprint 1 readiness only |
| `sprint-1-approved` | `ec7cfa1` | — | Duplicate of old `main` — delete after release |
| `sprint-1/1.1a-shared-domain-foundation` | `83362e9` | — | **Integration branch — all Sprint 1–2 work** |
| `develop` | — | — | **Does not exist** |
| `release/v1.1.0` | — | — | **Does not exist** |

**Commits on integration branch ahead of `main`:** 24

### Existing tags

| Tag | Type | Notes |
|-----|------|-------|
| `sprint-1-approved` | Milestone | Legacy — retain for history |
| `sprint-1-complete` | Milestone | Legacy |
| `sprint-1.3-complete` | Milestone | Legacy |
| `v1.1.0` | SemVer | **Does not exist** |
| `v1.0.0` | SemVer | **Does not exist** |
| `arch-v1.0.0` | Architecture | **Does not exist** |

### Remote status

| Item | Status |
|------|--------|
| `origin` configured | **No** |
| Upstream tracking | **None** |
| Push required | First-time setup |

---

## Pre-Flight (mandatory before Step 1)

Working tree must be **clean**. Stabilization audit found uncommitted documentation.

```bash
cd /Users/paulohenriquerodrigues/Downloads/PE-AI-Studio

# Inspect pending changes
git status

# Stage release documentation (adjust if additional files were added)
git add CHANGELOG.md \
        docs/RELEASE_MANIFEST_v1.1.0.md \
        docs/RELEASE_STABILIZATION_REPORT.md \
        docs/RELEASE_EXECUTION_PLAN.md

git commit -m "$(cat <<'EOF'
docs(release): finalize v1.1.0 release documentation

Includes Keep a Changelog, official release manifest, stabilization
and execution plans.

EOF
)"

# Verify clean tree and quality gates
git status          # must show: nothing to commit, working tree clean
make ci
make docs-check
```

**Record the new HEAD commit** — substitute `<RELEASE_TIP>` in commands below if it differs from `83362e9`.

---

## Execution Plan Overview

```mermaid
flowchart TD
    A[Pre-flight: clean tree + CI] --> B[Integration branch]
    B --> C[Create develop]
    C --> D[Create release/v1.1.0]
    D --> E[Stabilization on release branch]
    E --> F[Merge release → main]
    F --> G[Tag v1.1.0 on main]
    G --> H[Merge main → develop]
    H --> I[Push main develop tag]
    I --> J[Delete release/v1.1.0]
    J --> K[Create feature/sprint-3-messaging]
```

---

## Step 1 — Create `develop`

Bootstrap `develop` from the integration branch (first official integration branch — contains all Phase 1 + Phase 2 work).

```bash
cd /Users/paulohenriquerodrigues/Downloads/PE-AI-Studio

git checkout sprint-1/1.1a-shared-domain-foundation

git checkout -b develop

git log -1 --oneline
# Expected: <RELEASE_TIP> docs(release): ...
```

**Verify:**

```bash
git branch --show-current   # develop
git rev-parse develop
git rev-parse sprint-1/1.1a-shared-domain-foundation
# develop and integration branch must point to the same commit
```

---

## Step 2 — Create `release/v1.1.0`

Release branch for final stabilization only (no new features).

```bash
git checkout develop

git checkout -b release/v1.1.0

git log -1 --oneline
```

**Optional stabilization commit** (version bumps, typos — only if needed):

```bash
make ci && make docs-check

# If changes required:
# git add <files>
# git commit -m "chore(release): v1.1.0 stabilization fixes"
```

---

## Step 3 — Merge `release/v1.1.0` into `main`

```bash
git checkout main

git merge --no-ff release/v1.1.0 \
  -m "$(cat <<'EOF'
release: v1.1.0 Phase 2 Persistence

Sprint 2 — SQLite and PostgreSQL repository adapters, Alembic
migrations, aggregate snapshot mapper, env-driven composition root.

EOF
)"

git log -3 --oneline --graph
```

**Verify:**

```bash
git branch --show-current   # main
make ci
make docs-check
pytest -q
```

---

## Step 4 — Merge `main` back into `develop`

Sync `develop` with the release merge commit on `main`.

```bash
git checkout develop

git merge --no-ff main \
  -m "merge: sync develop with v1.1.0 release on main"

git log -3 --oneline --graph
```

**Verify:**

```bash
git rev-parse main^{commit}
git merge-base --is-ancestor main develop && echo "develop contains main"
```

---

## Step 5 — Create annotated tag `v1.1.0`

Tag **on `main`** after merge verification.

```bash
git checkout main

git tag -a v1.1.0 -m "$(cat <<'EOF'
v1.1.0 — Phase 2 Persistence

First official SemVer implementation release.

Added:
- SQLite and PostgreSQL ProjectBrainRepository adapters
- ProjectBrainMapper aggregate snapshot v1
- Alembic migrations (make migrate)
- PE_REPOSITORY_ADAPTER env-driven composition root

Tests: 173 collected (172 passing, 1 skipped)
Sprint: 2 | Roadmap Phase: 2

EOF
)"

git show v1.1.0 --no-patch
git tag -l 'v*'
```

**Verify tag points to `main` tip:**

```bash
git rev-parse main
git rev-parse v1.1.0^{commit}
# commits must match
```

---

## Step 6 — Push branches

First-time remote setup (skip `git remote add` if `origin` already exists):

```bash
git remote add origin <repository-url>

git push -u origin main
git push -u origin develop
```

**Verify remote:**

```bash
git remote -v
git branch -vv
# main and develop should show [origin/main] [origin/develop]
```

---

## Step 7 — Push tag

Push the annotated tag separately or with branches:

```bash
git push origin v1.1.0
```

**Or combined:**

```bash
git push origin main develop --tags
```

**Verify on remote:**

```bash
git ls-remote --tags origin 'v1.1.0'
git ls-remote --heads origin main develop
```

---

## Step 8 — Delete release branch

Delete locally after successful push and verification:

```bash
git branch -d release/v1.1.0
```

Delete on remote (if it was pushed):

```bash
git push origin --delete release/v1.1.0
```

**Optional cleanup** (legacy branches — only after release confirmed):

```bash
git branch -d sprint-1-approved
git branch -d sprint-1/1.1a-shared-domain-foundation
```

> Do **not** delete the integration branch until `main`, `develop`, and tag are verified on remote.

---

## Step 9 — Open Sprint 3 feature branch

Precondition: ADR-0029 accepted before implementation code.

```bash
git checkout develop

git pull origin develop

git checkout -b feature/sprint-3-messaging

git push -u origin feature/sprint-3-messaging
```

**Sprint 3 target:** `v1.2.0` — Phase 3 Messaging per [ROADMAP_2_0.md](ROADMAP_2_0.md).

---

## Complete Command Sequence (copy-paste block)

Replace `<repository-url>` and run only after pre-flight passes.

```bash
cd /Users/paulohenriquerodrigues/Downloads/PE-AI-Studio

# --- PRE-FLIGHT (see section above) ---
# commit docs, make ci, make docs-check, clean git status

# --- STEP 1: develop ---
git checkout sprint-1/1.1a-shared-domain-foundation
git checkout -b develop

# --- STEP 2: release branch ---
git checkout -b release/v1.1.0
make ci && make docs-check

# --- STEP 3: merge to main ---
git checkout main
git merge --no-ff release/v1.1.0 -m "release: v1.1.0 Phase 2 Persistence"
make ci && make docs-check

# --- STEP 4: sync develop ---
git checkout develop
git merge --no-ff main -m "merge: sync develop with v1.1.0 release on main"

# --- STEP 5: tag ---
git checkout main
git tag -a v1.1.0 -m "v1.1.0 — Phase 2 Persistence"

# --- STEP 6–7: push ---
git remote add origin <repository-url>    # first time only
git push -u origin main develop
git push origin v1.1.0

# --- STEP 8: cleanup ---
git branch -d release/v1.1.0

# --- STEP 9: Sprint 3 ---
git checkout develop
git checkout -b feature/sprint-3-messaging
git push -u origin feature/sprint-3-messaging
```

---

## Post-Release Verification Checklist

| Check | Command | Expected |
|-------|---------|----------|
| Tag exists locally | `git tag -l 'v1.1.0'` | `v1.1.0` |
| Tag on correct commit | `git rev-parse v1.1.0^{commit} main` | Same SHA |
| `main` has release merge | `git log main -1 --oneline` | `release: v1.1.0...` |
| `develop` contains `main` | `git merge-base --is-ancestor main develop` | exit 0 |
| CI green on `main` | `git checkout main && make ci` | pass |
| Remote tag | `git ls-remote --tags origin v1.1.0` | SHA matches |
| Package version | `grep '^version' pyproject.toml` | `1.1.0` |
| Release branch gone | `git branch --list 'release/v1.1.0'` | empty |

Update [RELEASE_MANIFEST_v1.1.0.md](RELEASE_MANIFEST_v1.1.0.md) release checklist after execution.

---

## Rollback Procedure

**When to use:** Critical defect discovered on `main` **after** tag `v1.1.0` but **before** widespread consumption — or bad merge detected immediately.

### RB-1 — Revert release merge on `main` (tag not yet pushed)

```bash
git checkout main

# Identify merge commit
git log --oneline -5

# Revert the merge (replace <MERGE_SHA> with the release merge commit)
git revert -m 1 <MERGE_SHA> \
  -m "revert: rollback v1.1.0 release merge"

make ci

# Delete local tag if created
git tag -d v1.1.0
```

### RB-2 — Tag already pushed to remote (preferred: forward fix)

**Never delete public tags.** Release a patch forward.

```bash
git checkout main
git checkout -b hotfix/v1.1.1-<short-slug>

# apply fix
make ci

git checkout main
git merge --no-ff hotfix/v1.1.1-<short-slug> \
  -m "hotfix: v1.1.1 — <description>"

git tag -a v1.1.1 -m "v1.1.1 — hotfix: <description>"

git checkout develop
git merge --no-ff hotfix/v1.1.1-<short-slug>

git push origin main develop
git push origin v1.1.1

git branch -d hotfix/v1.1.1-<short-slug>
```

### RB-3 — Reset local `main` to pre-release (local only, tag not pushed)

> **Destructive — local only. Never use on shared/pushed history.**

```bash
git checkout main
git reset --hard ec7cfa1          # pre-release main tip
git tag -d v1.1.0                   # delete local tag only
```

---

## Recovery Procedure

**When to use:** Interrupted release (merge completed, tag not created; or push failed mid-way).

### RC-1 — Release merged to `main`, tag missing

```bash
git checkout main
make ci && make docs-check

git tag -a v1.1.0 -m "v1.1.0 — Phase 2 Persistence"
git push origin v1.1.0
```

### RC-2 — Tag created, `develop` out of sync

```bash
git checkout develop
git merge --no-ff main -m "merge: recover develop sync with main post v1.1.0"
git push origin develop
```

### RC-3 — Push rejected (non-fast-forward)

```bash
git fetch origin
git log --oneline main origin/main

# Inspect divergence — do NOT force push to main
# Resolve with merge or abort and investigate
git checkout main
git merge origin/main
# resolve conflicts if any
make ci
git push origin main
```

### RC-4 — Release branch deleted prematurely

```bash
git checkout main
git checkout -b release/v1.1.0-recovery v1.1.0
# use for audit only; do not re-merge if main already tagged
git branch -d release/v1.1.0-recovery
```

### RC-5 — Dirty working tree mid-release

```bash
git stash push -u -m "release-interrupted-$(date +%Y%m%d)"
# complete release steps
git stash pop
# resolve any conflicts
```

---

## Emergency Release Procedure

**When to use:** Critical production fix required on released `v1.1.0` with expedited path.

### EM-1 — Hotfix from tag (bypass normal sprint branch)

```bash
cd /Users/paulohenriquerodrigues/Downloads/PE-AI-Studio

git fetch origin
git checkout -b hotfix/critical-<slug> v1.1.0

# minimal fix — no feature scope
make ci

git checkout main
git merge --no-ff hotfix/critical-<slug> \
  -m "hotfix: critical fix for v1.1.0 — <description>"

git tag -a v1.1.1 -m "v1.1.1 — critical hotfix: <description>"

git checkout develop
git merge --no-ff hotfix/critical-<slug>

git push origin main develop
git push origin v1.1.1

git branch -d hotfix/critical-<slug>
```

### EM-2 — Emergency release without `develop` available

```bash
git checkout main
git checkout -b hotfix/emergency-<slug> v1.1.0
# fix + make ci
git checkout main
git merge --no-ff hotfix/emergency-<slug>
git tag -a v1.1.1 -m "v1.1.1 — emergency release"
git push origin main
git push origin v1.1.1

# bootstrap or sync develop afterward
git checkout -b develop main    # if develop missing
git push -u origin develop
```

### EM-3 — Communication checklist

| Action | Owner |
|--------|-------|
| Document incident in hotfix commit message | Release Manager |
| Update `CHANGELOG.md` `[1.1.1]` section | Release Engineer |
| Notify team — do not restart Sprint 3 work until hotfix merged | Engineering Lead |
| Run full `make ci` on `main` before push | Release Engineer |

---

## Risk Register

| ID | Risk | Mitigation |
|----|------|------------|
| R-01 | Dirty working tree at release cut | Pre-flight commit |
| R-02 | `main` force-push accident | Never `--force` on `main`; use revert/hotfix |
| R-03 | Tag pushed with wrong commit | Verify `git rev-parse main v1.1.0^{commit}` before push |
| R-04 | Public tag deletion | Forward-fix with v1.1.1+ only |
| R-05 | Integration branch deleted too early | Delete only after remote verification |
| R-06 | Sprint 3 starts before tag | Gate: `git tag -l v1.1.0` must exist |

---

## Related Documents

| Document | Purpose |
|----------|---------|
| [REPOSITORY_RELEASE_GUIDE.md](../REPOSITORY_RELEASE_GUIDE.md) | Permanent Git governance |
| [RELEASE_MANIFEST_v1.1.0.md](RELEASE_MANIFEST_v1.1.0.md) | Release bill of materials |
| [RELEASE_CANDIDATE_REPORT.md](RELEASE_CANDIDATE_REPORT.md) | RC gate audit |
| [RELEASE_STABILIZATION_REPORT.md](RELEASE_STABILIZATION_REPORT.md) | Stabilization audit |
| [CHANGELOG.md](../CHANGELOG.md) | Keep a Changelog release notes |

---

## Document History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-07-22 | Initial execution plan — plan only, no Git executed |
