# Rhino Plugin Architecture

## Plugin Rhino — Interface Nativa PE AI Studio

| Field                | Value                                                                                                           |
| -------------------- | --------------------------------------------------------------------------------------------------------------- |
| **Document ID**      | DEV04-PEAI-2026                                                                                                 |
| **Version**          | 1.0                                                                                                             |
| **Status**           | **Active — Maximum Rhino Plugin Authority**                                                                     |
| **Owner**            | Chief Software Architect · Chief Product Architect                                                              |
| **Co-owners**        | CTO · Chief AI Architect                                                                                        |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                             |
| **Parent authority** | [Monorepo Architecture](MONOREPO_ARCHITECTURE.md) DEV01 · [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV03 |
| **Product identity** | [Rhino & Grasshopper Copilot Framework](../ai/RHINO_GRASSHOPPER_COPILOT_FRAMEWORK.md)                           |
| **Engine companion** | [Rhino Intelligence Engine](../ai/RHINO_INTELLIGENCE_ENGINE.md) RIE — domain logic in Core SDK                  |
| **Last Reviewed**    | 2026-07-23                                                                                                      |
| **Horizon**          | Permanent — evolves via ADR + versioned amendment only                                                          |
| **Nature**           | **Presentation + integration layer** — not cognitive, not business logic                                        |

**Autoridade:** Este documento define **oficialmente a arquitectura do plugin Rhino** do PE AI Studio — a **primeira interface nativa** da plataforma cognitiva dentro do ambiente McNeel Rhino.

**Distinção inviolável:**

| Documento                                                       | Pergunta                                                | Escopo                                         |
| --------------------------------------------------------------- | ------------------------------------------------------- | ---------------------------------------------- |
| **Rhino Plugin Architecture (este doc)**                        | _Como o utilizador interage com PE AI Studio no Rhino?_ | `apps/rhino-plugin/` — UI, commands, observers |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                 | _Como hospedar Core SDK?_                               | Runtime Host, sessions, plugins                |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)               | _Onde vive a inteligência?_                             | Serviços cognitivos                            |
| [Rhino Intelligence Engine](../ai/RHINO_INTELLIGENCE_ENGINE.md) | _O que o sistema sabe sobre modelos Rhino?_             | Domain — **Core SDK**, não plugin              |

**Regras de isolamento:**

- Plugin **NÃO** implementa inteligência cognitiva, raciocínio, memória ou regras de negócio — DEV04R1
- Plugin = **Presentation Layer + Integration Layer** apenas
- Toda inteligência permanece no **Core SDK** — acedida via **Runtime** + **Language SDK C#**
- RhinoCommon isolado em **Adapters** — DEV04R10

---

## Princípio Fundamental

O Plugin Rhino **não contém inteligência**.

Não executa raciocínio.  
Não mantém memória cognitiva.  
Não implementa regras de negócio.

Actua exclusivamente como **Presentation Layer + Integration Layer** — materializando a experiência do utilizador e conectando Rhino ao Runtime e ao Core SDK.

---

## Princípio Arquitetural Oficial

> _"O Plugin Rhino do PE AI Studio não contém inteligência. Ele materializa a experiência do utilizador, conectando o ambiente do Rhino ao Runtime e ao Core SDK através de interfaces públicas, preservando a separação entre apresentação, execução e cognição."_

---

## Official Artifacts

| Artefacto              | Definição                                           |
| ---------------------- | --------------------------------------------------- |
| **Plugin Manifest**    | Versão, dependências Runtime/SDK, painéis, comandos |
| **Panel Registry**     | Painéis registados — id, tipo, dock position        |
| **Command Registry**   | Comandos Rhino — PEAI* mapping                      |
| **Observer Registry**  | Observers activos — documento, seleção, …           |
| **Workspace Registry** | Profiles, layout persistido                         |
| **Toolbar Registry**   | Toolbars e botões oficiais                          |
| **Ribbon Registry**    | Ribbons McNeel                                      |
| **Diagnostics Report** | Saúde plugin, runtime, SDK                          |
| **Plugin Report**      | Relatório consolidado — sessões, comandos, erros    |
| **UI Report**          | Métricas UI — responsividade, panel usage           |

