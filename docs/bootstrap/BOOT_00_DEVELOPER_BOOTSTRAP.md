# Developer Bootstrap

## BOOT-00 — Bootstrap Oficial do Desenvolvedor

| Field                   | Value                                                                                 |
| ----------------------- | ------------------------------------------------------------------------------------- |
| **Document ID**         | BOOT00-PEAI-2026                                                                      |
| **Version**             | 1.0                                                                                   |
| **Status**              | **Normative — Developer Bootstrap Authority**                                         |
| **Owner**               | Platform Engineering Lead · CTO                                                       |
| **Issued under**        | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #204            |
| **Blueprint alignment** | [Engineering Blueprint](../engineering/ENGINEERING_BLUEPRINT.md) ENG02                |
| **Sprint alignment**    | [Sprint 01 — Foundation](../sprints/SPRINT_01_FOUNDATION.md) SPR01 (next step)        |
| **Freeze alignment**    | [ADR-0001 Architecture Freeze](../governance/adrs/ADR-0001-architecture-freeze-v1.md) |
| **Last Reviewed**       | 2026-07-23                                                                            |
| **Horizon**             | Empty repo → first executable platform                                                |

**Autoridade:** Define o **processo oficial de bootstrap** do PE AI Studio. Transforma repositório vazio (ou spec-only) na **primeira versão executável** da plataforma. **Não redefine arquitetura — implementa arquitetura congelada.**

---

## Distinção inviolável

| Documento                                                            | Escopo                                               |
| -------------------------------------------------------------------- | ---------------------------------------------------- |
| **BOOT00 (este doc)**                                                | Repo bootstrap · monorepo · desktop · CI · installer |
| [Engineering Blueprint](../engineering/ENGINEERING_BLUEPRINT.md)     | ENG02 — normative engineering plan                   |
| [Sprint 01 — Foundation](../sprints/SPRINT_01_FOUNDATION.md)         | SPR01 — runtime foundation after BOOT00              |
| [Repository Architecture](../engineering/REPOSITORY_ARCHITECTURE.md) | ENG13 — physical paths                               |

**Sequence:** BOOT00 → SPR01 → SPR02–SPR10

---

## 1. Purpose

BOOT00 transforms an empty (or documentation-only) repository into the **first executable version** of PE AI Studio.

Implements frozen architecture from:

DOC · INT · DES · DEC · KRN · MEM · AUT · **ENG02** · **SPR01–SPR10** · **ADR0001**

---

## 2. Mandatory Validation

Every implementation **SHALL** comply with:

| Gate                               | On failure     |
| ---------------------------------- | -------------- |
| **12 POST-IT Constitution**        | **SHALL stop** |
| **3 Pillars** (ENG02 §2)           | **SHALL stop** |
| **Architecture Freeze** (ADR-0001) | **SHALL stop** |
| **ENG02** Engineering Blueprint    | **SHALL stop** |
| **ADRs**                           | **SHALL stop** |
| **RFC Process** (if change needed) | **SHALL stop** |

---

## 3. Objectives

Bootstrap **SHALL** create:

| #   | Deliverable            |
| --- | ---------------------- |
| ✓   | Working Monorepo       |
| ✓   | Working Build System   |
| ✓   | Desktop Application    |
| ✓   | Package Infrastructure |
| ✓   | Dependency Injection   |
| ✓   | Configuration System   |
| ✓   | Logging                |
| ✓   | Event Bus              |
| ✓   | Testing Framework      |
| ✓   | CI/CD                  |
| ✓   | Installer Generation   |

---

## 4. Required Tools

| Category              | Tools                              |
| --------------------- | ---------------------------------- |
| **Operating Systems** | Windows 11 · macOS                 |
| **Development**       | Git · Node LTS · TypeScript · pnpm |
| **IDE**               | Cursor                             |
| **Desktop**           | Electron                           |
| **Package Manager**   | pnpm Workspaces                    |
| **Testing**           | Vitest                             |
| **Lint**              | ESLint                             |
| **Formatting**        | Prettier                           |
| **Git Hooks**         | Husky                              |
| **Build**             | Vite                               |
| **Installer**         | electron-builder                   |

**BOOT00R1:** Node LTS version **pinned** in `.nvmrc` / `packageManager` field.

---

## 5. Official Repository Structure

