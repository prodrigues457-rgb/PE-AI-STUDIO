# Core SDK Architecture

## Core SDK — Núcleo da Plataforma PE AI Studio

| Field                   | Value                                                                                                                                                               |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**         | DEV02-PEAI-2026                                                                                                                                                     |
| **Version**             | 1.0                                                                                                                                                                 |
| **Status**              | **Active — Maximum Core SDK Authority**                                                                                                                             |
| **Owner**               | Chief Software Architect · Chief Product Architect                                                                                                                  |
| **Co-owners**           | CTO · Chief AI Architect                                                                                                                                            |
| **Issued under**        | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                                                                 |
| **Parent authority**    | [Monorepo Architecture](MONOREPO_ARCHITECTURE.md) DEV01 · [Constitution](../00_Constitution.md)                                                                     |
| **Cognitive alignment** | [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md) CA-01 → [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) CA-06 |
| **Language bindings**   | `sdk/python/` · `sdk/csharp/` · `sdk/typescript/` — thin consumers                                                                                                  |
| **Last Reviewed**       | 2026-07-23                                                                                                                                                          |
| **Horizon**             | Permanent — evolves via ADR + versioned amendment only                                                                                                              |
| **Nature**              | **Core SDK specification** — platform-independent cognitive implementation                                                                                          |

**Autoridade:** Este documento define **oficialmente o Core SDK** do PE AI Studio — o **núcleo da plataforma** e a **implementação directa** da Arquitectura Cognitiva (CA-01 → CA-06).

**Distinção inviolável:**

| Documento                                                                                         | Pergunta                                          | Escopo                                      |
| ------------------------------------------------------------------------------------------------- | ------------------------------------------------- | ------------------------------------------- |
| **Core SDK Architecture (este doc)**                                                              | _O que é o Core SDK e quais serviços existem?_    | Services · contracts · CA mapping — DEV02   |
| [Core SDK Implementation Architecture](../implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md) | _Como materializar o Core SDK em código?_         | Packages · DI · lifecycle · plugins — IMP01 |
| [Monorepo Architecture](MONOREPO_ARCHITECTURE.md)                                                 | _Como o repositório inteiro é organizado?_        | apps, packages, sdk bindings, boundaries    |
| CA-01 → CA-06                                                                                     | _Como o sistema cognitivo opera conceptualmente?_ | Arquitectura — não código                   |
| `sdk/python`, `sdk/csharp`, `sdk/typescript`                                                      | _Como expor o Core SDK numa linguagem?_           | Bindings finos — **sem lógica cognitiva**   |

**Regras de isolamento:**

- **Nenhuma funcionalidade cognitiva** fora do Core SDK — DEV02R1
- Plugins, Rhino, Grasshopper, CLI, desktop, cloud **apenas consomem** Core SDK
- Core SDK **NÃO** depende de Rhino, Grasshopper, UI, ou plataforma específica
- Core SDK **deve ser completamente independente** — único objectivo: implementar inteligência

---

## Princípio Fundamental

Nenhuma funcionalidade cognitiva poderá existir **fora** do Core SDK.

Plugins, interfaces, APIs, aplicações desktop, Rhino, Grasshopper, CLI e futuras aplicações cloud **apenas consomem** o Core SDK.

O Core SDK **não depende** de Rhino · Grasshopper · interface gráfica · sistema operacional específico.

Seu único objectivo é **implementar a inteligência** do PE AI Studio.

---

## Princípio Arquitetural Oficial

> _"O Core SDK representa a materialização da inteligência do PE AI Studio. Toda decisão cognitiva, memória, conhecimento, raciocínio e orquestração existem primeiramente no Core SDK e somente depois são consumidos pelas aplicações."_

---

## Official Artifacts

| Artefacto              | Definição                                                           |
| ---------------------- | ------------------------------------------------------------------- |
| **SDK Manifest**       | Manifesto oficial — versão, módulos, APIs expostas, CA traceability |
| **Service Registry**   | Registo serviços — ContextService, MemoryService, …                 |
| **Contract Registry**  | Registo contratos — IContextService, IMemoryService, …              |
| **Command Registry**   | Registo commands — CreateProject, StartSession, …                   |
| **Query Registry**     | Registo queries — GetProject, GetSession, …                         |
| **Event Registry**     | Registo eventos — SessionStarted, KnowledgeUpdated, …               |
| **Extension Registry** | Registo extension points — agents, pipelines, validators            |
| **Dependency Graph**   | Grafo dependências internas core-sdk — acíclico                     |
| **API Registry**       | APIs públicas — Application, Runtime, Context, …                    |
| **SDK Report**         | Relatório consolidado — saúde, coverage, compliance DEV02R          |

---

## Official Core SDK Graph

O **Core SDK Graph (SDK Graph)** conecta aplicação a plataformas externas — node type `SDK_*`:

```
Application
    ↓
Commands
    ↓
Services
    ↓
Domain
    ↓
Knowledge
    ↓
Memory
    ↓
Reasoning
    ↓
Planning
    ↓
Workflow
    ↓
Events
    ↓
Persistence
    ↓
Adapters
    ↓
External Platforms
```

**Regra:** toda operação **requer** Execution Trace — DEV02R6.

---

## Official Layer Stack

Arquitectura geral do Core SDK:

