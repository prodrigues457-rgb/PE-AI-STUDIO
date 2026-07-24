# Developer Experience Architecture

## ENG-12 — Autoridade Máxima sobre Developer Experience

| Field                      | Value                                                                                                                                                           |
| -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**            | ENG12-PEAI-2026                                                                                                                                                 |
| **Version**                | 1.0                                                                                                                                                             |
| **Status**                 | **Active — Maximum Developer Experience Authority**                                                                                                             |
| **Owner**                  | DX Lead · Platform Engineering                                                                                                                                  |
| **Co-owners**              | Chief Software Architect · Engineering Manager                                                                                                                  |
| **Issued under**           | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #109                                                                                      |
| **Parent authority**       | [Engineering Governance Architecture](ENGINEERING_GOVERNANCE_ARCHITECTURE.md) ENG01 · [Build & Workspace Architecture](BUILD_WORKSPACE_ARCHITECTURE.md) ENG04   |
| **Architecture alignment** | [Repository Architecture](REPOSITORY_ARCHITECTURE.md) ENG13 · [Package Architecture](PACKAGE_ARCHITECTURE.md) ENG03 · [Development Guide](../../DEVELOPMENT.md) |
| **Last Reviewed**          | 2026-07-23                                                                                                                                                      |
| **Horizon**                | Permanent — tooling evolves via EDR + MEP sprint gates                                                                                                          |
| **Nature**                 | **Developer Experience layer** — onboarding · CLI · templates · IDE — no product logic                                                                          |

**Autoridade:** Este documento estabelece **oficialmente** a Developer Experience Architecture do PE AI Studio.

A DX Architecture define os padrões, ferramentas, automações e fluxos de trabalho necessários para proporcionar uma experiência consistente, produtiva e reproduzível para todos os desenvolvedores da plataforma.

Estende a Engineering Architecture **sem alterar** a [Architecture Release 1.0](../../releases/v1.0/ARCHITECTURE_RELEASE.md).

---

## Distinção inviolável

| Documento                                                         | Pergunta                                                | Escopo                                     |
| ----------------------------------------------------------------- | ------------------------------------------------------- | ------------------------------------------ |
| **Developer Experience (este doc)**                               | _Como a experiência de desenvolvimento é arquitectada?_ | Onboarding · CLI · templates · IDE — ENG12 |
| [Development Guide](../../DEVELOPMENT.md)                         | _Como executar setup e comandos hoje?_                  | Sprint 2 playbook — operational            |
| [Engineering Manual](../ENGINEERING_MANUAL.md)                    | _Como executar o workflow diário?_                      | DoR/DoD · Git · PR process                 |
| [Build & Workspace Architecture](BUILD_WORKSPACE_ARCHITECTURE.md) | _Como o monorepo é construído?_                         | pnpm · Turbo · cache — ENG04               |
| [Repository Architecture](REPOSITORY_ARCHITECTURE.md)             | _Como o monorepo é organizado?_                         | Physical paths — ENG13                     |
| [Package Architecture](PACKAGE_ARCHITECTURE.md)                   | _Quais packages existem?_                               | Registry · lifecycle — ENG03               |
| [Testing Architecture](TESTING_ARCHITECTURE.md)                   | _Como testar?_                                          | Test matrix · layout — ENG07               |

---

## Princípio Arquitetural Oficial

> _"A Developer Experience Architecture estabelece o ambiente oficial de desenvolvimento do PE AI Studio, garantindo produtividade, consistência, automação e uma experiência reproduzível para todas as equipes de engenharia."_

---

## Official Developer Experience Graph

O **Developer Experience Graph (DX Graph)** — node type `DX_*`:

```
Architecture Release 1.0 (AR01)
    ↓
Engineering Governance (ENG01)
    ↓
[Repository Architecture](REPOSITORY_ARCHITECTURE.md) (ENG13)
    ↓
Workspace · Bootstrap
    ↓
Developer Experience Architecture (ENG12)
    ↓
Developer CLI · Generators · Templates
    ↓
IDE Integration · Dev Containers · Local Environment
    ↓
Development Loop (build · test · lint · debug · hot reload)
    ↓
Documentation · Metrics · Audit
    ↓
Applications · Packages (DEV01)
```

---

## 1. Mission

Reduzir a complexidade operacional do desenvolvimento através de **automação**, **padronização**, **documentação** e **ferramentas** que acelerem a implementação da plataforma cognitiva.

**Baseline actual (Sprint 2):** [DEVELOPMENT.md](../../DEVELOPMENT.md) + `Makefile` + `scripts/` — no `pe-ai` CLI · no `.devcontainer/` · no `tools/generators/` on disk yet.

---

## 2. Vision & Principles