```
/apps
  desktop/
/packages
  core
  kernel
  memory
  decision
  rhino
  grasshopper
  workflow
  shared
  contracts
/plugins
/tests
/docs
/tools
/scripts
```

**Physical authority:** ENG02 §4 · ENG13. Legacy `src/` **read-only** — no new cognitive modules.

---

## 6. Bootstrap Phases

### BOOT-01 — Repository Initialization

|                  |                                                                     |
| ---------------- | ------------------------------------------------------------------- |
| **Deliverables** | Git initialized · package manager configured · workspace configured |
| **DoD**          | Repository builds                                                   |

### BOOT-02 — TypeScript Configuration

|                  |                                                     |
| ---------------- | --------------------------------------------------- |
| **Deliverables** | Base tsconfig · path aliases · shared configuration |
| **DoD**          | Compilation succeeds                                |

### BOOT-03 — Workspace Creation

|                  |                                             |
| ---------------- | ------------------------------------------- |
| **Deliverables** | Apps · packages · shared libraries scaffold |
| **DoD**          | Workspace recognized by pnpm                |

### BOOT-04 — Desktop Bootstrap

|                  |                                            |
| ---------------- | ------------------------------------------ |
| **Deliverables** | Electron · window · menu · IPC · lifecycle |
| **DoD**          | Desktop application opens                  |

### BOOT-05 — Core Runtime

|                  |                                                                  |
| ---------------- | ---------------------------------------------------------------- |
| **Deliverables** | DI · configuration · logging · telemetry · lifecycle · event bus |
| **DoD**          | Runtime initialized                                              |

### BOOT-06 — Testing Infrastructure

|                  |                                            |
| ---------------- | ------------------------------------------ |
| **Deliverables** | Vitest · coverage · mocking · CI execution |
| **DoD**          | Tests execute automatically                |

### BOOT-07 — Quality Infrastructure

|                  |                                               |
| ---------------- | --------------------------------------------- |
| **Deliverables** | ESLint · Prettier · Husky · commit validation |
| **DoD**          | Quality gates operational                     |

### BOOT-08 — Build System

|                  |                                                       |
| ---------------- | ----------------------------------------------------- |
| **Deliverables** | Production build · dev build · watch mode · packaging |
| **DoD**          | Build succeeds                                        |

### BOOT-09 — Installer Generation

|                  |                                                                  |
| ---------------- | ---------------------------------------------------------------- |
| **Deliverables** | Windows installer · macOS installer · Linux package · versioning |
| **DoD**          | Installer generated successfully                                 |

**Note:** Digital signature — future release gate.

### BOOT-10 — Smoke Test

| Verify               |     |
| -------------------- | --- |
| Application starts   |     |
| Logs operational     |     |
| Configuration loaded |     |
| Runtime initialized  |     |
| No fatal errors      |     |
| Desktop visible      |     |

| **DoD** | Application starts successfully |

---

## 7. Mermaid

```mermaid
flowchart TB
    subgraph Validation["Mandatory Gates"]
        POSTIT[12 POST-IT]
        PILLARS[3 Pillars]
        FREEZE[ADR-0001]
        ENG02G[ENG02]
    end
    Validation --> BOOT00[BOOT-00 Bootstrap]
    subgraph Phases["BOOT-01 → BOOT-10"]
        B1[Repo Init]
        B2[TypeScript]
        B3[Workspace]
        B4[Desktop]
        B5[Runtime]
        B6[Tests]
        B7[Quality]
        B8[Build]
        B9[Installer]
        B10[Smoke]
    end
    BOOT00 --> B1 --> B2 --> B3 --> B4 --> B5
    B5 --> B6 --> B7 --> B8 --> B9 --> B10
    B10 --> OUT[PE AI Studio Launches]
    OUT --> SPR01[SPR01 Foundation]
```

---

## 8. Output

**Expected result:**

- PE AI Studio **launches successfully**
- Application presents **initial workspace**
- Runtime **operational**
- **Ready for SPR01** implementation

---

## 9. Deliverables

Repository · Executable · Installer · Workspace · CI · Tests · Documentation

---

## 10. Acceptance Criteria

- [ ] Repository builds
- [ ] Application launches
- [ ] Tests pass
- [ ] Installer generated
- [ ] Workspace initialized
- [ ] No blocking errors
- [ ] Architecture preserved

---

## 11. Definition of Done

BOOT00 is complete **only when**:

| ✓   | Criterion                  |
| --- | -------------------------- |
| ✓   | Build succeeds             |
| ✓   | Desktop application opens  |
| ✓   | Installer generated        |
| ✓   | Runtime initialized        |
| ✓   | Tests passing              |
| ✓   | Quality gates passing      |
| ✓   | Repository ready for SPR01 |

**Validation report:** [BOOT00_VALIDATION.md](BOOT00_VALIDATION.md)

---

## 12. Next Step

**Begin [SPR01 — Foundation](../sprints/SPRINT_01_FOUNDATION.md)**

No architectural changes allowed after BOOT00. Implementation proceeds **exclusively** through the official Sprint roadmap ([Execution Sprints](../sprints/EXECUTION_SPRINTS.md)).

---

## 13. Rules — BOOT00R1–BOOT00R30

| Rule          | Statement                                                |
| ------------- | -------------------------------------------------------- |
| **BOOT00R1**  | No architecture redefinition — implement frozen CA only. |
| **BOOT00R2**  | Validation failure **stops** bootstrap.                  |
| **BOOT00R3**  | pnpm workspaces **mandatory**.                           |
| **BOOT00R4**  | TypeScript **strict** mode.                              |
| **BOOT00R5**  | Electron **apps/desktop** only — no duplicate shells.    |
| **BOOT00R6**  | DI single root container — IMP01 aligned.                |
| **BOOT00R7**  | Event bus in-process stub — full dispatch SPR07+.        |
| **BOOT00R8**  | Vitest **required** before BOOT-10.                      |
| **BOOT00R9**  | CI **blocking** on lint · test · build.                  |
| **BOOT00R10** | Husky **pre-commit** lint + format.                      |
| **BOOT00R11** | No new code in legacy `src/` cognitive paths.            |
| **BOOT00R12** | Package names **kebab-case** ENG02.                      |
| **BOOT00R13** | contracts/ **before** public package APIs.               |
| **BOOT00R14** | Installer **semver** 0.0.1 bootstrap tag.                |
| **BOOT00R15** | Smoke test **documented** in CI.                         |
| **BOOT00R16** | Windows + macOS **matrix** minimum.                      |
| **BOOT00R17** | Secrets **never** in repo — .env.example only.           |
| **BOOT00R18** | Documentation **manifest** sync on BOOT close.           |
| **BOOT00R19** | PGM02 matrix **updated** on package create.              |
| **BOOT00R20** | TD-003 **resolved** on BOOT00 complete.                  |
| **BOOT00R21** | Compatible ENG02 · ENG13 · IMP01 · IMP02.                |
| **BOOT00R22** | Compatible ADR-0001 · ADR-0004 plugins stub.             |
| **BOOT00R23** | No direct Rhino SDK in bootstrap packages.               |
| **BOOT00R24** | Telemetry **opt-in** PII scrub.                          |
| **BOOT00R25** | Logging structured JSON option.                          |
| **BOOT00R26** | Vite **apps/desktop** bundler.                           |
| **BOOT00R27** | electron-builder **config** versioned.                   |
| **BOOT00R28** | BOOT phases **sequential** — no skip.                    |
| **BOOT00R29** | BOOT00 validation report **BOOT00_VALIDATION.md**.       |
| **BOOT00R30** | Retention permanent — bootstrap audit record.            |

---

## Integration Index

| Document                                                                                 | Integration |
| ---------------------------------------------------------------------------------------- | ----------- |
| [Engineering Blueprint](../engineering/ENGINEERING_BLUEPRINT.md)                         | ENG02       |
| [Sprint 01 — Foundation](../sprints/SPRINT_01_FOUNDATION.md)                             | SPR01 next  |
| [Execution Sprints](../sprints/EXECUTION_SPRINTS.md)                                     | SPR program |
| [Package Implementation Matrix](../program/PGM_02_PACKAGE_IMPLEMENTATION_MATRIX.md)      | PGM02       |
| [Developer Experience Architecture](../engineering/DEVELOPER_EXPERIENCE_ARCHITECTURE.md) | ENG12       |
| [Governance](../GOVERNANCE.md)                                                           | #151        |

---

## Document History

| Version | Date       | Author               | Changes                    |
| ------- | ---------- | -------------------- | -------------------------- |
| 1.0     | 2026-07-23 | Platform Engineering | Initial — BOOT00-PEAI-2026 |
