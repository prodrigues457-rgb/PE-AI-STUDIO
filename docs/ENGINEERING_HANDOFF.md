# Engineering Handoff

**Document type:** Official engineering phase charter  
**Project:** PE AI Studio  
**Date:** 2026-07-22  
**Status:** Active  
**From:** Chief Software Architect  
**To:** Engineering team  
**Precondition:** [Architecture Phase Closure](ARCHITECTURE_PHASE_CLOSURE.md) — **CLOSED**

---

## Official Statement

**The Architecture Phase of PE AI Studio is officially closed.**

**The project now enters the Engineering Phase.**

**Primary effort shifts from Architecture to Implementation.**

**Architecture becomes the governing reference for all future development.**

---

## Mission

Deliver the [Roadmap 2.0](ROADMAP_2_0.md) implementation phases — starting with **Phase 2 Persistence** — by **implementing approved architecture**, not redesigning it.

Build a production-ready architectural intelligence platform where:

- Project Brain is the reference bounded context
- Clean Architecture boundaries remain intact under real persistence, messaging, auth, and AI load
- Every structural change is traceable to an ADR
- Quality gates stay green

---

## Responsibilities

### Engineering team

| Responsibility | Detail |
|----------------|--------|
| **Implement** | Roadmap phases per sprint plans |
| **Preserve** | Layer boundaries, ports, dependency rules |
| **Test** | Unit, integration, port contract tests |
| **Document** | Sprint validation + Tier-1 metadata at close |
| **Release** | SemVer tags per [Repository Release Guide](../REPOSITORY_RELEASE_GUIDE.md) |
| **Escalate** | Architecture questions → ADR draft, not ad-hoc code |

### Architecture team (governance, not blocking delivery)

| Responsibility | Detail |
|----------------|--------|
| Review ADRs for new phases | Before implementation starts |
| Approve ADR-0028+ at phase boundaries | Persistence, messaging, auth, AI |
| Audit sprint close against gates | Quality + documentation |
| **Do not** redesign closed architecture during sprints | ADR required |

### Tech lead

| Responsibility | Detail |
|----------------|--------|
| Sprint planning against Roadmap 2.0 | |
| IMPLEMENTATION_VERSION updates | |
| Release tags and validation reports | |
| CI green on `main` / `develop` | |

---

## Implementation Priorities

**Critical path (mandatory order):**

```
Phase 1 ✓  →  Phase 2 Persistence  →  Phase 3 Messaging  →  Phase 4 Auth
           →  Phase 5 AI  →  Phase 6 Observability  →  Phase 7 Production
```

| Priority | Work | Tag | Plan |
|----------|------|-----|------|
| **P0** | Architecture Release merge + `arch-v1.0.0` | `arch-v1.0.0` | [Release Guide](../REPOSITORY_RELEASE_GUIDE.md) |
| **P0** | Sprint 1.4 code commit + `v1.0.0` | `v1.0.0` | Phase 1 close |
| **P1** | **Sprint 2 — Persistence** | `v1.1.0` | [Sprint 2 Plan](SPRINT_2_IMPLEMENTATION_PLAN.md) |
| **P2** | Remote + branch protection | — | Release Guide §14 |
| **P3** | Documentation Gate CI blocking | — | Quality Gates Phase 2 |

**Rule:** Do not start Phase 5 (AI) before Phase 4 (Auth). Do not start Phase 3 (Messaging) before Phase 2 (Persistence).

---

## Coding Principles