---

## Official Plugin Graph

O **Rhino Plugin Graph (RPG Graph)** — node type `RPG_*`:

```
Rhino
    ↓
Rhino Plugin
    ↓
UI
    ↓
Language SDK (C#)
    ↓
Runtime
    ↓
Core SDK
    ↓
Knowledge
    ↓
Reasoning
    ↓
Memory
```

**Regra:** toda interacção **requer** Execution Trace via Runtime — DEV04R5.

---

## Official Stack

```
Rhino
    ↓
Rhino Plugin (DEV04 — this doc)
    ↓
Language SDK (C#)
    ↓
Runtime (DEV03)
    ↓
Core SDK (DEV02)
    ↓
Knowledge → Memory → Reasoning → Agents
```

---

## 1. Mission

Permitir que **qualquer utilizador** utilize **toda a inteligência** do PE AI Studio **directamente dentro do Rhino** — sem conhecer a arquitectura interna.

**Objectivos:**

1. Rhino como **interface cognitiva nativa** — primeira da plataforma
2. Thin client — zero lógica cognitiva no plugin
3. Experiência integrada — chat, timeline, painéis, viewport
4. Multi-documento, multi-sessão, multi-projecto
5. Observabilidade completa — diagnostics, telemetry
6. Preparar integração Grasshopper e módulos futuros

---

## 2. Vision

**Visão:** O Plugin transforma o Rhino num **ambiente de colaboração** entre o utilizador e uma inteligência especializada em Arquitectura, Engenharia, Design Computacional e Construção.

O Rhino deixa de ser apenas CAD — torna-se **copiloto cognitivo nativo** ([Rhino & Grasshopper Copilot Framework](../ai/RHINO_GRASSHOPPER_COPILOT_FRAMEWORK.md)).

| Dimensão              | Estado alvo                                |
| --------------------- | ------------------------------------------ |
| **Thin client**       | DEV04R1 — no cognition in plugin           |
| **Responsive**        | Async UI — cancelamento — DEV04R6          |
| **Workspace aware**   | Multi-doc, multi-session                   |
| **Observable**        | Diagnostics + Execution Timeline           |
| **Replaceable**       | DEV04R12 — swap UI without Core SDK change |
| **Adapter isolation** | DEV04R10 — RhinoCommon behind adapters     |

---

## 3. Development Principles

### 3.1 Plugin qualities (DEV04P1–14)

| ID           | Princípio                                                  |
| ------------ | ---------------------------------------------------------- |
| **DEV04P1**  | **Thin client** — presentation only                        |
| **DEV04P2**  | **Presentation first** — UX drives structure               |
| **DEV04P3**  | **Zero business logic** — DEV04R1                          |
| **DEV04P4**  | **Zero cognitive logic** — delegate to Core SDK            |
| **DEV04P5**  | **Event driven** — observers + Runtime events              |
| **DEV04P6**  | **Reactive** — UI updates on state change — DEV04R7        |
| **DEV04P7**  | **Observable** — diagnostics, telemetry                    |
| **DEV04P8**  | **Extensible** — Plugin Extensions — DEV04R9               |
| **DEV04P9**  | **Multi document ready** — per-document context            |
| **DEV04P10** | **Workspace aware** — profiles, layout persist             |
| **DEV04P11** | **Async UI** — non-blocking — DEV04R6                      |
| **DEV04P12** | **Responsive** — progress, cancellation                    |
| **DEV04P13** | **Offline ready** — degraded mode when Runtime unavailable |
| **DEV04P14** | **Hot reload friendly** — panel/command reload (target)    |

### 3.2 Inviolable rules (DEV04R1–12)

