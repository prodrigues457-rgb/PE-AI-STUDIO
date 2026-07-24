# Grasshopper Generation Engine Architecture

## Grasshopper Generation Engine — Síntese Paramétrica GDM · PCM · PSG

| Field                   | Value                                                                                                                                                                                                                                                           |
| ----------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**         | DEV17-PEAI-2026                                                                                                                                                                                                                                                 |
| **Version**             | 1.0                                                                                                                                                                                                                                                             |
| **Status**              | **Active — Maximum Grasshopper Generation Engine Authority**                                                                                                                                                                                                    |
| **Owner**               | Chief Software Architect · Chief AI Architect                                                                                                                                                                                                                   |
| **Co-owners**           | CTO · Chief Product Architect                                                                                                                                                                                                                                   |
| **Issued under**        | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                                                                                                                                                             |
| **Parent authority**    | [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV08 · [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV02                                                                                                                       |
| **Schema authority**    | [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md) DEV09 · [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) DEV13 · [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md) DEV10 |
| **Actuation alignment** | [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) DEV16 — GDM patch → canvas                                                                                                                                                |
| **Cognitive alignment** | [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md) GHIE — behavior spec                                                                                                                                                                |
| **Last Reviewed**       | 2026-07-23                                                                                                                                                                                                                                                      |
| **Horizon**             | Permanent — evolves via ADR + versioned amendment only                                                                                                                                                                                                          |
| **Nature**              | **Parametric synthesis layer** — intent → GDM + PSG — platform-independent — not canvas mutation                                                                                                                                                                |

**Autoridade:** Este documento define **oficialmente o Grasshopper Generation Engine** — transformação de **intenções cognitivas** em **definições paramétricas válidas** utilizando exclusivamente **GDM**, **PCM** e **PSG**.

**Distinção inviolável:**

| Documento                                                                             | Pergunta                                   | Escopo                                          |
| ------------------------------------------------------------------------------------- | ------------------------------------------ | ----------------------------------------------- |
| **Generation Engine (este doc)**                                                      | _Como sintetizar definições paramétricas?_ | GDM + PSG composition, validation               |
| [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md)           | _Como a IA deve pensar sobre GH?_          | Cognitive behavior — GHIE                       |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)                                     | _Onde nasce a intenção?_                   | Reasoning, planning — DEV02                     |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) | _Como aplicar no canvas?_                  | Transactions, mutations — DEV16                 |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md)                       | _Qual o schema de saída?_                  | GDM — DEV09                                     |
| [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)   | _Qual o significado gerado?_               | PSG — DEV10                                     |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md)             | _Onde está a UI?_                          | `generation/` bridge — DEV08 — **no cognition** |

**Regras de isolamento:**

- **Nenhuma** geração depende directamente da API Grasshopper — DEV17R7
- Toda comunicação **exclusivamente via Runtime** — DEV17R8
- Saída **sempre** GDM válido + PSG consistente — DEV17R1, DEV17R3
- Respeito **integral** a contratos PCM — DEV17R2
- Command Engine **aplica**; Generation Engine **compõe** — separação DEV16/DEV17

---

## Princípio Fundamental

O Grasshopper Generation Engine transforma **intenções cognitivas** — aprovadas e entregues via Runtime — em **artefactos paramétricos canónicos**: **GDM Definition**, **PSG** associado, metadados de rastreabilidade e relatório de geração.

Compreende **GDM**, **PCM** e **PSG** — não GUIDs Grasshopper, não tipos nativos GH, não canvas.

---

## Princípio Arquitetural Oficial

> _"O Grasshopper Generation Engine transforma intenções cognitivas em definições paramétricas por meio do GDM, PCM e PSG, preservando independência de plataforma, rastreabilidade e consistência estrutural."_

---

## Official Artifacts

