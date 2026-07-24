# Engineering Blueprint

## ENG-02 — Blueprint Oficial de Engenharia

| Field                  | Value                                                                                                                                                              |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Document ID**        | ENG02-PEAI-2026                                                                                                                                                    |
| **Version**            | 1.0                                                                                                                                                                |
| **Status**             | **Normative — Official Engineering Blueprint Authority**                                                                                                           |
| **Owner**              | CTO · Chief Software Architect                                                                                                                                     |
| **Co-owners**          | Chief AI Architect · Platform Engineering Lead                                                                                                                     |
| **Issued under**       | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #176                                                                                         |
| **Parent authority**   | [Engineering Governance Architecture](ENGINEERING_GOVERNANCE_ARCHITECTURE.md) ENG01 · [Architecture Release 1.0](../../releases/v1.0/ARCHITECTURE_RELEASE.md) AR01 |
| **Implements**         | DOC · INT · DES · DEC · KRN · MEM · AUT — architecture → executable plan                                                                                           |
| **Physical alignment** | [Repository Architecture](REPOSITORY_ARCHITECTURE.md) ENG13 · [Package Architecture](PACKAGE_ARCHITECTURE.md) ENG03                                                |
| **Last Reviewed**      | 2026-07-23                                                                                                                                                         |
| **Horizon**            | Permanent — evolves via EDR + versioned amendment                                                                                                                  |
| **Nature**             | **Engineering blueprint** — transforms approved architecture into executable software plan — **does not redefine architecture**                                    |

**Autoridade:** Define o **blueprint oficial de engenharia** do PE AI Studio. Este documento **transforma arquitetura aprovada em plano de engenharia executável**. **Não redefine arquitetura — implementa arquitetura.**

---

## Distinção inviolável

| Documento                                                                     | Pergunta                                            | Escopo                                     |
| ----------------------------------------------------------------------------- | --------------------------------------------------- | ------------------------------------------ |
| **Engineering Blueprint (este doc)**                                          | _Como transformar arquitetura em plano executável?_ | Principles · monorepo · deps · DoD — ENG02 |
| [Engineering Governance Architecture](ENGINEERING_GOVERNANCE_ARCHITECTURE.md) | _Como governa a engenharia?_                        | Policies · CI/CD · release — ENG01         |
| [Repository Architecture](REPOSITORY_ARCHITECTURE.md)                         | _Como o monorepo é organizado fisicamente?_         | Paths · ownership — ENG13                  |
| [Package Architecture](PACKAGE_ARCHITECTURE.md)                               | _Quais packages existem?_                           | Registry · APIs — ENG03                    |
| [Architecture Release 1.0](../../releases/v1.0/ARCHITECTURE_RELEASE.md)       | _Qual arquitetura está congelada?_                  | CA + DEV normative — AR01                  |

---

## 1. Objective

Transformar a arquitetura aprovada (DOC · INT · DES · DEC · KRN · MEM · AUT) em **plano de engenharia de software executável** — packages · dependências · standards · testes · CI/CD · quality gates · Definition of Done.

**ENG02R1:** ENG02 **must not** alter normative architecture contracts — AR01 · DEV30R12 · [ADR-0001 Architecture Freeze](../governance/adrs/ADR-0001-architecture-freeze-v1.md).

**ENG02R2:** ENG02 **implements** architecture — never replaces CA documents. Breaking changes require [RFC-0001](../governance/rfc/RFC-0001-request-for-change.md).

---

## 2. Mandatory Validation — Three Pillars

Before **every** engineering decision validate:

| Pillar        | Question                                                                                                                                                                    | If NO                     |
| ------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------- |
| **PILLAR 01** | Does this implementation respect the **12 POST-IT Constitution**?                                                                                                           | **SHALL NOT** be approved |
| **PILLAR 02** | Does it strengthen **Computational Design Intelligence** (Grasshopper · Computational Design · Parametric Design · Zaha Hadid · Ross Lovegrove · H.R. Giger methodologies)? | **SHALL NOT** be approved |
| **PILLAR 03** | Does it improve PE AI Studio's ability to **autonomously execute architecture**?                                                                                            | **SHALL NOT** be approved |