```
Core SDK
    ↓
Application Layer
    ↓
Domain Layer
    ↓
Services Layer
    ↓
Infrastructure Contracts
    ↓
Adapters
    ↓
External Platforms
```

---

## 1. Mission

Implementar **toda a inteligência cognitiva** do PE AI Studio através de um SDK **modular**, **reutilizável**, **extensível**, **testável** e **independente da plataforma**.

**Objectivos:**

1. Materializar CA-01 → CA-06 em `packages/core-sdk/`
2. Expor serviços, contratos, commands, queries, events oficiais
3. Garantir isolamento total de Rhino/GH/UI
4. Permitir consumo uniforme por todas as aplicações
5. Rastreabilidade total — SDK Manifest + Execution Trace
6. Fundação técnica única para evolução contínua

---

## 2. Vision

**Visão:** Qualquer aplicação — Rhino Plugin, Grasshopper Plugin, Desktop, CLI, REST API, Future Cloud, Mobile, Web, Automated Pipelines — utiliza **exactamente o mesmo Core SDK** e obtém **exactamente a mesma inteligência cognitiva**.

| Consumer                 | Integration                     |
| ------------------------ | ------------------------------- |
| **Rhino Plugin**         | `sdk/csharp` → Core SDK         |
| **Grasshopper Plugin**   | `sdk/csharp` → Core SDK         |
| **Desktop Application**  | `sdk/typescript` or native host |
| **CLI**                  | `sdk/python` → Core SDK         |
| **REST API**             | Application layer + adapters    |
| **Future Cloud Runtime** | Headless Core SDK               |
| **Future Mobile / Web**  | Language SDK                    |
| **Automated Pipelines**  | `sdk/python` batch              |

**Consistência:** mesma decisão, mesma memória, mesmo raciocínio — independente da superfície.

---

## 3. Development Principles

### 3.1 SDK qualities (DEV02P1–14)

| ID           | Princípio                                               |
| ------------ | ------------------------------------------------------- |
| **DEV02P1**  | **Platform independent** — zero Rhino/GH/OS deps        |
| **DEV02P2**  | **Pure domain** — business rules in domain layer        |
| **DEV02P3**  | **Modular** — bounded modules within core-sdk           |
| **DEV02P4**  | **Deterministic** — reproducible reasoning paths        |
| **DEV02P5**  | **Observable** — telemetry on every service — DEV02R9   |
| **DEV02P6**  | **Event driven** — Event Registry — DEV02R5             |
| **DEV02P7**  | **Thread safe** — concurrent session support            |
| **DEV02P8**  | **Async ready** — async/await first-class               |
| **DEV02P9**  | **Dependency injected** — no concrete cross-module deps |
| **DEV02P10** | **Versioned** — semver + SDK Manifest                   |
| **DEV02P11** | **Testable** — ports + fakes — DEV02R7                  |
| **DEV02P12** | **Extensible** — extension points documented            |
| **DEV02P13** | **Auditable** — Execution Trace — DEV02R6               |
| **DEV02P14** | **Traceable** — CA-01 → CA-06 mapping — DEV02R11        |

### 3.2 Inviolable rules (DEV02R1–12)

| ID           | Regra                                                               |
| ------------ | ------------------------------------------------------------------- |
| **DEV02R1**  | **Toda inteligência cognitiva pertence exclusivamente ao Core SDK** |
| **DEV02R2**  | **Plugins nunca implementam lógica de negócio**                     |
| **DEV02R3**  | **Todo acesso ao Core SDK via Interfaces Públicas**                 |
| **DEV02R4**  | **Todo serviço possui contrato explícito**                          |
| **DEV02R5**  | **Todo evento registrado no Event Registry**                        |
| **DEV02R6**  | **Toda operação gera Execution Trace**                              |
| **DEV02R7**  | **Todo serviço possui testes unitários**                            |
| **DEV02R8**  | **Toda API pública possui documentação**                            |
| **DEV02R9**  | **Todo módulo suporta telemetria**                                  |
| **DEV02R10** | **Nenhuma dependência circular permitida**                          |
| **DEV02R11** | **Toda implementação rastreável a CA-01 → CA-06**                   |
| **DEV02R12** | **Toda nova funcionalidade registrada no SDK Manifest**             |

---

## 4. Repository Architecture

**Função:** Localização do Core SDK no monorepo — [Monorepo Architecture](MONOREPO_ARCHITECTURE.md).

### 4.1 Package location

```
packages/core-sdk/
```

**Single package** — cognitive intelligence unified. Domain-specific ENG implementations may delegate to sub-modules **inside** core-sdk or sibling packages that **only** expose interfaces consumed by core-sdk services — never bypass Core SDK public API.

### 4.2 Relationship to language SDKs

```
packages/core-sdk/          ← DEV02 authority (Python reference implementation)
sdk/python/                 ← Thin binding — re-exports public API
sdk/csharp/                 ← Thin binding — P/Invoke or gRPC to core
sdk/typescript/             ← Thin binding — HTTP/gRPC client
```

**Rule:** Language SDKs **never** duplicate cognitive logic — DEV02R1.

### 4.3 Relationship to apps

```
apps/rhino-plugin/      → sdk/csharp → Core SDK
apps/grasshopper-plugin/ → sdk/csharp → Core SDK
apps/cli/               → sdk/python → Core SDK
apps/desktop/           → sdk/* → Core SDK
```

### 4.4 Transitional baseline