| Artefacto                | Definição                                          |
| ------------------------ | -------------------------------------------------- |
| **Generation Manifest**  | Schema version, pipelines, component registry refs |
| **Generated Definition** | GDM Definition output — DEV17R1                    |
| **Generated PSG**        | PSG consistent with GDM — DEV17R3                  |
| **Generation Plan**      | Intent Planner output — explainable — DEV17R4      |
| **Composition Report**   | Graph Composer + Connection Planner summary        |
| **Validation Report**    | Validation Engine results — DEV17R10               |
| **Generation Audit**     | Conformidade DEV17R — traceability — DEV17R11      |
| **Generation Timeline**  | Ordered generation steps — DEV17R6                 |

---

## Official Generation Graph

O **Grasshopper Generation Graph (GGE Graph)** — node type `GGE_*`:

```
Cognitive Intent (Core SDK)
    ↓
Runtime
    ↓
Generation Engine (DEV17)
    ↓
GDM Definition + PSG
    ↓
Validation · Audit
    ↓
Runtime
    ↓
Command Engine (DEV16) · Lifecycle (DEV11) · Cognition (DEV02)
```

---

## Parametric Stack Position

| Layer         | DEV                  | Generation role                                   |
| ------------- | -------------------- | ------------------------------------------------- |
| Platform      | DEV08                | UI bridge — `generation/` — triggers Runtime only |
| **Synthesis** | **DEV17 Generation** | **Intent → GDM + PSG**                            |
| Structure     | DEV09 GDM            | **Output schema** — DEV17R1                       |
| Components    | DEV13 PCM            | Component Selector input — DEV17R2                |
| Semantics     | DEV10 PSG            | **Co-generated** — DEV17R3                        |
| Lifecycle     | DEV11                | Generated state on commit                         |
| Actuation     | DEV16                | Applies GDM patch to canvas                       |
| Cognition     | DEV02 + GHIE         | Intent via DEV20 Orchestration — not in engine    |

---

## 1. Mission

Gerar definições paramétricas **semanticamente correctas**, **estruturalmente válidas** e **compatíveis com o Runtime**.

**Objectivos:**

1. Autoridade oficial sobre geração paramétrica — DEV17R12
2. GDM válido em toda saída — DEV17R1
3. PCM contract compliance — DEV17R2
4. PSG consistente e explicável — DEV17R3, DEV17R4
5. Reproducibilidade — DEV17R5
6. Auditabilidade e rastreabilidade — DEV17R6, DEV17R11
7. Zero dependência GH API — DEV17R7
8. Runtime-only I/O — DEV17R8

---

## 2. Vision

**Visão:** Geração paramétrica deixa de ser ligação manual de componentes. Torna-se **composição declarativa** sobre GDM, capacidades PCM e operações semânticas PSG — independente de Grasshopper, Dynamo ou qualquer VPL.

| Dimensão                 | Estado alvo                                          |
| ------------------------ | ---------------------------------------------------- |
| **GDM-native**           | Output is canonical graph — not `.gh`                |
| **PCM-driven**           | Component Selector uses capabilities — not nicknames |
| **PSG-aligned**          | Semantic layer co-generated — DEV17R3                |
| **Explainable**          | Every definition traceable to intent — DEV17R4       |
| **Reproducible**         | Same intent + context → same GDM — DEV17R5           |
| **Validated**            | Validation Engine gate — DEV17R10                    |
| **Platform independent** | No GH types — DEV17R7                                |

---

## 3. Development Principles

### 3.1 Generation qualities (DEV17P1–10)

| ID           | Princípio                          |
| ------------ | ---------------------------------- |
| **DEV17P1**  | **GDM-first** — DEV17R1            |
| **DEV17P2**  | **PCM contract driven** — DEV17R2  |
| **DEV17P3**  | **PSG consistent** — DEV17R3       |
| **DEV17P4**  | **Explainable** — DEV17R4          |
| **DEV17P5**  | **Reproducible** — DEV17R5         |
| **DEV17P6**  | **Auditable** — DEV17R6, DEV17R11  |
| **DEV17P7**  | **Platform independent** — DEV17R7 |
| **DEV17P8**  | **Runtime mediated** — DEV17R8     |
| **DEV17P9**  | **Versionable** — DEV17R9          |
| **DEV17P10** | **Validatable** — DEV17R10         |

### 3.2 Inviolable rules (DEV17R1–12)