1. **Implement, don't redesign** — architecture is closed; follow layer docs
2. **Ports in `domain/ports/`** — [ADR-0027](../adr/0027-repository-port-placement.md)
3. **Adapters in infrastructure** — swap at composition root only
4. **No ORM in domain** — mappers in infrastructure
5. **No FastAPI in domain/application** — presentation only
6. **No `ai_gateway` imports outside gateway** — [ADR-0014](../adr/0014-ai-gateway-isolation.md)
7. **Conventional Commits** — [Release Guide §9](../REPOSITORY_RELEASE_GUIDE.md#9-commit-standard--conventional-commits)
8. **Minimal diff** — one story per PR; match existing conventions
9. **Authorship invariants** — [ADR-0015](../adr/0015-human-actors-authorship-preservation.md) always

---

## Testing Principles

1. **Port contract tests** — every repository adapter runs shared suite
2. **In-memory for unit speed** — persistent adapters for integration
3. **No regression below 142 tests** — baseline from Sprint 1.4
4. **Mapper round-trip tests** — highest coverage priority in Sprint 2
5. **Architecture tests** — activate when ADR-0023 lands (Phase 7)
6. **CI before push** — `make ci` locally

---

## Definition of Done (Engineering Phase)

Every sprint / phase close requires:

### Code

- [ ] Phase objectives from [Roadmap 2.0](ROADMAP_2_0.md) met
- [ ] Expected ADRs **Accepted** before merge
- [ ] Domain/application unchanged unless ADR authorizes
- [ ] `make ci` green

### Quality

- [ ] [Architecture Quality Gates](ARCHITECTURE_QUALITY_GATES.md) satisfied
- [ ] Import Linter Gate pass
- [ ] New code has tests

### Documentation

- [ ] `docs/SPRINT_N_VALIDATION.md` published
- [ ] `IMPLEMENTATION_VERSION.md` updated
- [ ] Tier-1 `Last Reviewed` refreshed
- [ ] `make docs-check` pass (zero warnings at sprint close)

### Release

- [ ] Merged via `release/v*.*.*` → `main`
- [ ] SemVer tag applied
- [ ] Roadmap phase Definition of Done checked

---

## Quality Gates

Mandatory gates: [ARCHITECTURE_QUALITY_GATES.md](ARCHITECTURE_QUALITY_GATES.md)

| When | Minimum |
|------|---------|
| **Every PR** | ADR Gate (if arch impact) + CI Gate |
| **Docs PR** | Documentation Gate |
| **Sprint close** | All gates + Release Gate checklist |
| **Phase close** | Validation report + tag |

```bash
make ci          # every PR
make docs-check  # when docs/ or adr/ touched; mandatory at sprint close
```

---

## Sprint Workflow

```mermaid
flowchart LR
    plan[Sprint plan from Roadmap] --> adr[Accept phase ADR]
    adr --> branch[feature/* from develop]
    branch --> code[Implement]
    code --> ci[make ci]
    ci --> pr[PR to develop]
    pr --> release[release/v* at sprint close]
    release --> main[merge main + tag]
```

### Sprint start

1. Confirm phase ADR accepted (e.g. ADR-0028 for Sprint 2)
2. Branch `feature/{scope}-{slug}` from `develop`
3. Read sprint execution plan (e.g. [Sprint 2 Plan](SPRINT_2_IMPLEMENTATION_PLAN.md))

### Daily

1. Conventional Commits
2. `make ci` before push

### Sprint close

1. `make ci` + `make docs-check` (0 warnings)
2. Write sprint validation report
3. Update IMPLEMENTATION_VERSION
4. `release/v*.*.*` → `main` → tag
5. Back-merge to `develop`

### Architecture change mid-sprint

**Stop.** Draft ADR. Do not implement until Accepted.

---

## Primary References (read before coding)

| Document | Use |
|----------|-----|
| [Roadmap 2.0](ROADMAP_2_0.md) | What to build, in what order |
| [Sprint 2 Plan](SPRINT_2_IMPLEMENTATION_PLAN.md) | Immediate execution |
| [Infrastructure Architecture](architecture/INFRASTRUCTURE_ARCHITECTURE.md) | Adapter pattern |
| [API Architecture — Sprint 2](architecture/API_ARCHITECTURE.md#sprint-2--persistent-repository) | Composition root swap |
| [Domain Architecture](architecture/DOMAIN_ARCHITECTURE.md) | Port frozen |
| [Quality Gates](ARCHITECTURE_QUALITY_GATES.md) | Merge requirements |
| [GOVERNANCE](GOVERNANCE.md) | ADR process |

---

## What Engineering Does Not Do

- Redesign DDD model or aggregate boundaries without ADR
- Move ports out of `domain/ports/`
- Add `shared/contracts/` or `shared/utils/`
- Skip ADR for structural changes
- Prioritize documentation sprints over implementation without tech lead approval
- Force-push `main` or `develop`

---

## Document History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-07-22 | Initial engineering handoff — Architecture Phase closed |