Sprint 2 `src/atlas/project_brain/` → migrates into `core-sdk/domain/project/` + `ProjectService` — ADR required.

---

## 5. Package Architecture

**Função:** Estrutura oficial interna do Core SDK.

### 5.1 Official directory structure

```
packages/core-sdk/
├── application/
├── domain/
├── services/
├── contracts/
├── interfaces/
├── events/
├── commands/
├── queries/
├── dto/
├── models/
├── factories/
├── builders/
├── validators/
├── pipelines/
├── registries/
├── repositories/
├── providers/
├── adapters/
├── configuration/
├── diagnostics/
├── telemetry/
├── security/
├── serialization/
├── caching/
├── runtime/
└── testing/              # Test doubles, fixtures — not production tests
```

### 5.2 Layer responsibilities

| Layer / folder     | Responsibility                             | Depends on                  |
| ------------------ | ------------------------------------------ | --------------------------- |
| **domain/**        | Entities, VOs, domain rules — pure         | Nothing external            |
| **models/**        | Canonical SDK models — Intent, Session, …  | domain                      |
| **contracts/**     | Port interfaces — IRepository, I*Service   | models, domain              |
| **interfaces/**    | Public API surface types                   | dto, contracts              |
| **services/**      | Service implementations                    | contracts, domain           |
| **application/**   | Use cases, orchestration of services       | services, commands, queries |
| **commands/**      | Command handlers — CQRS write              | application                 |
| **queries/**       | Query handlers — CQRS read                 | application                 |
| **pipelines/**     | Cognitive pipelines — Intent → Persistence | services                    |
| **registries/**    | Service, Command, Event, … registries      | contracts                   |
| **factories/**     | Object construction                        | domain, models              |
| **builders/**      | Fluent builders                            | models                      |
| **validators/**    | Input/domain validation                    | domain                      |
| **events/**        | Domain + integration events                | models                      |
| **dto/**           | Boundary DTOs — never leak domain          | models                      |
| **repositories/**  | Repository interfaces + in-memory refs     | contracts                   |
| **adapters/**      | External system adapters                   | contracts only              |
| **providers/**     | Pluggable providers — LLM, KG store        | contracts                   |
| **runtime/**       | Session, state machine — PAOS              | services                    |
| **configuration/** | SDK bootstrap config                       | —                           |
| **telemetry/**     | Spans, metrics                             | contracts                   |
| **security/**      | Auth ports                                 | contracts                   |
| **serialization/** | JSON/MessagePack schemas                   | dto                         |
| **caching/**       | Cache abstractions                         | contracts                   |
| **diagnostics/**   | Health, debug                              | telemetry                   |
| **testing/**       | Fakes, test builders                       | all (dev only)              |

### 5.3 Cognitive module mapping (CA → core-sdk)

| CA / PAOS         | core-sdk module           | Service                        |
| ----------------- | ------------------------- | ------------------------------ |
| CA-01 Cognitive   | `domain/cognitive/`       | —                              |
| CA-02 Knowledge   | `services/knowledge/`     | KnowledgeService               |
| CA-03 Memory      | `services/memory/`        | MemoryService                  |
| CA-04 Reasoning   | `services/reasoning/`     | ReasoningService               |
| CA-05 Multi-Agent | `services/agents/`        | AgentService                   |
| CA-06 OS          | `runtime/`                | RuntimeService, SessionService |
| Context Engine    | `services/context/`       | ContextService                 |
| OIE               | `services/workflow/`      | WorkflowService                |
| Planning          | `services/planning/`      | PlanningService                |
| Validation        | `services/validation/`    | ValidationService              |
| COMIE             | `services/communication/` | CommunicationService           |
| AVIE              | `services/visualization/` | VisualizationService           |
| Project Brain     | `domain/project/`         | ProjectService                 |

---

## 6. Application Architecture

**Função:** Application Layer — entry point for all consumers.

### 6.1 Application API

Primary facade consumed by language SDKs:

| API class                 | Responsibility                     |
| ------------------------- | ---------------------------------- |
| **PeAiStudioApplication** | Bootstrap, lifecycle, DI container |
| **PeAiStudioRuntime**     | Operating Session — PAOS           |
| **PeAiStudioContext**     | Context API                        |
| **PeAiStudioProject**     | Project API                        |

### 6.2 Application flow

```
Consumer (app/plugin/cli)
    → Language SDK (thin)
    → Application API
    → CommandBus / QueryBus
    → Application handlers
    → Services
    → Domain
    → Events → Adapters
```

### 6.3 Bootstrap sequence

```
[1] Load Configuration
[2] Register Services (Service Registry)
[3] Register Commands / Queries
[4] Register Event handlers
[5] Wire Adapters (injected)
[6] Emit ApplicationStarted
[7] RuntimeReady
```

---

## 7. SDK Architecture

**Função:** Public API e language bindings.

### 7.1 Public API surfaces (official)

Core SDK exposes **only**:

| API                   | Contents                                     |
| --------------------- | -------------------------------------------- |
| **Application API**   | Bootstrap, shutdown                          |
| **Runtime API**       | Session, state, Operating Session            |
| **Context API**       | PCM operations                               |
| **Memory API**        | Store, retrieve, consolidate                 |
| **Knowledge API**     | Query, propose update                        |
| **Reasoning API**     | Run reasoning, trace                         |
| **Planning API**      | Plans, decomposition                         |
| **Workflow API**      | Execute workflow                             |
| **Project API**       | Project CRUD                                 |
| **Session API**       | Cognitive session                            |
| **Visualization API** | Visual artifact requests — **not rendering** |
| **Plugin API**        | Load/unload extension — **not plugin logic** |

### 7.2 Language SDK mapping

| Language       | Package             | Core SDK access             |
| -------------- | ------------------- | --------------------------- |
| **Python**     | `pe-ai-studio`      | In-process — reference impl |
| **C#**         | `PeAiStudio.Sdk`    | In-process or IPC           |
| **TypeScript** | `@pe-ai-studio/sdk` | HTTP/gRPC to runtime        |

### 7.3 Internal vs public

| Visibility   | Location                    | Export             |
| ------------ | --------------------------- | ------------------ |
| **Public**   | `interfaces/public/`        | Language SDKs      |
| **Partner**  | `interfaces/partner/`       | Extension authors  |
| **Internal** | `domain/`, `services/` impl | **Never** exported |

**DEV02R3:** Plugins use **Public API only** — never internal models.

---

## 8. Runtime Architecture

**Função:** Runtime, session, state — PAOS materialization.

### 8.1 RuntimeService

| Capability              | PAOS alignment                 |
| ----------------------- | ------------------------------ |
| **Operating Session**   | Open, suspend, resume, close   |
| **Runtime State**       | Idle → Completed state machine |
| **System Snapshot**     | Checkpoint / recovery          |
| **Runtime Coordinator** | Manager handoffs               |

### 8.2 SessionService

| Capability          | Description           |
| ------------------- | --------------------- |
| **StartSession**    | Intent + context init |
| **FinishSession**   | Memory update trigger |
| **GetRuntimeState** | Current state query   |

### 8.3 Runtime events

| Event              | When                  |
| ------------------ | --------------------- |
| **RuntimeReady**   | Bootstrap complete    |
| **RuntimeStopped** | Clean shutdown        |
| **SessionStarted** | New Operating Session |
| **SessionEnded**   | Session closed        |

---

## 9. Module Boundaries

**Função:** Boundaries dentro do core-sdk.

### 9.1 Module isolation

| Rule                         | Enforcement                       |
| ---------------------------- | --------------------------------- |
| Domain isolated              | No imports from services/adapters |
| Services via contracts       | I*Service interfaces              |
| Adapters implement contracts | No domain imports from adapters   |
| Plugins → Public API only    | DEV02R2, DEV02R3                  |
| No internal model access     | DTOs at boundary                  |

### 9.2 Interface segregation

- One contract per service — DEV02R4
- Small command/query handlers
- Events for cross-module async

### 9.3 Extension points

| Extension                    | Registry           | Interface                                  |
| ---------------------------- | ------------------ | ------------------------------------------ |
| **Agent Extensions**         | Agent Registry     | `IAgentExtension`                          |
| **Reasoning Extensions**     | Reasoning Registry | `IReasoningExtension`                      |
| **Knowledge Extensions**     | Knowledge Registry | `IKnowledgeExtension`                      |
| **Memory Extensions**        | Memory Registry    | `IMemoryExtension`                         |
| **Visualization Extensions** | Extension Registry | `IVisualizationExtension`                  |
| **Geometry Extensions**      | Extension Registry | `IGeometryExtension`                       |
| **Rhino Extensions**         | Plugin Registry    | `IRhinoExtension` — **adapter only**       |
| **Grasshopper Extensions**   | Plugin Registry    | `IGrasshopperExtension` — **adapter only** |
| **Custom Pipelines**         | Factory Registry   | `IPipeline`                                |
| **Custom Validators**        | Extension Registry | `IValidator`                               |
| **Custom Commands**          | Command Registry   | `ICommandHandler`                          |
| **Custom Queries**           | Query Registry     | `IQueryHandler`                            |

---

## 10. Dependency Rules

**Função:** Regras de dependência oficiais.

### 10.1 Layer dependency rules

| Layer              | May depend on     | Must not depend on                  |
| ------------------ | ----------------- | ----------------------------------- |
| **Domain**         | Nothing           | Application, Services, Adapters, UI |
| **Application**    | Domain, Contracts | Adapters (concrete)                 |
| **Services**       | Domain, Contracts | Other services (concrete)           |
| **Adapters**       | Contracts only    | Domain internals                    |
| **Plugins (apps)** | Public API        | Internal models — DEV02R3           |

### 10.2 Official rules (verbatim)

1. **Domain não depende de nenhuma camada.**
2. **Application depende apenas de Domain.**
3. **Services dependem de Contracts.**
4. **Adapters dependem apenas de Contracts.**
5. **Plugins nunca dependem directamente dos Models internos.**
6. **Toda comunicação via Interfaces Públicas.**
7. **Nenhum módulo acede implementações concretas de outro módulo.**
8. **Todas as dependências via Dependency Injection.**

### 10.3 Prohibited dependencies (Core SDK)

| Dependency               | Status                                      |
| ------------------------ | ------------------------------------------- |
| **RhinoCommon**          | **FORBIDDEN**                               |
| **Grasshopper SDK**      | **FORBIDDEN**                               |
| **UI frameworks**        | **FORBIDDEN**                               |
| **OS-specific APIs**     | **FORBIDDEN** (except via adapter contracts |
| **Rendering engines**    | **FORBIDDEN** in core-sdk                   |
| **Plugin-specific code** | **FORBIDDEN**                               |

### 10.4 Circular dependency policy

**Zero tolerance** — DEV02R10 — import-linter + Dependency Graph in CI.

---

## 11. Coding Standards

**Função:** Standards for Core SDK implementation — detail: [Engineering Manual](../ENGINEERING_MANUAL.md), [Monorepo Architecture](MONOREPO_ARCHITECTURE.md) §11.

### 11.1 Core SDK specific standards

| Standard          | Rule                                      |
| ----------------- | ----------------------------------------- |
| **Namespaces**    | `pe_ai_studio.core.<layer>.<module>`      |
| **Contracts**     | `I` prefix — `IContextService`            |
| **Commands**      | Imperative verb — `CreateProjectCommand`  |
| **Queries**       | `Get*` / `Search*` — `GetProjectQuery`    |
| **Events**        | Past tense — `SessionStarted`             |
| **DTOs**          | Immutable dataclasses / records           |
| **Services**      | Single responsibility — Service Registry  |
| **Logging**       | `ILogger` — structured, session_id        |
| **Errors**        | Domain exceptions — never vendor leaks    |
| **Async**         | `async def` for I/O bound service methods |
| **Thread safety** | Document concurrency model per service    |

### 11.2 Documentation requirement — DEV02R8

Every public API method: docstring + architecture doc link + example in `examples/`.

---

## 12. Testing Strategy

**Função:** Testes Core SDK — [Testing Strategy](../testing/TESTING_STRATEGY.md).

### 12.1 Required tests — DEV02R7

| Layer            | Minimum                  |
| ---------------- | ------------------------ |
| **domain/**      | Unit — 95% branch target |
| **services/**    | Unit + contract tests    |
| **application/** | Unit + integration       |
| **pipelines/**   | Integration + golden     |
| **adapters/**    | Integration with fakes   |
| **Public API**   | Acceptance smoke         |

### 12.2 Test location

```
tests/unit/core-sdk/
tests/integration/core-sdk/
tests/runtime/core-sdk/
packages/core-sdk/testing/    # fakes only
```

### 12.3 Test principles

- Domain tests — **no** DB, **no** network, **no** LLM
- Service tests — injected fakes via DI
- Pipeline tests — deterministic fixtures
- Every service → at least one contract test asserting interface compliance

---

## 13. Build Pipeline

**Função:** Build Core SDK artefactos.

### 13.1 Build outputs

| Output                    | Consumer                 |
| ------------------------- | ------------------------ |
| `pe-ai-studio-core` wheel | sdk/python               |
| Core native lib (future)  | sdk/csharp               |
| OpenAPI / proto spec      | sdk/typescript, external |
| SDK Manifest JSON         | CI, consumers            |

### 13.2 Build stages

```
[1] Lint + typecheck (core-sdk)
[2] Unit tests
[3] Integration tests
[4] Generate SDK Manifest
[5] Generate API Registry snapshot
[6] Build language SDK bindings
[7] SDK Report
```

### 13.3 SDK Manifest contents

- Version, git SHA
- Services registered
- Public API list
- Extension points
- CA doc traceability matrix
- Breaking changes vs previous manifest

---

## 14. Release Strategy

**Função:** Versionamento Core SDK.

### 14.1 Semantic versioning

| Artifact          | Policy                                   |
| ----------------- | ---------------------------------------- |
| **core-sdk**      | Independent semver — `MAJOR.MINOR.PATCH` |
| **Language SDKs** | Major tracks core-sdk major              |
| **Public API**    | Stable — breaking = major                |

### 14.2 API stability

| Tier             | Policy                                                      |
| ---------------- | ----------------------------------------------------------- |
| **Stable**       | Application, Runtime, Context, Memory, Knowledge, Reasoning |
| **Preview**      | Visualization, Plugin API                                   |
| **Experimental** | Extension points — documented                               |

### 14.3 Migration

- Deprecated API — 2 minor releases warning
- SDK Manifest diff in Release Report
- Codemods for Python SDK when feasible

---

## 15. Rules

### Official services

| Service                  | Contract               | CA / ENG                        |
| ------------------------ | ---------------------- | ------------------------------- |
| **ContextService**       | IContextService        | ENG-00, PAOS Context Manager    |
| **MemoryService**        | IMemoryService         | MA, PAOS Memory Manager         |
| **KnowledgeService**     | IKnowledgeService      | KGA, ENG-01                     |
| **ReasoningService**     | IReasoningService      | RA                              |
| **PlanningService**      | IPlanningService       | PAOS Planning Manager           |
| **WorkflowService**      | IWorkflowService       | OIE ENG-05                      |
| **RuntimeService**       | IRuntimeService        | PAOS                            |
| **AgentService**         | IAgentService          | MAOA                            |
| **CommunicationService** | ICommunicationService  | COMIE ENG-26                    |
| **ValidationService**    | IValidationService     | PAOS Validation Manager         |
| **VisualizationService** | IVisualizationService  | AVIE — requests only            |
| **ProjectService**       | IProjectService        | Project Brain                   |
| **SessionService**       | ISessionService        | PAOS Operating Session          |
| **ConfigurationService** | IConfiguration         | Bootstrap                       |
| **TelemetryService**     | (via telemetry module) | DEV02R9                         |
| **SecurityService**      | ISecurityService       | Auth ports                      |
| **ExtensionService**     | IExtension             | Extension Registry              |
| **PluginService**        | IPlugin                | Load/unload — no business logic |
| **DocumentService**      | IDocumentService       | Document metadata               |
| **AssetService**         | IAssetService          | DTIE assets                     |

### Mandatory contracts

`IContextService` · `IMemoryService` · `IKnowledgeService` · `IReasoningService` · `IPlanningService` · `IAgentService` · `IRuntimeService` · `IWorkflowService` · `IValidationService` · `ICommunicationService` · `IVisualizationService` · `ISessionService` · `IProjectService` · `ILogger` · `IEventBus` · `ICommandBus` · `IQueryBus` · `ICache` · `IConfiguration` · `IPlugin` · `IExtension` · `IRepository` · `IFactory` · `IRegistry`

### Official models

`Intent` · `Context` · `Memory` · `Knowledge` · `Evidence` · `Constraint` · `Hypothesis` · `Decision` · `Project` · `Session` · `Workflow` · `Agent` · `Task` · `Artifact` · `Validation` · `Visualization` · `Geometry` · `Material` · `Component` · `Document` · `Asset`

### Official commands

`CreateProject` · `OpenProject` · `CloseProject` · `StartSession` · `FinishSession` · `CreateWorkflow` · `ExecuteWorkflow` · `GenerateGeometry` · `GenerateGrasshopper` · `RunReasoning` · `RunPlanning` · `UpdateKnowledge` · `StoreMemory` · `RetrieveMemory` · `ValidateDecision` · `RegisterAgent` · `LoadPlugin` · `UnloadPlugin`

### Official queries

`GetProject` · `GetSession` · `GetKnowledge` · `SearchKnowledge` · `SearchMemory` · `GetReasoningTrace` · `GetWorkflow` · `GetArtifacts` · `GetAgents` · `GetRuntimeState` · `GetValidationReport`

### Official events — DEV02R5

`ApplicationStarted` · `ApplicationStopped` · `ProjectOpened` · `ProjectClosed` · `SessionStarted` · `SessionEnded` · `IntentReceived` · `ContextCreated` · `PlanningStarted` · `PlanningFinished` · `ReasoningStarted` · `ReasoningFinished` · `KnowledgeUpdated` · `MemoryUpdated` · `WorkflowStarted` · `WorkflowCompleted` · `AgentActivated` · `AgentCompleted` · `ValidationCompleted` · `ArtifactGenerated` · `PluginLoaded` · `PluginUnloaded` · `RuntimeReady` · `RuntimeStopped`

### Official pipelines

```
Intent Pipeline
    ↓
Context Pipeline
    ↓
Planning Pipeline
    ↓
Reasoning Pipeline
    ↓
Knowledge Pipeline
    ↓
Memory Pipeline
    ↓
Validation Pipeline
    ↓
Communication Pipeline
    ↓
Visualization Pipeline
    ↓
Persistence Pipeline
```

### Official registries

Service Registry · Command Registry · Query Registry · Agent Registry · Plugin Registry · Workflow Registry · Knowledge Registry · Memory Registry · Reasoning Registry · Event Registry · Factory Registry · Extension Registry

### Official factories

`ContextFactory` · `KnowledgeFactory` · `ReasoningFactory` · `PlanningFactory` · `WorkflowFactory` · `ProjectFactory` · `SessionFactory` · `ArtifactFactory` · `VisualizationFactory` · `GeometryFactory`

### Official builders

`ContextBuilder` · `IntentBuilder` · `KnowledgeBuilder` · `ReasoningBuilder` · `WorkflowBuilder` · `DecisionBuilder` · `ProjectBuilder` · `ArtifactBuilder`

### Official validators

`ContextValidator` · `ReasoningValidator` · `KnowledgeValidator` · `WorkflowValidator` · `GeometryValidator` · `DecisionValidator` · `ProjectValidator` · `SessionValidator`

---

## 16. Constraints

### Prohibitions — Core SDK never

| Prohibition                               | Reason                    |
| ----------------------------------------- | ------------------------- |
| Depend on **RhinoCommon**                 | Platform independence     |
| Depend on **Grasshopper SDK**             | Platform independence     |
| Possess **graphical UI**                  | Separation — apps own UI  |
| Execute **plugin-specific logic**         | DEV02R2                   |
| Know **UI details**                       | DEV02R3                   |
| Execute **rendering**                     | AVIE adapter outside core |
| Execute **OS-specific operations**        | Adapter pattern           |
| Hold **cognitive logic outside services** | DEV02R1                   |

---

## 17. Anti-Patterns

| Anti-pattern                          | Violation        | Correctivo            |
| ------------------------------------- | ---------------- | --------------------- |
| **Reasoning in Rhino plugin**         | DEV02R1, DEV02R2 | ReasoningService      |
| **Direct domain import from app**     | DEV02R3          | Public API + DTO      |
| **Service without interface**         | DEV02R4          | I*Service contract    |
| **Undocumented event**                | DEV02R5          | Event Registry        |
| **Silent operation**                  | DEV02R6          | Execution Trace       |
| **Untested service**                  | DEV02R7          | Unit + contract tests |
| **RhinoCommon in core-sdk**           | Prohibition      | Geometry adapter      |
| **Duplicate logic in sdk/csharp**     | DEV02R1          | Thin binding          |
| **Circular service deps**             | DEV02R10         | Extract interface     |
| **Feature not in SDK Manifest**       | DEV02R12         | Register on add       |
| **Rendering in VisualizationService** | Prohibition      | Request artifact only |
| **God service**                       | DEV01R2          | Split by CA domain    |

---

## 18. Future Evolution

| Horizon                         | Capability                   |
| ------------------------------- | ---------------------------- |
| **gRPC bridge**                 | C#/TS remote Core SDK        |
| **WASM core**                   | Browser-safe subset          |
| **Plugin sandbox**              | Isolated extension execution |
| **Auto SDK Manifest**           | Generated from AST           |
| **Multi-tenant RuntimeService** | Cloud                        |
| **Streaming Reasoning API**     | Async pipelines              |

**Frozen:** DEV02R1–12, layer stack, official services/contracts/models/commands/queries/events, pipeline order, SDK Graph schema, public API list §7.1.

---

## 19. Integration

### 19.1 Cognitive architecture

| Doc                                                                                                                      | core-sdk mapping                          |
| ------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------- |
| [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md) CA-01                                                | domain/cognitive, application             |
| [Knowledge Graph Architecture](../architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md) CA-02                                    | KnowledgeService                          |
| [Memory Architecture](../architecture/MEMORY_ARCHITECTURE.md) CA-03                                                      | MemoryService                             |
| [Memory Engine Implementation Architecture](../implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP-03       | `packages/memory/` implementation         |
| [Knowledge Engine Implementation Architecture](../implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP-04 | `packages/knowledge/` implementation      |
| [Reasoning Architecture](../architecture/REASONING_ARCHITECTURE.md) CA-04                                                | ReasoningService                          |
| [Multi-Agent Orchestration Architecture](../architecture/MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md) CA-05                | AgentService                              |
| [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) CA-06                                  | RuntimeService, SessionService, pipelines |

### 19.2 Development & engines

| Doc                                                                                                            | Integration                                                      |
| -------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| [Monorepo Architecture](MONOREPO_ARCHITECTURE.md) DEV-01                                                       | `packages/core-sdk/` parent                                      |
| [Core SDK Implementation Architecture](../implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md) IMP-01       | Executable package map · DI · lifecycle                          |
| [Runtime Implementation Architecture](../implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md) IMP-02         | Runtime host · bootstrap · health                                |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV-03                                                         | `packages/runtime/` hosts Core SDK                               |
| All ENG-XX                                                                                                     | Service or extension — [AI Stack Index](../ai/AI_STACK_INDEX.md) |
| [Rhino Intelligence Engine](../ai/RHINO_INTELLIGENCE_ENGINE.md)                                                | Adapter — **not** in core-sdk                                    |
| [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md)                                    | Adapter — **not** in core-sdk                                    |
| [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) DEV-13                   | PCM DTOs only — never native GH types — DEV13R2                  |
| [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md) DEV-14                               | Canonical events — DEV14R3                                       |
| [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) DEV-15 | Parametric Context Model — DEV15R7                               |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) DEV-17             | Parametric synthesis — DEV17R8                                   |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV-18                 | Parametric evaluation — DEV18R7                                  |
| [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) DEV-19                       | Parametric diagnosis — DEV19R7                                   |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md) DEV-20                               | `packages/core-sdk/intent-orchestration/` — DEV20R12             |
| [Planning Architecture](PLANNING_ARCHITECTURE.md) DEV-21                                                       | `packages/core-sdk/planning/` — DEV21R12                         |
| [Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md) DEV-23                                   | `packages/core-sdk/agent-coordination/` — DEV23R12               |
| [Tool Invocation Architecture](TOOL_INVOCATION_ARCHITECTURE.md) DEV-24                                         | `packages/core-sdk/tool-invocation/` — DEV24R12                  |
| [Multi-Agent Collaboration Architecture](MULTI_AGENT_COLLABORATION_ARCHITECTURE.md) DEV-25                     | `packages/core-sdk/multi-agent-collaboration/` — DEV25R12        |
| [Workflow Architecture](WORKFLOW_ARCHITECTURE.md) DEV-26                                                       | `packages/workflow/` — DEV26R12                                  |
| [Session Architecture](SESSION_ARCHITECTURE.md) DEV-27                                                         | `packages/runtime/session/` — DEV27R12                           |
| [Conversation Architecture](CONVERSATION_ARCHITECTURE.md) DEV-28                                               | `packages/core-sdk/conversation/` — DEV28R12                     |
| [Human Interaction Architecture](HUMAN_INTERACTION_ARCHITECTURE.md) DEV-29                                     | `packages/core-sdk/human-interaction/` — DEV29R12                |
| [Architecture Baseline & Governance](ARCHITECTURE_BASELINE_GOVERNANCE.md) DEV-30                               | Baseline authority — DEV30R11                                    |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) DEV-16                   | Parametric actuation — DEV16R8                                   |

### 19.3 Consumers

| Consumer           | Path                                                                  |
| ------------------ | --------------------------------------------------------------------- |
| Rhino Plugin       | `apps/rhino-plugin/` → `sdk/csharp`                                   |
| Grasshopper Plugin | `apps/grasshopper-plugin/` → `sdk/csharp`                             |
| CLI                | `apps/cli/` → `sdk/python` → Runtime                                  |
| Runtime Host       | `packages/runtime/` — [Runtime Architecture](RUNTIME_ARCHITECTURE.md) |
| SDK Python         | `sdk/python/`                                                         |
| SDK C#             | `sdk/csharp/`                                                         |
| SDK TypeScript     | `sdk/typescript/`                                                     |

### 19.4 Ownership matrix

| Topic                     | Owner                                                 |
| ------------------------- | ----------------------------------------------------- |
| **Core SDK architecture** | **DEV02 (this doc)**                                  |
| **Runtime host**          | [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV03 |
| **SDK Graph schema**      | **DEV02** (`SDK_*`)                                   |
| **SDK Manifest**          | **DEV02**                                             |
| **Monorepo layout**       | DEV01                                                 |
| **Cognitive behaviour**   | CA-01 → CA-06                                         |
| **Language bindings**     | DEV01 §7                                              |
| **Plugin apps**           | DEV01 §6 — thin only                                  |

---

## 20. Epilogue

O Core SDK é onde a arquitectura cognitiva **torna-se código** — não em plugins, não em interfaces gráficas, não em adaptadores de CAD — mas num núcleo **puro**, **independente**, **testável** e **partilhado** por toda a plataforma.

Rhino e Grasshopper são consumidores privilegiados — não proprietários da inteligência. O CLI, o desktop, a API REST e o cloud futuro executam **exactamente** os mesmos serviços, **exactamente** os mesmos pipelines, **exactamente** a mesma memória e raciocínio.

Cada command passa pelo Command Registry. Cada decisão deixa Execution Trace. Cada evento entra no Event Registry. Cada serviço honra o seu contrato. Cada linha de código aponta para CA-01 → CA-06.

> _"O Core SDK representa a materialização da inteligência do PE AI Studio. Toda decisão cognitiva, memória, conhecimento, raciocínio e orquestração existem primeiramente no Core SDK e somente depois são consumidos pelas aplicações."_

---

## Document History

| Version | Date       | Author                   | Changes                                         |
| ------- | ---------- | ------------------------ | ----------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Core SDK Architecture — DEV02-PEAI-2026 |

## Related Documents

| Document                                                                                                | Relationship                                      |
| ------------------------------------------------------------------------------------------------------- | ------------------------------------------------- |
| [Development Index](README.md)                                                                          | Navigation                                        |
| [Monorepo Architecture](MONOREPO_ARCHITECTURE.md)                                                       | Parent — repo layout                              |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                                         | Execution host — DEV03                            |
| [Rhino Command Engine Architecture](RHINO_COMMAND_ENGINE_ARCHITECTURE.md)                               | Action output — DEV06 (write via Runtime)         |
| [Rhino Context Synchronization Architecture](RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)             | Context bridge — DEV07 (read model for cognition) |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)                   | Parametric actuation — DEV16                      |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                               | Second native platform — DEV08                    |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md)                                         | GDM — parametric graph schema — DEV09             |
| [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)                     | PSG — cognitive parametric semantics — DEV10      |
| [Grasshopper Definition Lifecycle Architecture](GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md)       | Definition lifecycle — DEV11                      |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)                 | Graph execution — DEV12                           |
| [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md)                   | PCM DTOs — DEV13 — DEV13R2                        |
| [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md)                               | Event consumer — DEV14                            |
| [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) | Context consumer — DEV15                          |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)                   | Actuation output — DEV16                          |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md)             | Synthesis service — DEV17                         |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md)                 | Analysis service — DEV18                          |
| [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md)                       | Debug service — DEV19                             |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md)                               | Intent → Execution Plan — DEV20                   |
| [Planning Architecture](PLANNING_ARCHITECTURE.md)                                                       | Execution Plan → Execution Graph — DEV21          |
| [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md)                                           | Graph execution — DEV22 (Runtime)                 |
| [Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md)                                   | Agent assignment — DEV23                          |
| [Tool Invocation Architecture](TOOL_INVOCATION_ARCHITECTURE.md)                                         | Tool access — DEV24                               |
| [Multi-Agent Collaboration Architecture](MULTI_AGENT_COLLABORATION_ARCHITECTURE.md)                     | Agent collaboration — DEV25                       |
| [Workflow Architecture](WORKFLOW_ARCHITECTURE.md)                                                       | Process orchestration — DEV26                     |
| [Session Architecture](SESSION_ARCHITECTURE.md)                                                         | Session lifecycle — DEV27                         |
| [Conversation Architecture](CONVERSATION_ARCHITECTURE.md)                                               | Dialogue structure — DEV28                        |
| [Human Interaction Architecture](HUMAN_INTERACTION_ARCHITECTURE.md)                                     | Human I/O contracts — DEV29                       |
| [Architecture Baseline & Governance](ARCHITECTURE_BASELINE_GOVERNANCE.md)                               | Normative baseline — DEV30                        |
| [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md)                                     | Behaviour authority CA-01                         |
| [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md)                       | Runtime / session CA-06                           |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                                      | Test requirements                                 |
| [DEVELOPMENT.md](../../DEVELOPMENT.md)                                                                  | Developer setup                                   |

## Core SDK Pipeline

```
Application → Commands → Services → Domain
    → Knowledge → Memory → Reasoning → Planning → Workflow
    → Events → Persistence → Adapters → External Platforms
```