| ID           | Regra                                                               |
| ------------ | ------------------------------------------------------------------- |
| **DEV17R1**  | **Toda geração produz GDM válido**                                  |
| **DEV17R2**  | **Toda geração respeita PCM**                                       |
| **DEV17R3**  | **Toda geração produz PSG consistente**                             |
| **DEV17R4**  | **Toda definição pode ser explicada**                               |
| **DEV17R5**  | **Toda geração é reproduzível**                                     |
| **DEV17R6**  | **Toda geração é auditável**                                        |
| **DEV17R7**  | **Nenhuma lógica depende da API do Grasshopper**                    |
| **DEV17R8**  | **Runtime é o único canal de comunicação**                          |
| **DEV17R9**  | **Todo artefato é versionável**                                     |
| **DEV17R10** | **Toda geração suporta validação**                                  |
| **DEV17R11** | **Toda geração preserva rastreabilidade**                           |
| **DEV17R12** | **Este documento é a autoridade oficial sobre geração paramétrica** |

---

## 4. Repository Architecture

### 4.1 Code location

```
packages/grasshopper/
└── generation/                 # DEV17 authority
    ├── planner/                # Intent Planner
    ├── composer/               # Graph Composer, Connection Planner
    ├── selector/               # Component Selector — PCM registry
    ├── constraints/            # Constraint Resolver
    ├── patterns/               # Pattern Generator
    ├── builder/                # Definition Builder
    ├── validation/             # Validation Engine
    ├── optimization/           # Optimization Preprocessor
    ├── monitor/                # Generation Monitor
    ├── serialization/          # GDM + PSG serializers
    └── pipelines/              # Official pipelines §15.1

apps/grasshopper-platform/
└── generation/                 # DEV08 — UI bridge only — Runtime triggers
```

**Note:** Cognitive logic from [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md) informs **intent shape** — Generation Engine **materializes** GDM/PSG — does not replace GHIE reasoning policy.

### 4.2 Generation flow

```
Runtime receives GenerateIntent
    → Intent Pipeline
    → Planning Pipeline (Intent Planner)
    → Composition Pipeline (Graph Composer, Component Selector, Connection Planner)
    → Constraint Resolver + Pattern Generator
    → Definition Builder → GDM candidate
    → PSG build (DEV10 rules) → PSG candidate
    → Validation Pipeline — DEV17R10
    → Optimization Preprocessor (optional)
    → Serialization Pipeline — DEV17R9
    → Audit Pipeline — DEV17R6
    → Runtime delivers GeneratedDefinition DTO
    → Command Engine (apply) | Lifecycle (Generated) | Core SDK (explain)
```

### 4.3 Forbidden locations

- **No generation logic in** `apps/grasshopper-platform/generation/` — UI bridge only — DEV08R1
- **No GH SDK in** `packages/grasshopper/generation/`
- **No direct Core SDK calls from** generation/ — DEV17R8
- **No canvas mutation in** generation/ — DEV16 owns actuation

---

## 5. Package Architecture

### 5.1 Official components

| Component                     | Responsibility                                           |
| ----------------------------- | -------------------------------------------------------- |
| **Intent Planner**            | Decompose cognitive intent → generation plan — DEV17R4   |
| **Graph Composer**            | Assemble node graph skeleton — GDM structure             |
| **Component Selector**        | Map capabilities → PCM Component Types — DEV17R2         |
| **Connection Planner**        | Wire plan — ports, types, data flow                      |
| **Constraint Resolver**       | Satisfy structural + parametric constraints              |
| **Pattern Generator**         | Reusable subgraph patterns — clusters, modules           |
| **Definition Builder**        | Emit GDM Definition — DEV17R1                            |
| **Validation Engine**         | GDM schema, PCM ports, PSG consistency — DEV17R10        |
| **Optimization Preprocessor** | Graph simplification, redundancy removal — non-cognitive |
| **Generation Monitor**        | Progress, cancellation, metrics                          |

### 5.2 Output model (canonical)

