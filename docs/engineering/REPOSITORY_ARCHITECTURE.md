# Repository Architecture

## ENG-13 — Autoridade Máxima sobre o Monorepo

| Field                      | Value                                                                                                                                                 |
| -------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**            | ENG13-PEAI-2026                                                                                                                                       |
| **Version**                | 1.0                                                                                                                                                   |
| **Status**                 | **Active — Maximum Repository Authority**                                                                                                             |
| **Owner**                  | Chief Software Architect · Platform Engineering                                                                                                       |
| **Co-owners**              | CTO · Chief Product Architect                                                                                                                         |
| **Issued under**           | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #99                                                                             |
| **Parent authority**       | [Engineering Governance Architecture](ENGINEERING_GOVERNANCE_ARCHITECTURE.md) ENG01 · [Governance](../GOVERNANCE.md)                                  |
| **Architecture alignment** | [Architecture Release 1.0](../../releases/v1.0/ARCHITECTURE_RELEASE.md) AR01 · [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md) DEV01 |
| **Last Reviewed**          | 2026-07-23                                                                                                                                            |
| **Horizon**                | Permanent — evolves via EDR + ADR only                                                                                                                |
| **Nature**                 | **Repository layer** — physical structure, ownership, namespaces, validation — no product logic                                                       |

**Autoridade:** Este documento define **oficialmente a Repository Architecture** do PE AI Studio.

A Repository Architecture estabelece a **organização física, lógica e normativa do monorepo**, definindo domínios, ownership, boundaries, convenções, namespaces e políticas de evolução do código-fonte.

**Nenhum artefato poderá ser criado fora desta arquitetura.**

---

## Distinção inviolável

| Documento                                                                     | Pergunta                                         | Escopo                                 |
| ----------------------------------------------------------------------------- | ------------------------------------------------ | -------------------------------------- |
| **Repository Architecture (este doc)**                                        | _Como o monorepo é organizado fisicamente?_      | Paths · ownership · namespaces — ENG13 |
| [Engineering Governance Architecture](ENGINEERING_GOVERNANCE_ARCHITECTURE.md) | _Como a engenharia governa a implementação?_     | Policies · CI/CD · quality — ENG01     |
| [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md)              | _Como o código reflete a arquitetura cognitiva?_ | Package cognitive mapping — DEV01      |
| [Architecture Release 1.0](../../releases/v1.0/ARCHITECTURE_RELEASE.md)       | _Qual arquitetura está congelada?_               | Normative CA + DEV — AR01              |

**Regras de isolamento:**

- Repository Architecture **NÃO redefine** contratos cognitivos — DEV01 · AR01
- Repository Architecture **NÃO altera** políticas de qualidade/release — ENG01
- Repository Architecture **NÃO implementa** lógica de produto — DEV03
- **Única** responsabilidade: **estrutura oficial do repositório e governança física de artefactos** — ENG13R11

---

## Princípio Fundamental

O repositório é a **materialização física** da arquitetura. Cada pasta, package e artefacto deve ser **rastreável**, **owned** e **validável**.

---

## Princípio Arquitetural Oficial

> _"A Repository Architecture estabelece a organização oficial do monorepo do PE AI Studio, garantindo modularidade, escalabilidade, rastreabilidade e governança sobre todos os artefatos da plataforma."_

---

## Official Artifacts

| Artefacto                | Definição                                           |
| ------------------------ | --------------------------------------------------- |
| **Repository Manifest**  | Authoritative root structure — ENG13 §6             |
| **Repository Inventory** | Complete path catalog with ownership                |
| **Folder Registry**      | Every top-level and domain folder                   |
| **Ownership Registry**   | Team · individual owner per path/package            |
| **Namespace Registry**   | Python · C# · TypeScript namespace map              |
| **Repository Graph**     | Physical dependency and containment graph — `REP_*` |
| **Compliance Report**    | Structure validation against ENG13                  |

---

## Official Repository Graph

O **Repository Graph (REP Graph)** — node type `REP_*`:

```
Architecture Release 1.0 (AR01)
    ↓
Engineering Governance (ENG01)
    ↓
Repository Architecture (ENG13)
    ↓
Workspace
    ↓
packages/ · apps/ · plugins/ · services/
    ↓
docs/ · tests/ · tools/ · scripts/
    ↓
releases/ · examples/ · resources/
    ↓
CI/CD Validation
```

