# Core SDK Implementation Architecture

## IMP-01 — Autoridade sobre Implementação do Core SDK

| Field                      | Value                                                                                                                                                                                                                           |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**            | IMP01-PEAI-2026                                                                                                                                                                                                                 |
| **Version**                | 1.0                                                                                                                                                                                                                             |
| **Status**                 | **Active — Maximum Core SDK Implementation Authority**                                                                                                                                                                          |
| **Owner**                  | Platform Engineering · Chief Software Architect                                                                                                                                                                                 |
| **Co-owners**              | Core SDK Lead · Test Architect                                                                                                                                                                                                  |
| **Issued under**           | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #110                                                                                                                                                      |
| **Parent authority**       | [Core SDK Architecture](../development/CORE_SDK_ARCHITECTURE.md) DEV02 · [Engineering Governance Architecture](../engineering/ENGINEERING_GOVERNANCE_ARCHITECTURE.md) ENG01                                                     |
| **Architecture alignment** | [Package Architecture](../engineering/PACKAGE_ARCHITECTURE.md) ENG03 · [Testing Architecture](../engineering/TESTING_ARCHITECTURE.md) ENG07 · [Architecture Baseline](../development/ARCHITECTURE_BASELINE_GOVERNANCE.md) DEV30 |
| **Last Reviewed**          | 2026-07-23                                                                                                                                                                                                                      |
| **Horizon**                | Permanent — evolves via EDR + ADR + MEP sprint gates                                                                                                                                                                            |
| **Nature**                 | **Implementation layer** — executable Core SDK foundation — no product UI                                                                                                                                                       |

**Autoridade:** Este documento estabelece **oficialmente** a arquitetura de implementação do Core SDK do PE AI Studio.

O Core SDK constitui a **fundação executável** da plataforma e materializa a [Architecture Release 1.0](../../releases/v1.0/ARCHITECTURE_RELEASE.md) em componentes reutilizáveis, modulares e compatíveis com toda a Engineering Architecture.

**Nenhuma implementação poderá contornar o Core SDK.**

---

## Distinção inviolável

| Documento                                                                     | Pergunta                                  | Escopo                                         |
| ----------------------------------------------------------------------------- | ----------------------------------------- | ---------------------------------------------- |
| **Core SDK Implementation (este doc)**                                        | _Como materializar o Core SDK em código?_ | Packages · DI · lifecycle · plugin API — IMP01 |
| [Core SDK Architecture](../development/CORE_SDK_ARCHITECTURE.md)              | _O que é o Core SDK conceptualmente?_     | Services · contracts · CA mapping — DEV02      |
| [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md)              | _Como o repositório é organizado?_        | apps · packages · boundaries — DEV01           |
| [Package Architecture](../engineering/PACKAGE_ARCHITECTURE.md)                | _Quais packages existem no registry?_     | T0–T4 tiers · owners — ENG03                   |
| [Runtime Architecture](../development/RUNTIME_ARCHITECTURE.md)                | _Como o runtime hospeda o SDK?_           | Execution host · PAOS — DEV03                  |
| [Runtime Implementation Architecture](RUNTIME_IMPLEMENTATION_ARCHITECTURE.md) | _Como materializar o Runtime?_            | Host · bootstrap · health — IMP02              |
| CA-01 → CA-06                                                                 | _Como o sistema cognitivo opera?_         | Architecture — not code                        |

---

## Princípio Arquitetural Oficial

> _"O Core SDK Implementation Architecture materializa os contratos da Architecture Baseline em componentes concretos, testáveis e reutilizáveis — a única fundação executável sobre a qual toda a plataforma cognitiva é construída."_

---

## Official Implementation Graph

O **Core SDK Implementation Graph (IMP Graph)** — node type `IMP_*`:

```
Architecture Release 1.0 (AR01)
    ↓
Engineering Architecture (ENG01 → ENG12)
    ↓
Core SDK Architecture (DEV02) — specification
    ↓
Core SDK Implementation Architecture (IMP01)
    ↓
Package Map (shared · config · events · logging · types · core-sdk)
    ↓
Core Kernel · DI · Registries · Lifecycle
    ↓
Plugin API · Extension API
    ↓
Runtime Implementation (IMP02) · Applications · Language SDKs
```

