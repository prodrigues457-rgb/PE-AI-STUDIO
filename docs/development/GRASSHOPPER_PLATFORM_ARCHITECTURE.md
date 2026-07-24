# Grasshopper Platform Architecture

## Grasshopper Platform — Segunda Interface Nativa PE AI Studio

| Field                | Value                                                                                                           |
| -------------------- | --------------------------------------------------------------------------------------------------------------- |
| **Document ID**      | DEV08-PEAI-2026                                                                                                 |
| **Version**          | 1.0                                                                                                             |
| **Status**           | **Active — Maximum Grasshopper Platform Authority**                                                             |
| **Owner**            | Chief Software Architect · Chief Product Architect                                                              |
| **Co-owners**        | CTO · Chief AI Architect                                                                                        |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                             |
| **Parent authority** | [Monorepo Architecture](MONOREPO_ARCHITECTURE.md) DEV01 · [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV03 |
| **Rhino symmetry**   | [Rhino Plugin Architecture](RHINO_PLUGIN_ARCHITECTURE.md) DEV04–DEV07 — symmetric platform pattern              |
| **Product identity** | [Rhino & Grasshopper Copilot Framework](../ai/RHINO_GRASSHOPPER_COPILOT_FRAMEWORK.md)                           |
| **Engine companion** | `packages/grasshopper/` — GHIE domain logic in **Core SDK**, not Platform                                       |
| **Last Reviewed**    | 2026-07-23                                                                                                      |
| **Horizon**          | Permanent — evolves via ADR + versioned amendment only                                                          |
| **Nature**           | **Presentation + integration layer** — parametric visual programming — not cognition                            |

**Autoridade:** Este documento define **oficialmente a Grasshopper Platform** do PE AI Studio — a **segunda plataforma nativa** e camada de integração entre o ambiente Grasshopper e a Plataforma Cognitiva.

**Distinção inviolável:**

| Documento                                                 | Pergunta                                     | Escopo                                              |
| --------------------------------------------------------- | -------------------------------------------- | --------------------------------------------------- |
| **Grasshopper Platform (este doc)**                       | _Como integrar PE AI Studio no Grasshopper?_ | Canvas, definições, painéis, módulos especializados |
| [Rhino Plugin Architecture](RHINO_PLUGIN_ARCHITECTURE.md) | _Como integrar no Rhino?_                    | Primeira plataforma nativa — DEV04                  |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)           | _Como hospedar Core SDK?_                    | Runtime Host — DEV03                                |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)         | _Onde vive a inteligência?_                  | Serviços cognitivos — DEV02                         |

**Regras de isolamento:**

- Platform **NÃO** implementa inteligência cognitiva — DEV08R1
- Platform **NÃO** executa raciocínio — **NÃO** mantém memória — DEV08R1, DEV08R8
- Toda inteligência permanece **exclusivamente no Core SDK**
- Toda comunicação via **Runtime** — DEV08R2
- Grasshopper SDK isolado em **Adapters** — symmetric to DEV04R10

---

## Princípio Fundamental

A Grasshopper Platform **não contém inteligência**.

Não executa raciocínio.  
Não mantém memória cognitiva.  
Não implementa regras de negócio.

Fornece **integração**, **apresentação**, **observação** e **execução especializada** para definições paramétricas — conectando o editor visual ao Runtime e ao Core SDK.

---

## Princípio Arquitetural Oficial

> _"A Grasshopper Platform constitui a camada de integração especializada entre o ambiente de programação visual e a Plataforma Cognitiva do PE AI Studio. Sua responsabilidade é hospedar a experiência paramétrica, preservando integralmente a separação entre cognição, execução, integração e apresentação."_

---

## Official Artifacts

| Artefacto               | Definição                                          |
| ----------------------- | -------------------------------------------------- |
| **Platform Manifest**   | Versão, dependências Runtime/SDK, painéis, módulos |
| **Component Registry**  | Componentes GH registados — PE AI + extensões      |
| **Definition Registry** | Definições abertas — ids, paths, graph refs        |
| **Package Registry**    | Packages GH instalados — referência cognitiva      |
| **Panel Registry**      | Painéis oficiais — §5.2                            |
| **Execution Registry**  | Execuções canvas — estado, solução                 |
| **Canvas Registry**     | Canvases activos — document binding                |
| **Platform Report**     | Relatório consolidado — sessões, execuções, erros  |

---

## Official Platform Graph

O **Grasshopper Platform Graph (GPG Graph)** — node type `GPG_*`:

```
Grasshopper
    ↓
Grasshopper Platform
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

**Regra:** toda operação **requer** Execution Trace via Runtime — DEV08R11.

---

## Official Stack

```
Grasshopper
    ↓