**ENG02R3:** Every PR **must** attest three-pillar validation in template.

**ENG02R4:** POST-IT violations **block merge** — no exception without EDR.

---

## 3. Engineering Principles

| Principle                   | Statement                                         |
| --------------------------- | ------------------------------------------------- |
| Architecture First          | Design before code — AR01 precedes implementation |
| Code Second                 | Implementation follows blueprint                  |
| Execution over Conversation | AUT stack over chat-only features                 |
| Deterministic Runtime       | KRN01 · reproducible execution                    |
| Strong Typing               | Branded types · schema validation                 |
| Modular Design              | Package boundaries ENG03                          |
| Plugin First                | KRN10 · platform adapters                         |
| API First                   | Contracts before internals                        |
| Test First                  | ENG07 · gates before merge                        |
| Documentation Driven        | docs/ · manifest sync                             |
| Domain Driven Design        | Bounded contexts per domain prefix                |
| SOLID                       | Single responsibility per package                 |
| Clean Architecture          | Domain inward · infra outward                     |
| Hexagonal Architecture      | Ports · adapters · DEV06/16                       |
| Event Driven                | Domain events · KRN bus                           |
| Dependency Injection        | shared/di · IMP01                                 |
| CQRS where applicable       | Read/write separation when justified              |

**ENG02R5:** New package **must** declare which principles apply — ENG03 registration.

---

## 4. Official Monorepo (`ENG_MONO_*`)

```
/apps
  desktop/
/packages
  core
  kernel
  memory
  decision
  reasoning
  execution
  geometry
  workflow
  agents
  plugins
  rhino
  grasshopper
  revit
  autocad
  qgis
  max
  render
  sdk
  api
  shared
/contracts
/docs
/tests
/tools
/scripts
```

**Physical authority:** [Repository Architecture](REPOSITORY_ARCHITECTURE.md) ENG13. **Package registry:** [Package Architecture](PACKAGE_ARCHITECTURE.md) ENG03.

**ENG02R6:** No artifact **outside** official structure — ENG13R1 aligned.

**ENG02R7:** Transitional `src/` **must not** receive new cognitive modules — packages/ only.

---

## 5. Package Responsibilities

| Package       | Domain                | Primary CA/DEV   | Must NOT                |
| ------------- | --------------------- | ---------------- | ----------------------- |
| `core`        | Foundation types · DI | DEV02 · IMP01    | Domain knowledge        |
| `kernel`      | KRN runtime           | KRN01–10 · IMP02 | Architectural decisions |
| `memory`      | MEM persistence       | MEM01–10 · IMP03 | Direct CAD API          |
| `decision`    | DEC engines           | DEC01–08 · IMP07 | Rhino/GH execution      |
| `reasoning`   | RA pipeline           | RA · IMP04       | Tool invocation         |
| `execution`   | AUT · IMP08–10        | AUT01–15         | LLM inference           |
| `geometry`    | Geometry kernel       | DEV06 · AUT04    | Brief parsing           |
| `workflow`    | WFG · KRN03           | DEV26 · IMP06    | Agent assignment        |
| `agents`      | AUT02/03 agents       | AUT02 · AUT03    | Direct platform SDK     |
| `plugins`     | KRN10                 | KRN10 · DEV04    | Core cognition          |
| `rhino`       | AUT04 · DEV06         | AUT04 · DEV04–07 | GH graph                |
| `grasshopper` | AUT05 · DEV08–19      | AUT05 · AUT03    | Revit API               |
| `revit`       | AUT06 · AUT12         | AUT06 · AUT12    | QGIS ops                |
| `autocad`     | AUT08 · AUT11         | AUT08 · AUT11    | BIM federation          |
| `qgis`        | AUT07                 | AUT07 · INT02    | Design intent           |
| `max`         | AUT09                 | AUT09 · AUT10    | Norm compliance         |
| `render`      | AUT10                 | AUT10            | Geometry mutation       |
| `sdk`         | Public API            | DEV02            | Internal packages       |
| `api`         | HTTP/gRPC surface     | DEV02            | Domain logic            |
| `shared`      | Cross-cutting         | DEV01 §shared    | Feature logic           |