### 2.1 Vision

Todo desenvolvedor deve conseguir **instalar**, **compreender**, **executar**, **testar**, **depurar** e **contribuir** para o PE AI Studio seguindo um fluxo único, reproduzível e documentado.

### 2.2 Core principles

| Principle                         | Statement                                              |
| --------------------------------- | ------------------------------------------------------ |
| **Developer First**               | Decisions optimize developer time — ENG12R11           |
| **Convention over Configuration** | Sensible defaults everywhere — ENG12R5                 |
| **Automation First**              | No manual steps when scriptable — ENG12R2              |
| **Documentation Driven**          | Docs and code generated together — ENG12R4             |
| **Zero Manual Setup**             | Reproducible bootstrap — ENG12R1 · ENG12R9             |
| **Fast Feedback**                 | `make ci` < 5 min target · hot reload where applicable |
| **Consistency**                   | Same commands across Python · TS · C# packages         |
| **Reproducibility**               | Dev Container + lockfiles — ENG12R1                    |
| **Self-Service**                  | CLI · templates · doctor — no ticket for setup         |
| **Discoverability**               | Developer Portal · `--help` on every command — ENG12R8 |
| **Platform Independence**         | Core SDK workflows identical across hosts — DEV02      |
| **Continuous Improvement**        | DX metrics drive backlog — ENG12R11                    |

---

## 3. Scope

| Domain                      | ENG12 authority                               |
| --------------------------- | --------------------------------------------- |
| **Developer Onboarding**    | Checklist · automated path · time-to-first-PR |
| **CLI**                     | Unified `pe-ai` command surface               |
| **Workspace Bootstrap**     | One-command environment                       |
| **Project Scaffolding**     | Package · app · plugin creation               |
| **Templates**               | Official starter layouts                      |
| **Code Generators**         | ADR · package · test scaffolds                |
| **IDE Integration**         | VS Code · JetBrains official configs          |
| **Dev Containers**          | Reproducible local/cloud dev                  |
| **Local Environment**       | Python · Node · Docker orchestration          |
| **Hot Reload**              | Fast iteration for API · Runtime              |
| **Debugging**               | Attach configs · breakpoints · trace          |
| **Documentation Generator** | API · architecture index automation           |
| **Developer Portal**        | Discoverability hub (target)                  |
| **Coding Standards**        | Ruff · Prettier · import-linter alignment     |
| **AI-assisted Development** | Cursor rules · prompt templates · guardrails  |

---

## 4. Components

| Component                   | Responsibility                          | Sprint 2 status                        |
| --------------------------- | --------------------------------------- | -------------------------------------- |
| **Developer CLI**           | Unified command surface                 | `Makefile` interim · `pe-ai` planned   |
| **Project Generator**       | Scaffold apps · packages · plugins      | Planned `tools/generators/`            |
| **Template Registry**       | Versioned starter templates             | Planned `tools/templates/`             |
| **Workspace Bootstrap**     | Install deps · hooks · env validation   | `make install-dev` · `make pre-commit` |
| **Environment Manager**     | Python venv · Node · Docker profiles    | Manual · Dev Container planned         |
| **Documentation Generator** | Manifest · index · API stubs            | `scripts/check_documentation.py`       |
| **Code Generator**          | Package · ADR · test boilerplate        | Planned                                |
| **Configuration Manager**   | `.vscode/` · `.idea/` · editor defaults | Planned                                |
| **Dev Container Manager**   | `.devcontainer/devcontainer.json`       | Planned                                |
| **IDE Integration Manager** | Launch · tasks · extensions manifest    | Planned                                |
| **Hot Reload Manager**      | uvicorn reload · Turbo watch            | Partial (API manual)                   |
| **Debug Manager**           | debugpy · VS Code launch.json           | Planned                                |
| **Onboarding Manager**      | Checklist automation · doctor           | Planned                                |
| **DX Metrics Manager**      | Onboarding time · CLI adoption          | Planned                                |

---

## 5. Models

### 5.1 Developer Model

| Field              | Definition                                   |
| ------------------ | -------------------------------------------- |
| **Role**           | Contributor · Maintainer · Platform Engineer |
| **Workspace**      | Local · Dev Container · Codespaces           |
| **Toolchain**      | Official stack §12 — no ad-hoc linters       |
| **Onboarding SLA** | < 30 min to `make ci` pass — target          |

### 5.2 Workspace Model

| Layer                   | Authority                      |
| ----------------------- | ------------------------------ |
| **Repository root**     | ENG13 paths                    |
| **Python workspace**    | Root `pyproject.toml` · `src/` |
| **JS workspace**        | `pnpm-workspace.yaml` (target) |
| **Build orchestration** | ENG04 Turbo · Makefile         |
| **Secrets**             | `.env.example` only — ENG09    |