Grasshopper Platform (DEV08 — this doc)
    ↓
Language SDK (C#)
    ↓
Runtime (DEV03)
    ↓
Core SDK (DEV02)
    ↓
Knowledge → Memory → Reasoning → Planning
```

---

## Rhino Symmetry

| Rhino (DEV04–07)       | Grasshopper Platform (DEV08)               |
| ---------------------- | ------------------------------------------ |
| `apps/rhino-plugin/`   | `apps/grasshopper-platform/`               |
| Plugin Bootstrap       | Platform Bootstrap                         |
| Observers (DEV14)      | `observers/` — GH canvas events            |
| Context Sync (DEV15)   | `context-sync/` — definition graph context |
| Command Engine (DEV16) | `command-engine/` — canvas mutations       |
| Viewport overlays      | Canvas overlays + node highlighting        |
| PEAI* commands         | Platform actions via Runtime               |

**DEV08R12:** Arquitectura **simétrica** ao Rhino sempre que aplicável — módulos independentes, mesmas fronteiras Runtime/Core SDK.

---

## 1. Mission

Transformar o Grasshopper numa **interface cognitiva para modelagem paramétrica** — permitindo que a inteligência do PE AI Studio **compreenda**, **gere**, **analise**, **modifique** e **explique** definições visuais **sem incorporar lógica cognitiva** na camada de integração.

**Objectivos:**

1. Grasshopper como **segunda plataforma nativa** — paridade com Rhino
2. Thin client — zero cognição na Platform
3. Definições como **grafos dirigidos** — DEV08R4
4. Integração nativa com Canvas — observação contínua
5. Módulos especializados independentes — DEV08R7
6. Mesmo Runtime e Core SDK que Rhino — reutilização total

---

## 2. Vision

**Visão:** A Grasshopper Platform converte o editor visual num **ambiente colaborativo** entre o utilizador e uma inteligência especializada em **Design Computacional**.

O utilizador deixa de construir apenas definições. Passa a **colaborar continuamente** com agentes especializados — geração, análise, optimização, explicação de grafos.

| Dimensão             | Estado alvo                              |
| -------------------- | ---------------------------------------- |
| **Thin client**      | DEV08R1 — no cognition in platform       |
| **Node based**       | Canvas = directed graph — DEV08R4        |
| **Event driven**     | Observers + Runtime events               |
| **Graph oriented**   | Definition, generation, analysis modules |
| **Observable**       | Execution + canvas telemetry — DEV08R5   |
| **Incremental sync** | Context sync — DEV08R6                   |
| **Extensible**       | Component Registry, packages             |
| **Deterministic**    | Same definition state → same sync output |

---

## 3. Development Principles

### 3.1 Platform qualities (DEV08P1–12)

| ID           | Princípio                                                              |
| ------------ | ---------------------------------------------------------------------- |
| **DEV08P1**  | **Thin client** — presentation + integration only                      |
| **DEV08P2**  | **Zero cognitive logic** — DEV08R1                                     |
| **DEV08P3**  | **Platform independent** — context model reusable — DEV07R12 alignment |
| **DEV08P4**  | **Reactive** — UI updates on canvas/solution change                    |
| **DEV08P5**  | **Event driven** — observers publish canonical events                  |
| **DEV08P6**  | **Node based** — components as graph nodes                             |
| **DEV08P7**  | **Graph oriented** — definitions as directed graphs — DEV08R4          |
| **DEV08P8**  | **Observable** — execution, canvas, diagnostics                        |
| **DEV08P9**  | **Extensible** — components, panels, packages                          |
| **DEV08P10** | **Async** — non-blocking canvas operations                             |
| **DEV08P11** | **Deterministic** — sync and trace reproducibility                     |
| **DEV08P12** | **Auditable** — Execution Trace — DEV08R11                             |

### 3.2 Inviolable rules (DEV08R1–12)

| ID           | Regra                                                                                                                                            |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| **DEV08R1**  | **Nenhuma lógica cognitiva poderá existir na Platform**                                                                                          |
| **DEV08R2**  | **Toda comunicação ocorre através do Runtime**                                                                                                   |
| **DEV08R3**  | **Toda integração utiliza apenas APIs públicas**                                                                                                 |
| **DEV08R4**  | **Toda definição é tratada como um grafo dirigido**                                                                                              |
| **DEV08R5**  | **Toda execução é observável**                                                                                                                   |
| **DEV08R6**  | **Toda sincronização é incremental**                                                                                                             |
| **DEV08R7**  | **Toda funcionalidade especializada em módulos independentes** — Observer, Context Sync, Command Engine, Definition, Generation, Analysis, Debug |
| **DEV08R8**  | **A Platform deve permanecer desacoplada do Core SDK**                                                                                           |
| **DEV08R9**  | **Toda integração deverá suportar evolução independente**                                                                                        |
| **DEV08R10** | **Nenhum módulo poderá violar a separação entre apresentação, integração, execução e cognição**                                                  |
| **DEV08R11** | **Toda operação deverá gerar Execution Trace**                                                                                                   |
| **DEV08R12** | **A arquitectura deverá permanecer simétrica à arquitectura oficial do Rhino sempre que aplicável**                                              |

---

## 4. Repository Architecture

### 4.1 Package location

```
apps/grasshopper-platform/
```

Companion domain package (Grasshopper intelligence — **Core SDK**, not Platform):

```
packages/grasshopper/     # GHIE domain — invoked via Core SDK only
```

**Transitional note:** [Monorepo Architecture](MONOREPO_ARCHITECTURE.md) may reference `grasshopper-plugin/` until physical migration — **DEV08 authority** is `grasshopper-platform/`.

### 4.2 Build outputs

| Output                 | Format               |
| ---------------------- | -------------------- |
| **PeAiStudio.gha**     | Grasshopper assembly |
| **PeAiStudio.GH.pdb**  | Symbols              |
| Platform Manifest JSON | CI artifact          |

### 4.3 Dependencies (allowed)

| Dependency                      | Purpose                                   |
| ------------------------------- | ----------------------------------------- |
| **Grasshopper SDK**             | Adapters + components layer only          |
| **RhinoCommon**                 | Via adapters when GH requires doc context |
| **Eto.Forms**                   | Cross-platform UI panels                  |
| **sdk/csharp**                  | Runtime + Core SDK public API             |
| **Newtonsoft/System.Text.Json** | Serialization — DTOs only                 |

**Forbidden:** Direct Core SDK internal assemblies, OpenAI SDK, KG client, reasoning engines, memory stores.

---

## 5. Package Architecture

**Autoridade expandida (definition model):** [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md) — DEV09 — schema canónico GDM; parser em `definition/`.

**Autoridade expandida (lifecycle):** [Grasshopper Definition Lifecycle Architecture](GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md) — DEV11 — state machine, versioning, recovery.

**Autoridade expandida (execution):** [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md) — DEV12 — resolução computacional GDM.

**Autoridade expandida (components):** [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) — DEV13 — representação canónica de componentes; adapters em `adapters/`.

**Autoridade expandida (observers):** [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md) — DEV14 — percepção canónica do canvas; implementação em `observers/`.

**Autoridade expandida (context sync):** [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) — DEV15 — Parametric Context Model; implementação em `context-sync/`.

**Autoridade expandida (command engine):** [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) — DEV16 — mutações transaccionais do canvas; implementação em `command-engine/`.

**Autoridade expandida (generation):** [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) — DEV17 — síntese GDM · PCM · PSG; lógica em `packages/grasshopper/generation/`; UI bridge em `generation/`.

**Autoridade expandida (analysis):** [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) — DEV18 — avaliação GDM · PSG; lógica em `packages/grasshopper/analysis/`; UI bridge em `analysis/`.

**Autoridade expandida (debug):** [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) — DEV19 — diagnóstico paramétrico; lógica em `packages/grasshopper/debug/`; UI bridge em `debugging/`.

### 5.1 Official directory structure

```
apps/grasshopper-platform/
├── bootstrap/              # Platform Bootstrap — OnLoad, OnUnload
├── ui/                     # Shared UI components, styles
├── components/             # PE AI GH components — thin wrappers
├── ribbons/                # Ribbon / menu integration
├── panels/                 # Dockable panels — official list §5.2
├── observers/              # Canvas, solution, document observers
├── adapters/               # Grasshopper SDK isolation
├── context-sync/           # Definition graph → cognitive context
├── command-engine/         # Canvas mutations — add/remove/wire nodes
├── definition/             # GH → GDM parser — [Definition Model](GRASSHOPPER_DEFINITION_MODEL.md) DEV09
├── generation/             # Generation UI bridge — Runtime only
├── analysis/               # Analysis UI bridge — Runtime only
├── debugging/              # Debug overlays, component diagnostics
├── services/               # Thin facades → Runtime API only
├── events/                 # Platform-local UI events (not cognitive)
├── telemetry/              # Telemetry Manager
├── diagnostics/            # Diagnostics Manager
├── logging/                # Platform logging — session correlation
├── settings/               # Settings Manager — persisted
└── localization/           # i18n resources
```

### 5.2 Official panels

| Panel ID         | Purpose                                        |
| ---------------- | ---------------------------------------------- |
| **PE AI Studio** | **Main panel** — chat, timeline, state, agents |
| **Definitions**  | Open definitions, graph summary, switch active |
| **Components**   | Component Registry browse — packages           |
| **Knowledge**    | KG browse — read via Runtime                   |
| **Memory**       | Memory browse — read via Runtime               |
| **Agents**       | Active agents — MAOA view                      |
| **Workflows**    | Workflow status                                |
| **Analysis**     | Analysis results, graph metrics                |
| **Generation**   | Generate / modify definition intents           |
| **Optimization** | Optimization runs, parameters                  |
| **Validation**   | Validation reports, constraint gates           |
| **History**      | Decision / interaction history                 |
| **Diagnostics**  | Health, execution timeline                     |
| **Settings**     | Platform + workspace settings                  |
| **Developer**    | Manifest, registries, dev tools                |

### 5.3 Main components

| Component                 | Responsibility                               |
| ------------------------- | -------------------------------------------- |
| **Platform Bootstrap**    | GH add-on lifecycle — load/unload            |
| **Runtime Connector**     | Boot Runtime, health — DEV08R2               |
| **SDK Connector**         | C# SDK facade — public API only — DEV08R3    |
| **Canvas Controller**     | Active canvas, zoom, focus, overlays         |
| **Definition Controller** | Active definition, graph identity — DEV08R4  |
| **Document Controller**   | GH document ↔ Runtime session binding        |
| **Selection Controller**  | Selected nodes/wires → intent payload        |
| **Execution Controller**  | Solution events, recompute — DEV08R5         |
| **Node Controller**       | Node CRUD coordination — via command-engine  |
| **Connection Controller** | Wire CRUD coordination — via command-engine  |
| **Component Registry**    | PE AI + tracked third-party components       |
| **Package Manager**       | Installed GH packages — metadata for context |
| **Notification Center**   | Toasts, alerts                               |
| **Diagnostics Manager**   | Platform Report, health                      |
| **Telemetry Manager**     | Usage, execution metrics                     |
| **Settings Manager**      | Persist config                               |

### 5.4 Specialized modules — DEV08R7

| Module              | Responsibility                              | Rhino symmetry                                                            |
| ------------------- | ------------------------------------------- | ------------------------------------------------------------------------- |
| **observers/**      | Canvas, solution, wire events → canonical   | [Grasshopper Observer](GRASSHOPPER_OBSERVER_ARCHITECTURE.md) DEV14        |
| **context-sync/**   | Definition graph → Parametric Context Model | [Context Sync](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) DEV15 |
| **command-engine/** | Mutate canvas — transactional               | [Command Engine](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) DEV16        |
| **definition/**     | GH → GDM parser, normalizer — DEV09         | —                                                                         |
| **generation/**     | UI for auto-definition — Runtime bridge     | [Generation Engine](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) DEV17  |
| **analysis/**       | Performance, topology analysis UI           | [Analysis Engine](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV18      |
| **debugging/**      | Component errors, wire diagnostics          | [Debug Engine](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) DEV19            |

Each module **must not** import cognitive services — DEV08R10.

---

## 6. Application Architecture

### 6.1 Base capabilities

| Capability                             | Implementation                                                                                   |
| -------------------------------------- | ------------------------------------------------------------------------------------------------ |
| **Integração nativa com Canvas**       | Canvas Controller + adapters                                                                     |
| **Múltiplas definições**               | Definition Registry — per-definition session                                                     |
| **Monitorização contínua da execução** | Execution Controller + observers — DEV08R5                                                       |
| **Sincronização contextual**           | context-sync/ — incremental — DEV08R6                                                            |
| **Comunicação bidireccional Runtime**  | Runtime Connector — DEV08R2                                                                      |
| **Geração automática de definições**   | generation/ → Runtime → [Generation Engine](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) DEV17 |
| **Explicação de grafos**               | Analysis panel — DTO from Core SDK                                                               |
| **Análise de desempenho**              | analysis/ → Runtime → [Analysis Engine](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV18       |
| **Diagnóstico de componentes**         | debugging/ → Runtime → [Debug Engine](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) DEV19            |

### 6.2 Main panel — PE AI Studio (official)

| Zone                  | Content                                   |
| --------------------- | ----------------------------------------- |
| **Chat Cognitivo**    | Intent → Runtime → Core SDK — streaming   |
| **Timeline**          | Execution Timeline — DEV08R11             |
| **Estado do Runtime** | Ready / Running / Waiting                 |
| **Definição Actual**  | Active definition — Definition Controller |
| **Canvas State**      | Solution phase, errors count              |
| **Agentes Activos**   | Agent list via Runtime                    |
| **Geração / Análise** | Quick actions — generation/, analysis/    |
| **Histórico**         | Recent interactions                       |
| **Notificações**      | Notification Center                       |

### 6.3 User interaction flow

```
User action (chat, canvas select, generate)
    → Observer / Controller (if GH event)
    → Platform services facade
    → Runtime Connector (command/query)
    → Runtime → Core SDK
    → DTO response
    → UI bindings → Panel / Canvas update
    → Execution Trace logged — DEV08R11
```

### 6.4 Definition as directed graph — DEV08R4

Every Grasshopper definition is modeled as a **[Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md) (GDM)** directed graph — DEV09 authority:

```
Nodes (components) + Edges (wires) + Groups + Metadata
    → Canonical Definition Graph DTO
    → context-sync/ → Context Model
    → Core SDK — Reasoning, Planning, Generation
```

**Rule:** No implicit graph inference in Platform — explicit nodes and edges only.

---

## 7. SDK Architecture

### 7.1 Connection pattern

```
Platform Bootstrap.OnLoad()
    → RuntimeConnector.Initialize(sdk/csharp)
    → RuntimeHost.boot()
    → RuntimeReady event
    → Panels + Canvas bind to Runtime public API
```

### 7.2 Allowed SDK calls

| API                      | Platform use                    |
| ------------------------ | ------------------------------- |
| **Runtime API**          | Boot, session, health — DEV08R2 |
| **Session API**          | Per definition / document       |
| **Project API**          | Open, get                       |
| **Plugin API**           | Platform registration           |
| **Public Core SDK DTOs** | Display only — via queries      |

**DEV08R8:** Platform **never** calls Core SDK internal services directly.

---

## 8. Runtime Architecture

### 8.1 Platform registration

```
Runtime.load_plugin("grasshopper", manifest)
    → PlatformLoaded event
    → Session can bind to active GH document / definition
```

### 8.2 Session per definition

| GH state             | Runtime binding                         |
| -------------------- | --------------------------------------- |
| Definition opened    | Session created or attached             |
| Definition closed    | Session closed — snapshot optional      |
| Active canvas switch | Document Controller switches context    |
| Solution finished    | Observer → context-sync delta — DEV08R6 |

### 8.3 Bidirectional communication — DEV08R2

| Direction              | Path                                                  |
| ---------------------- | ----------------------------------------------------- |
| **Platform → Runtime** | Intents, queries, command requests                    |
| **Runtime → Platform** | Approved commands → command-engine/; DTO updates → UI |

---

## 9. Module Boundaries

### 9.1 Layer diagram

```
UI (panels, canvas overlays)     → bindings only
Controllers                        → services facades
Services                           → Runtime Connector only
Adapters                           → Grasshopper SDK only here
observers/                         → adapters + canonical events
context-sync/                      → events → Context Model DTOs
command-engine/                    → Runtime commands → canvas mutations
definition/ generation/ analysis/  → specialized bridges — no cognition
```

### 9.2 Adapter pattern

| Adapter              | Isolates                   |
| -------------------- | -------------------------- |
| **CanvasAdapter**    | GH_Canvas operations       |
| **DocumentAdapter**  | GH_Document read/write     |
| **ComponentAdapter** | IGH_Component instances    |
| **ParameterAdapter** | Params, data trees         |
| **WireAdapter**      | Connections                |
| **SolutionAdapter**  | Solution events, recompute |

**Rule:** Only `adapters/` imports Grasshopper SDK types beyond bootstrap/components registration.

### 9.3 Context sync — DEV08R6

Reuses [Rhino Context Synchronization](RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) **patterns** (DEV07) — GH-specific mappers and **Parametric Context Model** authority in [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) DEV15:

- Definition Graph → Entity Graph
- Component instances → entities
- Wires → relationships
- Data trees → metadata (not full payload unless requested via Runtime)

---

## 10. Dependency Rules

### 10.1 Dependency matrix

| From            | To                             | Allowed           |
| --------------- | ------------------------------ | ----------------- |
| Platform UI     | Services facades               | Yes               |
| Services        | Runtime Connector              | Yes — DEV08R2     |
| command-engine/ | adapters/                      | Yes               |
| context-sync/   | observers/ events              | Yes               |
| Platform        | Core SDK                       | **No** — DEV08R8  |
| generation/     | LLM directly                   | **No** — DEV08R1  |
| Any module      | Another module cognitive logic | **No** — DEV08R10 |

### 10.2 Observers (official)

**Autoridade expandida:** [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md) — DEV14 — schema completo, pipelines e registries. DEV08 **hospeda** o módulo; DEV14 define comportamento.

| Observer              | Events                                      |
| --------------------- | ------------------------------------------- |
| **CanvasObserver**    | CanvasOpened, CanvasClosed                  |
| **DocumentObserver**  | DocumentAdded, DocumentRemoved              |
| **SolutionObserver**  | SolutionStart, SolutionEnd, SolutionExpired |
| **NodeObserver**      | ObjectAdded, ObjectDeleted, ObjectChanged   |
| **WireObserver**      | WireConnected, WireDisconnected             |
| **SelectionObserver** | SelectionChanged                            |
| **ParameterObserver** | ParameterChanged                            |
| **ClusterObserver**   | Cluster changes                             |
| **GroupObserver**     | Group changes                               |
| **FileObserver**      | Definition saved, loaded                    |

Observers publish **canonical events** — same pattern as [Rhino Observer](RHINO_OBSERVER_ARCHITECTURE.md) DEV05 — full specification in [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md) DEV14 — consumed by context-sync/ and Runtime.

### 10.3 Official PE AI components (thin)

| Component category | Purpose                        |
| ------------------ | ------------------------------ |
| **PEAI_Intent**    | Submit intent to Runtime       |
| **PEAI_Context**   | Display context snapshot ref   |
| **PEAI_Generate**  | Trigger generation via Runtime |
| **PEAI_Analyze**   | Trigger analysis via Runtime   |
| **PEAI_Validate**  | Trigger validation via Runtime |

Components are **thin wrappers** — no cognitive logic — DEV08R1.

---

## 11. Coding Standards

| Standard       | Rule                                                    |
| -------------- | ------------------------------------------------------- |
| **Namespace**  | `PeAiStudio.GrasshopperPlatform.<area>`                 |
| **UI thread**  | GH canvas thread rules — async with marshaling          |
| **Components** | Inherit GH standards — minimal logic in `SolveInstance` |
| **Adapters**   | Interface in `adapters/contracts/` — mockable           |
| **ViewModels** | No Runtime calls — Services facades only                |
| **DTOs**       | From SDK only — never map domain entities               |
| **Graph IDs**  | Stable node id per component instance — DEV08R4         |
| **Logging**    | `session_id` + `definition_id` + `execution_trace_id`   |
| **Errors**     | User-friendly + Diagnostics Report detail               |

---

## 12. Testing Strategy

**Location:** `tests/grasshopper/`

| Test type       | Scope                                               |
| --------------- | --------------------------------------------------- |
| **Unit**        | Adapters (mocked GH), ViewModels, graph DTO mappers |
| **Integration** | Services → mocked Runtime; context-sync delta chain |
| **Graph unit**  | Definition → Entity Graph mapping                   |
| **GH harness**  | Component smoke — nightly                           |
| **Compliance**  | DEV08R1–R12                                         |
| **Symmetry**    | Parity checks with `tests/rhino/` patterns          |

---

## 13. Build Pipeline

```
[1] Restore NuGet — sdk/csharp, Grasshopper SDK
[2] Build grasshopper-platform Release
[3] Sign (release channel)
[4] Generate Platform Manifest
[5] Package .gha + manifest
[6] Platform Report
```

CI: build matrix Windows/macOS; unit tests without GH; optional GH integration nightly.

---

## 14. Release Strategy

| Artifact                  | Policy                                           |
| ------------------------- | ------------------------------------------------ |
| **Platform version**      | Semver — tracks Runtime major                    |
| **GH compatibility**      | Manifest declares Rhino/GH min versions          |
| **SDK bundle**            | Compatible Runtime + Core SDK range              |
| **Independent evolution** | DEV08R9 — Platform minor without Core SDK change |

Distribution: Yak package manager + direct `.gha` release asset.

---

## 15. Rules

### 15.1 Official pipelines

| Pipeline                  | Purpose                                                                                             |
| ------------------------- | --------------------------------------------------------------------------------------------------- |
| **Capture Pipeline**      | Observer events → canonical                                                                         |
| **Context Sync Pipeline** | Incremental definition context — DEV08R6                                                            |
| **Command Pipeline**      | Runtime → command-engine → canvas                                                                   |
| **Generation Pipeline**   | Runtime → [Generation Engine](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) DEV17 → Command Engine |
| **Analysis Pipeline**     | Runtime → [Analysis Engine](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV18 → report DTO display |
| **Debug Pipeline**        | Runtime → [Debug Engine](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) DEV19 → diagnostic DTO display   |
| **Telemetry Pipeline**    | Execution, canvas metrics — DEV08R5                                                                 |
| **Audit Pipeline**        | Execution Trace — DEV08R11                                                                          |

### 15.2 Public API (platform-facing)

| API                 | Purpose                           |
| ------------------- | --------------------------------- |
| **Platform API**    | Extension registration            |
| **Panel API**       | Register dockable panel           |
| **Component API**   | Register PE AI component          |
| **Observer API**    | Subscribe to canonical events     |
| **Canvas API**      | Overlays, node highlight          |
| **Definition API**  | Query active definition graph DTO |
| **Diagnostics API** | Platform Report, timeline         |

---

## 16. Constraints

| Constraint                   | Descrição                              |
| ---------------------------- | -------------------------------------- |
| **No cognitive logic**       | DEV08R1                                |
| **No memory in platform**    | Core SDK MemoryService                 |
| **No reasoning in platform** | Core SDK ReasoningService              |
| **GH SDK scoped**            | adapters/ + components/ only           |
| **Runtime only**             | DEV08R2                                |
| **Public API only**          | DEV08R3                                |
| **Rhino symmetry**           | DEV08R12 — same boundaries as DEV04–07 |
| **Constitution**             | Human authorship — L5 gates in UI      |

---

## 17. Anti-Patterns

| Anti-pattern                            | Violation  | Correctivo                                                                            |
| --------------------------------------- | ---------- | ------------------------------------------------------------------------------------- |
| **LLM in component SolveInstance**      | DEV08R1    | Runtime → Core SDK                                                                    |
| **KG write in panel**                   | DEV08R8    | Knowledge API via Runtime                                                             |
| **Direct IReasoningService**            | DEV08R8    | Runtime query                                                                         |
| **Grasshopper SDK in ViewModel**        | Boundaries | Adapter                                                                               |
| **Skip Observer**                       | DEV08R5    | Observer Registry                                                                     |
| **Full snapshot every wire change**     | DEV08R6    | Incremental delta                                                                     |
| **Implicit graph in Platform**          | DEV08R4    | Explicit Definition Graph DTO                                                         |
| **Cognitive generation in generation/** | DEV08R1    | [Generation Engine](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) DEV17 in packages/ |
| **Cognitive analysis in analysis/**     | DEV08R1    | [Analysis Engine](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV18 in packages/     |
| **Cognitive debug in debugging/**       | DEV08R1    | [Debug Engine](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) DEV19 in packages/           |
| **Platform couples Core SDK version**   | DEV08R9    | Public API only                                                                       |
| **Monolithic module**                   | DEV08R7    | Split observers, sync, command-engine                                                 |
| **Rhino-only context schema**           | DEV07R12   | Shared canonical context model                                                        |
| **Silent canvas mutation**              | DEV08R11   | Execution Trace                                                                       |

---

## 18. Future Evolution

| Horizon                        | Capability                             |
| ------------------------------ | -------------------------------------- |
| **Revit / AutoCAD platforms**  | Same DEV08 pattern — new apps/         |
| **Cross-platform definitions** | Rhino ↔ GH shared project context      |
| **Live collaboration**         | Multi-user canvas — Runtime session    |
| **Component marketplace**      | Package Registry + verified components |

**Frozen:** DEV08R1–12, directory §5.1, panels §5.2, components §5.3, modules §5.4, GPG Graph schema, artifacts.

---

## 19. Integration

### 19.1 Development stack

| Documento                                                                                                      | Integração                                 |
| -------------------------------------------------------------------------------------------------------------- | ------------------------------------------ |
| [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md) CA-01                                      | Cognitive consumer of definition context   |
| [Knowledge Graph Architecture](../architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md) CA-02                          | Entity graph alignment                     |
| [Memory Architecture](../architecture/MEMORY_ARCHITECTURE.md) CA-03                                            | Episodic ingest from GH events             |
| [Reasoning Architecture](../architecture/REASONING_ARCHITECTURE.md) CA-04                                      | Graph reasoning input                      |
| [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) CA-06                        | OS cycle — second native platform          |
| [Monorepo Architecture](MONOREPO_ARCHITECTURE.md) DEV-01                                                       | `apps/grasshopper-platform/`               |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV-02                                                       | Intelligence — never called directly       |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md) DEV-20                               | User → Execution Plan — DEV20R3            |
| [Planning Architecture](PLANNING_ARCHITECTURE.md) DEV-21                                                       | Execution Plan → Execution Graph           |
| [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md) DEV-22                                           | Executes graph                             |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV-03                                                         | Host — DEV08R2                             |
| [Rhino Plugin Architecture](RHINO_PLUGIN_ARCHITECTURE.md) DEV-04                                               | First native platform — symmetry           |
| [Rhino Observer Architecture](RHINO_OBSERVER_ARCHITECTURE.md) DEV-05                                           | Observer pattern reference — CAD           |
| [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md) DEV-14                               | Observer authority — parametric            |
| [Rhino Command Engine Architecture](RHINO_COMMAND_ENGINE_ARCHITECTURE.md) DEV-06                               | CAD motor symmetry                         |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) DEV-16                   | Command authority — parametric             |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) DEV-17             | Generation authority — GDM · PCM · PSG     |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV-18                 | Analysis authority — GDM · PSG evaluation  |
| [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) DEV-19                       | Debug authority — parametric diagnosis     |
| [Rhino Context Synchronization Architecture](RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) DEV-07             | CAD context symmetry                       |
| [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) DEV-15 | Parametric context authority               |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md) DEV-09                                         | GDM schema — parser output                 |
| [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md) DEV-10                     | PSG — cognitive semantic layer             |
| [Grasshopper Definition Lifecycle Architecture](GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md) DEV-11       | Definition state machine                   |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md) DEV-12                 | Graph execution — platform adapters        |
| [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) DEV-13                   | Native → PCM adapters — Component Registry |
| [Rhino & Grasshopper Copilot Framework](../ai/RHINO_GRASSHOPPER_COPILOT_FRAMEWORK.md)                          | Product identity                           |
| Grasshopper SDK                                                                                                | Integration via adapters                   |

### 19.2 Ownership matrix

| Topic                      | Owner                              |
| -------------------------- | ---------------------------------- |
| **Grasshopper Platform**   | **DEV08 (this doc)**               |
| **Platform Graph schema**  | **DEV08** (`GPG_*`)                |
| **GH domain intelligence** | `packages/grasshopper/` — Core SDK |
| **Rhino Platform**         | DEV04–DEV07                        |
| **Decisions**              | DEV02 Core SDK                     |
| **Dispatch**               | DEV03 Runtime                      |

---

## 20. Epilogue

Rhino e Grasshopper não são dois produtos separados — são **duas linguagens** do mesmo sistema cognitivo. O arquitecto modela em superfícies; o designer computacional modela em grafos. A inteligência **não duplica** — **reutiliza** Runtime e Core SDK.

A Grasshopper Platform não pensa sobre parametrismo. **Hospeda** a experiência paramétrica, **observa** o canvas, **sincroniza** o grafo, **executa** o que a cognição aprova — e devolve ao utilizador um editor visual que **colabora** em vez de apenas calcular.

> _"A Grasshopper Platform constitui a camada de integração especializada entre o ambiente de programação visual e a Plataforma Cognitiva do PE AI Studio. Sua responsabilidade é hospedar a experiência paramétrica, preservando integralmente a separação entre cognição, execução, integração e apresentação."_

---

## Document History

| Version | Date       | Author                   | Changes                                                     |
| ------- | ---------- | ------------------------ | ----------------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Grasshopper Platform Architecture — DEV08-PEAI-2026 |

## Related Documents

| Document                                                                                                | Relationship                     |
| ------------------------------------------------------------------------------------------------------- | -------------------------------- |
| [Development Index](README.md)                                                                          | Navigation                       |
| [Rhino Plugin Architecture](RHINO_PLUGIN_ARCHITECTURE.md)                                               | Symmetric platform — DEV04       |
| [Rhino Context Synchronization Architecture](RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)             | CAD context symmetry — DEV07     |
| [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) | Parametric context — DEV15       |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md)                                         | GDM schema — DEV09               |
| [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)                     | PSG — DEV10                      |
| [Grasshopper Definition Lifecycle Architecture](GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md)       | Lifecycle — DEV11                |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)                 | Execution — DEV12                |
| [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md)                   | PCM — DEV13                      |
| [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md)                               | Observer — DEV14                 |
| [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) | Context Sync — DEV15             |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)                   | Command Engine — DEV16           |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md)             | Generation Engine — DEV17        |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md)                 | Analysis Engine — DEV18          |
| [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md)                       | Debug Engine — DEV19             |
| [Human Interaction Architecture](HUMAN_INTERACTION_ARCHITECTURE.md)                                     | Embedded channel adapter — DEV29 |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md)                               | Intent Orchestration — DEV20     |
| [Planning Architecture](PLANNING_ARCHITECTURE.md)                                                       | Planning — DEV21                 |
| [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md)                                           | Task Execution — DEV22           |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                                         | Host — DEV03                     |
| [Monorepo Architecture](MONOREPO_ARCHITECTURE.md)                                                       | Repo layout — DEV01              |
| [Rhino & Grasshopper Copilot Framework](../ai/RHINO_GRASSHOPPER_COPILOT_FRAMEWORK.md)                   | Product identity                 |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                                      | tests/grasshopper/               |

## Platform Pipeline

```
Grasshopper canvas → Observer → Context Sync → Runtime → Core SDK
    → Generation / Analysis decision → Runtime → Command Engine → canvas
    → Observer → … (continuous loop)
```