---

## Platform Stack Position

| Layer                                                            | Authority | Repository role                 |
| ---------------------------------------------------------------- | --------- | ------------------------------- |
| **Architecture Release 1.0**                                     | AR01      | Traceability target             |
| **Engineering Governance**                                       | ENG01     | Parent policy authority         |
| **Repository Architecture**                                      | **ENG13** | **Physical monorepo authority** |
| [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md) | DEV01     | Cognitive package mapping       |
| CI Structure Validator                                           | ENG13 §8  | Automated enforcement           |

---

## 1. Mission

Estabelecer uma **estrutura de repositório escalável, modular, auditável** e preparada para sustentar a evolução contínua do PE AI Studio como plataforma cognitiva para **Arquitetura, BIM, Design Computacional e IA**.

**Objectivos:**

1. Estrutura oficial única — ENG13R1
2. Ownership explícito por path/package — ENG13R2
3. Zero dependências circulares — ENG13R3
4. Convenções de naming uniformes — ENG13R4
5. Rastreabilidade documental — ENG13R5
6. Validação automatizada — ENG13R11

---

## 2. Scope

| #   | Domain            | Root path                             | Authority              |
| --- | ----------------- | ------------------------------------- | ---------------------- |
| 1   | **Monorepo**      | `/`                                   | Repository Manager     |
| 2   | **Packages**      | `packages/`                           | Package Registry       |
| 3   | **Applications**  | `apps/`                               | Product Engineering    |
| 4   | **Plugins**       | `plugins/` · `apps/*-plugin/`         | Product Engineering    |
| 5   | **Services**      | `services/`                           | Platform Engineering   |
| 6   | **Documentation** | `docs/` · `adr/` · `edr/`             | Documentation Registry |
| 7   | **Testing**       | `tests/`                              | Testing Manager        |
| 8   | **Tools**         | `tools/`                              | Platform Engineering   |
| 9   | **Scripts**       | `scripts/`                            | Automation Manager     |
| 10  | **Templates**     | `templates/` · `resources/templates/` | DX Manager             |
| 11  | **Resources**     | `resources/`                          | Product Engineering    |
| 12  | **Releases**      | `releases/`                           | Release Registry       |
| 13  | **Examples**      | `examples/`                           | DX Manager             |
| 14  | **CI/CD**         | `.github/` · `Makefile`               | DevOps                 |

_Transitional:_ `src/` — legacy Sprint 2 code — migration target `packages/` per DEV01 §4.4 · ENG13R10.

---

## 3. Principles

| #   | Principle                  | Rule                                     |
| --- | -------------------------- | ---------------------------------------- |
| P1  | **Repository as Platform** | Monorepo is the delivery unit — ENG13R1  |
| P2  | **Architecture First**     | Every path maps to AR01/DEV — ENG13R5    |
| P3  | **Bounded Contexts**       | One package = one responsibility — DEV01 |
| P4  | **Package Isolation**      | Public API only — ENG01R2                |
| P5  | **Explicit Ownership**     | No orphan paths — ENG13R2                |
| P6  | **No Cyclic Dependencies** | Acyclic graph — ENG13R3                  |
| P7  | **Documentation First**    | docs/ indexed — ENG13R7                  |
| P8  | **Automation First**       | CI validates structure — ENG13R11        |
| P9  | **Scalability**            | Add packages without root sprawl         |
| P10 | **Maintainability**        | Predictable conventions — ENG13R4        |

---

## 4. Architecture

### 4.1 Official engineering stack

```
Architecture Release 1.0 (AR01)
    ↓
Engineering Governance (ENG01)
    ↓
Repository Architecture (ENG13)
    ↓
Workspace
    ↓
Packages
    ↓
Applications
    ↓
Plugins
    ↓
Services
    ↓
Releases
```

### 4.2 Containment model

```mermaid
flowchart TB
    ROOT[Repository Root]
    APPS[apps/]
    PKG[packages/]
    PLG[plugins/]
    SVC[services/]
    DOC[docs/]
    TST[tests/]
    REL[releases/]

    ROOT --> APPS
    ROOT --> PKG
    ROOT --> PLG
    ROOT --> SVC
    ROOT --> DOC
    ROOT --> TST
    ROOT --> REL
    PKG --> APPS
    PKG --> PLG
```