---

## 1. Mission

Transformar os contratos definidos na [Architecture Baseline](../development/ARCHITECTURE_BASELINE_GOVERNANCE.md) em **componentes concretos, reutilizáveis e testáveis** — sem alterar contratos públicos congelados.

**Baseline actual (Sprint 2):** Precursor em `src/shared/` (DI · logging · domain primitives) · `src/atlas/project_brain/` (domain module) · **`packages/` not on disk yet** · migration to IMP01 package map planned MEP S4+.

---

## 2. Scope

| Domain                   | IMP01 authority                           |
| ------------------------ | ----------------------------------------- |
| **Core Packages**        | Official package map §8                   |
| **Interfaces**           | Public API surface · ports                |
| **Shared Types**         | IDs · branded types · value objects       |
| **Dependency Injection** | Container · registration · resolution     |
| **Configuration**        | Centralized config · env · feature flags  |
| **Logging**              | Structured logging · correlation          |
| **Events**               | Event Bus · domain events                 |
| **Errors**               | Normalized error hierarchy                |
| **Lifecycle**            | Bootstrap · init · shutdown               |
| **Plugin API**           | Plugin loading · isolation                |
| **Extension API**        | Extension points · registration           |
| **Utilities**            | Cross-cutting helpers (no business logic) |
| **Registries**           | Service · contract · plugin registries    |
| **Factories**            | Object creation · adapter wiring          |

---

## 3. Components

| Component                 | Responsibility                                | Sprint 2 status                                     |
| ------------------------- | --------------------------------------------- | --------------------------------------------------- |
| **Core Kernel**           | Orchestrates bootstrap · coordinates managers | Planned `packages/core-sdk/kernel/`                 |
| **Configuration Manager** | Load · validate · merge config sources        | Planned `packages/config/`                          |
| **Extension Manager**     | Register · discover extension points          | Planned `packages/extensions/`                      |
| **Plugin Manager**        | Load · validate · lifecycle plugins           | Planned `packages/plugins/`                         |
| **Event Bus**             | Publish · subscribe domain/integration events | Planned `packages/events/`                          |
| **Logger**                | Structured logging · correlation IDs          | `src/shared/infrastructure/logging/` (transitional) |
| **Dependency Container**  | Service registration · resolution             | `src/shared/di/container.py` (transitional)         |
| **Registry Manager**      | Unified registry for services · contracts     | Planned                                             |
| **Lifecycle Manager**     | State machine · graceful shutdown             | Planned                                             |
| **Type Registry**         | Shared types · schema validation              | Planned `packages/types/`                           |
| **Error Manager**         | Error mapping · HTTP/domain translation       | `src/shared/domain/errors/` (partial)               |
| **Feature Flags**         | Toggle features without redeploy              | Planned in config                                   |

Reference: [Package Architecture](../engineering/PACKAGE_ARCHITECTURE.md) T0 kernel tier.

---

## 4. Models

### 4.1 Kernel Model

| Field               | Definition                                                                    |
| ------------------- | ----------------------------------------------------------------------------- |
| **Kernel ID**       | `CORE-KERNEL-001`                                                             |
| **State**           | `Created` → `Initializing` → `Ready` → `Running` → `ShuttingDown` → `Stopped` |
| **Managers**        | Config · DI · Event · Plugin · Extension · Lifecycle                          |
| **Bootstrap entry** | `CoreKernel.bootstrap(config)`                                                |

### 4.2 Configuration Model

| Field          | Definition                                            |
| -------------- | ----------------------------------------------------- |
| **Sources**    | defaults · `config.yaml` · env vars · secrets (ENG09) |
| **Precedence** | env > file > defaults — ENG12R5                       |
| **Schema**     | Pydantic models per module                            |
| **Profiles**   | `dev` · `test` · `ci` · `prod`                        |

