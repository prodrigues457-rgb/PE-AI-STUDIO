# Monorepo Architecture

## Arquitetura de Desenvolvimento — PE AI Studio

| Field                     | Value                                                                                                                                                               |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**           | DEV01-PEAI-2026                                                                                                                                                     |
| **Version**               | 1.0                                                                                                                                                                 |
| **Status**                | **Active — Maximum Code Organization Authority**                                                                                                                    |
| **Owner**                 | Chief Software Architect · Chief Product Architect                                                                                                                  |
| **Co-owners**             | CTO · Chief AI Architect                                                                                                                                            |
| **Issued under**          | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                                                                 |
| **Parent authority**      | [Constitution](../00_Constitution.md) · [Software Architecture Bible](../Software_Architecture_Bible.md)                                                            |
| **Cognitive alignment**   | [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md) CA-01 → [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) CA-06 |
| **Engineering companion** | [Engineering Manual](../ENGINEERING_MANUAL.md) · [DEVELOPMENT.md](../../DEVELOPMENT.md)                                                                             |
| **Testing companion**     | [Testing Strategy](../testing/TESTING_STRATEGY.md)                                                                                                                  |
| **Last Reviewed**         | 2026-07-23                                                                                                                                                          |
| **Horizon**               | Permanent — evolves via ADR + versioned amendment only                                                                                                              |
| **Nature**                | **Product code architecture** — not cognitive architecture, not infrastructure                                                                                      |

**Autoridade:** Este documento é a **autoridade máxima sobre como todo o código-fonte será organizado, versionado, modularizado, integrado, testado e distribuído** no PE AI Studio. Inaugura oficialmente a **fase de implementação estruturada** do produto.

**Distinção inviolável:**

| Documento                                                                     | Pergunta                                 | Escopo                                       |
| ----------------------------------------------------------------------------- | ---------------------------------------- | -------------------------------------------- |
| **Monorepo Architecture (este doc)**                                          | _Como o código do produto é organizado?_ | Repo, packages, apps, SDK, boundaries, build |
| [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md)           | _Como o sistema cognitivo opera?_        | Camadas, modelos, grafos                     |
| [AI Platform Architecture](../AI_PLATFORM_ARCHITECTURE.md)                    | _Como implementar runtime técnico?_      | Gateway, serviços                            |
| [Infrastructure Architecture](../architecture/INFRASTRUCTURE_ARCHITECTURE.md) | _Como deployar?_                         | DB, rede, cloud                              |

**Baseline actual (Sprint 2):** O repositório implementa Project Brain em `src/atlas/project_brain/` com Clean Architecture. A estrutura **alvo** deste documento é a **autoridade de migração** — ver §4.4 Transitional Mapping.

---

## Princípio Fundamental

O código deve refletir **exactamente** a arquitectura cognitiva.

Nenhum módulo poderá existir sem responsabilidade claramente definida.  
Nenhum módulo poderá misturar responsabilidades.  
Toda implementação deverá ser **rastreável** até um documento oficial da arquitectura.

O código deve ser **modular**, **escalável**, **testável**, **reutilizável** e **auditável**.

---

## Princípio Arquitetural Oficial

> _"O código do PE AI Studio é a implementação directa da sua arquitectura cognitiva. Cada módulo existe para materializar uma responsabilidade previamente definida pela arquitectura."_

---

## Official Artifacts

| Artefacto                        | Definição                                                   |
| -------------------------------- | ----------------------------------------------------------- |
| **Repository Map**               | Mapa completo — apps, packages, sdk, paths oficiais         |
| **Module Registry**              | Registo módulos — responsabilidade, owner, doc traceability |
| **Package Registry**             | Registo packages — versão, APIs públicas, dependências      |
| **Dependency Graph**             | Grafo dependências — permitidas, proibidas, validado CI     |
| **API Registry**                 | Registo APIs públicas — package, versão, stability tier     |
| **SDK Registry**                 | Registo SDKs — linguagem, packages expostos, semver         |
| **Build Report**                 | Relatório build — artefactos, testes, lint, coverage        |
| **Release Report**               | Relatório release — changelog, migrations, compat           |
| **Development Audit**            | Auditoria dev — boundaries, traceability, standards         |
| **Monorepo Architecture Report** | Relatório consolidado — saúde estrutural repositório        |

---

## Official Development Graph

O **Development Graph (DEV Graph)** conecta repositório a distribuição — rastreabilidade documental — node type `DEV_*`:

```
Repository
    ↓
Applications
    ↓
Packages
    ↓
SDKs
    ↓
Interfaces
    ↓
Modules
    ↓
Tests
    ↓
Build
    ↓
Release
    ↓
Distribution
```

**Regra:** todo package **requer** entrada Module Registry + doc traceability link — DEV01R10.

---

## Official Repository Structure