| Output               | Schema owner | Required      |
| -------------------- | ------------ | ------------- |
| **GDM Definition**   | DEV09        | Yes — DEV17R1 |
| **PSG**              | DEV10        | Yes — DEV17R3 |
| **Generation Plan**  | DEV17        | Yes — DEV17R4 |
| **PCM refs used**    | DEV13        | Yes — audit   |
| **Generation Audit** | DEV17        | Yes — DEV17R6 |
| **Version metadata** | DEV17        | Yes — DEV17R9 |

### 5.3 Explainability model — DEV17R4

Every generated definition includes:

| Field                    | Description                    |
| ------------------------ | ------------------------------ |
| **Intent ID**            | Source cognitive intent        |
| **Decision ID**          | Core SDK decision ref          |
| **Plan steps**           | Intent Planner trace           |
| **Component rationale**  | PCM capability → selected type |
| **Connection rationale** | Data-flow justification        |
| **PSG semantic ops**     | Mapped operations — DEV10      |

---

## 6. Application Architecture

### 6.1 Intent → Definition pipeline

```
GenerateIntent (from Runtime)
    → Intent Pipeline — normalize, bind session/project/definition context
    → Planning Pipeline — Intent Planner
    → Composition Pipeline
        → Pattern Generator (optional templates)
        → Graph Composer — node ids, layout hints
        → Component Selector — PCM registry lookup
        → Connection Planner — port compatibility DEV17R2
        → Constraint Resolver
    → Definition Builder — GDM
    → PSG Interpreter (DEV10) — semantic layer DEV17R3
    → Validation Engine
    → Generation Monitor → Runtime progress events
    → Serialization + Audit
```

### 6.2 Post-generation dispatch

| Outcome                 | Consumer                                    |
| ----------------------- | ------------------------------------------- |
| **Validated GDM + PSG** | Runtime → Core SDK Memory/Knowledge         |
| **Apply to canvas**     | Runtime → Command Engine — GDM diff → DEV16 |
| **Lifecycle**           | Runtime → DEV11 Generated transition        |
| **Reject / revise**     | Runtime → Core SDK replanning               |

Generation Engine **never** calls Command Engine directly — DEV17R8.

### 6.3 Reproducibility — DEV17R5

Deterministic generation requires:

- Versioned **PCM registry** snapshot ref
- Versioned **GDM schema** version
- Versioned **PSG schema** version
- Stable **Intent Planner** seed when stochastic helpers used
- Immutable **Generation Plan** stored with output

---

## 7. SDK Architecture

**DEV17R8:** Generation Engine communicates **only via Runtime**.

| Direction                          | Allowed                              |
| ---------------------------------- | ------------------------------------ |
| Runtime → Generation Engine        | GenerateIntent, context refs         |
| Generation Engine → Runtime        | GeneratedDefinition, reports, errors |
| Generation Engine → Core SDK       | **No** direct                        |
| Generation Engine → GH API         | **No** — DEV17R7                     |
| Generation Engine → Command Engine | **No** — Runtime routes apply        |

DTOs published in `sdk/` — `PeAiStudio.Parametric.Generation.*`.

---

## 8. Runtime Architecture

### 8.1 Runtime Generation API

| Runtime (DEV03)            | Generation Engine (DEV17) |
| -------------------------- | ------------------------- |
| Generation Service facade  | Orchestrates pipelines    |
| Session + definition scope | Binds context             |
| Delivers to Command Engine | Post-validate apply path  |
| Progress events            | Generation Monitor        |

### 8.2 Integration with GHIE

| GHIE (behavior)          | DEV17 (implementation)                |
| ------------------------ | ------------------------------------- |
| Definition Graph concept | Graph Composer + PSG                  |
| Validated Definition     | Validation Engine output              |
| Cluster / Module policy  | Pattern Generator rules               |
| Human authorization gate | Runtime L5 token before apply — DEV16 |

---

## 9. State Management

### 9.1 Generation job states

```
Requested → Planning → Composing → Validating → Succeeded
                                      ↘ Failed → Audit + error
                                      ↘ Canceled
```

### 9.2 Version model — DEV17R9