**Regra:** `apps/` e `plugins/` **consomem** `packages/` via SDK — nunca contêm lógica cognitiva — DEV01R3 · ENG13R5.

---

## 5. Official Structure

### 5.1 Root layout (authoritative)

```
/
├── apps/                   # Deployable applications
├── packages/               # Cognitive + platform libraries
├── plugins/                # Native plugin manifests · binaries
├── services/               # Long-running backend services
├── docs/                   # Official documentation
├── tests/                  # Test taxonomy root
├── tools/                  # Engineering tooling
├── scripts/                # CI · validation · automation
├── examples/               # Reference implementations
├── resources/              # Static assets · schemas
├── templates/              # Project · package · ADR templates
├── releases/               # Architecture releases · conformance
├── sdk/                    # Language bindings — DEV01 §7
├── adr/                    # Architecture Decision Records
├── edr/                    # Engineering Decision Records
├── src/                    # TRANSITIONAL — Sprint 2 legacy
├── .github/                # CI/CD workflows · templates
├── .vscode/                # Workspace settings · extensions
├── pyproject.toml          # Python workspace root
├── Makefile                # Developer commands
├── README.md               # Product entry
├── DEVELOPMENT.md          # Developer quick start
└── CHANGELOG.md            # Release history
```

### 5.2 Forbidden at root

| Anti-pattern                         | Action                             |
| ------------------------------------ | ---------------------------------- |
| Ad-hoc top-level directories         | ADR + Repository Manifest update   |
| Cognitive code in new `src/` modules | Block — use `packages/` — ENG13R10 |
| Secrets in repo                      | `.env` gitignored · vault only     |
| Duplicate documentation trees        | Single `docs/` authority           |

### 5.3 apps/ (official)

```
apps/
├── rhino-plugin/           # DEV04 — C# host adapter
├── grasshopper-platform/   # DEV08 — C# parametric host
├── cli/                    # Python CLI — ops · batch
├── desktop/                # Reserved — unified shell
├── future-web/             # Reserved — browser client
└── future-cloud/           # Reserved — control plane
```

### 5.4 packages/ (official — summary)

Full cognitive mapping: [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md) DEV01 §5.

```
packages/
├── core-sdk/               # DEV02 — cognitive nucleus
├── core/                   # Kernel · project-brain
├── runtime/                # DEV03 — execution host
├── memory/                 # CA-03
├── knowledge/              # CA-02
├── reasoning/              # CA-04
├── agents/                 # CA-05
├── orchestration/          # CA-05 · CA-06
├── workflow/               # DEV26
├── planning/               # DEV21
├── rhino/                  # DEV04–07
├── grasshopper/            # DEV08–19
├── shared/                 # Cross-cutting domain primitives
├── interfaces/             # Cross-package ports · DTOs
└── events/                 # Event envelope schema
```

### 5.5 docs/ (official)

```
docs/
├── architecture/           # CA-01 → CA-06
├── development/            # DEV-01 → DEV-30
├── engineering/            # ENG-01 → ENG-XX
├── ai/                     # Engine specifications
├── testing/                # Test strategy · matrix
├── governance/             # Process documents
├── c4/                     # Structural views
└── directives/             # Executive Directives
```

### 5.6 tests/ (official)

```
tests/
├── unit/                   # Per-module unit tests
├── integration/            # Cross-layer integration
├── core-sdk/               # DEV02 suites
├── runtime/                # DEV03 suites
├── rhino/                  # DEV04–07 suites
├── grasshopper/            # DEV08–19 suites
├── workflow/               # DEV26 suites
└── governance/             # Baseline · repository validation
    └── architecture-baseline/
    └── repository/         # ENG13 structure tests
```

### 5.7 tools/ · scripts/

| Path                                  | Purpose                        |
| ------------------------------------- | ------------------------------ |
| `tools/architecture-baseline/`        | DEV30 conformance tooling      |
| `tools/codegen/`                      | Deterministic generators       |
| `scripts/check_documentation.py`      | Documentation gate             |
| `scripts/run_import_linter.py`        | Boundary validation            |
| `scripts/run_baseline_conformance.py` | AR01 audit                     |
| `scripts/run_repository_validator.py` | ENG13 structure gate (planned) |