**ENG02R8:** No package **may violate** another domain boundary.

**ENG02R9:** Dependencies **must** be unidirectional — ENG05 graph.

---

## 6. Official Dependency Order

```
DOC
  ↓ INT
  ↓ DES
  ↓ DEC
  ↓ KRN
  ↓ MEM
  ↓ AUT
  ↓ SDK
  ↓ API
  ↓ Desktop
```

**ENG02R10:** Lower layer **must not** depend on higher layer.

**ENG02R11:** SDK **is** the only public consumption path for apps — DEV02R11.

---

## 7. Coding Standards

| Area             | Standard                                                |
| ---------------- | ------------------------------------------------------- |
| Naming           | kebab-case paths · PascalCase types · camelCase members |
| Folder Structure | Mirror ENG13 · ENG03 package map                        |
| Imports          | Public API only across packages — ENG05                 |
| Dependency Rules | Acyclic · declared in package.json                      |
| Logging          | Structured · ENG10 trace ids                            |
| Exceptions       | Branded errors · domain boundary                        |
| Configuration    | Environment + feature flags                             |
| Feature Flags    | Central registry · default safe                         |
| Telemetry        | ENG10 metrics on public operations                      |
| Metrics          | RED/USE per service boundary                            |

**ENG02R12:** Public API change **requires** contract test update.

---

## 8. Testing Strategy

| Type              | Scope                        | Authority     |
| ----------------- | ---------------------------- | ------------- |
| Unit              | Pure domain · single package | ENG07         |
| Integration       | Cross-package · adapters     | ENG07         |
| Contract          | SDK · API · IMP contracts    | ENG07 · DEV30 |
| Regression        | Golden files · snapshots     | ENG07         |
| Performance       | Budget ENG11                 | ENG11         |
| Stress            | Queue · memory limits        | ENG11         |
| Plugin Tests      | KRN10 load/unload            | ENG07         |
| Rhino Tests       | AUT04 · DEV06                | ENG07         |
| Grasshopper Tests | AUT05 · DEV12                | ENG07         |
| End-to-End        | Desktop · AUT01 cycle        | ENG07         |

**ENG02R13:** No module merge without **unit + integration** pass.

**ENG02R14:** AUT04/AUT05 **must** have platform test harness before GA.

---

## 9. CI/CD

| Component                | Implementation                      |
| ------------------------ | ----------------------------------- |
| Platform                 | GitHub Actions                      |
| Build Matrix             | Windows · macOS · Linux             |
| Automatic Tests          | Unit · integration · contract on PR |
| Documentation Validation | Manifest · link check · POST-IT     |
| Release Pipeline         | ENG08 semver · AR01 tag             |

**ENG02R15:** CI **blocking** on all quality gates §10.

---

## 10. Quality Gates

No Pull Request may merge unless:

| Gate                    | Requirement                      |
| ----------------------- | -------------------------------- |
| Architecture Validation | AR01 · DEV30 compliance          |
| 12 POST-IT Validation   | Constitution checklist           |
| 3 Pillars Validation    | §2 attestation                   |
| Unit Tests              | Pass · coverage threshold ENG06  |
| Integration Tests       | Pass                             |
| Documentation Updated   | docs/ · manifest                 |
| API Contracts Updated   | contracts/ · breaking change ADR |
| Version Updated         | Semver · changelog               |

**ENG02R16:** Gate skip **forbidden** — ENG01R8.

---

## 11. Definition of Done

Every module is complete only when **all** present:

| Artifact      | Complete                      |
| ------------- | ----------------------------- |
| Code          | Merged · reviewed             |
| Tests         | Unit · integration · contract |
| Documentation | Package README · CA link      |
| Examples      | Minimal working sample        |
| API           | Public surface documented     |
| Contracts     | Schema/version pinned         |
| Logging       | Structured operations         |
| Telemetry     | Metrics on hot paths          |
| Performance   | Within ENG11 budget           |
| Validation    | Three pillars · POST-IT       |

**ENG02R17:** DoD checklist **required** in PR template.

---

## 12. Mermaid

### 12.1 Engineering Architecture