| ID           | Regra                                                         |
| ------------ | ------------------------------------------------------------- |
| **DEV04R1**  | **Nenhuma lógica cognitiva no Plugin**                        |
| **DEV04R2**  | **Todo comando utiliza o Runtime**                            |
| **DEV04R3**  | **Toda comunicação via APIs públicas Core SDK (via Runtime)** |
| **DEV04R4**  | **Todo evento Rhino passa pelos Observers**                   |
| **DEV04R5**  | **Toda interacção gera Execution Trace**                      |
| **DEV04R6**  | **Toda operação async possui cancelamento**                   |
| **DEV04R7**  | **Todo painel suporta actualização dinâmica**                 |
| **DEV04R8**  | **Toda configuração persistida**                              |
| **DEV04R9**  | **Toda extensão via Plugin Extensions**                       |
| **DEV04R10** | **Integração RhinoCommon apenas via Adapters**                |
| **DEV04R11** | **Nenhum componente UI acede serviços internos**              |
| **DEV04R12** | **Plugin substituível sem alterar Core SDK**                  |

---

## 4. Repository Architecture

**Função:** Localização no monorepo — [Monorepo Architecture](MONOREPO_ARCHITECTURE.md) §6.1.

### 4.1 Package location

```
apps/rhino-plugin/
```

Companion domain package (Rhino intelligence — **Core SDK**, not plugin):

```
packages/rhino/     # RIE domain — invoked via Core SDK only
```

### 4.2 Build outputs

| Output               | Format          |
| -------------------- | --------------- |
| **PeAiStudio.rhp**   | Rhino 8+ plugin |
| **PeAiStudio.pdb**   | Symbols         |
| Plugin Manifest JSON | CI artifact     |

### 4.3 Dependencies (allowed)

| Dependency                      | Purpose                        |
| ------------------------------- | ------------------------------ |
| **RhinoCommon**                 | Adapters layer only — DEV04R10 |
| **Eto.Forms**                   | Cross-platform UI              |
| **sdk/csharp**                  | Runtime + Core SDK public API  |
| **Newtonsoft/System.Text.Json** | Serialization — DTOs only      |

**Forbidden:** Direct Core SDK internal assemblies, OpenAI SDK, KG client, reasoning engines.

---

## 5. Package Architecture

**Função:** Estrutura oficial `apps/rhino-plugin/`.

**Autoridade expandida (observers):** [Rhino Observer Architecture](RHINO_OBSERVER_ARCHITECTURE.md) — DEV05 — sensorial, read-only.

**Autoridade expandida (command engine):** [Rhino Command Engine Architecture](RHINO_COMMAND_ENGINE_ARCHITECTURE.md) — DEV06 — motor, transacções, write via adapters.

**Autoridade expandida (context sync):** [Rhino Context Synchronization Architecture](RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) — DEV07 — ponte CAD ↔ contexto cognitivo.

**Grasshopper Platform (segunda interface nativa):** [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) — DEV08 — integração paramétrica; simétrica a DEV04–07.

### 5.1 Official directory structure

```
apps/rhino-plugin/
├── bootstrap/              # Plugin Bootstrap — OnLoad, OnShutdown
├── commands/               # Rhino commands — PEAI*
├── ui/                     # Shared UI components, styles
├── panels/                 # Dockable panels — official list §5.2
├── toolbars/               # Toolbar definitions
├── ribbons/                # Ribbon tabs
├── dockbars/               # Dock bar hosts
├── menus/                  # Menu items
├── viewport/               # Viewport overlays, conduits
├── selection/              # Selection Controller helpers
├── observers/              # Document, Layer, Selection, … — DEV05
├── command-engine/         # Transactional executors — DEV06
├── context-sync/           # Context bridge — DEV07
├── adapters/               # RhinoCommon isolation — DEV04R10
├── bindings/               # ViewModel ↔ DTO bindings
├── events/                 # Plugin-local UI events (not cognitive)
├── services/               # Thin facades → Runtime API only
├── settings/               # Settings Manager — persisted DEV04R8
├── localization/           # i18n resources
├── themes/                 # Theme Manager — light/dark
├── icons/                  # Icon assets
├── diagnostics/            # Diagnostics Manager
├── telemetry/              # Telemetry Manager
└── logging/                # Plugin logging — correlation to session
```

### 5.2 Official panels