| Artifact                 | Versioning                          |
| ------------------------ | ----------------------------------- |
| **Generated Definition** | GDM version + generation id         |
| **Generated PSG**        | PSG version + links GDM             |
| **Generation Plan**      | Immutable append-only               |
| **PCM snapshot**         | Registry version at generation time |

---

## 10. Dependency Rules

### 10.1 GenerateIntent model (canonical)

| Field                   | Required                               |
| ----------------------- | -------------------------------------- |
| **Intent ID**           | Yes                                    |
| **Session ID**          | Yes                                    |
| **Project ID**          | When bound                             |
| **Definition ID**       | When modifying existing                |
| **Timestamp**           | Yes                                    |
| **Intent Type**         | create \| extend \| refactor \| patch  |
| **Semantic Goals**      | PSG-aligned goal refs                  |
| **Constraints**         | Structural, performance, editability   |
| **Context refs**        | DEV15 Parametric Context snapshot refs |
| **Authorization token** | When apply requested                   |
| **Trace correlation**   | DEV17R11                               |

### 10.2 Dependency matrix

| From                    | To                    | Allowed                      |
| ----------------------- | --------------------- | ---------------------------- |
| generation/             | pcm/ registry         | Yes — read-only — DEV17R2    |
| generation/             | definition/ GDM types | Yes — DEV17R1                |
| generation/             | psg/ builders         | Yes — DEV17R3                |
| generation/             | Runtime API           | Yes — DEV17R8                |
| generation/             | Core SDK              | **No**                       |
| generation/             | GH SDK                | **No** — DEV17R7             |
| generation/             | command-engine/       | **No**                       |
| platform generation/ UI | generation/ package   | **No** direct — Runtime only |

---

## 11. Coding Standards

| Standard            | Rule                                             |
| ------------------- | ------------------------------------------------ |
| **Namespace**       | `PeAiStudio.Grasshopper.Generation.<area>`       |
| **Pure transforms** | Composers produce GDM — no side effects          |
| **PCM lookup**      | Component Selector uses registry — never GH GUID |
| **PSG build**       | Follow DEV10 interpreters — DEV17R3              |
| **Errors**          | Validation Report + Generation Audit             |
| **Logging**         | `intent_id`, `generation_id`, `definition_id`    |
| **Tests**           | Golden intent → GDM fixtures — no GH             |

---

## 12. Testing Strategy

**Location:** `tests/grasshopper/generation/`.

| Test type           | Scope                                                    |
| ------------------- | -------------------------------------------------------- |
| **Unit**            | Planner, composer, selector, connection planner          |
| **Contract**        | DEV17R1–R12 compliance                                   |
| **GDM validation**  | Every output passes DEV09 schema                         |
| **PCM compliance**  | Port types match contracts — DEV17R2                     |
| **PSG consistency** | GDM → PSG round-trip — DEV17R3                           |
| **Explainability**  | Generation Plan present — DEV17R4                        |
| **Reproducibility** | Same seed → same GDM — DEV17R5                           |
| **Integration**     | Mock Runtime → GeneratedDefinition → mock Command Engine |
| **Golden fixtures** | Intent → expected GDM snapshots                          |

---

## 13. Build Pipeline

- Built as part of `packages/grasshopper/generation/`
- **Generation Manifest** in CI
- **Golden generation fixtures** regression suite
- Validation Report on every CI generation test

---

## 14. Release Strategy

- Generation schema version in Generation Manifest
- Breaking GDM output shape → major
- New Pattern Generator template → minor
- PCM registry changes → compatibility matrix update — DEV17R2

---

## 15. Rules

### 15.1 Official pipelines

| Pipeline                   | Purpose                                      |
| -------------------------- | -------------------------------------------- |
| **Intent Pipeline**        | Normalize GenerateIntent — bind context      |
| **Planning Pipeline**      | Intent Planner — DEV17R4                     |
| **Composition Pipeline**   | Graph Composer, Selector, Connection Planner |
| **Validation Pipeline**    | GDM + PCM + PSG — DEV17R10                   |
| **Optimization Pipeline**  | Preprocessor — optional graph simplify       |
| **Generation Pipeline**    | End-to-end orchestration                     |
| **Serialization Pipeline** | GDM + PSG artifacts — DEV17R9                |
| **Audit Pipeline**         | Generation Audit — DEV17R6, DEV17R11         |

