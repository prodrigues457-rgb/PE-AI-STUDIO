# Sprint 01 — Foundation

## SPR-01 — Fundação de Engenharia

| Field                        | Value                                                                                                                                                                                                           |
| ---------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Sprint ID**                | SPR01-PEAI-2026                                                                                                                                                                                                 |
| **Version**                  | 1.0                                                                                                                                                                                                             |
| **Status**                   | **Execution — Foundation Sprint Authority**                                                                                                                                                                     |
| **Owner**                    | CTO · Platform Engineering Lead                                                                                                                                                                                 |
| **Issued under**             | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #177                                                                                                                                      |
| **Blueprint alignment**      | [Engineering Blueprint](../engineering/ENGINEERING_BLUEPRINT.md) ENG02                                                                                                                                          |
| **Bootstrap prerequisite**   | [Developer Bootstrap](../bootstrap/BOOT_00_DEVELOPER_BOOTSTRAP.md) BOOT00 **complete**                                                                                                                          |
| **Implementation alignment** | [Core SDK Implementation Architecture](../implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md) IMP01 · [Runtime Implementation Architecture](../implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md) IMP02 |
| **Architecture references**  | DOC · INT · DES · DEC · KRN · MEM · AUT — **frozen — no redesign**                                                                                                                                              |
| **Last Reviewed**            | 2026-07-23                                                                                                                                                                                                      |
| **Output**                   | **Working Runtime Foundation**                                                                                                                                                                                  |

**Autoridade:** Implementa a **fundação de engenharia** do PE AI Studio — primeiro runtime executável. **Nenhum redesign arquitectónico permitido. Arquitetura congelada.**

---

## 1. Objective

Transformar arquitetura aprovada no **primeiro runtime executável** — monorepo · DI · config · logging · event bus · bootstrap · lifecycle · telemetry.

**SPR01R1:** Sprint **must not** alter AR01 · DEV30R12 contracts.

**SPR01R2:** Validation failure **stops** implementation immediately.

---

## 2. Mandatory Validation

Before **every** implementation validate:

| Gate                            | Requirement          | On fail        |
| ------------------------------- | -------------------- | -------------- |
| **12 POST-IT Constitution**     | Full checklist       | **SHALL stop** |
| **3 Pillars**                   | ENG02 §2             | **SHALL stop** |
| **ENG02 Engineering Blueprint** | Package · deps · DoD | **SHALL stop** |

---

## 3. Packages

| Package   | Path                 | Responsibility        |
| --------- | -------------------- | --------------------- |
| Core      | `packages/core`      | Types · errors · base |
| Kernel    | `packages/kernel`    | KRN01 bootstrap stub  |
| Shared    | `packages/shared`    | DI · cross-cutting    |
| Contracts | `packages/contracts` | Public schemas        |
| Desktop   | `apps/desktop`       | Shell entry · health  |

---

## 4. Implement

| Component            | Description                      |
| -------------------- | -------------------------------- |
| Project bootstrap    | Monorepo scaffold per ENG02 §4   |
| Dependency Injection | Container · IMP01 pattern        |
| Configuration        | Environment + file loader        |
| Logging              | Structured logger                |
| Environment Loader   | `.env` · profiles                |
| Event Bus            | In-process pub/sub stub          |
| Runtime Bootstrap    | IMP02 init sequence              |
| Error Handling       | Branded errors · boundary        |
| Lifecycle Manager    | Start · stop · graceful shutdown |
| Plugin Loader Stub   | KRN10 placeholder                |
| Health Check         | `/health` · readiness            |
| Telemetry            | Metrics hook ENG10               |

---

## 5. Tasks

| #   | Task                             |
| --- | -------------------------------- |
| T1  | Create monorepo structure        |
| T2  | Configure TypeScript             |
| T3  | Configure package manager (pnpm) |
| T4  | Configure lint                   |
| T5  | Configure formatter              |
| T6  | Configure tests (vitest/jest)    |
| T7  | Create bootstrap entry           |
| T8  | Create runtime initialization    |
| T9  | Create dependency container      |
| T10 | Create logger                    |
| T11 | Create configuration manager     |
| T12 | Create event bus                 |
| T13 | Create lifecycle manager         |
| T14 | Create telemetry hooks           |

---

## 6. Deliverables

| Deliverable          | Criterion             |
| -------------------- | --------------------- |
| Compilable solution  | `pnpm build` green    |
| Executable bootstrap | `apps/desktop` starts |
| Runtime starts       | Lifecycle `running`   |
| Configuration loads  | Env + config file     |
| Logging works        | Structured output     |
| Events work          | Bus publish/subscribe |
| Tests execute        | Unit + integration    |
| CI passes            | GitHub Actions green  |

---

## 7. Tests

| Type          | Scope                 |
| ------------- | --------------------- |
| Unit          | DI · config · logger  |
| Integration   | Bootstrap · lifecycle |
| Bootstrap     | Cold start · shutdown |
| Configuration | Env override          |
| Logging       | Level · format        |
| DI            | Container resolve     |
| Event Bus     | Publish · subscribe   |

---

## 8. Acceptance Criteria