### 4.3 Plugin Model

| Field           | Definition                                    |
| --------------- | --------------------------------------------- |
| **Plugin ID**   | `PLG-{platform}-{name}`                       |
| **Manifest**    | `plugin.yaml` — version · entry · permissions |
| **API surface** | Public Plugin API only — IMP01R4              |
| **Isolation**   | No direct domain imports — DEV02R2            |

### 4.4 Extension Model

| Field               | Definition                                 |
| ------------------- | ------------------------------------------ |
| **Extension ID**    | `EXT-{point}-{name}`                       |
| **Extension point** | Registered hook in Extension Registry      |
| **Discovery**       | Runtime registration via Extension Manager |
| **Contract**        | Interface + version semver                 |

### 4.5 Registry Model

| Registry               | Contents                     | Owner             |
| ---------------------- | ---------------------------- | ----------------- |
| **Service Registry**   | Runtime service instances    | Kernel            |
| **Contract Registry**  | I*Service interfaces         | DEV02 §6          |
| **Plugin Registry**    | Loaded plugins               | Plugin Manager    |
| **Extension Registry** | Extension points + handlers  | Extension Manager |
| **Type Registry**      | Shared schemas · branded IDs | Type Registry     |

### 4.6 Lifecycle Model

| Phase                     | Actions                                  | Gate               |
| ------------------------- | ---------------------------------------- | ------------------ |
| **Bootstrap**             | Load config · init logging               | Config valid       |
| **Registration**          | Register services · plugins · extensions | DI complete        |
| **Discovery**             | Scan extension points · plugin manifests | Schema valid       |
| **Dependency Resolution** | Topological sort · wire adapters         | Acyclic — IMP01R10 |
| **Ready**                 | Accept traffic · emit `KernelReady`      | Health check       |
| **Shutdown**              | Drain · flush · dispose                  | Timeout bounded    |

---

## 5. Pipelines

### 5.1 Bootstrap pipeline

```
Load Configuration (Configuration Manager)
    ↓
Initialize Logger
    ↓
Build Dependency Container
    ↓
Register Core Services (Registry Manager)
    ↓
Load Plugins (Plugin Manager)
    ↓
Register Extensions (Extension Manager)
    ↓
Resolve Dependencies (topological)
    ↓
Lifecycle → Ready
    ↓
Emit KernelReady event
```

### 5.2 Initialization pipeline

| Step | Component             | Output                      |
| ---- | --------------------- | --------------------------- |
| 1    | Configuration Manager | Validated `AppConfig`       |
| 2    | Logger                | Configured root logger      |
| 3    | Dependency Container  | Empty container + factories |
| 4    | Registry Manager      | Service + contract maps     |
| 5    | Event Bus             | Subscriptions wired         |

### 5.3 Registration pipeline

| Entity        | Registry           | Validation                   |
| ------------- | ------------------ | ---------------------------- |
| **Service**   | Service Registry   | Contract exists — DEV02R4    |
| **Plugin**    | Plugin Registry    | Manifest + signature — ENG09 |
| **Extension** | Extension Registry | Point exists + version match |
| **Type**      | Type Registry      | Schema valid                 |

### 5.4 Discovery pipeline

| Source                       | Target            | Mechanism                        |
| ---------------------------- | ----------------- | -------------------------------- |
| `plugin.yaml` manifests      | Plugin Manager    | Filesystem scan · entry point    |
| Extension point declarations | Extension Manager | Registry lookup                  |
| Service modules              | DI Container      | Explicit registration (no magic) |

### 5.5 Dependency resolution pipeline

```
Collect registrations
    ↓
Build dependency graph
    ↓
Detect cycles (fail — IMP01R10)
    ↓
Topological sort
    ↓
Instantiate in order
    ↓
Wire Event Bus subscriptions
```

Reference: [Dependency Architecture](../engineering/DEPENDENCY_ARCHITECTURE.md) · import-linter contracts.

### 5.6 Plugin loading pipeline