### 5.3 Template Model

| Field           | Definition                                                                       |
| --------------- | -------------------------------------------------------------------------------- |
| **Template ID** | `TPL-{kind}-{version}` e.g. `TPL-PKG-001`                                        |
| **Kind**        | application · package · plugin · service · tool · script · example · test · docs |
| **Variables**   | `{name}` · `{owner}` · `{package}`                                               |
| **Tests**       | Template smoke test required — ENG12R7                                           |
| **Registry**    | `tools/templates/registry.yaml` (target)                                         |

### 5.4 Generator Model

| Field            | Definition                                |
| ---------------- | ----------------------------------------- |
| **Generator ID** | `GEN-{scope}`                             |
| **Input**        | CLI flags · interactive prompts           |
| **Output**       | Files + manifest entry + test stub        |
| **Registry**     | `tools/generators/registry.yaml` (target) |

### 5.5 CLI Model

| Field           | Definition                                                |
| --------------- | --------------------------------------------------------- |
| **Entry**       | `pe-ai` (target) · `make` (interim)                       |
| **Manifest**    | `tools/cli/manifest.yaml` (target)                        |
| **Subcommands** | §14 inventory                                             |
| **Exit codes**  | 0 success · 1 validation · 2 environment · 3 gate failure |

### 5.6 Environment Model

| Profile     | Contents                            |
| ----------- | ----------------------------------- |
| **minimal** | Python 3.12 · pip · make            |
| **full**    | + Node · pnpm · Docker · pre-commit |
| **cad**     | + Rhino 8 · Grasshopper (DEV04–19)  |
| **ci**      | Frozen lockfiles · no dev extras    |

### 5.7 IDE Model

| IDE           | Official artifacts                                                         |
| ------------- | -------------------------------------------------------------------------- |
| **VS Code**   | `.vscode/extensions.json` · `settings.json` · `launch.json` · `tasks.json` |
| **JetBrains** | Run configurations · Ruff · pytest integration                             |
| **Cursor**    | `.cursor/rules/` · skills alignment                                        |

### 5.8 Documentation Model

| Artifact               | Generator                   | Consumer          |
| ---------------------- | --------------------------- | ----------------- |
| **Developer Guide**    | Manual + generated sections | All engineers     |
| **CLI Manifest**       | From CLI source             | Portal · `--help` |
| **Architecture Index** | Manifest gate               | docs-check        |
| **API Reference**      | OpenAPI → markdown (target) | SDK consumers     |

---

## 6. Developer Onboarding

### 6.1 Official onboarding pipeline

```
Clone repository
    ↓
Workspace Bootstrap (make install-dev · pre-commit)
    ↓
Environment validation (pe-ai doctor — target)
    ↓
Read DEVELOPMENT.md + ENGINEERING_MANUAL
    ↓
make ci (local gate)
    ↓
First PR (contribution pipeline)
```

### 6.2 Onboarding checklist (artefact)

| Step | Command / action                                    | Gate                   |
| ---- | --------------------------------------------------- | ---------------------- |
| 1    | Clone + branch from `main`                          | Git access             |
| 2    | `make install-dev`                                  | Dependencies installed |
| 3    | `make pre-commit`                                   | Hooks active           |
| 4    | `make ci`                                           | All gates pass         |
| 5    | Read [DEVELOPMENT.md](../../DEVELOPMENT.md)         | Acknowledged           |
| 6    | Read [Engineering Manual](../ENGINEERING_MANUAL.md) | Acknowledged           |
| 7    | First issue assigned                                | DoR complete           |

**Target SLA:** Onboarding time < 30 minutes on standard laptop — DX metric §15.

### 6.3 Sprint 2 path (current)

Reference: [DEVELOPMENT.md](../../DEVELOPMENT.md) § Requirements · Setup · Commands.

| Step       | Current command                                 |
| ---------- | ----------------------------------------------- |
| Install    | `pip install -e ".[dev]"` or `make install-dev` |
| Validate   | `make ci`                                       |
| Docs gate  | `make docs-check`                               |
| Migrations | `make migrate`                                  |

---

## 7. CLI Architecture

### 7.1 Purpose

Single **discoverable** command surface wrapping build · test · lint · scaffold · audit — delegating to ENG04 build · ENG07 test · ENG06 gates.

### 7.2 CLI layers

```
pe-ai (Developer CLI — target)
    ↓
Makefile / turbo / pytest / ruff (executors)
    ↓
scripts/ (audit · conformance · docs-check)
    ↓
ENG04 build · ENG07 test · ENG06 quality gates
```

### 7.3 Interim vs target