- [ ] Project compiles
- [ ] Runtime initializes
- [ ] No circular dependencies (ENG05)
- [ ] CI green
- [ ] Documentation updated
- [ ] Architecture preserved

---

## 9. Definition of Done

Code · Tests · Documentation · Examples · Metrics · Telemetry · Validation — **all complete** per ENG02 §11.

---

## 10. Mermaid

```mermaid
flowchart TB
    subgraph Validation["Mandatory Gates"]
        POSTIT[12 POST-IT]
        PILLARS[3 Pillars]
        ENG02G[ENG02 Blueprint]
    end
    Validation --> SPR01[SPR-01 Foundation]
    subgraph Packages["packages/"]
        core[core]
        kernel[kernel]
        shared[shared]
        contracts[contracts]
    end
    SPR01 --> Packages
    SPR01 --> apps[apps/desktop]
    Packages --> RT[Runtime Bootstrap]
    RT --> OUT[Working Runtime Foundation]
```

---

## 11. Rules — SPR01R1–SPR01R50

| Rule         | Statement                                      |
| ------------ | ---------------------------------------------- |
| **SPR01R1**  | No AR01 · DEV30R12 contract change.            |
| **SPR01R2**  | Validation fail **stops** work.                |
| **SPR01R3**  | POST-IT checklist **mandatory** per PR.        |
| **SPR01R4**  | 3 Pillars attestation **mandatory**.           |
| **SPR01R5**  | ENG02 package map **only** allowed paths.      |
| **SPR01R6**  | TypeScript **strict** mode.                    |
| **SPR01R7**  | pnpm workspaces **required**.                  |
| **SPR01R8**  | No circular deps — CI block.                   |
| **SPR01R9**  | DI container **single** root.                  |
| **SPR01R10** | Config **env override** file.                  |
| **SPR01R11** | Logger **structured JSON** option.             |
| **SPR01R12** | Event bus **in-process** only Sprint 1.        |
| **SPR01R13** | Plugin loader **stub** — no load.              |
| **SPR01R14** | Health **liveness + readiness**.               |
| **SPR01R15** | Telemetry **opt-in** PII scrub.                |
| **SPR01R16** | Errors **branded** types.                      |
| **SPR01R17** | Lifecycle **graceful** shutdown.               |
| **SPR01R18** | Bootstrap **deterministic** order.             |
| **SPR01R19** | contracts/ **versioned** schemas.              |
| **SPR01R20** | shared/ **no** domain logic.                   |
| **SPR01R21** | kernel/ **no** CAD imports.                    |
| **SPR01R22** | core/ **foundation** only.                     |
| **SPR01R23** | desktop **SDK consumer** only.                 |
| **SPR01R24** | Unit tests **≥80%** new code.                  |
| **SPR01R25** | Integration **bootstrap** path.                |
| **SPR01R26** | CI **Windows macOS Linux**.                    |
| **SPR01R27** | Lint **blocking** merge.                       |
| **SPR01R28** | Format **pre-commit**.                         |
| **SPR01R29** | Docs **manifest** sync.                        |
| **SPR01R30** | Examples **minimal** bootstrap.                |
| **SPR01R31** | No `src/` new cognitive code.                  |
| **SPR01R32** | IMP01 **aligned** DI wiring.                   |
| **SPR01R33** | IMP02 **aligned** host lifecycle.              |
| **SPR01R34** | KRN01 **stub** registration.                   |
| **SPR01R35** | Feature flags **default safe**.                |
| **SPR01R36** | Secrets **never** in repo.                     |
| **SPR01R37** | .env.example **committed**.                    |
| **SPR01R38** | Package names **kebab-case**.                  |
| **SPR01R39** | Public API **contracts** first.                |
| **SPR01R40** | Changelog **entry** required.                  |
| **SPR01R41** | PR template **gates** filled.                  |
| **SPR01R42** | Architecture **preserved** attestation.        |
| **SPR01R43** | Performance **baseline** logged.               |
| **SPR01R44** | Memory leak **smoke** test.                    |
| **SPR01R45** | Shutdown **≤5s** default.                      |
| **SPR01R46** | Startup **≤3s** dev target.                    |
| **SPR01R47** | Compatible **SPR02** handoff.                  |
| **SPR01R48** | Validation report **SPRINT_01_VALIDATION.md**. |
| **SPR01R49** | Sprint close **retro** documented.             |
| **SPR01R50** | Retention permanent — foundation audit.        |

---

## Integration Index

| Document                                                                                          | Integration |
| ------------------------------------------------------------------------------------------------- | ----------- |
| [Engineering Blueprint](../engineering/ENGINEERING_BLUEPRINT.md)                                  | ENG02       |
| [Core SDK Implementation Architecture](../implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md) | IMP01       |
| [Runtime Implementation Architecture](../implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md)   | IMP02       |
| [Execution Sprints Index](EXECUTION_SPRINTS.md)                                                   | SPR01–SPR10 |
| [Governance](../GOVERNANCE.md)                                                                    | #123        |

---

## Document History

| Version | Date       | Author               | Changes                   |
| ------- | ---------- | -------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Platform Engineering | Initial — SPR01-PEAI-2026 |