Estrutura oficial do monorepo **pe-ai-studio/**:

```
pe-ai-studio/
├── apps/
├── packages/
├── sdk/
├── docs/
├── examples/
├── tests/
├── scripts/
├── tools/
├── resources/
├── configs/
└── .github/
```

---

## 1. Mission

A missão da Monorepo Architecture é definir **oficialmente** a arquitectura de desenvolvimento do PE AI Studio — para que **qualquer engenheiro** inicie implementação **sem ambiguidade estrutural**.

**Objectivos:**

1. Estrutura completa do repositório — apps, packages, sdk
2. Modularização alinhada a CA-01 → CA-06 e ENG-XX
3. Boundaries, dependências, APIs públicas
4. Pipelines build, test, release
5. Standards de código, testes, observabilidade
6. Governança e rastreabilidade código → arquitectura
7. Inaugurar fase de implementação oficial

---

## 2. Vision

**Visão:** Um engenheiro abre o repositório, localiza **exactamente um** package para cada responsabilidade cognitiva, importa **apenas interfaces públicas**, escreve testes no path correto, e o CI valida boundaries automaticamente — sem surpresas arquitecturais no review.

| Dimensão                | Estado alvo                               |
| ----------------------- | ----------------------------------------- |
| **Traceability**        | Module → architecture doc — DEV01R10      |
| **Isolation**           | Plugins sem lógica cognitiva — DEV01R3    |
| **Testability**         | Every package has tests — DEV01R6         |
| **No cycles**           | Dependency graph acyclic — DEV01R1        |
| **API clarity**         | Public vs internal — documented — DEV01R7 |
| **Cognitive alignment** | Package map = OS managers — §5            |

---

## 3. Development Principles

### 3.1 Core principles (DEV01P1–12)

| ID           | Princípio                                                                |
| ------------ | ------------------------------------------------------------------------ |
| **DEV01P1**  | **Architecture-first code** — doc before module                          |
| **DEV01P2**  | **Single responsibility** — one module, one purpose — DEV01R2            |
| **DEV01P3**  | **Dependency inversion** — depend on interfaces, not implementations     |
| **DEV01P4**  | **Inward dependencies** — domain never imports infra                     |
| **DEV01P5**  | **Plugin thin** — integration only — DEV01R3, DEV01R4                    |
| **DEV01P6**  | **Test co-located policy** — tests in `tests/` mirror packages — DEV01R6 |
| **DEV01P7**  | **Public API explicit** — `__all__`, OpenAPI, SDK exports                |
| **DEV01P8**  | **No circular deps** — DEV01R1                                           |
| **DEV01P9**  | **Contract-only cross-package** — DEV01R8, DEV01R9                       |
| **DEV01P10** | **Semantic versioning** — packages + SDK independently versioned         |
| **DEV01P11** | **Feature flags for experimental** — never in domain core                |
| **DEV01P12** | **Audit everything** — Build Report + Development Audit on release       |

### 3.2 Inviolable rules (DEV01R1–11)

| ID           | Regra                                                                                                         |
| ------------ | ------------------------------------------------------------------------------------------------------------- |
| **DEV01R1**  | **Nenhum package pode depender circularmente de outro**                                                       |
| **DEV01R2**  | **Toda funcionalidade pertence a exactamente um módulo**                                                      |
| **DEV01R3**  | **Nenhum plugin implementa lógica cognitiva**                                                                 |
| **DEV01R4**  | **Toda lógica cognitiva pertence aos packages**                                                               |
| **DEV01R5**  | **Plugins apenas integram com Rhino e Grasshopper**                                                           |
| **DEV01R6**  | **Todo package deve possuir testes**                                                                          |
| **DEV01R7**  | **Toda API pública deve possuir documentação**                                                                |
| **DEV01R8**  | **Nenhum módulo acede directamente a outro sem contrato**                                                     |
| **DEV01R9**  | **Toda integração entre módulos utiliza interfaces públicas**                                                 |
| **DEV01R10** | **Nenhum documento contradiz CA-01 → CA-06; todo código rastreável**                                          |
| **DEV01R11** | **Nenhum `utils/` genérico — código tem casa arquitectural** ([ADR-0024](../adr/0024-remove-shared-utils.md)) |

---

## 4. Repository Architecture

**Função:** Estrutura completa do repositório.

**Autoridade física:** [Repository Architecture](../engineering/REPOSITORY_ARCHITECTURE.md) (ENG13). **Autoridade de packages:** [Package Architecture](../engineering/PACKAGE_ARCHITECTURE.md) (ENG03). **Autoridade de build:** [Build & Workspace Architecture](../engineering/BUILD_WORKSPACE_ARCHITECTURE.md) (ENG04). **Autoridade cognitiva:** este documento (DEV01).

### 4.1 Top-level directories

| Directory      | Purpose                                                | Owner                |
| -------------- | ------------------------------------------------------ | -------------------- |
| **apps/**      | Deployable applications — desktop, CLI, plugins        | Product Engineering  |
| **packages/**  | Cognitive + platform libraries — all business logic    | Platform Engineering |
| **sdk/**       | Language bindings exposing public APIs                 | Developer Experience |
| **docs/**      | Official documentation — architecture, AI, development | Architecture + Docs  |
| **examples/**  | Reference implementations — not production             | Developer Experience |
| **tests/**     | Cross-package test suites — mirror taxonomy §12        | QA + Engineering     |
| **scripts/**   | Build, lint, migration, doc-check automation           | DevOps               |
| **tools/**     | Developer tools — codegen, linters extensions          | Platform             |
| **resources/** | Static assets — icons, templates, schemas              | Product              |
| **configs/**   | Shared config templates — not secrets                  | DevOps               |
| **.github/**   | CI/CD workflows, templates, policies                   | DevOps               |

### 4.2 apps/ — Applications

```
apps/
├── desktop/                  # Future — Electron/Tauri shell
├── rhino-plugin/             # Rhino integration — DEV01R5
├── grasshopper-platform/     # Grasshopper integration — DEV08
├── cli/                      # pe-ai CLI — ops, batch, dev tools
├── future-web/               # Reserved — web client
└── future-cloud/             # Reserved — cloud control plane
```

| App                      | Language   | Responsibility                                    | Cognitive logic                   |
| ------------------------ | ---------- | ------------------------------------------------- | --------------------------------- |
| **rhino-plugin**         | C#         | Host adapter, UI commands, document hooks         | **None** — calls packages via SDK |
| **grasshopper-platform** | C#         | GH canvas, panels, parametric integration — DEV08 | **None** — calls packages via SDK |
| **cli**                  | Python     | Batch, admin, CI helpers                          | Thin — orchestrates packages      |
| **desktop**              | TBD        | Unified shell                                     | Thin — hosts web/Rhino bridge     |
| **future-web**           | TypeScript | Browser client                                    | Thin — API consumer               |
| **future-cloud**         | TBD        | Multi-tenant control                              | Infra boundary — not cognitive    |

**Regra DEV01R3:** plugins **nunca** contêm reasoning, planning, KG writes, agent orchestration — apenas **integração, UI, e chamadas SDK**.

### 4.3 Root files (preserved)

| File             | Purpose                                                |
| ---------------- | ------------------------------------------------------ |
| `pyproject.toml` | Python workspace root — packages, tools, import-linter |
| `Makefile`       | Developer commands — `make ci`, `make test`            |
| `DEVELOPMENT.md` | Quick start — points here for structure                |
| `README.md`      | Product entry                                          |
| `CHANGELOG.md`   | Release history                                        |
| `LICENSE`        | License                                                |

### 4.4 Transitional mapping (Sprint 2 → target)

**Actual code** lives under `src/` until migration ADR executes:

| Current path                               | Target package                                   | Architecture doc            |
| ------------------------------------------ | ------------------------------------------------ | --------------------------- |
| `src/atlas/project_brain/`                 | `packages/core/project-brain/` + bounded context | CA · Project Brain PRD      |
| `src/shared/`                              | `packages/shared/`                               | Clean Architecture ADR-0001 |
| `src/ai_gateway/`                          | `packages/runtime/gateway/`                      | AI Platform Architecture    |
| `src/platform/`                            | `packages/core/platform/`                        | Bible Ch. Platform          |
| `src/nexus/infrastructure/adapters/rhino/` | `apps/rhino-plugin/` + `packages/rhino/`         | RIE ENG                     |
| `tests/unit/`                              | `tests/unit/` (unchanged taxonomy)               | Testing Strategy            |

**Migration rule:** no new cognitive code in `src/` after DEV01 acceptance — new work targets `packages/` (ADR required for physical move).

### 4.5 docs/ organization

```
docs/
├── architecture/       # CA-01 → CA-06 cognitive authority
├── ai/                 # ENG-XX engine specifications
├── development/        # This document + dev guides
├── testing/            # Testing strategy
├── governance/         # Process
├── adr/ → ../adr/      # ADR symlink or reference
├── c4/                 # Structural views
└── ...
```

### 4.6 scripts/ organization

| Script category | Examples                                        | Standards               |
| --------------- | ----------------------------------------------- | ----------------------- |
| **Quality**     | `check_documentation.py`, import-linter wrapper | Idempotent, CI-callable |
| **Codegen**     | SDK stub generator                              | Deterministic output    |
| **Migration**   | Alembic helpers                                 | Never auto-run in prod  |
| **Release**     | Version bump, changelog                         | Conventional commits    |

### 4.7 resources/ and configs/

| Path                     | Content                                  |
| ------------------------ | ---------------------------------------- |
| `resources/schemas/`     | JSON Schema for DEV Graph, API contracts |
| `resources/templates/`   | Project templates, GH cluster templates  |
| `configs/import-linter/` | Shared boundary contracts                |
| `configs/ruff/`          | Lint profiles per package tier           |

---

## 5. Package Architecture

**Função:** Organização oficial dos packages — alinhamento cognitivo.

### 5.1 packages/ structure

```
packages/
├── core-sdk/           # **Cognitive nucleus** — DEV02 — intent-orchestration/ DEV20 · planning/ DEV21 · agent-coordination/ DEV23 · tool-invocation/ DEV24 · multi-agent-collaboration/ DEV25 · conversation/ DEV28 · human-interaction/ DEV29
├── core/               # Kernel, project brain, platform primitives
├── context/            # Context Engine ENG-00 — PCM
├── memory/             # Memory Architecture — MA
├── knowledge/          # Knowledge Graph ENG-01 — KGA
├── reasoning/          # Reasoning Architecture — RA
├── planning/           # Planning Manager — PAOS
├── orchestration/      # Orchestration Intelligence Engine ENG-05
├── agents/             # Multi-Agent Orchestration — MAOA
├── runtime/            # OS runtime, session, state — PAOS
├── workflow/           # Workflow Manager, registry — DEV26
├── communication/      # COMIE ENG-26
├── archviz/            # AVIE ENG-60
├── geometry/           # Shared geometry primitives — no Rhino dep in domain
├── rhino/              # RIE — Rhino domain logic (not plugin UI)
├── grasshopper/        # GHIE — GH domain logic
├── simulation/         # SIMIE ENG-23
├── materials/          # MIE ENG-18
├── lighting/           # LTIE ENG-19
├── construction/       # CONIE ENG-51
├── engineering/        # EIE ENG-50
├── digital-twin/       # DTIE ENG-24
├── regulatory/         # Regulatory ENG-03
├── validation/         # Validation Manager, gates
├── shared/             # Shared kernel — types, errors, events base
├── utils/              # **FORBIDDEN** — use named package (DEV01R11)
├── interfaces/         # Public contract packages — ports, DTOs cross-domain
├── events/             # Event envelope, outbox contracts
├── logging/            # Structured logging adapters
├── security/           # Auth, authorization ports
├── configuration/      # Config loading — bootstrap only
└── telemetry/          # Metrics, tracing — no business logic
```

### 5.2 Package → cognitive mapping

| Package                 | OS Manager / Architecture           | ENG        |
| ----------------------- | ----------------------------------- | ---------- |
| `context`               | Context Manager                     | ENG-00     |
| `memory`                | Memory Manager                      | MA         |
| `knowledge`             | Knowledge Manager                   | ENG-01     |
| `reasoning`             | Reasoning Manager                   | RA         |
| `planning`              | Planning Manager                    | —          |
| `orchestration`         | Workflow + OIE                      | ENG-05     |
| `agents`                | Agent Manager                       | MAOA       |
| `runtime`               | Runtime Coordinator                 | PAOS       |
| `workflow`              | Workflow Manager                    | PAOS       |
| `validation`            | Validation Manager                  | ENG-03+    |
| `communication`         | Communication Manager               | ENG-26     |
| `archviz`               | Visualization Manager (visual)      | ENG-60     |
| `rhino` / `grasshopper` | Visualization Manager (operational) | RIE / GHIE |

### 5.3 Package internal layout (Python)

Every Python package **must** follow Clean Architecture when containing domain logic:

```
packages/<name>/
├── pyproject.toml          # Package metadata — independent version
├── README.md               # Package purpose + architecture traceability
├── src/
│   └── pe_ai_studio/<name>/
│       ├── domain/         # Entities, VOs, events, ports
│       ├── application/    # Use cases, commands, queries
│       ├── infrastructure/ # Adapters — DB, HTTP, LLM
│       └── api/            # Optional — HTTP/gRPC surface
└── tests/                  # Package-local unit tests (optional mirror)
```

### 5.4 Package tiers

| Tier                  | Packages                                                                                                    | Dependency rule                |
| --------------------- | ----------------------------------------------------------------------------------------------------------- | ------------------------------ |
| **T0 Kernel**         | `shared`, `interfaces`, `events`, `logging`, `configuration`                                                | No upward deps                 |
| **T1 Cognitive Core** | `context`, `memory`, `knowledge`, `reasoning`, `planning`, `orchestration`, `agents`, `runtime`, `workflow` | T0 only + cross via interfaces |
| **T2 Domain**         | `materials`, `lighting`, `simulation`, … all ENG domains                                                    | T0–T1 via public APIs          |
| **T3 Integration**    | `geometry`, `rhino`, `grasshopper`, `telemetry`, `security`                                                 | T0–T2 via interfaces           |
| **T4 Apps**           | `apps/*`                                                                                                    | SDK + T3 only                  |

### 5.5 Module Registry (excerpt)

| Module ID   | Package              | Responsibility              | Architecture doc |
| ----------- | -------------------- | --------------------------- | ---------------- |
| MOD-PB-001  | `core/project-brain` | Project aggregate, workflow | PRD-001, CA      |
| MOD-CTX-001 | `context`            | PCM, SCU                    | Context Engine   |
| MOD-KG-001  | `knowledge`          | KG operations               | KGA, ENG-01      |
| MOD-ORC-001 | `orchestration`      | Engine pipeline             | OIE ENG-05       |
| MOD-AGT-001 | `agents`             | Agent sessions              | MAOA             |
| MOD-RT-001  | `runtime`            | Operating Session           | PAOS             |
| MOD-RHI-001 | `rhino`              | Rhino intelligence          | RIE              |
| MOD-GH-001  | `grasshopper`        | GH intelligence             | GHIE             |

Full registry maintained in `configs/module-registry.yaml` (future) — PR requirement for new modules.

---

## 6. Application Architecture

**Função:** Apps — deployable surfaces.

### 6.1 rhino-plugin/

**Autoridade expandida:** [Rhino Plugin Architecture](RHINO_PLUGIN_ARCHITECTURE.md) — DEV04-PEAI-2026.

```
apps/rhino-plugin/
├── bootstrap/              # See DEV04 §5.1 full structure
├── commands/               # PEAI* commands — thin
├── panels/                 # Main panel + official panels
├── observers/              # Document, Selection, …
├── adapters/               # RhinoCommon isolation — DEV04R10
├── viewport/               # Overlays, conduits
└── …                       # Full tree: DEV04 §5.1
```

**Allowed dependencies:** `sdk/csharp` → Runtime → Core SDK public API only.

**Forbidden:** Cognitive logic, OpenAI SDK, KG direct write, reasoning inline — DEV04R1.

### 6.2 grasshopper-platform/

**Authority:** [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV08 — official path `apps/grasshopper-platform/`.

```
apps/grasshopper-platform/    # DEV08 — second native platform
├── bootstrap/
├── panels/
├── observers/
├── context-sync/
├── command-engine/
├── components/
└── …                         # see DEV08 §5.1
```

**Transitional:** legacy references to `grasshopper-plugin/` map here until monorepo migration completes.

### 6.3 cli/

```
apps/cli/
├── src/pe_ai_cli/
│   ├── commands/           # Typer/Click commands
│   └── main.py
└── tests/
```

Primary consumer: developers, CI, batch operations.

### 6.4 Application integration pattern

```
User action (Rhino/GH/CLI)
    → App bridge (thin)
    → SDK (language binding)
    → packages/runtime (Operating Session)
    → packages/orchestration (OIE)
    → domain packages
    → Response / artifact
```

---

## 7. SDK Architecture

**Função:** Estratégia SDK — exposição controlada de packages. **Autoridade expandida:** [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) — DEV02-PEAI-2026 define `packages/core-sdk/` como núcleo cognitivo; language SDKs são bindings finos.

### 7.0 Core SDK (parent)

| Package                                         | Authority                                                                                |
| ----------------------------------------------- | ---------------------------------------------------------------------------------------- |
| `packages/core-sdk/`                            | [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV02 — **all cognitive intelligence** |
| `sdk/python/`, `sdk/csharp/`, `sdk/typescript/` | Thin bindings — DEV02R1, DEV02R2                                                         |

### 7.1 sdk/ structure

```
sdk/
├── python/                 # pip install pe-ai-studio
├── csharp/                 # NuGet PeAiStudio.Sdk
├── typescript/             # npm @pe-ai-studio/sdk
└── future-cpp/             # Reserved — compute-heavy native
```

### 7.2 SDK principles

| Principle             | Rule                                                   |
| --------------------- | ------------------------------------------------------ |
| **Stable surface**    | SDK exports **only** `@stable` APIs from API Registry  |
| **No domain leakage** | SDK never exposes internal domain entities — DTOs only |
| **Version alignment** | SDK major version tracks platform major                |
| **Thin wrapper**      | SDK delegates to packages — no duplicated logic        |

### 7.3 SDK Registry

| SDK            | Packages exposed                    | Primary consumers     |
| -------------- | ----------------------------------- | --------------------- |
| **python**     | **core-sdk** public API             | CLI, tests, notebooks |
| **csharp**     | **core-sdk** public API             | Rhino/GH plugins      |
| **typescript** | **core-sdk** public API (HTTP/gRPC) | future-web            |
| **future-cpp** | geometry, simulation (compute)      | performance adapters  |

### 7.4 Public vs internal (SDK)

| Visibility       | Location                             | SDK export           |
| ---------------- | ------------------------------------ | -------------------- |
| **Public**       | `interfaces/`, package `api/` module | Yes                  |
| **Internal**     | `domain/`, `infrastructure/`         | **Never**            |
| **Experimental** | `@experimental` namespace            | Opt-in, semver minor |

---

## 8. Runtime Architecture

**Função:** Organização do Runtime — PAOS materialization. **Autoridade expandida:** [Runtime Architecture](RUNTIME_ARCHITECTURE.md) — DEV03-PEAI-2026.

### 8.1 packages/runtime/

See [Runtime Architecture](RUNTIME_ARCHITECTURE.md) for full component registry (Runtime Host, Session Manager, Plugin Loader, …).

| Module            | PAOS component   | Responsibility                                                      |
| ----------------- | ---------------- | ------------------------------------------------------------------- |
| `host/`           | Runtime Host     | Boot, shutdown — DEV03                                              |
| `session/`        | Session Manager  | [Session Architecture](SESSION_ARCHITECTURE.md) DEV27               |
| `lifecycle/`      | Runtime State    | State machine                                                       |
| `plugins/`        | Plugin Loader    | DEV03R4                                                             |
| `pipelines/`      | Pipeline Manager | Startup, execution, shutdown                                        |
| `task-execution/` | Task Execution   | [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md) DEV22 |

### 8.2 packages/orchestration/

| Module             | OIE responsibility       |
| ------------------ | ------------------------ |
| `pipeline/`        | Engine activation order  |
| `execution-graph/` | Execution Graph          |
| `gates/`           | Human + validation gates |
| `fan-in/`          | Multi-engine synthesis   |

### 8.3 Runtime discovery

| Mechanism            | Purpose                                                  |
| -------------------- | -------------------------------------------------------- |
| **Entry points**     | `pyproject.toml` `[project.entry-points]` — plugins, CLI |
| **Service registry** | Runtime Coordinator discovers managers at bootstrap      |
| **Engine registry**  | Orchestration loads ENG-XX by Module Registry            |
| **Extension points** | Documented hooks — `@extension("validation.gate")`       |

**Plugin loading (Rhino/GH):** App loads SDK → SDK connects runtime session → **no direct package import from plugin binary** except SDK.

---

## 9. Module Boundaries

**Função:** Boundaries, visibility, extension points.

### 9.1 Module boundaries

| Boundary                | Enforcement                                   |
| ----------------------- | --------------------------------------------- |
| **Domain ↔ Domain**     | Via `interfaces/` contracts only — DEV01R9    |
| **Domain ↔ Infra**      | Ports in domain, adapters in infra — ADR-0001 |
| **Cognitive ↔ Plugin**  | SDK only — DEV01R3                            |
| **AI Gateway ↔ Domain** | Forbidden direct — ADR-0014                   |
| **Package ↔ Package**   | Public API in `api/` or `interfaces/`         |

### 9.2 Interface segregation

- **Small ports** — one responsibility per port file
- **DTOs at boundary** — never pass aggregate across packages
- **Events for async** — domain events via `events/` envelope
- **No shared god-interface** — [ADR-0026](../adr/0026-no-shared-contracts-layer.md)

### 9.3 Extension points

| Extension            | Registrar     | Example            |
| -------------------- | ------------- | ------------------ |
| `engines.register`   | orchestration | New ENG-XX adapter |
| `validation.gates`   | validation    | Custom gate        |
| `workflow.templates` | workflow      | New workflow type  |
| `sdk.exports`        | sdk/*         | Stable API surface |

### 9.4 Circular dependency policy

**Zero tolerance** — DEV01R1:

- import-linter validates in CI
- Dependency Graph generated on each PR
- Cycles block merge — no exceptions

### 9.5 Package visibility

| Symbol       | Prefix            | Importable from              |
| ------------ | ----------------- | ---------------------------- |
| Public API   | none / `@stable`  | Any tier ≤ consumer tier     |
| Internal     | `_` module prefix | Same package only            |
| Experimental | `@experimental`   | Opt-in — documented breakage |

---

## 10. Dependency Rules

**Função:** Dependências permitidas e proibidas.

**Autoridade de dependências:** [Dependency Architecture](../engineering/DEPENDENCY_ARCHITECTURE.md) (ENG05). Regras abaixo alinhadas com ENG05 · import-linter.

### 10.1 Dependency layer diagram

```
apps → sdk → packages(T3) → packages(T2) → packages(T1) → packages(T0)
                ↓
           interfaces/events (horizontal — T0)
```

### 10.2 Allowed dependencies

| From           | To                    | Via                                     |
| -------------- | --------------------- | --------------------------------------- |
| App            | SDK                   | Direct                                  |
| App            | packages              | **Forbidden** — DEV01R8                 |
| SDK            | packages public API   | Direct                                  |
| T2 domain      | T1 interfaces         | Ports                                   |
| T1             | T0                    | Direct                                  |
| infrastructure | domain (same package) | Implements ports                        |
| tests          | all                   | Test imports allowed with `@test` scope |

### 10.3 Forbidden dependencies

| From                   | To                         | Reason                       |
| ---------------------- | -------------------------- | ---------------------------- |
| `domain/`              | `infrastructure/`          | ADR-0001 inversion           |
| `domain/`              | `ai_gateway/`              | ADR-0014                     |
| `domain/`              | `RhinoCommon` / `rhino3dm` | ADR-0012 execution isolation |
| Any package            | `utils/` generic           | DEV01R11, ADR-0024           |
| Plugin                 | Any package except SDK     | DEV01R3                      |
| T0                     | T1+                        | Upward dependency            |
| Package A ↔ B circular | —                          | DEV01R1                      |

### 10.4 Import rules

```python
# ✅ Allowed — application use case
from pe_ai_studio.interfaces.context import ContextPort
from pe_ai_studio.context.api import ContextService  # public API

# ❌ Forbidden — cross-package domain
from pe_ai_studio.knowledge.domain.entities.claim import Claim  # DEV01R8

# ❌ Forbidden — infra in domain
from pe_ai_studio.knowledge.infrastructure.postgres import PostgresKG  # ADR-0001
```

### 10.5 Shared Contracts

| Location               | Content                    | Rule                |
| ---------------------- | -------------------------- | ------------------- |
| `packages/interfaces/` | Cross-package ports + DTOs | Versioned, semver   |
| `packages/events/`     | Event envelope schema      | Immutable additive  |
| BC `domain/ports/`     | BC-internal ports          | Not exported to SDK |

### 10.6 Dependency policy

| Dependency type    | Policy                                |
| ------------------ | ------------------------------------- |
| **Runtime deps**   | Pin major in prod; lockfile committed |
| **Dev deps**       | Root `pyproject.toml` workspace       |
| **Vendor SDKs**    | Only in `infrastructure/` adapters    |
| **New dependency** | ADR if architectural impact           |

---

## 11. Coding Standards

**Função:** Standards oficiais — referência detalhada [Engineering Manual](../ENGINEERING_MANUAL.md).

### 11.1 Standards registry

| Standard                     | Authority                                                                                            | Key rules                             |
| ---------------------------- | ---------------------------------------------------------------------------------------------------- | ------------------------------------- |
| **Coding Standards**         | Engineering Manual §5                                                                                | Clean code, type hints, no magic      |
| **Naming Standards**         | This doc §11.2                                                                                       | Packages, modules, types              |
| **Folder Standards**         | §5.3, ADR-0001                                                                                       | domain/application/infrastructure/api |
| **Documentation Standards**  | DOCUMENTATION_GOVERNANCE                                                                             | Every public API documented           |
| **API Standards**            | OpenAPI 3.1, semver                                                                                  | REST + SDK parity                     |
| **Logging Standards**        | structured JSON                                                                                      | correlation_id = session_id           |
| **Error Handling Standards** | domain errors in shared                                                                              | never leak vendor exceptions          |
| **Testing Standards**        | Testing Strategy                                                                                     | §12                                   |
| **Performance Standards**    | [Performance Engineering Architecture](../engineering/PERFORMANCE_ENGINEERING_ARCHITECTURE.md) ENG11 | benchmark in `tests/performance/`     |
| **Developer Experience**     | [Developer Experience Architecture](../engineering/DEVELOPER_EXPERIENCE_ARCHITECTURE.md) ENG12       | onboarding · CLI · templates          |
| **Security Standards**       | security package                                                                                     | secrets never in repo                 |
| **Telemetry Standards**      | telemetry package                                                                                    | OpenTelemetry-compatible              |
| **Observability Standards**  | PAOS §11                                                                                             | trace spans per manager handoff       |

### 11.2 Naming conventions

| Element                | Convention             | Example                     |
| ---------------------- | ---------------------- | --------------------------- |
| **Repository**         | `pe-ai-studio`         | —                           |
| **Python package**     | `snake_case`           | `pe_ai_studio.context`      |
| **Python module**      | `snake_case`           | `context_manager.py`        |
| **C# namespace**       | `PascalCase`           | `PeAiStudio.Rhino`          |
| **TypeScript package** | `@pe-ai-studio/<name>` | `@pe-ai-studio/sdk`         |
| **Directory**          | `kebab-case`           | `packages/digital-twin/`    |
| **ENG code in paths**  | optional suffix        | `packages/materials/` (MIE) |
| **Tests**              | `test_<unit>.py`       | `test_context_manager.py`   |
| **ADR**                | `NNNN-kebab-title.md`  | ADR-0034-monorepo-layout    |

### 11.3 Namespaces (official)

| Language       | Root namespace                            |
| -------------- | ----------------------------------------- |
| **Python**     | `pe_ai_studio.<package>.<layer>.<module>` |
| **C#**         | `PeAiStudio.<Package>.<Layer>`            |
| **TypeScript** | `@pe-ai-studio/<package>`                 |

---

## 12. Testing Strategy

**Função:** Organização dos testes — authority: [Testing Architecture](../engineering/TESTING_ARCHITECTURE.md) (ENG07) · [Testing Strategy](../testing/TESTING_STRATEGY.md). **Quality gates:** [Quality Assurance Architecture](../engineering/QUALITY_ASSURANCE_ARCHITECTURE.md) (ENG06).

### 12.1 tests/ structure

```
tests/
├── unit/                   # Fast — domain, application
├── integration/            # Adapters — DB, HTTP
├── runtime/                # Operating Session, OIE pipeline
├── rhino/                  # Rhino adapter — mocked RhinoCommon
├── grasshopper/            # GH components — mocked GH runtime
├── performance/            # Benchmarks — regression thresholds
├── regression/             # Bug reproduction — frozen
├── acceptance/             # User-story level — BDD optional
└── golden/                 # Snapshot outputs — renders, exports
```

### 12.2 Package test requirement — DEV01R6

| Package tier | Minimum tests                     |
| ------------ | --------------------------------- |
| T0           | Unit — 90% public API             |
| T1           | Unit + integration + architecture |
| T2           | Unit + domain scenario            |
| T3           | Integration + adapter mock        |
| Apps         | Acceptance + golden (plugins)     |

### 12.3 CI test pipeline tiers

| Tier        | Command                    | Gate                            |
| ----------- | -------------------------- | ------------------------------- |
| **PR**      | `make ci`                  | Blocking                        |
| **PR + PG** | `pytest -m postgres`       | Blocking when DB touched        |
| **Nightly** | performance + mutation     | Advisory → blocking pre-release |
| **Release** | full + golden + acceptance | Blocking                        |

### 12.4 Test traceability

Every test module **should** reference architecture doc in header:

```python
"""Tests MOD-CTX-001 — Context Manager.
Architecture: docs/ai/CONTEXT_ENGINE.md
"""
```

---

## 13. Build Pipeline

**Função:** Pipeline de build oficial.

**Autoridade de build:** [Build & Workspace Architecture](../engineering/BUILD_WORKSPACE_ARCHITECTURE.md) (ENG04). Stages abaixo alinhados com ENG04 · Turbo pipeline.

### 13.1 Build stages

```
[1] Lint          — Ruff format + lint
[2] Typecheck     — MyPy strict
[3] Import lint   — import-linter contracts
[4] Unit tests    — pytest tests/unit
[5] Integration   — pytest tests/integration
[6] Architecture  — tests/architecture + check scripts
[7] Package build — wheel/sdist per package
[8] SDK build     — python/csharp/typescript artifacts
[9] App build     — plugin binaries, CLI
[10] Build Report — artifact manifest
```

### 13.2 Build commands (target)

| Command              | Output                   |
| -------------------- | ------------------------ |
| `make ci`            | PR gate — stages 1–6     |
| `make build`         | All packages + SDK       |
| `make build-plugins` | Rhino + GH `.rhp`/`.gha` |
| `make docs-check`    | Documentation Gate       |

### 13.3 Build Report contents

- Git SHA, version, timestamp
- Packages built + versions
- Test counts pass/fail/skip
- import-linter result
- Coverage advisory
- Artifact checksums

---

## 14. Release Strategy

**Função:** Versionamento, channels, compatibilidade.

### 14.1 Semantic versioning

| Artifact     | Version scope                                      |
| ------------ | -------------------------------------------------- |
| **Platform** | Root tag `vX.Y.Z`                                  |
| **Packages** | Independent semver per `packages/*/pyproject.toml` |
| **SDK**      | Tracks platform major — independent minor/patch    |
| **Plugins**  | Match SDK major                                    |

### 14.2 Release channels

| Channel          | Branch/tag                          | Audience       |
| ---------------- | ----------------------------------- | -------------- |
| **stable**       | `v*.*.*` tags on main               | Production     |
| **preview**      | `v*.*.*-preview.N`                  | Early adopters |
| **experimental** | feature flags + `@experimental` API | Internal only  |

### 14.3 API stability tiers

| Tier             | Policy                            |
| ---------------- | --------------------------------- |
| **Stable**       | Semver — breaking = major         |
| **Preview**      | May break in minor — documented   |
| **Experimental** | May break anytime — feature flag  |
| **Deprecated**   | 2 minor releases warning → remove |

### 14.4 Migration strategy

- **Database:** Alembic migrations — forward-only
- **API:** Deprecation headers + changelog
- **SDK:** Codemods when feasible
- **Backward compatibility:** 1 major version support for Stable APIs

### 14.5 Release pipeline

```
Release branch → full test suite → Build Report
    → Release Report (changelog, migrations, compat notes)
    → Tag → GitHub Release → PyPI/NuGet/npm publish
    → Plugin artifacts attached
    → Development Audit