### 15.2 Public API

| API                 | Purpose                                   |
| ------------------- | ----------------------------------------- |
| **Generation API**  | Start, cancel, status — Runtime bridge    |
| **Plan API**        | Retrieve Generation Plan — explainability |
| **Validation API**  | Re-validate generated artifact            |
| **Pattern API**     | Register reusable patterns                |
| **Diagnostics API** | Timeline, monitor metrics                 |

---

## 16. Constraints

| Constraint             | Descrição                                  |
| ---------------------- | ------------------------------------------ |
| **GDM output only**    | DEV17R1 — no native GH structures          |
| **PCM contracts**      | DEV17R2                                    |
| **PSG consistency**    | DEV17R3                                    |
| **No GH API**          | DEV17R7                                    |
| **Runtime only**       | DEV17R8                                    |
| **No canvas mutation** | DEV16 separation                           |
| **GHIE alignment**     | Behavior spec — not duplicated logic in UI |

---

## 17. Anti-Patterns

| Anti-pattern                          | Violation         | Correctivo                       |
| ------------------------------------- | ----------------- | -------------------------------- |
| **GH component GUID in generator**    | DEV17R7           | PCM Component Type               |
| **Direct canvas wire in generation/** | DEV17R7, DEV16    | GDM → Command Engine             |
| **Skip PSG on generate**              | DEV17R3           | PSG co-generation                |
| **Nickname-based component pick**     | DEV17R2           | PCM capability lookup            |
| **Generation in platform UI module**  | DEV08R1           | packages/grasshopper/generation/ |
| **Direct Core SDK call**              | DEV17R8           | Runtime API                      |
| **Non-validated GDM emit**            | DEV17R1, DEV17R10 | Validation Engine                |
| **Non-reproducible random graph**     | DEV17R5           | Seed + plan persistence          |
| **Silent generation failure**         | DEV17R6           | Generation Audit                 |
| **PSG without explainability**        | DEV17R4           | Generation Plan                  |
| **Modify PSG only without GDM**       | DEV17R1, DEV17R3  | Joint output                     |

---

## 18. Future Evolution

| Horizon                          | Capability                                                                        |
| -------------------------------- | --------------------------------------------------------------------------------- |
| **Cross-VPL generation**         | Same GDM output — Dynamo/Houdini apply adapters                                   |
| **Incremental patch generation** | extend \| refactor intent types                                                   |
| **Collaborative generation**     | Multi-agent plans merged by Constraint Resolver                                   |
| **Learning from user edits**     | Observer deltas → pattern library — not in-engine ML                              |
| **Analysis Engine symmetry**     | [Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV18 |

**Frozen:** DEV17R1–12, components §5.1, pipelines §15.1, GGE Graph schema, output model §5.2.

---

## 19. Integration

### 19.1 Development stack

| Documento                                                                                                      | Integração                                   |
| -------------------------------------------------------------------------------------------------------------- | -------------------------------------------- |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV-02                                                       | Plan step source — DEV20 → Runtime — DEV17R8 |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md) DEV-20                               | grasshopper.generate plan steps              |
| [Planning Architecture](PLANNING_ARCHITECTURE.md) DEV-21                                                       | Task expansion before generate               |
| [Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md) DEV-23                                   | Assigns Generation Agent                     |
| [Tool Invocation Architecture](TOOL_INVOCATION_ARCHITECTURE.md) DEV-24                                         | Routes via Generation Tool adapter           |
| [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md) DEV-22                                           | Dispatches generate task                     |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV-03                                                         | Generation API — DEV17R8                     |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV-08                               | UI bridge — `generation/`                    |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md) DEV-09                                         | Output schema — DEV17R1                      |
| [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md) DEV-10                     | PSG output — DEV17R3                         |
| [Grasshopper Definition Lifecycle Architecture](GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md) DEV-11       | Generated state                              |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md) DEV-12                 | Execution graph validation                   |
| [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) DEV-13                   | Selector input — DEV17R2                     |
| [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md) DEV-14                               | Post-apply events                            |
| [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) DEV-15 | Context input refs                           |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) DEV-16                   | Apply path                                   |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV-18                 | Evaluation symmetry — DEV18R3                |
| [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) DEV-19                       | Diagnosis symmetry — DEV19R1                 |
| [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md) GHIE                               | Behavior authority                           |
| [Reasoning Architecture](../architecture/REASONING_ARCHITECTURE.md) CA-04                                      | Upstream planning                            |

### 19.2 Ownership matrix

| Topic                             | Owner                  |
| --------------------------------- | ---------------------- |
| **Grasshopper Generation Engine** | **DEV17 (this doc)**   |
| **GGE Graph schema**              | **DEV17** (`GGE_*`)    |
| **GDM output schema**             | DEV09                  |
| **PSG output schema**             | DEV10                  |
| **PCM selection**                 | DEV13 + DEV17 Selector |
| **Canvas apply**                  | DEV16                  |
| **Cognitive behavior**            | GHIE + DEV02           |
| **Platform UI bridge**            | DEV08 `generation/`    |
| **Orchestration**                 | DEV03 Runtime          |

### 19.3 Parametric stack summary

| Layer          | DEV                  |
| -------------- | -------------------- |
| Platform       | DEV08                |
| Perception     | DEV14                |
| Context        | DEV15                |
| **Synthesis**  | **DEV17 Generation** |
| **Evaluation** | **DEV18 Analysis**   |
| **Diagnosis**  | **DEV19 Debug**      |
| Actuation      | DEV16                |
| Components     | DEV13 PCM            |
| Structure      | DEV09 GDM            |
| Semantics      | DEV10 PSG            |
| Lifecycle      | DEV11                |
| Execution      | DEV12                |

---

## 20. Epilogue

Geração paramétrica inteligente não é magia no canvas. É **composição disciplinada** — intenção traduzida em GDM, capacidades PCM escolhidas por contrato, significado declarado em PSG, validação antes de qualquer fio tocado no Grasshopper.

O [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md) define **como** a IA deve pensar sobre definições. O **Generation Engine** **materializa** esse pensamento em artefactos canónicos. O [Command Engine](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) **aplica** o que foi validado. O [Observer](GRASSHOPPER_OBSERVER_ARCHITECTURE.md) **confirma** o resultado.

Sem DEV17, a cognição produziria intenções flutuantes. Com DEV17, produz **definições** — versionáveis, explicáveis, reproduzíveis, independentes da plataforma.

> _"O Grasshopper Generation Engine transforma intenções cognitivas em definições paramétricas por meio do GDM, PCM e PSG, preservando independência de plataforma, rastreabilidade e consistência estrutural."_

---

## Document History

| Version | Date       | Author                   | Changes                                                              |
| ------- | ---------- | ------------------------ | -------------------------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Grasshopper Generation Engine Architecture — DEV17-PEAI-2026 |

## Related Documents

| Document                                                                                | Relationship                  |
| --------------------------------------------------------------------------------------- | ----------------------------- |
| [Development Index](README.md)                                                          | Navigation                    |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md)               | UI bridge — DEV08             |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md)                         | Output — DEV09                |
| [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)     | PSG output — DEV10            |
| [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md)   | PCM selection — DEV13         |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)   | Apply path — DEV16            |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) | Evaluation symmetry — DEV18   |
| [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md)       | Diagnosis symmetry — DEV19    |
| [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md)             | Cognitive behavior — GHIE     |
| [Tool Invocation Architecture](TOOL_INVOCATION_ARCHITECTURE.md)                         | Adapter target — DEV24        |
| [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md)                           | Dispatch source — DEV22       |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                         | Orchestration — DEV03         |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md)               | Plan step source — DEV20      |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                      | tests/grasshopper/generation/ |

## Generation Pipeline

```
Intent → Plan → Compose → Build GDM + PSG → Validate → Runtime → Apply (DEV16) · Explain (DEV02)
```