```
Validate manifest (plugin.yaml)
    ↓
Check permissions · signature (ENG09)
    ↓
Load entry module
    ↓
Register Plugin API bindings
    ↓
Invoke plugin.on_load()
    ↓
Subscribe to lifecycle events
```

### 5.7 Lifecycle pipeline

| Transition                 | Trigger                         | Actions           |
| -------------------------- | ------------------------------- | ----------------- |
| **Ready → Running**        | First request or explicit start | Enable handlers   |
| **Running → ShuttingDown** | SIGTERM · API shutdown          | Stop accepting    |
| **ShuttingDown → Stopped** | Drain complete                  | Dispose resources |

### 5.8 Shutdown pipeline

```
Emit KernelShuttingDown
    ↓
Unload plugins (reverse order)
    ↓
Flush event queue
    ↓
Close persistence connections
    ↓
Dispose DI container
    ↓
Emit KernelStopped
```

---

## 6. Public APIs

| API                   | Consumers                         | Contract location               |
| --------------------- | --------------------------------- | ------------------------------- |
| **Kernel API**        | Runtime · apps                    | `packages/core-sdk/kernel/api/` |
| **Plugin API**        | Rhino · Grasshopper · third-party | `packages/plugins/api/`         |
| **Extension API**     | Internal modules · agents         | `packages/extensions/api/`      |
| **Registry API**      | Platform tooling · diagnostics    | `packages/core-sdk/registry/`   |
| **Lifecycle API**     | Runtime host · orchestrator       | `packages/core-sdk/lifecycle/`  |
| **Configuration API** | All packages                      | `packages/config/api/`          |
| **Logging API**       | All packages                      | `packages/logging/api/`         |

**Rule IMP01R1:** Applications **must** consume these APIs — never internal modules.

Reference: [Public Contract Registry](../../releases/v1.0/PUBLIC_CONTRACT_REGISTRY.md) · DEV02 §7.

---

## 7. Package Map

Official Core SDK implementation packages — [Package Architecture](../engineering/PACKAGE_ARCHITECTURE.md) T0–T1:

```
packages/
├── shared/           # Domain primitives — entity · VO · errors · IDs (T0)
├── types/            # Shared schemas · branded types · validation (T0)
├── config/           # Configuration Manager · profiles · feature flags (T0)
├── events/           # Event Bus · event base · subscriptions (T0)
├── logging/          # Logger · formatters · correlation (T0)
├── core-sdk/         # Cognitive kernel · services · domain modules (T1)
├── plugins/          # Plugin Manager · Plugin API · manifests (T0)
└── extensions/       # Extension Manager · extension points (T0)
```

### 7.1 Dependency tiers

| Tier    | Packages                                                          | Rule                  |
| ------- | ----------------------------------------------------------------- | --------------------- |
| **T0**  | shared · types · config · events · logging · plugins · extensions | No upward deps        |
| **T1**  | core-sdk                                                          | Depends on T0 only    |
| **T2+** | memory · knowledge · workflow (inside core-sdk sub-modules)       | Via DEV02 service map |

### 7.2 Transitional mapping (Sprint 2)

| Target package       | Current location                        | Migration                |
| -------------------- | --------------------------------------- | ------------------------ |
| `packages/shared/`   | `src/shared/domain/` · `src/shared/di/` | ADR + incremental PR     |
| `packages/logging/`  | `src/shared/infrastructure/logging/`    | Extract module           |
| `packages/core-sdk/` | `src/atlas/project_brain/` (partial)    | Domain → service pattern |
| `packages/config/`   | env + pyproject defaults                | New package S4           |
| `packages/events/`   | `src/shared/domain/events/`             | Event Bus wrapper S4     |

**Rule IMP01R2:** New cognitive code lands in `packages/core-sdk/` — not `src/` (except transitional ADR).

---

## 8. Core Packages — Detail

### 8.1 `packages/shared/`