| Capability       | Sprint 2 (interim)                     | Target (MEP S4+)                  |
| ---------------- | -------------------------------------- | --------------------------------- |
| **Install**      | `make install-dev`                     | `pe-ai bootstrap`                 |
| **Validate env** | Manual                                 | `pe-ai doctor`                    |
| **Scaffold**     | Manual copy                            | `pe-ai create` · `pe-ai generate` |
| **CI locally**   | `make ci`                              | `pe-ai validate`                  |
| **Audit**        | `make docs-check` · conformance script | `pe-ai audit`                     |

**CLI location (target):** `apps/cli/` · manifest `tools/cli/manifest.yaml`.

Reference: [Build & Workspace Architecture](BUILD_WORKSPACE_ARCHITECTURE.md) §8 · [Repository Architecture](REPOSITORY_ARCHITECTURE.md) §tools.

---

## 8. Workspace Bootstrap

### 8.1 Bootstrap pipeline

| Phase         | Action                                  | Rule            |
| ------------- | --------------------------------------- | --------------- |
| **Detect**    | OS · Python version · optional Node     | ENG12R1         |
| **Install**   | Editable Python · pnpm (when packages/) | ENG04           |
| **Configure** | pre-commit · env from `.env.example`    | ENG12R5         |
| **Verify**    | `doctor` checks all tools               | ENG12R9         |
| **Report**    | Bootstrap manifest written              | Reproducibility |

### 8.2 Workspace manifest (artefact)

Target path: `tools/dx/workspace-manifest.yaml`

| Field               | Purpose              |
| ------------------- | -------------------- |
| `python_version`    | Locked interpreter   |
| `node_version`      | When JS active       |
| `profiles`          | minimal · full · cad |
| `bootstrap_command` | Single entry command |

### 8.3 Reproducibility policy

| Policy                   | Value                                           |
| ------------------------ | ----------------------------------------------- |
| **Lockfiles**            | `pyproject.toml` pins · future `pnpm-lock.yaml` |
| **No global installs**   | Project-local venv · pnpm                       |
| **Dev Container parity** | Same bootstrap inside container — ENG12R1       |
| **Documented overrides** | ADR for non-standard env                        |

---

## 9. Project Scaffolding & Templates

### 9.1 Official project templates

| Template ID     | Kind          | Purpose                       | Target path                |
| --------------- | ------------- | ----------------------------- | -------------------------- |
| **TPL-APP-001** | Application   | Deployable service            | `apps/{name}/`             |
| **TPL-PKG-001** | Package       | Shared library                | `packages/{name}/`         |
| **TPL-PLG-001** | Plugin        | Rhino · Grasshopper extension | `packages/plugins/{name}/` |
| **TPL-SVC-001** | Service       | Backend microservice          | `apps/{name}/`             |
| **TPL-TL-001**  | Tool          | CLI · generator · validator   | `tools/{name}/`            |
| **TPL-SCR-001** | Script        | One-off automation            | `scripts/{name}/`          |
| **TPL-EX-001**  | Example       | Reference implementation      | `examples/{name}/`         |
| **TPL-TST-001** | Test Suite    | Package test layout           | `tests/{scope}/`           |
| **TPL-DOC-001** | Documentation | Architecture doc skeleton     | `docs/{path}/`             |

**Rule ENG12R3:** Every new official package kind must have a generator before GA of that kind.

**Rule ENG12R7:** Every template must include smoke tests validating generated output.

### 9.2 Template registry (artefact)

Target: `tools/templates/registry.yaml` — version · owner · variables · test command.

### 9.3 Scaffolding flow

```
pe-ai create --template TPL-PKG-001 --name my-package
    ↓
Generator renders files from template
    ↓
Register in Package Architecture (ENG03)
    ↓
Run template smoke test
    ↓
First commit with generated tests
```

---

## 10. Code Generators

| Generator ID | Output                        | Trigger                  |
| ------------ | ----------------------------- | ------------------------ |
| **GEN-PKG**  | Package skeleton              | `pe-ai generate package` |
| **GEN-ADR**  | ADR markdown from template    | `pe-ai generate adr`     |
| **GEN-TEST** | Test module from spec         | `pe-ai generate test`    |
| **GEN-API**  | OpenAPI stub from route       | `pe-ai generate api`     |
| **GEN-DOC**  | Architecture section skeleton | `pe-ai generate doc`     |

**Registry (target):** `tools/generators/registry.yaml`

**Rule ENG12R4:** Documentation that can be generated from source must not be maintained manually.

Reference: [Documentation Manifest](../DOCUMENTATION_MANIFEST.yaml) · `scripts/check_documentation.py`.

---

## 11. IDE Integration

### 11.1 VS Code (official)