```mermaid
flowchart TB
    AR01[AR01 Architecture Release] --> ENG02[ENG-02 Blueprint]
    ENG02 --> ENG13[ENG13 Repository]
    ENG02 --> ENG03[ENG03 Packages]
    ENG02 --> ENG07[ENG07 Testing]
    subgraph Domains["Architecture Domains"]
        DOC --> INT --> DES --> DEC --> KRN --> MEM --> AUT
    end
    Domains --> ENG02
    ENG02 --> SDK[packages/sdk]
    SDK --> API[packages/api]
    API --> Desktop[apps/desktop]
```

### 12.2 Build Pipeline

```mermaid
flowchart LR
    PR[Pull Request] --> P1[POST-IT Gate]
    P1 --> P2[3 Pillars Gate]
    P2 --> P3[Architecture Gate]
    P3 --> UT[Unit Tests]
    UT --> IT[Integration Tests]
    IT --> DOC[Docs Validation]
    DOC --> MERGE[Merge]
    MERGE --> REL[Release ENG08]
```

### 12.3 Dependency Graph

```mermaid
flowchart TB
    DOC[DOC] --> INT[INT]
    INT --> DES[DES]
    DES --> DEC[DEC]
    DEC --> KRN[KRN]
    KRN --> MEM[MEM]
    MEM --> AUT[AUT]
    AUT --> SDK[SDK]
    SDK --> API[API]
    API --> DT[Desktop]
```

### 12.4 Package Graph

```mermaid
flowchart LR
    subgraph Platform["Platform Packages"]
        rhino[rhino]
        gh[grasshopper]
        revit[revit]
        qgis[qgis]
    end
    subgraph Core["Core Stack"]
        kernel[kernel]
        memory[memory]
        execution[execution]
    end
    kernel --> execution
    memory --> execution
    execution --> rhino
    execution --> gh
    execution --> revit
    sdk[sdk] --> Platform
    Core --> sdk
```

---

## 13. Rules — ENG02R1–ENG02R50

| Rule         | Statement                                                                    |
| ------------ | ---------------------------------------------------------------------------- |
| **ENG02R1**  | ENG02 **must not** alter AR01 · DEV30R12 contracts.                          |
| **ENG02R2**  | ENG02 **implements** architecture — never replaces CA.                       |
| **ENG02R3**  | PR **must** attest three-pillar validation.                                  |
| **ENG02R4**  | POST-IT violation **blocks** merge.                                          |
| **ENG02R5**  | New package **declares** principles — ENG03.                                 |
| **ENG02R6**  | No artifact **outside** official monorepo structure.                         |
| **ENG02R7**  | New cognitive code **targets** packages/ not src/.                           |
| **ENG02R8**  | No package **violates** another domain.                                      |
| **ENG02R9**  | Dependencies **unidirectional** — ENG05.                                     |
| **ENG02R10** | Lower layer **must not** depend on higher.                                   |
| **ENG02R11** | Apps consume **SDK only** — DEV02R11.                                        |
| **ENG02R12** | Public API change **requires** contract tests.                               |
| **ENG02R13** | Merge requires **unit + integration** pass.                                  |
| **ENG02R14** | AUT04/AUT05 **platform tests** before GA.                                    |
| **ENG02R15** | CI **blocking** on all gates §10.                                            |
| **ENG02R16** | Gate skip **forbidden**.                                                     |
| **ENG02R17** | DoD checklist **in PR template**.                                            |
| **ENG02R18** | Architecture First — **design before code**.                                 |
| **ENG02R19** | Execution over Conversation — **AUT over chat-only**.                        |
| **ENG02R20** | Deterministic Runtime — **KRN reproducibility**.                             |
| **ENG02R21** | Strong Typing — **branded types** domain boundary.                           |
| **ENG02R22** | Plugin First — **KRN10** adapter pattern.                                    |
| **ENG02R23** | Test First — **ENG07** before feature complete.                              |
| **ENG02R24** | Documentation Driven — **manifest sync** on doc change.                      |
| **ENG02R25** | DDD — **one bounded context** per package domain.                            |
| **ENG02R26** | Clean/Hexagonal — **ports inward** domain.                                   |
| **ENG02R27** | Event Driven — **domain events** not direct calls cross-context.             |
| **ENG02R28** | DI — **constructor injection** IMP01 pattern.                                |
| **ENG02R29** | CQRS **only** when read/write scale justifies.                               |
| **ENG02R30** | PILLAR 02 — **strengthen** computational design intelligence.                |
| **ENG02R31** | PILLAR 03 — **improve** autonomous execution capability.                     |
| **ENG02R32** | DOC package **no** CAD dependencies.                                         |
| **ENG02R33** | INT package **no** AUT execution deps.                                       |
| **ENG02R34** | DEC **no** direct RhinoCommon.                                               |
| **ENG02R35** | KRN **no** domain knowledge imports.                                         |
| **ENG02R36** | MEM **no** platform SDK imports.                                             |
| **ENG02R37** | AUT **reads** MEM snapshot refs.                                             |
| **ENG02R38** | contracts/ **versioned** breaking = ADR.                                     |
| **ENG02R39** | tools/ **no** product logic.                                                 |
| **ENG02R40** | scripts/ **CI and devops** only.                                             |
| **ENG02R41** | Windows · macOS · Linux **matrix** on release branch.                        |
| **ENG02R42** | Rhino/GH tests **Windows primary** macOS secondary.                          |
| **ENG02R43** | Feature flag **default off** new AUT paths.                                  |
| **ENG02R44** | Telemetry **opt-in** PII scrub.                                              |
| **ENG02R45** | Performance regression **blocks** merge ENG11.                               |
| **ENG02R46** | ENG02 **compatible** ENG01 · ENG03–ENG12 · IMP · DEV · SDK · API · SYS · UI. |
| **ENG02R47** | Sprint 2 **normative** — packages/ planned MEP.                              |
| **ENG02R48** | Examples **mandatory** new public API.                                       |
| **ENG02R49** | Changelog **required** user-visible change.                                  |
| **ENG02R50** | Retention permanent — engineering blueprint audit.                           |