---

## 6. Components

| Component                  | Manager              | Responsibility                      |
| -------------------------- | -------------------- | ----------------------------------- |
| **Repository Manager**     | Platform Engineering | Root structure · manifest authority |
| **Workspace Manager**      | Platform Engineering | `.vscode/` · dev environment        |
| **Ownership Manager**      | Engineering leads    | Owner assignment · RACI             |
| **Namespace Manager**      | Platform Engineering | Python/C#/TS namespace map          |
| **Package Registry**       | Platform Engineering | Package inventory · semver          |
| **Repository Validator**   | DevOps               | CI structure checks — ENG13R11      |
| **Structure Validator**    | DevOps               | Folder · naming conventions         |
| **Documentation Registry** | Technical Writing    | docs/ index · manifest sync         |
| **Release Registry**       | Release Manager      | `releases/` · SemVer artifacts      |
| **Compliance Manager**     | Chief Architect      | AR01 · ENG01 · ENG13 audit          |

---

## 7. Models

| Model                       | Purpose                              | Schema     |
| --------------------------- | ------------------------------------ | ---------- |
| **Repository Model**        | Root containment hierarchy           | `REP_ROOT` |
| **Workspace Model**         | Developer machine layout             | `REP_WS`   |
| **Folder Model**            | Directory anatomy · allowed children | `REP_DIR`  |
| **Package Ownership Model** | Owner · tier · escalation            | `REP_OWN`  |
| **Namespace Model**         | Import paths · public surface        | `REP_NS`   |
| **Repository Graph**        | Containment + dependency edges       | `REP_*`    |

---

## 8. Pipelines

| Pipeline                          | Trigger          | Output                 | Validator          |
| --------------------------------- | ---------------- | ---------------------- | ------------------ |
| **Repository Bootstrap**          | New clone        | Workspace ready        | Workspace Manager  |
| **Package Registration**          | New package ADR  | Package Registry entry | ENG13R2 · ENG13R5  |
| **Ownership Validation**          | PR / sprint gate | Ownership Report       | ENG13R2            |
| **Namespace Validation**          | PR               | Namespace diff         | ENG13R4            |
| **Repository Validation**         | CI on every PR   | Pass / fail            | ENG13R11           |
| **Documentation Synchronization** | PR with code     | Manifest updated       | ENG13R7            |
| **Release Packaging**             | Release tag      | Release Registry entry | ENG01R8            |
| **Repository Audit**              | Sprint gate      | Compliance Report      | Compliance Manager |

---

## 9. Artifacts

| Artifact                 | Location                                 | Owner               |
| ------------------------ | ---------------------------------------- | ------------------- |
| **Repository Manifest**  | ENG13 §5 · DEV01 §4                      | Repository Manager  |
| **Repository Inventory** | Generated CI report                      | Repository Manager  |
| **Folder Registry**      | `tools/repository/` (planned)            | Structure Validator |
| **Ownership Registry**   | DEV01 Module Registry + ENG13            | Ownership Manager   |
| **Namespace Registry**   | Per-package `pyproject.toml` / `.csproj` | Namespace Manager   |
| **Repository Graph**     | import-linter + containment map          | Dependency Manager  |
| **Compliance Report**    | Sprint gate · ENG13 audit                | Compliance Manager  |

---

## 10. Public APIs

| API                | Purpose                         | Consumer         |
| ------------------ | ------------------------------- | ---------------- |
| **Repository API** | Query official paths · manifest | Developers · CI  |
| **Workspace API**  | Query workspace configuration   | IDE · onboarding |
| **Ownership API**  | Query owner per path/package    | PR reviewers     |
| **Namespace API**  | Query allowed import paths      | import-linter    |
| **Validation API** | Run structure validation        | CI · pre-commit  |

_Implementação evolui via EDR — contratos documentados por ENG13R4._

---

## 11. Repository Policies

### 11.1 Naming Convention