| Artifact                  | Purpose                                   |
| ------------------------- | ----------------------------------------- |
| `.vscode/extensions.json` | Ruff · Python · Pylance · Prettier · YAML |
| `.vscode/settings.json`   | Format on save · Ruff as formatter        |
| `.vscode/launch.json`     | FastAPI debug · pytest debug              |
| `.vscode/tasks.json`      | `make ci` · `make test` · `make lint`     |

**Rule ENG12R10:** VS Code and JetBrains configs are first-class repo artifacts — not personal-only.

### 11.2 JetBrains IDEs

| Configuration          | Scope                              |
| ---------------------- | ---------------------------------- |
| **Run configurations** | pytest · uvicorn · Alembic migrate |
| **Ruff integration**   | Lint + format on save              |
| **Import linter**      | Pre-commit alignment               |

### 11.3 Dev Containers

Target: `.devcontainer/devcontainer.json`

| Feature           | Value                                         |
| ----------------- | --------------------------------------------- |
| **Base image**    | `mcr.microsoft.com/devcontainers/python:3.12` |
| **Features**      | Node · pnpm · Docker-in-Docker (optional)     |
| **Post-create**   | `make install-dev` · `make pre-commit`        |
| **Forward ports** | API default 8000                              |

**Rule ENG12R1:** Dev Container bootstrap must produce identical `make ci` result as documented local path.

### 11.4 Cursor / AI-assisted development

| Artifact         | Purpose                                |
| ---------------- | -------------------------------------- |
| `.cursor/rules/` | Project conventions · ENG references   |
| Agent skills     | Align with official architecture docs  |
| Prompt templates | Scaffolding · review · test generation |

Guardrails: AI output must pass `make ci` before merge — ENG06 · no secrets in prompts — ENG09.

---

## 12. Local Environment · Hot Reload · Debugging

### 12.1 Local environment

| Runtime          | Setup                        | Hot reload           |
| ---------------- | ---------------------------- | -------------------- |
| **Python API**   | `uvicorn` with `--reload`    | File watch on `src/` |
| **Python tests** | pytest · watch mode (target) | Re-run on save       |
| **TypeScript**   | `turbo run dev` (target)     | HMR per package      |
| **Rhino plugin** | Manual reload in Rhino       | DEV04 workflow       |

**Environment manifest (target):** `tools/dx/environment-manifest.yaml`

### 12.2 Hot reload manager

| Component         | Policy                               |
| ----------------- | ------------------------------------ |
| **API**           | `--reload` in dev profile only       |
| **Workers**       | Separate process · no reload in prod |
| **Graph engines** | Incremental recompute — DEV10–12     |

### 12.3 Debug pipeline

```
Set breakpoint (IDE)
    ↓
Launch debug config (FastAPI · pytest · worker)
    ↓
Attach debugpy (Python) or Node inspector (TS)
    ↓
Inspect · step · evaluate
    ↓
Fix · make test · PR
```

Target configs in `.vscode/launch.json` and JetBrains run configurations.

Reference: [Observability Architecture](OBSERVABILITY_ARCHITECTURE.md) — trace context in debug builds.

---

## 13. Documentation Generator & Developer Portal

### 13.1 Documentation generation

| Source                          | Generated artifact     | Tool                             |
| ------------------------------- | ---------------------- | -------------------------------- |
| **DOCUMENTATION_MANIFEST.yaml** | Tier-1 gate            | `scripts/check_documentation.py` |
| **OpenAPI**                     | API reference markdown | Target S6                        |
| **Package `__init__.py`**       | Public API index       | Target                           |
| **CLI manifest**                | Command reference      | From `pe-ai --help` JSON         |

### 13.2 Developer Portal (target)

| Section              | Content                      |
| -------------------- | ---------------------------- |
| **Getting Started**  | Onboarding checklist         |
| **CLI Reference**    | From CLI manifest            |
| **Templates**        | Template registry browser    |
| **Architecture Map** | Link to CA · DEV · ENG index |
| **Metrics**          | DX dashboard                 |

**Portal location (target):** `docs/portal/` or internal static site — MEP S8.

### 13.3 Coding standards integration

| Tool              | Scope                     | Authority                      |
| ----------------- | ------------------------- | ------------------------------ |
| **Ruff**          | Python lint + format      | `pyproject.toml`               |
| **MyPy**          | Python types              | `make typecheck`               |
| **Prettier**      | JSON · YAML · MD (target) | ENG04                          |
| **import-linter** | Layer contracts           | `scripts/run_import_linter.py` |

All tools integrate into `make ci` — ENG12R6.

---

## 14. Developer Toolchain

Official toolchain — **no ad-hoc alternatives** without ADR:

| Tool               | Role                         | Status         |
| ------------------ | ---------------------------- | -------------- |
| **VS Code**        | Primary IDE                  | Config planned |
| **JetBrains IDEs** | Supported alternative        | Config planned |
| **Dev Containers** | Reproducible environment     | Planned        |
| **Docker**         | Services · Dev Container     | Planned S4     |
| **pnpm**           | JS package manager           | Target ENG04   |
| **Turbo**          | Monorepo build orchestration | Target ENG04   |
| **GitHub**         | VCS · Actions · PR workflow  | Active         |
| **Python 3.12+**   | Core implementation          | Active         |
| **Node.js LTS**    | TS packages                  | Target         |
| **TypeScript**     | Frontend · tooling           | Target         |
| **Pytest**         | Test runner                  | Active         |
| **Ruff**           | Lint · format                | Active         |
| **Prettier**       | MD · YAML · JSON format      | Target         |
| **OpenTelemetry**  | Debug trace correlation      | Target ENG10   |

Reference: [Build & Workspace Architecture](BUILD_WORKSPACE_ARCHITECTURE.md) · [Testing Architecture](TESTING_ARCHITECTURE.md) · [Observability Architecture](OBSERVABILITY_ARCHITECTURE.md).

---

## 15. CLI Commands — Official Inventory

| Command         | Purpose                 | Sprint 2 mapping                                          | Owner            |
| --------------- | ----------------------- | --------------------------------------------------------- | ---------------- |
| **`create`**    | Scaffold from template  | Manual · target `pe-ai create`                            | DX Lead          |
| **`generate`**  | Run code generator      | Manual · target `pe-ai generate`                          | DX Lead          |
| **`build`**     | Build changed packages  | Target `make build` / `turbo run build`                   | ENG04            |
| **`test`**      | Run test suites         | `make test`                                               | ENG07            |
| **`lint`**      | Lint all packages       | `make lint`                                               | ENG06            |
| **`typecheck`** | Static type analysis    | `make typecheck`                                          | ENG06            |
| **`profile`**   | CPU/memory profiling    | Target · ENG11                                            | Performance Lead |
| **`benchmark`** | Performance benchmarks  | Target · ENG11                                            | Performance Lead |
| **`validate`**  | Full local gate         | `make ci`                                                 | ENG06            |
| **`release`**   | Release preparation     | Target · ENG08                                            | Release Manager  |
| **`audit`**     | Conformance · docs gate | `make docs-check` · `scripts/run_baseline_conformance.py` | QA               |
| **`doctor`**    | Environment diagnostics | Target                                                    | DX Lead          |

**Rule ENG12R8:** Every CLI command must appear in CLI manifest with `--help` documentation.

**CLI manifest (target):** `tools/cli/manifest.yaml`

---

## 16. Developer Metrics

| Metric                     | Definition                            | Target            | Collection            |
| -------------------------- | ------------------------------------- | ----------------- | --------------------- |
| **Onboarding Time**        | Clone → first `make ci` pass          | < 30 min          | Survey + CI telemetry |
| **Setup Time**             | Bootstrap command duration            | < 5 min           | CLI telemetry         |
| **Build Time**             | Local `make ci` / turbo               | < 5 min PR scope  | CI + local            |
| **Feedback Time**          | Save → test result                    | < 30 s unit tests | IDE integration       |
| **Developer Satisfaction** | Quarterly DX survey                   | ≥ 4.0 / 5.0       | Survey                |
| **Automation Coverage**    | % setup steps automated               | 100% by S6        | Audit                 |
| **Template Usage**         | Creates via official templates        | 100% new packages | Generator logs        |
| **CLI Adoption**           | % engineers using `pe-ai` vs raw make | 100% by S8        | Telemetry             |

**Artefact:** `DX Metrics Report` — quarterly · owned by DX Lead · ENG12R11.

---

## 17. Pipelines

| Pipeline                     | Stages                                | Output artefact        |
| ---------------------------- | ------------------------------------- | ---------------------- |
| **Developer Onboarding**     | Bootstrap · read · ci · first PR      | Onboarding Checklist ✓ |
| **Workspace Initialization** | detect · install · configure · verify | Workspace Manifest     |
| **Project Creation**         | template · generate · register · test | New package in ENG03   |
| **Package Scaffolding**      | GEN-PKG · smoke test                  | Package + tests        |
| **Template Generation**      | render · validate · commit            | Generated files        |
| **Documentation Generation** | manifest · index · api                | Updated docs           |
| **Development Loop**         | edit · lint · test · debug            | Fast feedback          |
| **Debug Pipeline**           | breakpoint · attach · fix · test      | Resolved issue         |
| **Contribution Pipeline**    | branch · ci · PR · review · merge     | Merged PR              |
| **Developer Audit**          | doctor · conformance · metrics        | Developer Audit Report |