---

## 14. Compatibility

| Scope                                   | Relationship                            |
| --------------------------------------- | --------------------------------------- |
| DOC · INT · DES · DEC · KRN · MEM · AUT | Implements — does not redefine          |
| SDK · API                               | Downstream consumption layers           |
| SYS · UI                                | Desktop shell consumes API              |
| ENG01                                   | Parent governance                       |
| ENG13 · ENG03–ENG12                     | Physical · package · operational detail |
| AR01 · DEV30                            | Normative architecture reference        |

---

## Integration Index

| Document                                                                      | Integration                    |
| ----------------------------------------------------------------------------- | ------------------------------ |
| [Engineering Governance Architecture](ENGINEERING_GOVERNANCE_ARCHITECTURE.md) | ENG01                          |
| [Repository Architecture](REPOSITORY_ARCHITECTURE.md)                         | ENG13 — physical               |
| [Package Architecture](PACKAGE_ARCHITECTURE.md)                               | ENG03 — registry               |
| [Testing Architecture](TESTING_ARCHITECTURE.md)                               | ENG07                          |
| [Quality Assurance Architecture](QUALITY_ASSURANCE_ARCHITECTURE.md)           | ENG06                          |
| [Build & Workspace Architecture](BUILD_WORKSPACE_ARCHITECTURE.md)             | ENG04                          |
| [Dependency Architecture](DEPENDENCY_ARCHITECTURE.md)                         | ENG05                          |
| [Release Engineering Architecture](RELEASE_ENGINEERING_ARCHITECTURE.md)       | ENG08                          |
| [Execution Sprints Index](sprints/EXECUTION_SPRINTS.md)                       | SPR01–SPR10 program            |
| [Program Management Index](program/README.md)                                 | PGM01–PGM08 executive tracking |
| [Bootstrap Index](../bootstrap/README.md)                                     | BOOT00 — developer bootstrap   |
| [Governance](../GOVERNANCE.md)                                                | #122                           |

---

## Document History

| Version | Date       | Author                         | Changes                                         |
| ------- | ---------- | ------------------------------ | ----------------------------------------------- |
| 1.0     | 2026-07-23 | CTO · Chief Software Architect | Initial Engineering Blueprint — ENG02-PEAI-2026 |