| Module                     | Contents                                |
| -------------------------- | --------------------------------------- |
| `domain/entity.py`         | Entity base                             |
| `domain/value_object.py`   | Value object base                       |
| `domain/aggregate_root.py` | Aggregate root                          |
| `domain/types/`            | Branded IDs · `ProjectId` · `SessionId` |
| `domain/errors/`           | Domain error hierarchy                  |

**Current:** `src/shared/domain/` · `src/shared/di/container.py`

### 8.2 `packages/config/`

| Module             | Contents               |
| ------------------ | ---------------------- |
| `manager.py`       | Configuration Manager  |
| `profiles/`        | dev · test · ci · prod |
| `feature_flags.py` | Feature flag service   |

### 8.3 `packages/events/`

| Module        | Contents                        |
| ------------- | ------------------------------- |
| `bus.py`      | Event Bus implementation        |
| `base.py`     | Domain event base (from shared) |
| `registry.py` | Event type registry — DEV02R5   |

### 8.4 `packages/logging/`

| Module           | Contents                                  |
| ---------------- | ----------------------------------------- |
| `config.py`      | `configure_logging()` · `get_logger()`    |
| `correlation.py` | Trace/request ID injection — ENG10 target |

**Current:** `src/shared/infrastructure/logging/config.py` — text format · OTel target S6.

### 8.5 `packages/types/`

| Module        | Contents                |
| ------------- | ----------------------- |
| `branded.py`  | Branded type helpers    |
| `schemas/`    | Pydantic shared schemas |
| `registry.py` | Type Registry           |

### 8.6 `packages/core-sdk/`

Internal structure per [Core SDK Architecture](../development/CORE_SDK_ARCHITECTURE.md) §5:

```
packages/core-sdk/
├── kernel/           # Core Kernel · bootstrap
├── application/      # Commands · queries · DTOs
├── domain/           # Entities · VOs · domain services
├── infrastructure/   # Adapters · persistence
├── services/         # Cognitive services (Memory · Reasoning · …)
└── public/           # Public API exports
```

### 8.7 `packages/plugins/` · `packages/extensions/`

| Package        | API           | Manager                     |
| -------------- | ------------- | --------------------------- |
| **plugins**    | Plugin API    | Plugin Manager — IMP01R4    |
| **extensions** | Extension API | Extension Manager — IMP01R5 |

---

## 9. Dependency Injection

### 9.1 Container contract

```python
# packages/shared/di/container.py (canonical)
class Container:
    def register(self, interface: type[T], implementation: T) -> None: ...
    def resolve(self, interface: type[T]) -> T: ...
    def clear(self) -> None: ...  # tests only
```

**Rule IMP01R3:** No service instantiation outside Container registration (except factories registered in Container).

### 9.2 Registration order

| Order | Registration                          |
| ----- | ------------------------------------- |
| 1     | Configuration · Logger                |
| 2     | Event Bus                             |
| 3     | Infrastructure adapters (persistence) |
| 4     | Domain services                       |
| 5     | Application use cases                 |
| 6     | Plugins · extensions                  |

### 9.3 Test isolation

| Policy             | Value                                         |
| ------------------ | --------------------------------------------- |
| **Test container** | Fresh `Container()` per test module           |
| **Fakes**          | Register in test setup — not production paths |
| **No globals**     | Singleton services resolved via Container     |

Reference: Project Brain DI wiring — `configure_container` pattern in atlas module.

---

## 10. Configuration · Logging · Events · Errors

### 10.1 Configuration

| Source          | Example                               |
| --------------- | ------------------------------------- |
| **Defaults**    | `packages/config/defaults.yaml`       |
| **Environment** | `PE_AI_LOG_LEVEL` · `DATABASE_URL`    |
| **Secrets**     | Vault / env — never committed — ENG09 |

### 10.2 Logging

| Policy          | Value                                   |
| --------------- | --------------------------------------- |
| **Namespace**   | `pe_ai_studio.{module}`                 |
| **Format**      | Structured JSON target — ENG10          |
| **Correlation** | Request ID · trace ID on every log line |
| **Levels**      | DEBUG dev · INFO prod default           |

### 10.3 Events