---

## 18. Public APIs

| API                   | Consumers                  | Contract                    |
| --------------------- | -------------------------- | --------------------------- |
| **CLI API**           | Engineers · CI · IDE tasks | Stable subcommands · semver |
| **Template API**      | Generators · Portal        | `TPL-*` registry schema     |
| **Generator API**     | CLI · automation           | `GEN-*` input/output schema |
| **Environment API**   | Dev Container · doctor     | Profile definitions         |
| **Documentation API** | docs-check · Portal        | Manifest tier-1 list        |
| **Developer API**     | Internal tooling           | Onboarding status · metrics |

Extension of public contracts requires EDR — DEV30R4.

---

## 19. Artefacts

| Artefact                   | Location                                            | Owner                |
| -------------------------- | --------------------------------------------------- | -------------------- |
| **Developer Guide**        | [DEVELOPMENT.md](../../DEVELOPMENT.md)              | DX Lead              |
| **CLI Manifest**           | `tools/cli/manifest.yaml` (target)                  | DX Lead              |
| **Template Registry**      | `tools/templates/registry.yaml` (target)            | DX Lead              |
| **Generator Registry**     | `tools/generators/registry.yaml` (target)           | DX Lead              |
| **Workspace Manifest**     | `tools/dx/workspace-manifest.yaml` (target)         | Platform Engineering |
| **Environment Manifest**   | `tools/dx/environment-manifest.yaml` (target)       | Platform Engineering |
| **Onboarding Checklist**   | `docs/engineering/ONBOARDING_CHECKLIST.md` (target) | DX Lead              |
| **DX Metrics Report**      | `docs/reports/dx/` (target)                         | DX Lead              |
| **Developer Audit Report** | Quarterly audit                                     | QA · DX Lead         |

---

## 20. Integration with Engineering Stack

| Layer              | Integration                       |
| ------------------ | --------------------------------- |
| **ENG01**          | DX domain · DX Manager role       |
| **ENG13**          | Repository paths for scaffolds    |
| **ENG03**          | Package registry on create        |
| **ENG04**          | Build · bootstrap · Turbo         |
| **ENG05**          | Dependency validation on scaffold |
| **ENG06**          | `make ci` · quality gates         |
| **ENG07**          | Test layout in templates          |
| **ENG08**          | `release` command · semver        |
| **ENG09**          | Secrets · sandbox in env profiles |
| **ENG10**          | OTel in debug · doctor checks     |
| **ENG11**          | `profile` · `benchmark` commands  |
| **DEV01–30**       | Cognitive architecture scaffolds  |
| **DEVELOPMENT.md** | Operational developer guide       |

---

## 21. Activation Timeline (MEP)

| Sprint           | Gate                                 | DX deliverable                  |
| ---------------- | ------------------------------------ | ------------------------------- |
| **S2 (current)** | Makefile · DEVELOPMENT.md            | Interim CLI · manual onboarding |
| **S4**           | Dev Container + `.vscode/`           | Reproducible bootstrap          |
| **S5**           | `pe-ai doctor` · bootstrap           | Environment validation          |
| **S6**           | `pe-ai create` · TPL-PKG-001         | Package generator               |
| **S7**           | Template registry + smoke tests      | ENG12R7 enforced                |
| **S8**           | Full CLI manifest · Portal MVP       | ENG12R8 · discoverability       |
| **S10**          | DX metrics quarterly                 | ENG12R11 reporting              |
| **S11**          | 100% template usage for new packages | ENG12R3 enforced                |

---

## 22. Rules

| Rule         | Statement                                                                                        |
| ------------ | ------------------------------------------------------------------------------------------------ |
| **ENG12R1**  | Todo ambiente deve ser reproduzível — lockfiles · Dev Container · documented bootstrap.          |
| **ENG12R2**  | Nenhum setup manual é permitido quando automatizável — bootstrap scripts mandatory.              |
| **ENG12R3**  | Todo novo package deve possuir gerador oficial antes de GA desse tipo.                           |
| **ENG12R4**  | Toda documentação deve ser gerada automaticamente quando possível — no duplicate manual indexes. |
| **ENG12R5**  | Toda configuração deve possuir valor padrão — convention over configuration.                     |
| **ENG12R6**  | Toda ferramenta deve integrar-se ao pipeline oficial — `make ci` / `pe-ai validate`.             |
| **ENG12R7**  | Todo template deve possuir testes — smoke test on generated output.                              |
| **ENG12R8**  | Toda CLI deve ser documentada — manifest + `--help`.                                             |
| **ENG12R9**  | Todo onboarding deve ser automatizado — checklist + doctor.                                      |
| **ENG12R10** | Toda integração IDE deve ser oficialmente suportada — VS Code + JetBrains configs in repo.       |
| **ENG12R11** | Toda melhoria de DX deve ser mensurável — metrics report quarterly.                              |
| **ENG12R12** | A Developer Experience Architecture permanece compatível com AR01 · ENG01–ENG11.                 |