| Element                 | Convention                          | Example                 |
| ----------------------- | ----------------------------------- | ----------------------- |
| **Top-level directory** | lowercase · plural where collection | `packages/` · `apps/`   |
| **Package directory**   | `kebab-case`                        | `packages/core-sdk/`    |
| **Python module**       | `snake_case`                        | `project_brain/`        |
| **C# project**          | `PascalCase`                        | `PeAi.RhinoPlugin/`     |
| **Test file**           | `test_<module>.py`                  | `test_project_brain.py` |
| **Script**              | `snake_case.py`                     | `run_import_linter.py`  |

### 11.2 Folder Convention

| Rule                   | Description                                                 |
| ---------------------- | ----------------------------------------------------------- |
| **Depth limit**        | Max 4 levels under `packages/` without ADR                  |
| **Index files**        | Every Python package has `__init__.py` exporting public API |
| **No misc/**           | Use `shared/` or specific package                           |
| **README per package** | Required — owner · DEV traceability                         |

### 11.3 Package Convention

| Rule                             | Description                                        |
| -------------------------------- | -------------------------------------------------- |
| **One DEV authority**            | Each package maps to one primary DEV doc — ENG13R5 |
| **pyproject.toml**               | Every Python package — independent semver          |
| **public/ surface**              | Explicit public API module or `__all__`            |
| **tests co-located or mirrored** | `tests/<domain>/` mirrors package                  |

### 11.4 Namespace Convention

| Stack                   | Root namespace     | Example               |
| ----------------------- | ------------------ | --------------------- |
| **Python packages**     | `pe_ai.<domain>`   | `pe_ai.project_brain` |
| **C# plugins**          | `PeAi.<Platform>`  | `PeAi.Rhino`          |
| **TypeScript (future)** | `@pe-ai/<package>` | `@pe-ai/core-sdk`     |

### 11.5 Ownership Convention

| Tier          | Owner type           | Escalation               |
| ------------- | -------------------- | ------------------------ |
| **Platform**  | Platform Engineering | Chief Software Architect |
| **Product**   | Product Engineering  | Chief Product Architect  |
| **Cognitive** | AI Architecture      | Chief AI Architect       |
| **Docs**      | Technical Writing    | Chief Architect          |

Every path in Repository Inventory **must** have an owner — ENG13R2.

### 11.6 Versioning Convention

| Scope                    | Scheme                                 | Authority                                                        |
| ------------------------ | -------------------------------------- | ---------------------------------------------------------------- |
| **Product release**      | SemVer                                 | [REPOSITORY_RELEASE_GUIDE.md](../../REPOSITORY_RELEASE_GUIDE.md) |
| **Python package**       | Independent SemVer in `pyproject.toml` | DEV01                                                            |
| **Architecture release** | AR01 · AR02+                           | `releases/`                                                      |
| **Documentation**        | Per-doc version in metadata            | GOVERNANCE                                                       |

---

## 12. Transitional State (Sprint 2)

| Current                    | Target                         | Status              |
| -------------------------- | ------------------------------ | ------------------- |
| `src/atlas/project_brain/` | `packages/core/project-brain/` | Implemented in src  |
| `src/shared/`              | `packages/shared/`             | Implemented in src  |
| `src/ai_gateway/`          | `packages/runtime/gateway/`    | Planned             |
| `src/platform/`            | `packages/core/platform/`      | Planned             |
| `packages/` (root)         | Full monorepo target           | **Not yet on disk** |
| `apps/`                    | Native applications            | **Not yet on disk** |

**Rule ENG13R10:** No new cognitive modules in `src/` — all new work targets `packages/` per ADR migration plan.

---

## 13. Rules

| Rule         | Statement                                                                                                  |
| ------------ | ---------------------------------------------------------------------------------------------------------- |
| **ENG13R1**  | Nenhum artefato poderá existir fora da estrutura oficial definida em ENG13 §5.                             |
| **ENG13R2**  | Todo path e package deve possuir owner registado no Ownership Registry.                                    |
| **ENG13R3**  | Nenhuma dependência circular é permitida entre packages ou apps.                                           |
| **ENG13R4**  | Toda convenção de naming (§11.1) deve ser respeitada.                                                      |
| **ENG13R5**  | Todo package deve mapear para documento DEV ou CA da Architecture Release 1.0.                             |
| **ENG13R6**  | Nenhum diretório órfão é permitido na raiz do repositório.                                                 |
| **ENG13R7**  | Toda documentação oficial reside em `docs/` ou é referenciada no Documentation Manifest.                   |
| **ENG13R8**  | Testes devem espelhar a estrutura de packages conforme [Testing Strategy](../testing/TESTING_STRATEGY.md). |
| **ENG13R9**  | Toda adição de path raiz ou domínio exige atualização do Repository Manifest e ADR.                        |
| **ENG13R10** | Código cognitivo novo deve targetar `packages/` — não `src/` (transitional).                               |
| **ENG13R11** | O repositório deve passar validação estrutural automatizada em CI.                                         |
| **ENG13R12** | A Repository Architecture deve permanecer compatível com AR01 e ENG01.                                     |

**Status:** Frozen — changes require EDR + ENG13 amendment.

---

## 14. Compatibility Declaration

### 14.1 Declared compatibility

| Scope     | Reference                                                                     | Relationship                               |
| --------- | ----------------------------------------------------------------------------- | ------------------------------------------ |
| **AR01**  | [Architecture Release 1.0](../../releases/v1.0/ARCHITECTURE_RELEASE.md)       | Physical layout preserves normative scope  |
| **ENG01** | [Engineering Governance Architecture](ENGINEERING_GOVERNANCE_ARCHITECTURE.md) | Implements ENG01 §11 Repository Governance |
| **DEV01** | [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md)              | Cognitive package mapping — complementary  |
| **DEV30** | [Architecture Baseline](../development/ARCHITECTURE_BASELINE_GOVERNANCE.md)   | Conforms — DEV30R12                        |

### 14.2 Explicit non-changes

| Assertion                              | Guarantee                                              |
| -------------------------------------- | ------------------------------------------------------ |
| **Não altera contratos públicos**      | ENG01R2 · DEV30R4 preserved                            |
| **Não modifica Architecture Baseline** | Read-only physical extension                           |
| **Não substitui DEV01**                | DEV01 = cognitive mapping · ENG13 = physical authority |
| **Conforme DEV30R12**                  | Future ENG-03+ requires Compatibility Declaration      |

---

## 15. Constraints

| Constraint                  | Description                      |
| --------------------------- | -------------------------------- |
| **Official structure only** | ENG13R1 — no shadow directories  |
| **Explicit ownership**      | ENG13R2 — RACI accountability    |
| **Acyclic dependencies**    | ENG13R3 — import-linter enforced |
| **Naming uniformity**       | ENG13R4 — CI naming checks       |
| **Document traceability**   | ENG13R5 — DEV/CA mapping         |
| **No root sprawl**          | ENG13R6 — ADR for new roots      |
| **CI validation**           | ENG13R11 — blocking gate         |
| **AR01 · ENG01 binding**    | ENG13R12                         |

---

## 16. Anti-Patterns

| Anti-pattern                     | Violation         | Correct action               |
| -------------------------------- | ----------------- | ---------------------------- |
| New top-level folder without ADR | ENG13R6 · ENG13R9 | ADR + manifest update        |
| Orphan package without owner     | ENG13R2           | Assign in Ownership Registry |
| Cognitive logic in `apps/`       | DEV01R3           | Move to `packages/`          |
| New code in `src/`               | ENG13R10          | Target `packages/`           |
| Circular import                  | ENG13R3           | Refactor via public API      |
| Undocumented package             | ENG13R5           | Link to DEV doc              |
| Tests outside taxonomy           | ENG13R8           | Mirror under `tests/`        |
| Duplicate docs tree              | ENG13R7           | Single `docs/` authority     |
| Non-kebab-case package path      | ENG13R4           | Rename per §11.1             |
| Skip structure CI                | ENG13R11          | Fix before merge             |

---

## 17. Integration

### 17.1 Engineering stack

| Document                                                                      | Integration                |
| ----------------------------------------------------------------------------- | -------------------------- |
| [Engineering Governance Architecture](ENGINEERING_GOVERNANCE_ARCHITECTURE.md) | Parent authority — ENG01   |
| [Architecture Release 1.0](../../releases/v1.0/ARCHITECTURE_RELEASE.md)       | Traceability target — AR01 |
| [Conformance Report](../../releases/v1.0/CONFORMANCE_REPORT.md)               | Architecture certification |

### 17.2 Development architecture

| Document                                                         | Integration                        |
| ---------------------------------------------------------------- | ---------------------------------- |
| [Repository Architecture](REPOSITORY_ARCHITECTURE.md)            | Parent — ENG13                     |
| [Package Architecture](PACKAGE_ARCHITECTURE.md)                  | Sibling — package registry — ENG03 |
| [Dependency Architecture](DEPENDENCY_ARCHITECTURE.md)            | Sibling — dependency graph — ENG05 |
| [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md) | Cognitive mapping — DEV01          |
| [Core SDK Architecture](../development/CORE_SDK_ARCHITECTURE.md) | `packages/core-sdk/` — DEV02       |
| [Runtime Architecture](../development/RUNTIME_ARCHITECTURE.md)   | `packages/runtime/` — DEV03        |

### 17.3 Operational documents

| Document                                                                        | Integration                       |
| ------------------------------------------------------------------------------- | --------------------------------- |
| [Engineering Manual](../ENGINEERING_MANUAL.md)                                  | Daily workflow                    |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                              | Test path taxonomy                |
| [Testing Architecture](TESTING_ARCHITECTURE.md)                                 | Test type authority — ENG07       |
| [Release Engineering Architecture](RELEASE_ENGINEERING_ARCHITECTURE.md)         | Release registry · SemVer — ENG08 |
| [Security Architecture](SECURITY_ARCHITECTURE.md)                               | Secrets · supply chain — ENG09    |
| [Observability Architecture](OBSERVABILITY_ARCHITECTURE.md)                     | Logging · health — ENG10          |
| [Performance Engineering Architecture](PERFORMANCE_ENGINEERING_ARCHITECTURE.md) | Plugin perf · graph — ENG11       |
| [Developer Experience Architecture](DEVELOPER_EXPERIENCE_ARCHITECTURE.md)       | Scaffold paths · CLI — ENG12      |
| [Documentation Manifest](../DOCUMENTATION_MANIFEST.yaml)                        | docs/ gate                        |
| [Governance](../GOVERNANCE.md)                                                  | Hierarchy                         |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)             | Authorization — #99               |
| [DEVELOPMENT.md](../../DEVELOPMENT.md)                                          | Developer entry                   |

### 17.4 Upstream · downstream

| Direction      | Documents                                               |
| -------------- | ------------------------------------------------------- |
| **Upstream**   | AR01 · ENG01 · GOVERNANCE · ED-001                      |
| **Downstream** | DEV01 (cognitive detail) · all packages · CI validators |

### 17.5 Ownership matrix

| Topic                         | Owner                                                                   |
| ----------------------------- | ----------------------------------------------------------------------- |
| **Repository Architecture**   | **ENG13 (this doc)**                                                    |
| **Package architecture**      | [Package Architecture](../engineering/PACKAGE_ARCHITECTURE.md) ENG03    |
| **Build & Workspace**         | [Build & Workspace Architecture](BUILD_WORKSPACE_ARCHITECTURE.md) ENG04 |
| **Dependency architecture**   | [Dependency Architecture](DEPENDENCY_ARCHITECTURE.md) ENG05             |
| **Cognitive package mapping** | [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md) DEV01  |
| **Engineering policies**      | [Engineering Governance](ENGINEERING_GOVERNANCE_ARCHITECTURE.md) ENG01  |
| **Structure CI validation**   | Platform Engineering                                                    |
| **Ownership Registry**        | Engineering leads                                                       |

---

## 18. Epilogue

A arquitetura **define** o produto. A engenharia **governa** a implementação. O repositório **materializa** a estrutura.

Com ENG13, o PE AI Studio possui **organização física oficial** — cada artefacto tem lugar, owner, namespace e validação. O monorepo deixa de ser convenção implícita e torna-se **contrato executável**.

> _"A Repository Architecture estabelece a organização oficial do monorepo do PE AI Studio, garantindo modularidade, escalabilidade, rastreabilidade e governança sobre todos os artefatos da plataforma."_

---

## Document History

| Version | Date       | Author                   | Changes                                           |
| ------- | ---------- | ------------------------ | ------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Repository Architecture — ENG13-PEAI-2026 |

**Retention:** Permanent — repository governance record.  
**Distribution:** All engineering; Platform Engineering; audit on request.
