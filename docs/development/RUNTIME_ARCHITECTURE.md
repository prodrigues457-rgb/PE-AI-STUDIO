# Runtime Architecture

## Runtime — Ambiente de Execução PE AI Studio

| Field                     | Value                                                                                                             |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| **Document ID**           | DEV03-PEAI-2026                                                                                                   |
| **Version**               | 1.0                                                                                                               |
| **Status**                | **Active — Maximum Runtime Authority**                                                                            |
| **Owner**                 | Chief Software Architect · Chief Product Architect                                                                |
| **Co-owners**             | CTO · Chief AI Architect                                                                                          |
| **Issued under**          | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                               |
| **Parent authority**      | [Monorepo Architecture](MONOREPO_ARCHITECTURE.md) DEV01 · [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV02 |
| **Operational companion** | [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) CA-06 — PAOS                    |
| **Last Reviewed**         | 2026-07-23                                                                                                        |
| **Horizon**               | Permanent — evolves via ADR + versioned amendment only                                                            |
| **Nature**                | **Runtime execution environment** — not cognitive intelligence, not infrastructure deploy                         |

**Autoridade:** Este documento define **oficialmente o Runtime** do PE AI Studio — o ambiente de execução responsável por **inicializar**, **conectar**, **coordenar**, **monitorar** e **encerrar** todos os componentes do [Core SDK](CORE_SDK_ARCHITECTURE.md).

**Distinção inviolável:**

| Documento                                                                                                   | Pergunta                                                | Escopo                                                  |
| ----------------------------------------------------------------------------------------------------------- | ------------------------------------------------------- | ------------------------------------------------------- |
| **Runtime Architecture (este doc)**                                                                         | _Como hospedar e executar o Core SDK operacionalmente?_ | `packages/runtime/`, host, lifecycle, plugins, sessions |
| [Runtime Implementation Architecture](../implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md)             | _Como materializar o Runtime em código?_                | Host · bootstrap · health · recovery — IMP02            |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)                                                           | _Onde vive a inteligência cognitiva?_                   | Services · contracts — DEV02                            |
| [Core SDK Implementation Architecture](../implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md)           | _Como materializar o Core SDK?_                         | Packages · DI · lifecycle — IMP01                       |
| [Memory Engine Implementation Architecture](../implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | _Como materializar o Memory Engine?_                    | Store · index · providers — IMP03                       |
| [Monorepo Architecture](MONOREPO_ARCHITECTURE.md)                                                           | _Como o repositório é organizado?_                      | apps · packages — DEV01                                 |
| [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md)                           | _Como a plataforma cognitiva opera conceptualmente?_    | Managers, estados, governança — PAOS                    |
| [AI Platform Architecture](../AI_PLATFORM_ARCHITECTURE.md)                                                  | _Como implementar gateway/infra técnica?_               | Deploy, rede, cloud                                     |

**Regras de isolamento:**

- Runtime **NÃO** implementa inteligência cognitiva — DEV03R1
- Toda inteligência permanece no **Core SDK** — DEV03R2
- Runtime **organiza a execução** — implementação operacional do PAOS — DEV03R12
- Nenhuma aplicação acede serviços internos directamente — DEV03R11

---

## Princípio Fundamental

O Runtime **não implementa inteligência cognitiva**.

Toda inteligência permanece no **Core SDK**.  
O Runtime **apenas organiza sua execução**.

É a **implementação operacional** do [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) (CA-06).

---

## Princípio Arquitetural Oficial

> _"O Runtime do PE AI Studio não toma decisões. Ele cria o ambiente operacional onde a inteligência cognitiva pode executar de forma segura, observável, extensível e consistente."_

---

## Official Artifacts

| Artefacto              | Definição                                                     |
| ---------------------- | ------------------------------------------------------------- |
| **Runtime Manifest**   | Manifesto — versão, componentes, serviços registados, plugins |
| **Runtime Snapshot**   | Estado runtime num instante — sessões, health, config         |
| **Runtime Report**     | Relatório execução — uptime, pipelines, métricas              |
| **Runtime Audit**      | Auditoria — compliance DEV03R, lifecycle trace                |
| **Execution Timeline** | Linha temporal — boot → shutdown, eventos ordenados           |
| **Lifecycle Report**   | Relatório ciclo de vida — transições de estado                |
| **Health Report**      | Saúde componentes — checks, heartbeat                         |
| **Diagnostics Report** | Diagnóstico erros — DEV03R7                                   |
| **Plugin Registry**    | Plugins carregados — versão, estado, dependências             |
| **Extension Registry** | Extensões activas — extension points                          |

---

## Official Runtime Graph

O **Runtime Graph (RTG Graph)** conecta aplicação a plataformas — node type `RTG_*`:

```
Application
    ↓
Runtime Host
    ↓
Service Container
    ↓
Core SDK
    ↓
Pipelines
    ↓
Events
    ↓
Plugins
    ↓
External Platforms
```

**Regra:** toda inicialização **requer** trace rastreável — DEV03R10.

---

## Official Consumer Stack

Qualquer aplicação inicia **exactamente o mesmo Runtime**:

```
Rhino Plugin      → Runtime → Core SDK
Grasshopper Plugin → Runtime → Core SDK
Desktop App       → Runtime → Core SDK
CLI               → Runtime → Core SDK
Cloud Runtime     → Runtime → Core SDK
Future Web/Mobile → Runtime → Core SDK
```

---

## 1. Mission

Transformar os serviços do **Core SDK** numa **plataforma operacional executável**.

**Responsabilidades:**

1. **Ciclo de vida** — boot → dispose
2. **Inicialização** — config, DI, serviços
3. **Execução** — pipelines, dispatchers, scheduler
4. **Comunicação** — event bus, command/query dispatch
5. **Eventos** — Event Dispatcher central — DEV03R6
6. **Plugins** — discovery, load, monitor — DEV03R4
7. **Sessões** — Operating Session — DEV03R5
8. **Observabilidade** — health, metrics, tracing — DEV03R8
9. **Desligamento** — graceful shutdown — DEV03R9

---

## 2. Vision

**Visão:** Rhino, Grasshopper, Desktop, CLI e Cloud hospedam **exactamente a mesma inteligência** — porque todos hospedam **exactamente o mesmo Runtime**, que por sua vez hospeda **exactamente o mesmo Core SDK**.

| Dimensão                    | Estado alvo                              |
| --------------------------- | ---------------------------------------- |
| **Consistency**             | Same Runtime binary / library everywhere |
| **Isolation**               | Apps never bypass Runtime — DEV03R11     |
| **Observability**           | Every state visible — DEV03R8            |
| **Recoverability**          | Session restore, pipeline resume         |
| **Extensibility**           | Plugin + extension loaders               |
| **PAOS alignment**          | Operational twin of CA-06 — DEV03R12     |
| **No cognition in Runtime** | DEV03R1 enforced                         |

---

## 3. Development Principles

### 3.1 Runtime qualities (DEV03P1–12)

| ID           | Princípio                                                                |
| ------------ | ------------------------------------------------------------------------ |
| **DEV03P1**  | **Platform independent** — host runs anywhere Core SDK runs              |
| **DEV03P2**  | **Plugin driven** — extensions via Plugin Loader                         |
| **DEV03P3**  | **Dependency injection** — all services resolved via container — DEV03R3 |
| **DEV03P4**  | **Event driven** — Event Dispatcher hub — DEV03R6                        |
| **DEV03P5**  | **Observable** — health, metrics, tracing — DEV03R8                      |
| **DEV03P6**  | **Async first** — non-blocking lifecycle and I/O                         |
| **DEV03P7**  | **Thread safe** — concurrent sessions supported                          |
| **DEV03P8**  | **Fault tolerant** — recovery paths documented                           |
| **DEV03P9**  | **Recoverable** — session snapshot + pipeline resume                     |
| **DEV03P10** | **Extensible** — extension + plugin registries                           |
| **DEV03P11** | **Hot reload ready** — plugin reload without full restart (target)       |
| **DEV03P12** | **Auditable** — Execution Timeline + Runtime Audit                       |

### 3.2 Inviolable rules (DEV03R1–12)

| ID           | Regra                                                                           |
| ------------ | ------------------------------------------------------------------------------- |
| **DEV03R1**  | **O Runtime nunca implementa lógica cognitiva**                                 |
| **DEV03R2**  | **Toda inteligência pertence ao Core SDK**                                      |
| **DEV03R3**  | **Todo serviço é resolvido por Dependency Injection**                           |
| **DEV03R4**  | **Todo plugin é carregado pelo Runtime**                                        |
| **DEV03R5**  | **Toda sessão é administrada pelo Runtime**                                     |
| **DEV03R6**  | **Todo evento passa pelo Event Dispatcher**                                     |
| **DEV03R7**  | **Todo erro gera Diagnostics Report**                                           |
| **DEV03R8**  | **Todo estado é observável**                                                    |
| **DEV03R9**  | **Todo componente suporta desligamento gracioso**                               |
| **DEV03R10** | **Toda inicialização é rastreável**                                             |
| **DEV03R11** | **Nenhuma aplicação acede serviços internos directamente**                      |
| **DEV03R12** | **O Runtime implementa operacionalmente o PAOS sem duplicar responsabilidades** |

---

## 4. Repository Architecture

**Função:** Localização do Runtime no monorepo — [Monorepo Architecture](MONOREPO_ARCHITECTURE.md).

### 4.1 Package location

```
packages/runtime/
```

**Separate from** `packages/core-sdk/` — Runtime **hosts** Core SDK; Core SDK **does not** embed Runtime Host.

### 4.2 Relationship stack

```
apps/*                    # Rhino, GH, CLI, desktop, cloud
    ↓
sdk/python | csharp | ts  # Language bindings — bootstrap Runtime
    ↓
packages/runtime/         # DEV03 — THIS document
    ↓
packages/core-sdk/        # DEV02 — intelligence
    ↓
adapters/                 # External platforms
```

### 4.3 Runtime vs Core SDK runtime module

| Location                     | Role                                                       |
| ---------------------------- | ---------------------------------------------------------- |
| `packages/runtime/`          | **Runtime Host** — lifecycle, DI, plugins — DEV03          |
| `packages/core-sdk/runtime/` | **RuntimeService** — Operating Session API — DEV02         |
| Relationship                 | Runtime Host **wires and invokes** Core SDK RuntimeService |

### 4.4 PAOS mapping

| PAOS (CA-06)        | Runtime component                   |
| ------------------- | ----------------------------------- |
| Operating Session   | Session Manager                     |
| Runtime State       | Lifecycle Manager                   |
| Runtime Coordinator | Pipeline Manager + Event Dispatcher |
| System Snapshot     | Session Manager + Runtime Snapshot  |
| Workflow Manager    | Pipeline Manager (operational)      |
| Observability §11   | Telemetry Manager, Health Monitor   |
| Governance §10      | Runtime Audit                       |

---

## 5. Package Architecture

**Função:** Estrutura interna `packages/runtime/`.

### 5.1 Official directory structure

```
packages/runtime/
├── host/                   # Runtime Host — entry point
├── container/              # Service Container + Dependency Container
├── plugins/                # Plugin Loader, registry
├── extensions/             # Extension Loader
├── configuration/          # Configuration Manager
├── environment/            # Environment Manager
├── session/                # Session Manager — [Session Architecture](SESSION_ARCHITECTURE.md) DEV27
├── lifecycle/              # Lifecycle Manager — state machine
├── dispatch/               # Event, Command, Query Dispatchers
├── scheduler/              # Scheduler, Worker Manager, Task Manager
├── pipelines/              # Pipeline Manager — startup, shutdown, …
├── telemetry/              # Telemetry Manager
├── logging/                # Logger Manager
├── health/                 # Health Monitor
├── diagnostics/            # Diagnostics Manager — DEV03R7
├── recovery/               # Recovery Manager
├── shutdown/               # Shutdown Manager
└── testing/                # Test doubles — fakes for host
```

### 5.2 Official components

| Component                 | Responsibility                                                                                    |
| ------------------------- | ------------------------------------------------------------------------------------------------- |
| **Runtime Host**          | Application entry — boot, run, shutdown                                                           |
| **Service Container**     | Registers Core SDK services                                                                       |
| **Dependency Container**  | DI resolution — DEV03R3                                                                           |
| **Plugin Loader**         | Discovery → unload — DEV03R4                                                                      |
| **Extension Loader**      | Extension points from Core SDK                                                                    |
| **Configuration Manager** | Load, validate, reload config                                                                     |
| **Environment Manager**   | env vars, profiles, secrets ports                                                                 |
| **Session Manager**       | Create, persist, restore, close — [Session Architecture](SESSION_ARCHITECTURE.md) DEV27 · DEV03R5 |
| **Lifecycle Manager**     | State machine — official states §9                                                                |
| **Event Dispatcher**      | All events — DEV03R6                                                                              |
| **Command Dispatcher**    | Route commands to Core SDK                                                                        |
| **Query Dispatcher**      | Route queries to Core SDK                                                                         |
| **Scheduler**             | Timers, deferred work                                                                             |
| **Worker Manager**        | Background workers                                                                                |
| **Task Manager**          | Async task tracking                                                                               |
| **Pipeline Manager**      | Startup, execution, shutdown pipelines                                                            |
| **Telemetry Manager**     | Metrics, spans export                                                                             |
| **Logger Manager**        | Structured logging bootstrap                                                                      |
| **Health Monitor**        | Health checks, heartbeat                                                                          |
| **Diagnostics Manager**   | Errors → Diagnostics Report                                                                       |
| **Recovery Manager**      | Retry, restart, resume                                                                            |
| **Shutdown Manager**      | Graceful dispose — DEV03R9                                                                        |

---

## 6. Application Architecture

**Função:** Como aplicações hospedam o Runtime.

### 6.1 Bootstrap pattern

```python
# Conceptual — all apps follow this pattern
runtime = RuntimeHost.create(config)
runtime.boot()           # Boot → Ready
session = runtime.create_session(intent)
runtime.run(session)     # Running
runtime.shutdown()       # Stopping → Disposed
```

### 6.2 Application responsibilities

| App layer             | Allowed                     | Forbidden                                 |
| --------------------- | --------------------------- | ----------------------------------------- |
| **UI / commands**     | User intent → Runtime API   | Direct Core SDK service access — DEV03R11 |
| **SDK binding**       | Bootstrap Runtime Host      | Cognitive logic — DEV02R1                 |
| **Plugin (Rhino/GH)** | Register with Plugin Loader | Business rules — DEV03R1                  |

### 6.3 Public entry points

| Entry                          | Consumer           |
| ------------------------------ | ------------------ |
| `RuntimeHost.boot()`           | All apps           |
| `RuntimeHost.create_session()` | Session-aware apps |
| `RuntimeHost.load_plugin()`    | Rhino, GH, desktop |

---

## 7. SDK Architecture

**Função:** Language SDKs bootstrap Runtime — not Core SDK directly.

### 7.1 SDK bootstrap order

```
Language SDK.initialize(config)
    → RuntimeHost.boot()
    → Core SDK services registered in container
    → RuntimeReady event
    → App code uses Runtime Public API
```

### 7.2 SDK vs Runtime API

| API owner            | Surfaces                                                                 |
| -------------------- | ------------------------------------------------------------------------ |
| **Runtime (DEV03)**  | Lifecycle, Plugin, Session, Health, Diagnostics, Config, Telemetry       |
| **Core SDK (DEV02)** | Context, Memory, Knowledge, Reasoning, … — **via Runtime dispatch only** |

**DEV03R11:** Apps use Runtime API → Runtime dispatches to Core SDK.

---

## 8. Runtime Architecture (Execution Model)

**Função:** Modelo de execução detalhado.

### 8.1 Managed services (hosted from Core SDK)

Runtime **registers and hosts** — does **not implement**:

| Service              | Core SDK contract     |
| -------------------- | --------------------- |
| ContextService       | IContextService       |
| MemoryService        | IMemoryService        |
| KnowledgeService     | IKnowledgeService     |
| ReasoningService     | IReasoningService     |
| PlanningService      | IPlanningService      |
| WorkflowService      | IWorkflowService      |
| ValidationService    | IValidationService    |
| CommunicationService | ICommunicationService |
| VisualizationService | IVisualizationService |
| ProjectService       | IProjectService       |
| SessionService       | ISessionService       |
| TelemetryService     | (telemetry module)    |
| ConfigurationService | IConfiguration        |
| SecurityService      | ISecurityService      |

### 8.2 Service lifecycle

```
Register contract (boot)
    → Resolve via DI (running)
    → Health check (monitoring)
    → Graceful stop (shutdown)
    → Dispose
```

### 8.3 Execution flow

```
App intent
    → Session Manager
    → Execution Pipeline
    → Command/Query Dispatcher
    → Core SDK Service
    → Event Dispatcher (results)
    → Telemetry + Execution Timeline
```

---

## 9. State Management

**Função:** Estados oficiais do Runtime.

### 9.1 Official states

```
Booting → Loading → Initializing → Ready → Running
    ↔ Waiting ↔ Paused
Running → Recovering → Running
Any → Stopping → Stopped → Disposed
Any → Failed (error path)
```

| State            | Meaning                                      |
| ---------------- | -------------------------------------------- |
| **Booting**      | Process starting                             |
| **Loading**      | Config + assemblies                          |
| **Initializing** | DI, services, plugins                        |
| **Ready**        | Accept sessions — maps PAOS _Idle/Listening_ |
| **Running**      | Active work — maps PAOS _Executing_          |
| **Waiting**      | Blocked — external/human                     |
| **Paused**       | Explicit pause — snapshot optional           |
| **Recovering**   | Recovery Manager active                      |
| **Stopping**     | Graceful shutdown in progress                |
| **Stopped**      | Quiescent — pre-dispose                      |
| **Failed**       | Unrecoverable — Diagnostics Report           |
| **Disposed**     | Resources released                           |

### 9.2 PAOS state alignment

| PAOS Runtime State   | Runtime Host State        |
| -------------------- | ------------------------- |
| Idle                 | Ready (no session)        |
| Listening            | Ready + session opening   |
| Planning / Executing | Running                   |
| Waiting              | Waiting                   |
| Reviewing            | Running + validation gate |
| Learning             | Running (Memory pipeline) |
| Completed            | Stopped (session closed)  |

---

## 10. Dependency Rules

**Função:** Dependências Runtime.

### 10.1 Allowed dependencies

| From                 | To                                                 |
| -------------------- | -------------------------------------------------- |
| `packages/runtime/`  | `packages/core-sdk/` public contracts + interfaces |
| `packages/runtime/`  | `packages/shared/`, `packages/configuration/`      |
| `apps/*`             | `packages/runtime/` public API, language SDK       |
| `packages/core-sdk/` | **Must NOT** depend on `packages/runtime/`         |

### 10.2 Forbidden

| Dependency                             | Reason                |
| -------------------------------------- | --------------------- |
| Runtime → RhinoCommon                  | Platform independence |
| Runtime → cognitive logic inline       | DEV03R1               |
| App → Core SDK internal services       | DEV03R11              |
| App → bypass Event Dispatcher          | DEV03R6               |
| Runtime → duplicate PAOS manager logic | DEV03R12              |

### 10.3 DI rules — DEV03R3

- All Core SDK services registered at boot
- Constructor injection only — no service locator in app code
- Scoped lifetime per Operating Session where applicable

---

## 11. Coding Standards

**Função:** Standards Runtime — [Engineering Manual](../ENGINEERING_MANUAL.md), [Monorepo Architecture](MONOREPO_ARCHITECTURE.md) §11.

### 11.1 Runtime-specific standards

| Standard              | Rule                                                      |
| --------------------- | --------------------------------------------------------- |
| **Namespace**         | `pe_ai_studio.runtime.<module>`                           |
| **Host entry**        | Single `RuntimeHost` public class                         |
| **State transitions** | Explicit — logged to Execution Timeline                   |
| **Events**            | Immutable — via Event Dispatcher only                     |
| **Errors**            | Catch → Diagnostics Report — never swallow — DEV03R7      |
| **Shutdown**          | Reverse boot order — DEV03R9                              |
| **Plugins**           | Isolated load context — validate before activation        |
| **Config**            | Schema-validated — hot reload emits ConfigurationReloaded |
| **Async**             | `async` lifecycle methods — no blocking boot              |
| **Thread safety**     | Document concurrency per manager                          |

---

## 12. Testing Strategy

**Função:** Testes Runtime — [Testing Strategy](../testing/TESTING_STRATEGY.md).

### 12.1 Test layout

```
tests/unit/runtime/
tests/integration/runtime/
tests/runtime/              # Full boot → shutdown
tests/performance/runtime/  # Boot time, session churn
```

### 12.2 Required coverage

| Component         | Tests                                  |
| ----------------- | -------------------------------------- |
| Lifecycle Manager | All state transitions                  |
| Session Manager   | Create, snapshot, restore, close       |
| Plugin Loader     | Load, unload, invalid plugin rejection |
| Event Dispatcher  | DEV03R6 — no bypass                    |
| Recovery Manager  | Retry, session restore                 |
| Shutdown Manager  | Graceful order — DEV03R9               |
| Boot pipeline     | Full boot with mocked Core SDK         |

### 12.3 Test principles

- Core SDK **mocked** in Runtime unit tests — test orchestration only
- Integration tests — real Core SDK + Runtime Host
- Every DEV03R → at least one compliance test

---

## 13. Build Pipeline

**Função:** Build Runtime artefactos.

### 13.1 Outputs

| Output                       | Consumer              |
| ---------------------------- | --------------------- |
| `pe-ai-studio-runtime` wheel | sdk/python in-process |
| Runtime library (C#)         | sdk/csharp            |
| Runtime Manifest JSON        | CI, ops               |

### 13.2 Build stages

```
[1] Lint + typecheck (runtime package)
[2] Unit tests — runtime/
[3] Integration — runtime + core-sdk
[4] Generate Runtime Manifest
[5] Bundle with language SDKs
[6] Runtime Report
```

---

## 14. Release Strategy

**Função:** Versionamento Runtime.

### 14.1 Semver coupling

| Artifact          | Policy                                        |
| ----------------- | --------------------------------------------- |
| **runtime**       | Independent semver                            |
| **core-sdk**      | Runtime major must support core-sdk major     |
| **Language SDKs** | Bundle compatible runtime + core-sdk versions |

### 14.2 Compatibility matrix

Runtime Manifest declares compatible Core SDK version range per release.

---

## 15. Rules

### 15.1 Official lifecycle cycle

```
Boot
    ↓
Load Configuration
    ↓
Initialize Services
    ↓
Register Contracts
    ↓
Load Extensions
    ↓
Load Plugins
    ↓
Create Runtime
    ↓
Create Session
    ↓
Ready
    ↓
Running
    ↓
Monitoring
    ↓
Idle
    ↓
Shutdown
    ↓
Dispose
```

### 15.2 Official pipelines

| Pipeline                | Purpose                |
| ----------------------- | ---------------------- |
| **Startup Pipeline**    | Boot → Ready           |
| **Dependency Pipeline** | DI registration order  |
| **Plugin Pipeline**     | Discovery → activation |
| **Extension Pipeline**  | Extension point wiring |
| **Runtime Pipeline**    | Host orchestration     |
| **Session Pipeline**    | Session create → close |
| **Execution Pipeline**  | Command/query routing  |
| **Monitoring Pipeline** | Health + metrics loop  |
| **Recovery Pipeline**   | Failure → resume       |
| **Shutdown Pipeline**   | Graceful dispose       |

### 15.3 Official runtime events — DEV03R6

`RuntimeStarting` · `RuntimeStarted` · `RuntimeReady` · `RuntimePaused` · `RuntimeResumed` · `RuntimeStopping` · `RuntimeStopped` · `PluginLoaded` · `PluginUnloaded` · `ExtensionLoaded` · `ExtensionUnloaded` · `SessionCreated` · `SessionDestroyed` · `HealthChanged` · `ConfigurationReloaded` · `RecoveryStarted` · `RecoveryFinished`

### 15.4 Plugin management lifecycle

```
Discovery → Validation → Dependency Resolution → Loading
    → Activation → Registration → Monitoring
    → Hot Reload (target) → Deactivation → Unload
```

### 15.5 Session management

| Operation               | Manager                            |
| ----------------------- | ---------------------------------- |
| **Session Creation**    | Session Manager                    |
| **Session Persistence** | Session Manager + adapter          |
| **Session Restore**     | Session Manager — PAOS PAOSR5      |
| **Session Snapshot**    | Runtime Snapshot artefact          |
| **Session Recovery**    | Recovery Manager                   |
| **Session Close**       | Session Manager → Shutdown partial |

### 15.6 Public API (official)

| API                   | Responsibility               |
| --------------------- | ---------------------------- |
| **Runtime API**       | Boot, run, shutdown          |
| **Lifecycle API**     | State, transitions           |
| **Plugin API**        | Load, unload, list           |
| **Session API**       | Create, get, close, snapshot |
| **Diagnostics API**   | Reports, timeline            |
| **Health API**        | Checks, status               |
| **Configuration API** | Get, reload                  |
| **Telemetry API**     | Metrics, tracing hooks       |

---

## 16. Constraints

| Constraint                  | Descrição                              |
| --------------------------- | -------------------------------------- |
| **No cognitive logic**      | DEV03R1 — delegate to Core SDK         |
| **No PAOS duplication**     | Operational wiring only — DEV03R12     |
| **No direct app → service** | DEV03R11                               |
| **No infra deploy spec**    | AI Platform Architecture owns          |
| **No rendering**            | VisualizationService via Core SDK only |
| **Plugin business logic**   | Forbidden — DEV02R2 + DEV03R1          |

---

## 17. Anti-Patterns

| Anti-pattern                        | Violation         | Correctivo                |
| ----------------------------------- | ----------------- | ------------------------- |
| **Reasoning in Runtime Host**       | DEV03R1           | Core SDK ReasoningService |
| **App resolves IContextService**    | DEV03R11          | Runtime API + dispatcher  |
| **Direct event publish**            | DEV03R6           | Event Dispatcher          |
| **Manual service new()**            | DEV03R3           | DI container              |
| **Plugin with domain rules**        | DEV03R1, DEV02R2  | Thin plugin + SDK         |
| **Skip Diagnostics on error**       | DEV03R7           | Diagnostics Report        |
| **Hard kill shutdown**              | DEV03R9           | Shutdown Manager          |
| **Invisible state**                 | DEV03R8           | Health + Lifecycle API    |
| **Duplicate SessionManager in app** | DEV03R5           | Runtime Session Manager   |
| **Boot without trace**              | DEV03R10          | Execution Timeline        |
| **Runtime imports Rhino**           | Platform coupling | Plugin adapter            |
| **Copy PAOS manager code**          | DEV03R12          | Wire Core SDK service     |

---

## 18. Future Evolution

| Horizon                      | Capability                      |
| ---------------------------- | ------------------------------- |
| **Hot reload plugins**       | DEV03P11 — without full restart |
| **Multi-session host**       | Cloud — tenant isolation        |
| **Remote Runtime**           | gRPC host — thin clients        |
| **Runtime Manifest CI diff** | Breaking change detection       |
| **Self-healing workers**     | Recovery Manager enhanced       |
| **WASM Runtime subset**      | Browser constraints             |

**Frozen:** DEV03R1–12, official components §5.2, lifecycle §15.1, states §9.1, pipelines §15.2, runtime events §15.3, RTG Graph schema, public API §15.6.

---

## 19. Integration

### 19.1 Development stack

| Documento                                                                                                                | Integração                                                     |
| ------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------- |
| [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) CA-06                                  | Operational twin — DEV03R12                                    |
| [Monorepo Architecture](MONOREPO_ARCHITECTURE.md) DEV-01                                                                 | `packages/runtime/`                                            |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV-02                                                                 | Hosted services                                                |
| [Core SDK Implementation Architecture](../implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md) IMP-01                 | Executable package map · DI · lifecycle                        |
| [Runtime Implementation Architecture](../implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md) IMP-02                   | Runtime host · bootstrap · health · recovery                   |
| [Memory Engine Implementation Architecture](../implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP-03       | Memory store · query · providers                               |
| [Knowledge Engine Implementation Architecture](../implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP-04 | Knowledge graph · inference · query                            |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md) DEV-20                                         | Execution Plan input — DEV20R6                                 |
| [Planning Architecture](PLANNING_ARCHITECTURE.md) DEV-21                                                                 | Execution Graph input — DEV21R7                                |
| [Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md) DEV-23                                             | `packages/core-sdk/agent-coordination/` — DEV23R12             |
| [Tool Invocation Architecture](TOOL_INVOCATION_ARCHITECTURE.md) DEV-24                                                   | `packages/core-sdk/tool-invocation/` — DEV24R12                |
| [Multi-Agent Collaboration Architecture](MULTI_AGENT_COLLABORATION_ARCHITECTURE.md) DEV-25                               | `packages/core-sdk/multi-agent-collaboration/` — DEV25R12      |
| [Workflow Architecture](WORKFLOW_ARCHITECTURE.md) DEV-26                                                                 | `packages/workflow/` — DEV26R12                                |
| [Session Architecture](SESSION_ARCHITECTURE.md) DEV-27                                                                   | `packages/runtime/session/` — DEV27R12 — **session authority** |
| [Conversation Architecture](CONVERSATION_ARCHITECTURE.md) DEV-28                                                         | `packages/core-sdk/conversation/` — DEV28R12                   |
| [Human Interaction Architecture](HUMAN_INTERACTION_ARCHITECTURE.md) DEV-29                                               | `packages/core-sdk/human-interaction/` — DEV29R12              |
| [Architecture Baseline & Governance](ARCHITECTURE_BASELINE_GOVERNANCE.md) DEV-30                                         | Baseline conformance — DEV30R11                                |
| [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md) DEV-22                                                     | `packages/runtime/task-execution/` — DEV22R12                  |
| CA-01 → CA-05                                                                                                            | Via Core SDK — Runtime hosts only                              |

### 19.2 Consumers

| Consumer                     | Integration path                                                                                        |
| ---------------------------- | ------------------------------------------------------------------------------------------------------- |
| Rhino Plugin                 | `apps/rhino-plugin/` → sdk/csharp → Runtime — [Rhino Plugin Architecture](RHINO_PLUGIN_ARCHITECTURE.md) |
| Grasshopper Plugin           | `apps/grasshopper-plugin/` → sdk/csharp → Runtime                                                       |
| Desktop                      | sdk/* → Runtime                                                                                         |
| CLI                          | sdk/python → Runtime                                                                                    |
| Cloud                        | headless Runtime Host                                                                                   |
| SDK Python / C# / TypeScript | Bootstrap Runtime                                                                                       |

### 19.3 ENG-XX motors

Engines execute **inside** Core SDK — Runtime **activates** via Execution Pipeline — never embeds engine logic.

### 19.4 Observability & recovery (operational)

| PAOS §            | Runtime component                                     |
| ----------------- | ----------------------------------------------------- |
| Observability §11 | Telemetry Manager, Health Monitor, Execution Timeline |
| Session §7        | Session Manager                                       |
| Governance §10    | Runtime Audit                                         |
| Recovery          | Recovery Manager — Recovery Report                    |

### 19.5 Ownership matrix

| Topic                      | Owner                    |
| -------------------------- | ------------------------ |
| **Runtime architecture**   | **DEV03 (this doc)**     |
| **Runtime Graph schema**   | **DEV03** (`RTG_*`)      |
| **Cognitive intelligence** | DEV02 Core SDK           |
| **Cognitive OS concept**   | CA-06 PAOS               |
| **Monorepo layout**        | DEV01                    |
| **Plugin apps**            | DEV01 §6 — thin          |
| **Platform deploy**        | AI Platform Architecture |

---

## 20. Epilogue

O Runtime é o **palco** — não o **actor**. Não raciocina, não memoriza, não decide. **Prepara**, **conecta**, **observa** e **encerra** — para que o Core SDK possa fazer o que foi desenhado para fazer.

Rhino abre o mesmo Runtime que o CLI. Cloud hospeda o mesmo Runtime que o desktop. O arquitecto no Grasshopper e o pipeline automatizado na CI compartilham **exactamente** o mesmo ambiente operacional — mesma inicialização, mesmos eventos, mesma observabilidade, mesmo desligamento gracioso.

O PAOS define **o quê** a plataforma cognitiva deve fazer. O Core SDK define **como a inteligência funciona**. O Runtime define **como essa inteligência corre** — em qualquer lugar, de forma segura e auditável.

> _"O Runtime do PE AI Studio não toma decisões. Ele cria o ambiente operacional onde a inteligência cognitiva pode executar de forma segura, observável, extensível e consistente."_

---

## Document History

| Version | Date       | Author                   | Changes                                        |
| ------- | ---------- | ------------------------ | ---------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Runtime Architecture — DEV03-PEAI-2026 |

## Related Documents

| Document                                                                                                | Relationship                    |
| ------------------------------------------------------------------------------------------------------- | ------------------------------- |
| [Development Index](README.md)                                                                          | Navigation                      |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)                                                       | Hosted intelligence — DEV02     |
| [Rhino Plugin Architecture](RHINO_PLUGIN_ARCHITECTURE.md)                                               | Primary consumer app — DEV04    |
| [Rhino Observer Architecture](RHINO_OBSERVER_ARCHITECTURE.md)                                           | Event source — DEV05            |
| [Rhino Command Engine Architecture](RHINO_COMMAND_ENGINE_ARCHITECTURE.md)                               | Action execution — DEV06        |
| [Rhino Context Synchronization Architecture](RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)             | Context bridge — DEV07          |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                               | Symmetric platform — DEV08      |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md)                                         | GDM transport — DEV09           |
| [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)                     | PSG orchestration — DEV10       |
| [Grasshopper Definition Lifecycle Architecture](GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md)       | Lifecycle governance — DEV11    |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)                 | Execution orchestration — DEV12 |
| [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md)                   | Component Registry API — DEV13  |
| [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md)                               | Event dispatch — DEV14          |
| [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) | Context Bridge input — DEV15    |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)                   | Command dispatch output — DEV16 |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md)             | Generation API — DEV17          |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md)                 | Analysis API — DEV18            |
| [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md)                       | Debug API — DEV19               |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md)                               | Plan source — DEV20             |
| [Planning Architecture](PLANNING_ARCHITECTURE.md)                                                       | Execution Graph source — DEV21  |
| [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md)                                           | Graph execution — DEV22         |
| [Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md)                                   | Agent coordination — DEV23      |
| [Tool Invocation Architecture](TOOL_INVOCATION_ARCHITECTURE.md)                                         | Tool invocation — DEV24         |
| [Multi-Agent Collaboration Architecture](MULTI_AGENT_COLLABORATION_ARCHITECTURE.md)                     | Agent collaboration — DEV25     |
| [Workflow Architecture](WORKFLOW_ARCHITECTURE.md)                                                       | Workflow orchestration — DEV26  |
| [Session Architecture](SESSION_ARCHITECTURE.md)                                                         | Session authority — DEV27       |
| [Conversation Architecture](CONVERSATION_ARCHITECTURE.md)                                               | Conversation — DEV28            |
| [Human Interaction Architecture](HUMAN_INTERACTION_ARCHITECTURE.md)                                     | Human Interaction — DEV29       |
| [Architecture Baseline & Governance](ARCHITECTURE_BASELINE_GOVERNANCE.md)                               | Architecture Baseline — DEV30   |
| [Monorepo Architecture](MONOREPO_ARCHITECTURE.md)                                                       | Repo layout — DEV01             |
| [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md)                       | Conceptual OS — CA-06           |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                                      | Runtime tests                   |
| [DEVELOPMENT.md](../../DEVELOPMENT.md)                                                                  | Developer setup                 |

## Runtime Pipeline

```
Boot → Configure → Initialize → Register → Extensions → Plugins
    → Ready → Session → Running → Monitor → Shutdown → Dispose
```