**Status:** Frozen — DX tooling changes require EDR + ENG12 amendment.

---

## 23. Compatibility Declaration

| Scope               | Reference                | Relationship                       |
| ------------------- | ------------------------ | ---------------------------------- |
| **CA-01 → CA-06**   | Cognitive architecture   | DX scaffolds preserve CA contracts |
| **DEV-01 → DEV-30** | Development architecture | DX enables DEV implementation      |
| **AR01**            | Architecture Release 1.0 | DX does not alter frozen contracts |
| **ENG01 → ENG11**   | Engineering stack        | DX wraps · does not replace        |
| **DEV30R12**        | Baseline compatibility   | No public contract changes         |

**Não altera contratos públicos.** **Não modifica a Architecture Baseline.** Define exclusivamente a experiência de desenvolvimento da plataforma.

---

## 24. Integration

| Document                                                                                          | Integration                          |
| ------------------------------------------------------------------------------------------------- | ------------------------------------ |
| [Engineering Governance Architecture](ENGINEERING_GOVERNANCE_ARCHITECTURE.md)                     | DX domain · ENG01                    |
| [Engineering Manual](../ENGINEERING_MANUAL.md)                                                    | Daily workflow                       |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                                | Test commands · layout               |
| [Repository Architecture](REPOSITORY_ARCHITECTURE.md)                                             | Scaffold paths — ENG13               |
| [Package Architecture](PACKAGE_ARCHITECTURE.md)                                                   | Package registry — ENG03             |
| [Quality Assurance Architecture](QUALITY_ASSURANCE_ARCHITECTURE.md)                               | Gates · validate — ENG06             |
| [Observability Architecture](OBSERVABILITY_ARCHITECTURE.md)                                       | Debug trace — ENG10                  |
| [Performance Engineering Architecture](PERFORMANCE_ENGINEERING_ARCHITECTURE.md)                   | profile · benchmark — ENG11          |
| [Core SDK Implementation Architecture](../implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md) | TPL-PKG · core-sdk scaffolds — IMP01 |
| [Runtime Implementation Architecture](../implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md)   | Runtime bootstrap · doctor — IMP02   |
| [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md)                                  | Code organization — DEV01            |
| [Governance](../GOVERNANCE.md)                                                                    | Hierarchy #57                        |
| [Documentation Manifest](../DOCUMENTATION_MANIFEST.yaml)                                          | Tier-1 gate                          |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                               | #109                                 |
| [Development Guide](../../DEVELOPMENT.md)                                                         | Operational setup                    |

### Ownership matrix

| Topic                                  | Owner                          |
| -------------------------------------- | ------------------------------ |
| **Developer Experience Architecture**  | **ENG12 (this doc)**           |
| **Developer CLI (`pe-ai`)**            | DX Lead · Platform Engineering |
| **Template · Generator registry**      | DX Lead                        |
| **Dev Container · IDE configs**        | Platform Engineering           |
| **DEVELOPMENT.md**                     | DX Lead · Tech Lead            |
| **Onboarding checklist**               | DX Lead · Engineering Manager  |
| **DX Metrics Report**                  | DX Lead · QA                   |
| **Coding standards (Ruff · Prettier)** | ENG06 · DX Lead                |

---

## 25. Epilogue

Developer Experience não é conveniência opcional — é **infraestrutura de produtividade** que escala a plataforma cognitiva.

Com ENG12, o PE AI Studio completa oficialmente a **Engineering Architecture v1.0** — do governance (ENG01) à performance (ENG11) até a experiência reproduzível de cada desenvolvedor (ENG12) — fornecendo base padronizada para implementação, evolução e colaboração em larga escala.

> _"A Developer Experience Architecture estabelece o ambiente oficial de desenvolvimento do PE AI Studio, garantindo produtividade, consistência, automação e uma experiência reproduzível para todas as equipes de engenharia."_

---

## Document History

| Version | Date       | Author                         | Changes                                                                                               |
| ------- | ---------- | ------------------------------ | ----------------------------------------------------------------------------------------------------- |
| 1.0     | 2026-07-23 | DX Lead · Platform Engineering | Initial Developer Experience Architecture — ENG12-PEAI-2026 — completes Engineering Architecture v1.0 |

**Retention:** Permanent — DX governance record.  
**Distribution:** All engineering; DX Lead · Platform Engineering · audit on request.