| Type                   | Bus                     | Registry                 |
| ---------------------- | ----------------------- | ------------------------ |
| **Domain events**      | In-process Event Bus    | Event Registry — DEV02R5 |
| **Integration events** | Outbox pattern (target) | ADR-0029                 |

**Rule IMP01R6:** No direct handler coupling — publish via Event Bus only.

### 10.4 Errors

| Layer              | Type                    | Mapping                   |
| ------------------ | ----------------------- | ------------------------- |
| **Domain**         | `DomainError` hierarchy | Business rule violations  |
| **Application**    | `ApplicationError`      | Use case failures         |
| **Infrastructure** | Wrapped exceptions      | Never leak to API         |
| **API**            | HTTP status + error DTO | Consistent error envelope |

**Rule IMP01R8:** All errors normalized through Error Manager before API boundary.

---

## 11. Lifecycle · Plugin · Extension APIs

### 11.1 Lifecycle states

```
Created → Initializing → Ready → Running → ShuttingDown → Stopped
                              ↑         │
                              └─────────┘ (restart — explicit only)
```

**Rule IMP01R9:** State transitions enforced by Lifecycle Manager — no ad-hoc flags.

### 11.2 Plugin API surface

| Method               | Purpose                  |
| -------------------- | ------------------------ |
| `on_load(kernel)`    | Register plugin services |
| `on_unload()`        | Cleanup                  |
| `get_capabilities()` | Declare plugin features  |
| `execute(command)`   | Plugin command dispatch  |

**Constraints:** DEV02R2 · DEV02R3 — public API only · no cognitive logic in plugins.

### 11.3 Extension API surface

| Method                              | Purpose                   |
| ----------------------------------- | ------------------------- |
| `register(point, handler, version)` | Attach to extension point |
| `unregister(point, handler)`        | Detach                    |
| `discover(point)`                   | List handlers for point   |

---

## 12. Test Strategy

Aligned with [Testing Architecture](../engineering/TESTING_ARCHITECTURE.md) ENG07:

| Test type       | Scope                                   | Location                      | Gate                   |
| --------------- | --------------------------------------- | ----------------------------- | ---------------------- |
| **Unit**        | Container · config · event bus · kernel | `tests/unit/core-sdk/`        | PR blocking            |
| **Integration** | Bootstrap · plugin load · persistence   | `tests/integration/core-sdk/` | PR blocking            |
| **Contract**    | Public API · I*Service interfaces       | `tests/contract/core-sdk/`    | PR blocking — IMP01R11 |
| **Performance** | Bootstrap time · event throughput       | `tests/performance/core-sdk/` | QG-09 advisory         |
| **Regression**  | Snapshot · golden bootstrap             | `tests/regression/core-sdk/`  | Nightly                |

### 12.1 Coverage targets

| Package                                        | Unit coverage target        | Activation |
| ---------------------------------------------- | --------------------------- | ---------- |
| **shared · types · config · events · logging** | ≥ 90%                       | S4         |
| **core-sdk kernel**                            | ≥ 85%                       | S5         |
| **core-sdk services**                          | ≥ 80% per service — DEV02R7 | S6+        |

### 12.2 Sprint 2 baseline

| Area                       | Status                                           |
| -------------------------- | ------------------------------------------------ |
| `tests/unit/`              | DI container · domain primitives · Project Brain |
| `tests/integration/`       | Project Brain persistence · API                  |
| `tests/contract/core-sdk/` | Not yet                                          |
| `tests/performance/`       | Not yet — ENG11                                  |

Reference: [Testing Strategy](../testing/TESTING_STRATEGY.md) · `make ci` — 173 tests.

---

## 13. Integration with Engineering Stack

| Layer     | Integration                               |
| --------- | ----------------------------------------- |
| **ENG03** | Package registry · T0/T1 tiers            |
| **ENG05** | Dependency graph · import-linter          |
| **ENG06** | Quality gates on core-sdk PRs             |
| **ENG07** | Test layout · contract tests              |
| **ENG09** | Plugin signature · secrets in config      |
| **ENG10** | Logging · tracing · correlation           |
| **ENG11** | Kernel bootstrap perf budget              |
| **ENG12** | TPL-PKG-001 scaffolds core-sdk modules    |
| **DEV02** | Service · contract · event specifications |
| **DEV03** | Runtime hosts Kernel bootstrap            |
| **DEV30** | Public contract preservation              |