| Panel ID         | Purpose                                                                                           |
| ---------------- | ------------------------------------------------------------------------------------------------- |
| **PE AI Studio** | **Main panel** — §6 (Chat, Timeline, state, …)                                                    |
| **Projects**     | Project list, open, create                                                                        |
| **Sessions**     | Active sessions per document                                                                      |
| **Knowledge**    | KG browse — read via Runtime                                                                      |
| **Memory**       | Memory browse — read via Runtime                                                                  |
| **Agents**       | Active agents — MAOA view                                                                         |
| **Tasks**        | Task graph progress                                                                               |
| **Workflows**    | Workflow status                                                                                   |
| **History**      | Decision / interaction history                                                                    |
| **Validation**   | Validation reports, gates                                                                         |
| **Assets**       | Project assets                                                                                    |
| **Materials**    | Material references                                                                               |
| **Components**   | GH/Rhino component refs                                                                           |
| **Grasshopper**  | GH bridge entry — [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV08 |
| **Diagnostics**  | Health, timeline                                                                                  |
| **Settings**     | Plugin + workspace settings                                                                       |
| **Developer**    | Dev tools — manifest, registries                                                                  |

### 5.3 Main components

| Component                    | Responsibility                             |
| ---------------------------- | ------------------------------------------ |
| **Plugin Bootstrap**         | Rhino PlugIn lifecycle — load/unload       |
| **Application Controller**   | App-level coordination                     |
| **Runtime Connector**        | Boot Runtime, health — DEV04R2             |
| **SDK Connector**            | C# SDK facade — public API only            |
| **Session Controller**       | Session per document — Runtime Session API |
| **Project Controller**       | Project binding — Runtime Project API      |
| **Selection Controller**     | Selection → intent payload                 |
| **Viewport Controller**      | Overlays, conduits — §10                   |
| **Command Controller**       | Route commands → Runtime                   |
| **Notification Center**      | Toasts, alerts                             |
| **Settings Manager**         | Persist config — DEV04R8                   |
| **Theme Manager**            | Themes                                     |
| **Diagnostics Manager**      | Diagnostics Report                         |
| **Telemetry Manager**        | Usage metrics                              |
| **Plugin Lifecycle Manager** | State, hot reload target                   |

---

## 6. Application Architecture

**Função:** Painel principal e fluxo utilizador.

### 6.1 Main panel — PE AI Studio (official)

O **painel principal** consolida a experiência cognitiva no Rhino:

| Zone                    | Content                                                                                                           |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------- |
| **Chat Cognitivo**      | User request → [Intent Orchestration](INTENT_ORCHESTRATION_ARCHITECTURE.md) DEV20 — **no NL in plugin** — DEV20R3 |
| **Timeline**            | Execution Timeline — DEV04R5                                                                                      |
| **Estado do Runtime**   | Ready / Running / Waiting — Runtime API                                                                           |
| **Projeto Actual**      | Current project — Project Controller                                                                              |
| **Sessão Actual**       | Operating Session — Session Controller                                                                            |
| **Agentes Activos**     | Agent list — query via Runtime                                                                                    |
| **Tarefas em Execução** | Task progress                                                                                                     |
| **Histórico**           | Recent interactions, decisions                                                                                    |
| **Sugestões**           | Contextual suggestions — from Core SDK DTO                                                                        |
| **Comandos Rápidos**    | Quick actions toolbar inline                                                                                      |
| **Uploads**             | Brief, PDF, image ingest — handoff to Runtime                                                                     |
| **Notificações**        | Notification Center feed                                                                                          |
| **Search Everywhere**   | Unified search — knowledge + commands                                                                             |

### 6.2 User interaction flow

```
User action (chat, command, selection)
    → Observer / Command (if Rhino event)
    → Application Controller
    → Runtime Connector (command/query)
    → Runtime → Core SDK
    → DTO response
    → Bindings → Panel update (DEV04R7)
    → Execution Trace logged (DEV04R5)
```

### 6.3 Async + cancellation — DEV04R6

Every long-running UI operation:

- `CancellationToken` propagated to Runtime
- Progress indicator in panel
- Cancel button visible
- UI remains responsive

---

## 7. SDK Architecture

**Função:** Integração Language SDK C#.

### 7.1 Connection pattern

```
Plugin Bootstrap.OnLoad()
    → RuntimeConnector.Initialize(sdk/csharp)
    → RuntimeHost.boot()
    → RuntimeReady event
    → Panels bind to Runtime public API
```

### 7.2 Allowed SDK calls

| API                      | Plugin use                       |
| ------------------------ | -------------------------------- |
| **Runtime API**          | Boot, session, health — DEV04R2  |
| **Session API**          | Create, close, snapshot          |
| **Project API**          | Open, get                        |
| **Plugin API**           | Extension registration — DEV04R9 |
| **Public Core SDK DTOs** | Display only — via queries       |

**DEV04R11:** UI never calls `IContextService` directly — only Runtime-dispatched queries.

---

## 8. Runtime Architecture

**Função:** Plugin como consumer Runtime — [Runtime Architecture](RUNTIME_ARCHITECTURE.md).

### 8.1 Plugin registration

Runtime **Plugin Loader** registers Rhino plugin as platform adapter:

```
Runtime.load_plugin("rhino", manifest)
    → PluginLoaded event
    → Session can bind to active Rhino document
```

### 8.2 Session per document

| Rhino state       | Runtime binding                        |
| ----------------- | -------------------------------------- |
| Document opened   | Session created or attached — Observer |
| Document closed   | Session closed — snapshot optional     |
| Active doc switch | Session Controller switches context    |

### 8.3 Command routing — DEV04R2

All `PEAI*` commands → **Command Controller** → Runtime Command Dispatcher → Core SDK — never inline logic.

---

## 9. Module Boundaries

**Função:** Boundaries plugin internos.

### 9.1 Layer diagram

```
UI (panels, viewport)     → bindings only
Controllers               → services facades
Services                  → Runtime Connector only
Adapters                  → RhinoCommon only here
Observers                 → adapters + event publish
Commands                  → Command Controller
```

### 9.2 Adapter pattern — DEV04R10

| Adapter              | Isolates              |
| -------------------- | --------------------- |
| **DocumentAdapter**  | RhinoDoc operations   |
| **ObjectAdapter**    | RhinoObject CRUD read |
| **LayerAdapter**     | Layers                |
| **SelectionAdapter** | Selection             |
| **ViewAdapter**      | Views, viewports      |
| **MaterialAdapter**  | Materials, renders    |

**Rule:** Only `adapters/` imports RhinoCommon types beyond bootstrap/commands registration.

### 9.3 Extension points — DEV04R9

Third-party Rhino plugin extensions via **Plugin Extensions** registry — no fork of core plugin.

---

## 10. Dependency Rules

### 10.1 Official toolbars

| Toolbar action   | Runtime command        |
| ---------------- | ---------------------- |
| **New Project**  | CreateProject          |
| **Open Project** | OpenProject            |
| **Save Context** | Context snapshot query |
| **Load Context** | Context restore        |
| **New Session**  | StartSession           |
| **Generate**     | PEAIGenerate           |
| **Analyze**      | PEAIAnalyze            |
| **Optimize**     | PEAIOptimize           |
| **Validate**     | PEAIValidate           |
| **Grasshopper**  | Open GH panel — future |
| **Materials**    | Materials panel        |
| **Assets**       | Assets panel           |
| **Knowledge**    | PEAIKnowledge          |
| **Search**       | Search Everywhere      |

### 10.2 Viewport integration

| Overlay                    | Source                                         |
| -------------------------- | ---------------------------------------------- |
| **Selection Highlight**    | Selection Controller + adapter                 |
| **AI Suggestions Overlay** | DTO from Core SDK — display only               |
| **Analysis Overlay**       | Validation/analysis DTO                        |
| **Warnings Overlay**       | Constraint warnings DTO                        |
| **Constraints Overlay**    | Regulatory DTO                                 |
| **Construction Guides**    | Geometry preview DTO                           |
| **Measurements**           | Analysis DTO                                   |
| **Preview Geometry**       | Temporary conduit — adapter                    |
| **Ghost Geometry**         | Preview state                                  |
| **Temporary Geometry**     | Non-commit preview — user confirms via Runtime |

### 10.3 Observers — DEV04R4

| Observer                | Events                                        |
| ----------------------- | --------------------------------------------- |
| **DocumentObserver**    | DocumentOpened, DocumentClosed, SaveCompleted |
| **LayerObserver**       | LayerCreated, LayerDeleted                    |
| **SelectionObserver**   | SelectionChanged                              |
| **ObjectObserver**      | ObjectCreated, ObjectDeleted, ObjectModified  |
| **MaterialObserver**    | MaterialChanged                               |
| **BlockObserver**       | Block changes                                 |
| **GroupObserver**       | Group changes                                 |
| **ViewObserver**        | ViewChanged                                   |
| **DisplayModeObserver** | Display mode changes                          |
| **UndoObserver**        | Undo                                          |
| **RedoObserver**        | Redo                                          |
| **CommandObserver**     | CommandExecuted                               |
| **FileObserver**        | ImportCompleted, ExportCompleted              |

Observers publish to **plugin event bus** → may trigger Runtime intent — **never** cognitive processing locally.

### 10.4 Official commands

| Command             | Purpose               |
| ------------------- | --------------------- |
| **PEAI**            | Open main panel       |
| **PEAIChat**        | Focus chat            |
| **PEAIGenerate**    | Generate intent       |
| **PEAIAnalyze**     | Analyze selection/doc |
| **PEAIOptimize**    | Optimize intent       |
| **PEAIValidate**    | Validate              |
| **PEAIKnowledge**   | Knowledge panel       |
| **PEAIMemory**      | Memory panel          |
| **PEAISession**     | Session panel         |
| **PEAIProject**     | Project panel         |
| **PEAISettings**    | Settings              |
| **PEAIDiagnostics** | Diagnostics panel     |

---

## 11. Coding Standards

**Função:** Standards plugin — C# / Rhino.

| Standard       | Rule                                              |
| -------------- | ------------------------------------------------- |
| **Namespace**  | `PeAiStudio.RhinoPlugin.<area>`                   |
| **UI thread**  | Rhino UI thread for Eto — async with marshaling   |
| **Commands**   | `[CommandStyle(ScriptRunner)]` where applicable   |
| **Adapters**   | Interface in `adapters/contracts/` — mockable     |
| **ViewModels** | No Runtime calls — use Services facades           |
| **DTOs**       | From SDK only — never map domain entities         |
| **Resources**  | Embedded — icons/, localization/                  |
| **Logging**    | `session_id` + `document_id` correlation          |
| **Errors**     | User-friendly message + Diagnostics Report detail |

---

## 12. Testing Strategy

**Função:** Testes plugin — [Testing Strategy](../testing/TESTING_STRATEGY.md) `tests/rhino/`.

### 12.1 Test pyramid

| Level           | Scope                                             |
| --------------- | ------------------------------------------------- |
| **Unit**        | Adapters (mocked RhinoCore), ViewModels, bindings |
| **Integration** | Services → mocked Runtime                         |
| **Rhino**       | Command smoke in Rhino.Test harness               |
| **Golden**      | Panel layout snapshots                            |

### 12.2 Compliance tests

Every DEV04R1–R12 → at least one automated or manual checklist item.

### 12.3 Mock strategy

- **RhinoCommon:** Mock via adapter interfaces — no Rhino in unit tests
- **Runtime:** Fake RuntimeConnector implementing public API

---

## 13. Build Pipeline

### 13.1 Build

```
[1] Restore NuGet — sdk/csharp, Rhino SDK
[2] Build rhino-plugin Release
[3] Sign (release channel)
[4] Generate Plugin Manifest
[5] Package .rhp + manifest
[6] Plugin Report
```

### 13.2 CI

- Build on Windows/macOS (Rhino platform matrix)
- Unit tests without Rhino
- Optional Rhino integration — nightly

---

## 14. Release Strategy

| Artifact                | Policy                                          |
| ----------------------- | ----------------------------------------------- |
| **Plugin version**      | Semver — tracks Runtime major                   |
| **Rhino compatibility** | Manifest declares Rhino 8+ min                  |
| **SDK bundle**          | Compatible Runtime + Core SDK range in Manifest |

Distribution: McNeel package manager + direct `.rhp` release asset.

---

## 15. Rules

### 15.1 Workspace support

| Capability                 | Implementation                            |
| -------------------------- | ----------------------------------------- |
| **Múltiplos documentos**   | Session per document — Session Controller |
| **Múltiplas sessões**      | Session list panel                        |
| **Múltiplos projectos**    | Project Controller                        |
| **Troca dinâmica**         | Active doc → active session               |
| **Persistência de layout** | Workspace Registry — DEV04R8              |
| **Workspace Profiles**     | Named layouts — Settings Manager          |

### 15.2 Diagnostics (official)

| Check                   | Source                    |
| ----------------------- | ------------------------- |
| **Plugin Health**       | Plugin Lifecycle Manager  |
| **Runtime Health**      | Runtime Health API        |
| **SDK Connection**      | RuntimeConnector ping     |
| **Memory Usage**        | Process metrics           |
| **Command Statistics**  | Telemetry Manager         |
| **Execution Timeline**  | Runtime Diagnostics API   |
| **Performance Metrics** | Telemetry                 |
| **Crash Reports**       | Diagnostics Report upload |

### 15.3 Public API (plugin-facing)

| API                  | For                          |
| -------------------- | ---------------------------- |
| **Plugin API**       | Extension authors — DEV04R9  |
| **UI API**           | Custom panels hosting        |
| **Panel API**        | Register dockable panel      |
| **Command API**      | Register PEAI-style command  |
| **Observer API**     | Subscribe to observer events |
| **Viewport API**     | Register overlay/conduit     |
| **Notification API** | Notification Center          |
| **Settings API**     | Workspace settings           |

---

## 16. Constraints

| Constraint                 | Descrição                          |
| -------------------------- | ---------------------------------- |
| **No cognitive logic**     | DEV04R1                            |
| **No memory in plugin**    | Core SDK MemoryService             |
| **No reasoning in plugin** | Core SDK ReasoningService          |
| **RhinoCommon scoped**     | adapters/ only — DEV04R10          |
| **Constitution**           | Human authorship — L5 gates in UI  |
| **Replaceable**            | DEV04R12                           |
| **Offline**                | Degraded UI — no fake intelligence |

---

## 17. Anti-Patterns

| Anti-pattern                        | Violation | Correctivo                |
| ----------------------------------- | --------- | ------------------------- |
| **LLM call in panel**               | DEV04R1   | Runtime → Core SDK        |
| **KG write in command**             | DEV04R3   | Knowledge API via Runtime |
| **Direct IReasoningService**        | DEV04R11  | Runtime query             |
| **RhinoCommon in ViewModel**        | DEV04R10  | Adapter                   |
| **Skip Observer**                   | DEV04R4   | Observer Registry         |
| **Blocking UI thread**              | DEV04P11  | Async + cancel            |
| **Hardcoded layout**                | DEV04R8   | Workspace Registry        |
| **Business rules in adapter**       | DEV04R1   | Core SDK                  |
| **Plugin couples Core SDK version** | DEV04R12  | Public API only           |
| **Silent long operation**           | DEV04R6   | Progress + cancel         |
| **Panel without dynamic update**    | DEV04R7   | Reactive bindings         |

---

## 18. Future Evolution

| Horizon                           | Capability                 |
| --------------------------------- | -------------------------- |
| **Grasshopper panel integration** | DEV-05 bridge              |
| **Rhino 9**                       | SDK update path            |
| **Mac ARM native**                | Eto + adapter parity       |
| **Voice input**                   | Chat panel extension       |
| **AR viewport overlay**           | Viewport API extension     |
| **Collaborative session**         | Multi-user Runtime session |
| **Package Manager publish**       | Automated release          |

**Frozen:** DEV04R1–12, official panels §5.2, main panel zones §6.1, commands §10.4, observers §10.3, toolbars §10.1, RPG Graph schema.

---

## 19. Integration

### 19.1 Development stack

| Documento                                                                             | Integração                                    |
| ------------------------------------------------------------------------------------- | --------------------------------------------- |
| CA-01 → CA-06                                                                         | Via Runtime → Core SDK — plugin displays only |
| [Monorepo Architecture](MONOREPO_ARCHITECTURE.md) DEV-01                              | `apps/rhino-plugin/`                          |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV-02                              | Intelligence source                           |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV-03                                | Execution host — DEV04R2                      |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md) DEV-20      | User → Execution Plan — DEV20R3               |
| [Rhino Intelligence Engine](../ai/RHINO_INTELLIGENCE_ENGINE.md)                       | RIE in Core SDK — not plugin                  |
| [Rhino & Grasshopper Copilot Framework](../ai/RHINO_GRASSHOPPER_COPILOT_FRAMEWORK.md) | Product identity                              |