```

### 14.6 Feature flags

| Flag type                 | Location                | Rule               |
| ------------------------- | ----------------------- | ------------------ |
| **Experimental features** | `configuration` package | Off by default     |
| **Preview features**      | env + config            | Logged when active |
| **Stable features**       | no flag — always on     | —                  |

---

## 15. Rules

### Regras Monorepo (DEV01R1–11 + operacionais)

| ID           | Regra                                      |
| ------------ | ------------------------------------------ |
| **DEV01R1**  | Sem dependências circulares                |
| **DEV01R2**  | Uma funcionalidade = um módulo             |
| **DEV01R3**  | Plugins sem lógica cognitiva               |
| **DEV01R4**  | Lógica cognitiva nos packages              |
| **DEV01R5**  | Plugins = Rhino/GH integration             |
| **DEV01R6**  | Todo package com testes                    |
| **DEV01R7**  | API pública documentada                    |
| **DEV01R8**  | Sem acesso directo cross-module            |
| **DEV01R9**  | Integração via interfaces públicas         |
| **DEV01R10** | Código rastreável; docs alinhados CA-01→06 |
| **DEV01R11** | Sem utils genérico                         |
| **DEV01R12** | Novo package exige Module Registry entry   |
| **DEV01R13** | Novo package exige import-linter contract  |
| **DEV01R14** | ADR obrigatório para mudança structural    |
| **DEV01R15** | `make ci` verde antes de merge             |

---

## 16. Constraints

| Constraint               | Descrição                               |
| ------------------------ | --------------------------------------- |
| **Not cognitive doc**    | Behaviour → architecture/               |
| **Not infra doc**        | Deploy → INFRASTRUCTURE_ARCHITECTURE    |
| **Sprint 2 baseline**    | `src/` until migration ADR              |
| **Python 3.12+**         | Minimum runtime                         |
| **Constitution**         | Knowledge before geometry in code order |
| **ADR-0024**             | No shared/utils                         |
| **ADR-0014**             | AI gateway isolation                    |
| **Monorepo single repo** | No split without ADR                    |

---

## 17. Anti-Patterns

| Anti-pattern                | Porquê errado       | Correctivo                 |
| --------------------------- | ------------------- | -------------------------- |
| **God package**             | DEV01R2 violation   | Split by architecture doc  |
| **Logic in plugin**         | DEV01R3             | Move to package, SDK call  |
| **Cross-domain import**     | DEV01R8             | interfaces/ contract       |
| **Circular deps**           | DEV01R1             | Extract shared interface   |
| **Undocumented public API** | DEV01R7             | README + OpenAPI           |
| **Package without tests**   | DEV01R6             | Minimum unit suite         |
| **utils/helpers dump**      | DEV01R11            | Named package              |
| **src/ new cognitive code** | Migration drift     | packages/ only             |
| **SDK exposes domain**      | Encapsulation break | DTO layer                  |
| **Copy-paste between ENG**  | DEV01R2             | Shared interface or event  |
| **Orphan module**           | No traceability     | Module Registry + doc link |
| **Contradicting CA docs**   | DEV01R10            | Architecture review        |

---

## 18. Future Evolution

| Horizon                  | Capability                                     |
| ------------------------ | ---------------------------------------------- |
| **Physical migration**   | `src/` → `packages/` — ADR + automated codemod |
| **Nx/Turborepo**         | Task orchestration — evaluate Phase 3          |
| **Module Registry YAML** | Generated Dependency Graph in CI               |
| **SDK auto-gen**         | From OpenAPI + public API AST                  |
| **Rhino 8 / GH2**        | Plugin app updates                             |
| **future-web app**       | TypeScript SDK consumer                        |
| **Package publishing**   | Private PyPI / NuGet feed                      |

**Frozen:** DEV01P1–12, DEV01R1–15, repository tree §4, package list §5.1, test taxonomy §12.1, DEV Graph schema, apps list §4.2.

---

## 19. Integration

**Função:** Integrações **obrigatórias**.

### 19.1 Cognitive architecture stack

| Documento                                                                                           | Package mapping                                |
| --------------------------------------------------------------------------------------------------- | ---------------------------------------------- |
| [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md)                                 | `core`, layer model                            |
| [Knowledge Graph Architecture](../architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md)                     | `knowledge`                                    |
| [Memory Architecture](../architecture/MEMORY_ARCHITECTURE.md)                                       | `memory`, `context`                            |
| [Reasoning Architecture](../architecture/REASONING_ARCHITECTURE.md)                                 | `reasoning`                                    |
| [Multi-Agent Orchestration Architecture](../architecture/MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md) | `agents`                                       |
| [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md)                   | `runtime`, `workflow`, all managers            |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md)                           | `core-sdk/intent-orchestration/` — DEV20       |
| [Planning Architecture](PLANNING_ARCHITECTURE.md)                                                   | `core-sdk/planning/` — DEV21                   |
| [Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md)                               | `core-sdk/agent-coordination/` — DEV23         |
| [Tool Invocation Architecture](TOOL_INVOCATION_ARCHITECTURE.md)                                     | `core-sdk/tool-invocation/` — DEV24            |
| [Multi-Agent Collaboration Architecture](MULTI_AGENT_COLLABORATION_ARCHITECTURE.md)                 | `core-sdk/multi-agent-collaboration/` — DEV25  |
| [Workflow Architecture](WORKFLOW_ARCHITECTURE.md)                                                   | `workflow/` — DEV26                            |
| [Session Architecture](SESSION_ARCHITECTURE.md)                                                     | `runtime/session/` — DEV27                     |
| [Conversation Architecture](CONVERSATION_ARCHITECTURE.md)                                           | `core-sdk/conversation/` — DEV28               |
| [Human Interaction Architecture](HUMAN_INTERACTION_ARCHITECTURE.md)                                 | `core-sdk/human-interaction/` — DEV29          |
| [Architecture Baseline & Governance](ARCHITECTURE_BASELINE_GOVERNANCE.md)                           | `tools/architecture-baseline/` — DEV30         |
| [Engineering Governance Architecture](../engineering/ENGINEERING_GOVERNANCE_ARCHITECTURE.md)        | Engineering policies · CI/CD · quality — ENG01 |
| [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md)                                       | `runtime/task-execution/` — DEV22              |

### 19.2 All ENG-XX motors

Every engine doc in [AI Stack Index](../ai/AI_STACK_INDEX.md) maps to **exactly one** domain package — Module Registry.

### 19.3 Plugins and SDK

| Component            | Location                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| -------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Rhino Plugin         | `apps/rhino-plugin/` — [Rhino Plugin Architecture](RHINO_PLUGIN_ARCHITECTURE.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Grasshopper Platform | `apps/grasshopper-platform/` — [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) + `packages/grasshopper/` — [Definition Model](GRASSHOPPER_DEFINITION_MODEL.md) + [PCM](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) + [PSG](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md) + [Lifecycle](GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md) + [Execution](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md) + [Generation](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) + [Observer](GRASSHOPPER_OBSERVER_ARCHITECTURE.md) + [Context Sync](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) + [Command Engine](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) |
| Python SDK           | `sdk/python/`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| C# SDK               | `sdk/csharp/`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |

### 19.4 Engineering documents

| Documento                                                                                                                           | Integração                                |
| ----------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| [Engineering Manual](../ENGINEERING_MANUAL.md)                                                                                      | Process, DoR/DoD                          |
| [Engineering Governance Architecture](../engineering/ENGINEERING_GOVERNANCE_ARCHITECTURE.md)                                        | Implementation authority — ENG01          |
| [Repository Architecture](../engineering/REPOSITORY_ARCHITECTURE.md)                                                                | Physical monorepo authority — ENG13       |
| [Dependency Architecture](../engineering/DEPENDENCY_ARCHITECTURE.md)                                                                | Graph · imports · validation — ENG05      |
| [Quality Assurance Architecture](../engineering/QUALITY_ASSURANCE_ARCHITECTURE.md)                                                  | Gates · validation · reports — ENG06      |
| [Testing Architecture](../engineering/TESTING_ARCHITECTURE.md)                                                                      | Test types · matrix · layout — ENG07      |
| [Release Engineering Architecture](../engineering/RELEASE_ENGINEERING_ARCHITECTURE.md)                                              | Release lifecycle · pipelines — ENG08     |
| [Security Architecture](../engineering/SECURITY_ARCHITECTURE.md)                                                                    | Supply chain · secrets · gates — ENG09    |
| [Observability Architecture](../engineering/OBSERVABILITY_ARCHITECTURE.md)                                                          | Logs · metrics · traces — ENG10           |
| [Performance Engineering Architecture](../engineering/PERFORMANCE_ENGINEERING_ARCHITECTURE.md)                                      | Budgets · benchmarks — ENG11              |
| [Developer Experience Architecture](../engineering/DEVELOPER_EXPERIENCE_ARCHITECTURE.md)                                            | Onboarding · CLI · IDE — ENG12            |
| [Core SDK Implementation Architecture](../implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md)                                   | Package map · DI · lifecycle — IMP01      |
| [Runtime Implementation Architecture](../implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md)                                     | Runtime host · health · bootstrap — IMP02 |
| [Memory Engine Implementation Architecture](../implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                         | Memory store · query — IMP03              |
| [Knowledge Engine Implementation Architecture](../implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                   | Knowledge graph · inference — IMP04       |
| [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                         | Intent parse · classify · resolve — IMP05 |
| [Workflow Engine Implementation Architecture](../implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                     | Workflow compose · templates — IMP06      |
| [Planning Engine Implementation Architecture](../implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                     | Plan generation · dependencies — IMP07    |
| [Task Execution Engine Implementation Architecture](../implementation/TASK_EXECUTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)         | Task execution · queue — IMP08            |
| [Agent Coordination Engine Implementation Architecture](../implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | Agent assignment · sync — IMP09           |
| [Tool Invocation Engine Implementation Architecture](../implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)       | Tool registry · invoke · audit — IMP10    |
| [Session Engine Implementation Architecture](../implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                       | Session lifecycle · recovery — IMP11      |
| [Conversation Engine Implementation Architecture](../implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)             | Conversation flow · history — IMP12       |
| [Human Interaction Engine Implementation Architecture](../implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)   | Interaction flow · accessibility — IMP13  |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)                                                                                   | Cognitive nucleus — DEV02                 |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md)                                                           | Intent → Execution Plan — DEV20           |
| [Planning Architecture](PLANNING_ARCHITECTURE.md)                                                                                   | Planning — DEV21                          |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                                                                     | Execution host — DEV03                    |
| [Rhino Plugin Architecture](RHINO_PLUGIN_ARCHITECTURE.md)                                                                           | Rhino app — DEV04                         |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                                                                  | Test taxonomy                             |
| [C4 Level 4](../c4/04-code-organization.md)                                                                                         | Current code map                          |
| [GOVERNANCE](../GOVERNANCE.md)                                                                                                      | ADR requirement                           |
| [DEVELOPMENT.md](../../DEVELOPMENT.md)                                                                                              | Developer entry                           |

### 19.5 Ownership matrix

| Topic                                        | Owner                                                                                                                                     |
| -------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| **Monorepo code architecture**               | **DEV01 (this doc)**                                                                                                                      |
| **Engineering governance**                   | [Engineering Governance Architecture](../engineering/ENGINEERING_GOVERNANCE_ARCHITECTURE.md) ENG01                                        |
| **Repository architecture**                  | [Repository Architecture](../engineering/REPOSITORY_ARCHITECTURE.md) ENG13                                                                |
| **Package architecture**                     | [Package Architecture](../engineering/PACKAGE_ARCHITECTURE.md) ENG03                                                                      |
| **Build & workspace**                        | [Build & Workspace Architecture](../engineering/BUILD_WORKSPACE_ARCHITECTURE.md) ENG04                                                    |
| **Dependency architecture**                  | [Dependency Architecture](../engineering/DEPENDENCY_ARCHITECTURE.md) ENG05                                                                |
| **Quality assurance**                        | [Quality Assurance Architecture](../engineering/QUALITY_ASSURANCE_ARCHITECTURE.md) ENG06                                                  |
| **Testing architecture**                     | [Testing Architecture](../engineering/TESTING_ARCHITECTURE.md) ENG07                                                                      |
| **Release engineering**                      | [Release Engineering Architecture](../engineering/RELEASE_ENGINEERING_ARCHITECTURE.md) ENG08                                              |
| **Security architecture**                    | [Security Architecture](../engineering/SECURITY_ARCHITECTURE.md) ENG09                                                                    |
| **Observability architecture**               | [Observability Architecture](../engineering/OBSERVABILITY_ARCHITECTURE.md) ENG10                                                          |
| **Performance engineering**                  | [Performance Engineering Architecture](../engineering/PERFORMANCE_ENGINEERING_ARCHITECTURE.md) ENG11                                      |
| **Developer experience**                     | [Developer Experience Architecture](../engineering/DEVELOPER_EXPERIENCE_ARCHITECTURE.md) ENG12                                            |
| **Core SDK implementation**                  | [Core SDK Implementation Architecture](../implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md) IMP01                                   |
| **Runtime implementation**                   | [Runtime Implementation Architecture](../implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md) IMP02                                     |
| **Memory engine implementation**             | [Memory Engine Implementation Architecture](../implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP03                         |
| **Knowledge engine implementation**          | [Knowledge Engine Implementation Architecture](../implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP04                   |
| **Intent engine implementation**             | [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP05                         |
| **Workflow engine implementation**           | [Workflow Engine Implementation Architecture](../implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP06                     |
| **Planning engine implementation**           | [Planning Engine Implementation Architecture](../implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP07                     |
| **Task execution engine implementation**     | [Task Execution Engine Implementation Architecture](../implementation/TASK_EXECUTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP08         |
| **Agent coordination engine implementation** | [Agent Coordination Engine Implementation Architecture](../implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP09 |
| **Tool invocation engine implementation**    | [Tool Invocation Engine Implementation Architecture](../implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP10       |
| **Session engine implementation**            | [Session Engine Implementation Architecture](../implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP11                       |
| **Conversation engine implementation**       | [Conversation Engine Implementation Architecture](../implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP12             |
| **Human interaction engine implementation**  | [Human Interaction Engine Implementation Architecture](../implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP13   |
| **Core SDK architecture**                    | [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV02                                                                                   |
| **Runtime architecture**                     | [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV03                                                                                     |
| **Rhino plugin architecture**                | [Rhino Plugin Architecture](RHINO_PLUGIN_ARCHITECTURE.md) DEV04                                                                           |
| **Rhino Observer architecture**              | [Rhino Observer Architecture](RHINO_OBSERVER_ARCHITECTURE.md) DEV05                                                                       |
| **Rhino Command Engine architecture**        | [Rhino Command Engine Architecture](RHINO_COMMAND_ENGINE_ARCHITECTURE.md) DEV06                                                           |
| **Context Synchronization architecture**     | [Rhino Context Synchronization Architecture](RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) DEV07                                         |
| **Grasshopper Platform architecture**        | [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV08                                                           |
| **Definition Model (GDM)**                   | [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md) DEV09                                                                     |
| **Parametric Semantic Graph (PSG)**          | [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md) DEV10                                                 |
| **Definition Lifecycle**                     | [Grasshopper Definition Lifecycle Architecture](GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md) DEV11                                   |
| **Execution Model**                          | [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md) DEV12                                             |
| **Development Graph schema**                 | **DEV01** (documentary `DEV_*`)                                                                                                           |
| **Module Registry**                          | Chief Software Architect                                                                                                                  |
| **Cognitive behaviour**                      | CA-01 → CA-06                                                                                                                             |
| **Engine specifications**                    | ENG-XX docs                                                                                                                               |
| **CI/import-linter**                         | Platform Engineering                                                                                                                      |
| **Plugin binaries**                          | Product Engineering                                                                                                                       |

---

## 20. Epilogue

A fase de implementação do PE AI Studio começa aqui — não com linhas de código soltas, mas com **estrutura que espelha a arquitectura cognitiva**.

Cada pasta tem um porquê. Cada package materializa uma responsabilidade definida em documento oficial. Cada plugin é fino — integração, não inteligência. Cada dependência é contrato. Cada release é auditável.

O engenheiro que entra amanhã não precisa perguntar _"onde isto vai?"_ — consulta o Module Registry, verifica o tier, importa a interface pública, escreve o teste no path correcto, e o CI confirma que a arquitectura permanece intacta.

> _"O código do PE AI Studio é a implementação directa da sua arquitectura cognitiva. Cada módulo existe para materializar uma responsabilidade previamente definida pela arquitectura."_

---

## Document History

| Version | Date       | Author                   | Changes                                         |
| ------- | ---------- | ------------------------ | ----------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Monorepo Architecture — DEV01-PEAI-2026 |

## Related Documents

| Document                                                                          | Relationship                     |
| --------------------------------------------------------------------------------- | -------------------------------- |
| [Development Index](README.md)                                                    | Navigation                       |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)                                 | Cognitive implementation nucleus |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                   | Execution host — DEV03           |
| [Architecture Baseline & Governance](ARCHITECTURE_BASELINE_GOVERNANCE.md)         | Baseline authority — DEV30       |
| [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md)               | Behaviour authority              |
| [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) | OS → runtime packages            |
| [Engineering Manual](../ENGINEERING_MANUAL.md)                                    | Engineering process              |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                | Test organization                |
| [DEVELOPMENT.md](../../DEVELOPMENT.md)                                            | Local setup                      |
| [C4 Level 4](../c4/04-code-organization.md)                                       | Sprint baseline code             |

## Development Pipeline

```
Repository → Applications → Packages → SDKs → Interfaces
    → Modules → Tests → Build → Release → Distribution
```