---

## 14. Rules

| Rule         | Statement                                                                                                                               |
| ------------ | --------------------------------------------------------------------------------------------------------------------------------------- |
| **IMP01R1**  | Nenhuma implementação contorna o Core SDK — apps consomem apenas Public APIs.                                                           |
| **IMP01R2**  | Todo código cognitivo reside em `packages/core-sdk/` — zero lógica cognitiva em apps ou plugins.                                        |
| **IMP01R3**  | Todo serviço registado no Dependency Container antes de uso — zero `new` ad-hoc em production paths.                                    |
| **IMP01R4**  | Plugins carregados exclusivamente via Plugin Manager — manifest + lifecycle obrigatórios.                                               |
| **IMP01R5**  | Extensões registadas exclusivamente via Extension Manager — zero acoplamento directo.                                                   |
| **IMP01R6**  | Eventos publicados apenas via Event Bus — handlers desacoplados.                                                                        |
| **IMP01R7**  | Configuração centralizada via Configuration Manager — zero hardcoded env reads em módulos.                                              |
| **IMP01R8**  | Erros normalizados via Error Manager antes de qualquer boundary API.                                                                    |
| **IMP01R9**  | Transições de lifecycle via Lifecycle Manager — estados explícitos.                                                                     |
| **IMP01R10** | Package map acíclico — import-linter + dependency graph em CI.                                                                          |
| **IMP01R11** | Toda API pública possui contract tests antes de merge to main.                                                                          |
| **IMP01R12** | Core SDK Implementation Architecture permanece compatível com AR01 · DEV01–30 · ENG01–12 — zero breaking changes em contratos públicos. |

**Status:** Frozen — implementation changes to public APIs require EDR + IMP01 amendment.

---

## 15. Compatibility Declaration

| Scope               | Reference                | Relationship                             |
| ------------------- | ------------------------ | ---------------------------------------- |
| **CA-01 → CA-06**   | Cognitive architecture   | IMP01 materializes via DEV02 services    |
| **DEV-01 → DEV-30** | Development architecture | IMP01 implements DEV02 · DEV03 host      |
| **AR01**            | Architecture Release 1.0 | No frozen contract changes               |
| **ENG01 → ENG12**   | Engineering stack        | Build · test · DX · security gates apply |
| **DEV30R12**        | Baseline compatibility   | Public API stability                     |
| **DEV02R1–12**      | Core SDK rules           | Specification — IMP01 enforces in code   |

**Compatible with CA-01 → CA-06 · DEV-01 → DEV-30 · AR01 · ENG01 → ENG12. No breaking changes.**

---

## 16. Integration