### 19.2 Future integrations

| Component              | Relationship                            |
| ---------------------- | --------------------------------------- |
| **Grasshopper Plugin** | DEV-05 — shared Runtime session         |
| **Desktop app**        | Alternative presentation — same Runtime |
| **packages/rhino/**    | Domain adapters consumed by Core SDK    |

### 19.3 Ownership matrix

| Topic                         | Owner                |
| ----------------------------- | -------------------- |
| **Rhino plugin architecture** | **DEV04 (this doc)** |
| **Rhino Plugin Graph schema** | **DEV04** (`RPG_*`)  |
| **Cognitive intelligence**    | DEV02 Core SDK       |
| **Runtime hosting**           | DEV03                |
| **Rhino domain knowledge**    | RIE — Core SDK       |
| **Product UX identity**       | Copilot Framework    |

---

## 20. Epilogue

O Rhino torna-se **oficialmente a primeira interface nativa** do PE AI Studio — não porque a inteligência vive aqui, mas porque **a experiência do arquitecto vive aqui**.

O plugin é fino, reactivo, observável e substituível. Traduz cliques, selecções e conversas em intenções que o Runtime entrega ao Core SDK. Devolve respostas, sugestões e geometria preview como experiência — nunca como raciocínio embutido.

Quando o Grasshopper, o desktop e a cloud seguirem o mesmo padrão, o utilizador não notará a arquitectura — notará **consistência**. A mesma inteligência, em qualquer superfície.

> _"O Plugin Rhino do PE AI Studio não contém inteligência. Ele materializa a experiência do utilizador, conectando o ambiente do Rhino ao Runtime e ao Core SDK através de interfaces públicas, preservando a separação entre apresentação, execução e cognição."_

---

## Document History

| Version | Date       | Author                   | Changes                                             |
| ------- | ---------- | ------------------------ | --------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Rhino Plugin Architecture — DEV04-PEAI-2026 |

## Related Documents

| Document                                                                                      | Relationship                    |
| --------------------------------------------------------------------------------------------- | ------------------------------- |
| [Development Index](README.md)                                                                | Navigation                      |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                               | Host — DEV03                    |
| [Rhino Observer Architecture](RHINO_OBSERVER_ARCHITECTURE.md)                                 | Sensory layer — DEV05           |
| [Rhino Command Engine Architecture](RHINO_COMMAND_ENGINE_ARCHITECTURE.md)                     | Motor layer — DEV06             |
| [Rhino Autonomous Agent Architecture](../architecture/RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md) | AUT-RH host integration — AUT02 |
| [Rhino Context Synchronization Architecture](RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)   | Context bridge — DEV07          |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                     | Second native platform — DEV08  |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)                                             | Intelligence — DEV02            |
| [Human Interaction Architecture](HUMAN_INTERACTION_ARCHITECTURE.md)                           | Plugin channel adapter — DEV29  |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md)                     | User → Execution Plan — DEV20   |
| [Planning Architecture](PLANNING_ARCHITECTURE.md)                                             | Execution Plan → tasks — DEV21  |
| [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md)                                 | Task dispatch — DEV22           |
| [Rhino Intelligence Engine](../ai/RHINO_INTELLIGENCE_ENGINE.md)                               | RIE domain                      |
| [Rhino & Grasshopper Copilot Framework](../ai/RHINO_GRASSHOPPER_COPILOT_FRAMEWORK.md)         | Product identity                |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                            | tests/rhino/                    |

## Plugin Pipeline

```
Rhino event → Observer → Controller → Runtime → Core SDK
    → DTO → Binding → Panel / Viewport update
```