| Document                                                                                                                          | Integration                              |
| --------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------- |
| [Core SDK Architecture](../development/CORE_SDK_ARCHITECTURE.md)                                                                  | Specification authority — DEV02          |
| [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md)                                                                  | Repository layout — DEV01                |
| [Runtime Architecture](../development/RUNTIME_ARCHITECTURE.md)                                                                    | Kernel host — DEV03                      |
| [Package Architecture](../engineering/PACKAGE_ARCHITECTURE.md)                                                                    | Package registry — ENG03                 |
| [Dependency Architecture](../engineering/DEPENDENCY_ARCHITECTURE.md)                                                              | Graph validation — ENG05                 |
| [Testing Architecture](../engineering/TESTING_ARCHITECTURE.md)                                                                    | Test matrix — ENG07                      |
| [Quality Assurance Architecture](../engineering/QUALITY_ASSURANCE_ARCHITECTURE.md)                                                | Gates — ENG06                            |
| [Security Architecture](../engineering/SECURITY_ARCHITECTURE.md)                                                                  | Plugin sandbox — ENG09                   |
| [Observability Architecture](../engineering/OBSERVABILITY_ARCHITECTURE.md)                                                        | Logging · tracing — ENG10                |
| [Performance Engineering Architecture](../engineering/PERFORMANCE_ENGINEERING_ARCHITECTURE.md)                                    | Bootstrap budget — ENG11                 |
| [Developer Experience Architecture](../engineering/DEVELOPER_EXPERIENCE_ARCHITECTURE.md)                                          | Scaffolding — ENG12                      |
| [Runtime Implementation Architecture](RUNTIME_IMPLEMENTATION_ARCHITECTURE.md)                                                     | Kernel host · bootstrap — IMP02          |
| [Memory Engine Implementation Architecture](MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                                         | MemoryService backend — IMP03            |
| [Knowledge Engine Implementation Architecture](KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                                   | KnowledgeService backend — IMP04         |
| [Intent Engine Implementation Architecture](INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                                         | Intent API backend — IMP05               |
| [Workflow Engine Implementation Architecture](WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                                     | WorkflowService backend — IMP06          |
| [Planning Engine Implementation Architecture](PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                                     | PlanningService backend — IMP07          |
| [Task Execution Engine Implementation Architecture](TASK_EXECUTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                         | TaskExecutionService backend — IMP08     |
| [Agent Coordination Engine Implementation Architecture](AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                 | AgentCoordinationService backend — IMP09 |
| [Tool Invocation Engine Implementation Architecture](../implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)     | ToolInvocationService backend — IMP10    |
| [Session Engine Implementation Architecture](../implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                     | SessionService backend — IMP11           |
| [Conversation Engine Implementation Architecture](../implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)           | ConversationService backend — IMP12      |
| [Human Interaction Engine Implementation Architecture](../implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | InteractionService backend — IMP13       |
| [Briefing Intelligence Architecture](../architecture/BRIEFING_INTELLIGENCE_ARCHITECTURE.md)                                       | Briefing comprehension upstream — DOC01  |
| [Architecture Baseline](../development/ARCHITECTURE_BASELINE_GOVERNANCE.md)                                                       | Contracts — DEV30                        |
| [Public Contract Registry](../../releases/v1.0/PUBLIC_CONTRACT_REGISTRY.md)                                                       | Frozen APIs                              |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                               | #110                                     |

### Ownership matrix

| Topic                                    | Owner                                   |
| ---------------------------------------- | --------------------------------------- |
| **Core SDK Implementation Architecture** | **IMP01 (this doc)**                    |
| **Package map (T0/T1)**                  | Platform Engineering · Core SDK Lead    |
| **Dependency Container**                 | Platform Engineering                    |
| **Plugin · Extension Managers**          | Platform Engineering · Security (ENG09) |
| **Contract tests**                       | Test Architect · Core SDK Lead          |
| **Migration src/ → packages/**           | Platform Engineering · ADR owner        |
| **Kernel bootstrap perf**                | Performance Lead · SRE                  |

---

## 17. Epilogue

O Core SDK não é apenas uma pasta — é a **fundação executável** que transforma arquitectura em software testável.

Com IMP01, o PE AI Studio possui package map oficial, pipelines de bootstrap e lifecycle, DI discipline, Plugin/Extension APIs, test strategy completa e regras de implementação que garantem que **nenhuma implementação contorna o Core SDK**.

> _"O Core SDK Implementation Architecture materializa os contratos da Architecture Baseline em componentes concretos, testáveis e reutilizáveis — a única fundação executável sobre a qual toda a plataforma cognitiva é construída."_

---

## Document History

| Version | Date       | Author                                          | Changes                                                        |
| ------- | ---------- | ----------------------------------------------- | -------------------------------------------------------------- |
| 1.0     | 2026-07-23 | Platform Engineering · Chief Software Architect | Initial Core SDK Implementation Architecture — IMP01-PEAI-2026 |

**Retention:** Permanent — implementation governance record.  
**Distribution:** All engineering; Core SDK Lead · Platform Engineering · audit on request.
