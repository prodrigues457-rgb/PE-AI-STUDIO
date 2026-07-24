# Grasshopper Definition Model

## Grasshopper Definition Model — Representação Canónica de Grafos Paramétricos

| Field                   | Value                                                                                                                                                                                                                               |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**         | DEV09-PEAI-2026                                                                                                                                                                                                                     |
| **Version**             | 1.0                                                                                                                                                                                                                                 |
| **Status**              | **Active — Maximum Definition Model Authority**                                                                                                                                                                                     |
| **Owner**               | Chief Software Architect · Chief AI Architect                                                                                                                                                                                       |
| **Co-owners**           | CTO · Chief Product Architect                                                                                                                                                                                                       |
| **Issued under**        | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                                                                                                                                 |
| **Parent authority**    | [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV08 · [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV02                                                                                           |
| **Context alignment**   | [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) DEV15 · [Rhino Context Synchronization Architecture](RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) DEV07 — shared patterns |
| **Cognitive alignment** | [Knowledge Graph Architecture](../architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md) CA-02 · [Reasoning Architecture](../architecture/REASONING_ARCHITECTURE.md) CA-04                                                                   |
| **Last Reviewed**       | 2026-07-23                                                                                                                                                                                                                          |
| **Horizon**             | Permanent — evolves via ADR + versioned amendment only                                                                                                                                                                              |
| **Nature**              | **Canonical domain model** — platform-independent parametric graph — not cognition, not parsing implementation                                                                                                                      |

**Autoridade:** Este documento define **oficialmente o Modelo Canónico de Definições Paramétricas** do PE AI Studio — a abstração independente de plataforma para qualquer definição de programação visual paramétrica.

**Distinção inviolável:**

| Documento                                                                             | Pergunta                                               | Escopo                                                               |
| ------------------------------------------------------------------------------------- | ------------------------------------------------------ | -------------------------------------------------------------------- |
| **Definition Model (este doc)**                                                       | _Como representar um grafo paramétrico canonicamente?_ | Schema, entidades, regras, serialização                              |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md)             | _Como integrar no Grasshopper?_                        | Platform, parser host, UI — DEV08                                    |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                       | _Como transportar definições?_                         | Definition DTO delivery — DEV03                                      |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)                                     | _Como raciocinar sobre grafos?_                        | Consome **PSG** — [DEV10](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md) |
| [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) | _Como representar um componente?_                      | PCM Component Type — **DEV13**                                       |

**Regras de isolamento:**

- Modelo **NÃO** depende da API Grasshopper — DEV09R11
- Modelo **NÃO** depende do Rhino
- Modelo **NÃO** depende de componentes específicos de terceiros — DEV09R2
- Toda definição **convertida** para GDM antes do Runtime — DEV09R1
- Serviços cognitivos consomem **PSG** ([DEV10](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)) — **não** GDM directamente — DEV10R1
- Core SDK **nunca** acede estruturas nativas GH — DEV09R11

---

## Princípio Fundamental

O Grasshopper Definition Model representa a **abstração independente de plataforma** para descrever qualquer definição visual de programação paramétrica.

O PE AI Studio **não raciocina sobre componentes Grasshopper**. Raciocina sobre um **modelo canónico de grafos paramétricos**.

---

## Princípio Arquitetural Oficial

> _"O Grasshopper Definition Model estabelece uma representação canônica, independente da plataforma, para grafos paramétricos. Toda definição visual deverá ser traduzida para esse modelo antes de participar dos processos cognitivos do PE AI Studio."_

---

## Official Artifacts

| Artefacto               | Definição                                                                                                       |
| ----------------------- | --------------------------------------------------------------------------------------------------------------- |
| **Definition Manifest** | Schema version, platform source, compatibility                                                                  |
| **Node Registry**       | Node types known to platform — semantic ids                                                                     |
| **Component Registry**  | Canonical component types — [PCM](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) Component Type ids — not GH GUIDs |
| **Connection Registry** | Connection types and validation rules                                                                           |
| **Execution Graph**     | Topological execution order — DEV09 execution model                                                             |
| **Dependency Graph**    | Data and control dependencies                                                                                   |
| **Definition Report**   | Parse/normalize summary — nodes, wires, issues                                                                  |
| **Graph Audit**         | Conformidade DEV09R — traceability                                                                              |

---

## Official Definition Graph

O **Definition Graph (GDM Graph)** — node type `GDM_*`:

```
Grasshopper (or future VPL)
    ↓
Definition Parser (platform — DEV08 definition/)
    ↓
Canonical Definition Model (DEV09 — this doc)
    ↓
Semantic Interpreter (DEV10)
    ↓
PSG
    ↓
Runtime (DEV03)
    ↓
Core SDK (DEV02)
    ↓
Knowledge · Reasoning · Planning · Memory
```

---

## Official Stack

```
Native definition (GH .gh / canvas state)
    ↓
Parsing Pipeline (platform adapter)
    ↓
Canonical Definition Model (GDM DTOs)
    ↓
Runtime Definition API
    ↓
Core SDK — GHIE / Reasoning / Planning
```

**Rule:** Runtime transports GDM; **cognitive services consume PSG only** — [Parametric Semantic Graph](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md) DEV10 — DEV10R1.

---

## 1. Mission

Representar qualquer definição paramétrica através de um modelo **semântico**, **estruturado** e **independente da plataforma** — permitindo **análise**, **geração**, **transformação**, **versionamento** e **explicação** de grafos computacionais.

**Objectivos:**

1. Linguagem oficial de grafos paramétricos para Runtime e Core SDK
2. Conversão obrigatória antes de cognição — DEV09R1
3. Identidade persistente e rastreabilidade — DEV09R3, DEV09R8
4. Serialização e versionamento — DEV09R6, DEV09R7
5. Extensibilidade multi-plataforma — DEV09R12
6. Base para [Context Sync](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) definition layers

---

## 2. Vision

**Visão:** Definições deixam de ser ficheiros Grasshopper opacos. Tornam-se **grafos semânticos padronizados** — compreensíveis, geráveis e explicáveis pela inteligência.

| Dimensão                 | Estado alvo                          |
| ------------------------ | ------------------------------------ |
| **Platform independent** | No GH/Rhino types in model           |
| **Graph native**         | Nodes + connections first-class      |
| **Immutable identity**   | Stable ids across versions — DEV09R3 |
| **Semantic**             | Component type = meaning, not GUID   |
| **Deterministic**        | Same source → same canonical graph   |
| **Versionable**          | DEV09R7 — definition versioning      |
| **Traceable**            | DEV09R8 — change lineage             |
| **Extensible**           | DEV09R9 — schema evolution           |

---

## 3. Development Principles

### 3.1 Model qualities (DEV09P1–11)

| ID           | Princípio                                   |
| ------------ | ------------------------------------------- |
| **DEV09P1**  | **Platform independent** — DEV09R12         |
| **DEV09P2**  | **Graph native** — directed graph semantics |
| **DEV09P3**  | **Immutable identity** — DEV09R3            |
| **DEV09P4**  | **Semantic representation** — DEV09R2       |
| **DEV09P5**  | **Deterministic** — canonical normalization |
| **DEV09P6**  | **Versionable** — DEV09R7                   |
| **DEV09P7**  | **Traceable** — DEV09R8                     |
| **DEV09P8**  | **Composable** — subgraphs, clusters        |
| **DEV09P9**  | **Observable** — Definition Report, audit   |
| **DEV09P10** | **Extensible** — DEV09R9                    |
| **DEV09P11** | **Auditable** — Graph Audit                 |

### 3.2 Inviolable rules (DEV09R1–12)

| ID           | Regra                                                                             |
| ------------ | --------------------------------------------------------------------------------- |
| **DEV09R1**  | **Toda definição deverá ser convertida para o modelo canônico**                   |
| **DEV09R2**  | **Nenhum componente específico do Grasshopper poderá ser exposto ao Core SDK**    |
| **DEV09R3**  | **Toda entidade possuirá identidade persistente**                                 |
| **DEV09R4**  | **Todo nó possuirá entradas e saídas explicitamente definidas**                   |
| **DEV09R5**  | **Toda conexão será representada como uma relação explícita**                     |
| **DEV09R6**  | **Toda definição será serializável**                                              |
| **DEV09R7**  | **Toda definição será versionável**                                               |
| **DEV09R8**  | **Toda alteração deverá preservar rastreabilidade**                               |
| **DEV09R9**  | **O modelo deverá suportar extensões futuras sem quebra de compatibilidade**      |
| **DEV09R10** | **O Runtime consumirá exclusivamente o modelo canônico**                          |
| **DEV09R11** | **O Core SDK nunca acessará diretamente estruturas nativas do Grasshopper**       |
| **DEV09R12** | **O modelo poderá ser reutilizado por futuras plataformas de programação visual** |

---

## 4. Repository Architecture

### 4.1 Code locations

```
packages/grasshopper/
└── definition/                 # Canonical GDM schema — DEV09 authority
    ├── schema/                 # JSON Schema / protobuf definitions
    ├── models/                 # DTOs — platform-neutral
    └── validation/             # Semantic validation rules

apps/grasshopper-platform/
└── definition/                 # Parser + normalizer — GH → GDM
    ├── parser/                 # Grasshopper Definition Parser
    ├── normalizer/             # Canonical normalization
    └── serializer/             # GDM ↔ storage
```

**Rule:** `packages/grasshopper/definition/` is the **single source of truth** for GDM types. Platform parsers **produce** GDM; they do **not** define alternate schemas.

### 4.2 Consumption boundaries

| Consumer                 | Access                                            |
| ------------------------ | ------------------------------------------------- |
| **Grasshopper Platform** | Parser output → GDM DTOs                          |
| **Runtime**              | GDM DTOs only — DEV09R10                          |
| **Core SDK**             | GDM DTOs via Runtime — DEV09R11                   |
| **Context Sync (DEV15)** | Definition layer maps to Parametric Context Model |

---

## 5. Package Architecture

### 5.1 Official entities

| Entity             | Description                                               |
| ------------------ | --------------------------------------------------------- |
| **Definition**     | Root graph container — metadata, nodes, connections       |
| **Node**           | Graph vertex — component instance                         |
| **Port**           | Input or output terminal on a node — DEV09R4              |
| **Connection**     | Directed edge — source port → target port — DEV09R5       |
| **Parameter**      | Configurable node parameter — sliders, lists, expressions |
| **Component**      | Component **type** schema — not instance                  |
| **Group**          | Visual/logical grouping of nodes                          |
| **Cluster**        | Encapsulated subgraph reference                           |
| **Annotation**     | Canvas annotation — text, scribble                        |
| **Relay**          | Wire relay / junction                                     |
| **Value**          | Typed literal or computed value snapshot                  |
| **Expression**     | Formula / script reference — semantic, not GH-specific    |
| **Script**         | Embedded script block metadata                            |
| **Metadata**       | Key-value extensibility — DEV09R9                         |
| **Dependency**     | Explicit dependency edge                                  |
| **Subgraph**       | Reusable graph fragment                                   |
| **Execution Path** | Ordered execution trace segment                           |
| **Solution**       | Last solution state summary — observability only          |

### 5.2 Definition model (canonical)

| Field               | Required | Notes                                      |
| ------------------- | -------- | ------------------------------------------ |
| **Definition ID**   | Yes      | UUID — DEV09R3                             |
| **Version**         | Yes      | Semantic version — DEV09R7                 |
| **Author**          | Optional | User or system                             |
| **Created**         | Yes      | ISO timestamp                              |
| **Modified**        | Yes      | ISO timestamp                              |
| **Platform**        | Yes      | `grasshopper` \| future enum — source only |
| **Units**           | Optional | Document units                             |
| **Metadata**        | Optional | Extensible bag                             |
| **Nodes**           | Yes      | Array of Node                              |
| **Connections**     | Yes      | Array of Connection                        |
| **Groups**          | Optional | Array of Group                             |
| **Clusters**        | Optional | Array of Cluster                           |
| **Dependencies**    | Optional | Explicit Dependency list                   |
| **Execution Order** | Optional | Computed or cached order                   |
| **Diagnostics**     | Optional | Parse/validation messages                  |

### 5.3 Node model (canonical)

| Field                | Required | Notes                                     |
| -------------------- | -------- | ----------------------------------------- |
| **Node ID**          | Yes      | Persistent — DEV09R3                      |
| **Component Type**   | Yes      | Canonical type id — not GH GUID — DEV09R2 |
| **Category**         | Optional | Semantic category                         |
| **Nickname**         | Optional | Display name                              |
| **Inputs**           | Yes      | Port[] — DEV09R4                          |
| **Outputs**          | Yes      | Port[] — DEV09R4                          |
| **Parameters**       | Optional | Parameter[]                               |
| **Attributes**       | Optional | Metadata                                  |
| **Location**         | Optional | Canvas x,y — presentation hint            |
| **State**            | Optional | Enabled, hidden, locked                   |
| **Execution Status** | Optional | From last solution                        |
| **Metadata**         | Optional | Extensibility                             |

### 5.4 Connection model (canonical)

| Field             | Required | Notes                        |
| ----------------- | -------- | ---------------------------- |
| **Connection ID** | Yes      | UUID                         |
| **Source Node**   | Yes      | Node ID ref                  |
| **Source Port**   | Yes      | Port ID ref                  |
| **Target Node**   | Yes      | Node ID ref                  |
| **Target Port**   | Yes      | Port ID ref                  |
| **Data Type**     | Yes      | Canonical type enum          |
| **Relationship**  | Optional | Data \| Control \| Reference |
| **State**         | Optional | Active, disabled             |

### 5.5 Port model (canonical)

| Field               | Required | Notes                        |
| ------------------- | -------- | ---------------------------- |
| **Port ID**         | Yes      | Persistent within definition |
| **Direction**       | Yes      | Input \| Output              |
| **Name**            | Yes      | Semantic name                |
| **Type**            | Yes      | Canonical data type          |
| **Access**          | Optional | Read \| Write \| ReadWrite   |
| **Optional**        | Optional | bool                         |
| **Persistent Data** | Optional | Default Value                |
| **Description**     | Optional | Human-readable               |

### 5.6 Component model (canonical type schema)

**Autoridade expandida:** [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) — DEV13 — schema completo, registries e contratos. GDM **referencia** PCM Component Type ids; não redefine o modelo de componente.

| Field                | Required | Notes                                 |
| -------------------- | -------- | ------------------------------------- |
| **Component Type**   | Yes      | Stable canonical id                   |
| **Library**          | Optional | Logical library — not GH package path |
| **Version**          | Optional | Component schema version              |
| **Capabilities**     | Optional | Tags — generator, filter, sink, …     |
| **Input Schema**     | Yes      | Port template                         |
| **Output Schema**    | Yes      | Port template                         |
| **Execution Policy** | Optional | Single \| Iterative \| Recursive      |
| **Compatibility**    | Optional | Platform compatibility matrix         |

### 5.7 Execution model (canonical)

| Concept             | Description                               |
| ------------------- | ----------------------------------------- |
| **Execution Graph** | DAG or annotated graph with cycle markers |
| **Execution Order** | Topological sort — deterministic          |
| **Dependencies**    | Data-flow + optional control-flow         |
| **Cycles**          | Explicitly marked — not silent            |
| **Branches**        | Conditional paths — semantic tags         |
| **Iterations**      | Data tree / list iteration metadata       |
| **Recursion**       | Recursive cluster markers                 |
| **Parallelism**     | Independent branches — hints only         |

---

## 6. Application Architecture

### 6.1 Parsing flow

```
Grasshopper document / file
    → Definition Parser (DEV08 definition/parser/)
    → Normalization Pipeline — canonical component types
    → Graph Assembly Pipeline — nodes, ports, connections
    → Semantic Validation Pipeline — DEV09R4, DEV09R5
    → Dependency Pipeline — Dependency Graph
    → Execution Graph Pipeline — order, cycles
    → GDM Definition DTO
    → Runtime Definition API — DEV09R10
    → Core SDK ingest
```

### 6.2 Generation flow (inverse)

```
Core SDK generates intent → [Generation Engine](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) produces GDM Definition (planned graph)
    → Runtime delivers to Platform
    → GDM → GH serializer (command-engine/)
    → Canvas mutation via [Command Engine](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) — DEV16
    → Re-parse → verify round-trip — DEV09R1
```

### 6.3 Component type mapping — DEV09R2

| Native (platform)        | Canonical (GDM)                  |
| ------------------------ | -------------------------------- |
| GH component GUID + name | **Component Type** stable id     |
| GH parameter nicknames   | **Port** semantic names          |
| GH wire                  | **Connection** explicit relation |
| GH cluster               | **Cluster** + **Subgraph** ref   |

**Rule:** Mapping tables live in **platform parser** — never exported to Core SDK as GH identifiers.

---

## 7. SDK Architecture

GDM DTOs are part of **public SDK contracts** — `sdk/csharp` and future bindings expose:

| DTO                | SDK surface                           |
| ------------------ | ------------------------------------- |
| **Definition**     | `PeAiStudio.Definition.DefinitionDto` |
| **Node**           | `NodeDto`                             |
| **Connection**     | `ConnectionDto`                       |
| **ExecutionGraph** | `ExecutionGraphDto`                   |

**DEV09R11:** Core SDK packages import GDM DTOs — **never** Grasshopper SDK types.

---

## 8. Runtime Architecture

### 8.1 Runtime Definition API — DEV09R10

| Operation              | Input / Output                  |
| ---------------------- | ------------------------------- |
| **SubmitDefinition**   | GDM Definition DTO              |
| **GetDefinition**      | Definition ID → GDM             |
| **GetExecutionGraph**  | Definition ID → Execution Graph |
| **ValidateDefinition** | GDM → Validation result         |
| **DiffDefinitions**    | v1, v2 → Delta — DEV09R8        |

Runtime **stores and routes** GDM — does not parse native GH files.

### 8.2 Session binding

Definition ID links to [Grasshopper Platform](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) session and [Context Sync](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) Parametric Context Model.

---

## 9. State Management

### 9.1 Definition lifecycle

```
Native → Parsing → Normalized → Validated → Published → Versioned
                              ↘ Invalid → Definition Report
```

### 9.2 Versioning — DEV09R7

| Version field            | Semantics             |
| ------------------------ | --------------------- |
| **Definition.Version**   | Graph content version |
| **Parent Definition ID** | Lineage — DEV09R8     |
| **Change trace**         | Who/when/why — audit  |

### 9.3 Serialization — DEV09R6

| Format                  | Use                                  |
| ----------------------- | ------------------------------------ |
| **JSON (GDM)**          | Primary interchange — human-readable |
| **Binary (GDM)**        | Optional — large graphs              |
| **Definition Manifest** | Schema version + checksum            |

---

## 10. Dependency Rules

### 10.1 Dependency matrix

| From            | To                 | Allowed                                  |
| --------------- | ------------------ | ---------------------------------------- |
| Parser (DEV08)  | GDM schema (DEV09) | Produces                                 |
| Runtime         | GDM DTOs           | Consumes — DEV09R10                      |
| Core SDK        | GDM DTOs           | Consumes via Runtime — DEV09R11          |
| Core SDK        | GH API             | **No**                                   |
| Context Sync    | GDM Definition     | Maps to Parametric Context Model — DEV15 |
| Knowledge Graph | GDM entities       | Semantic alignment — CA-02               |

### 10.2 Graph invariants

| Invariant                 | Rule                                               |
| ------------------------- | -------------------------------------------------- |
| **Unique node ids**       | DEV09R3                                            |
| **Ports on nodes**        | DEV09R4                                            |
| **Explicit connections**  | DEV09R5 — no implicit data flow                    |
| **Serializable**          | DEV09R6 — round-trip lossless for semantic content |
| **No orphan connections** | Validation Pipeline                                |

---

## 11. Coding Standards

| Standard            | Rule                                                                                           |
| ------------------- | ---------------------------------------------------------------------------------------------- |
| **Namespace**       | `PeAiStudio.Definition.*` in packages; parser in `PeAiStudio.GrasshopperPlatform.Definition.*` |
| **IDs**             | UUID v4 or stable hash — never GH instance pointers                                            |
| **Component types** | Registry lookup — `gh.curve.primitive.line` style, not GUID                                    |
| **Immutability**    | Published Definition versions immutable — new version on change                                |
| **Validation**      | Fail with Definition Report — never silent coerce                                              |
| **Tests**           | Golden GDM fixtures — no GH in Core SDK unit tests                                             |

---

## 12. Testing Strategy

**Locations:**

- `packages/grasshopper/definition/tests/` — schema, validation, execution graph
- `tests/grasshopper/definition/` — parser round-trip with mocked GH

| Test type           | Scope                               |
| ------------------- | ----------------------------------- |
| **Schema unit**     | Required fields, DEV09R4–R6         |
| **Validation**      | Invalid graphs rejected             |
| **Execution graph** | Cycles, order determinism           |
| **Round-trip**      | GH sample → GDM → serialize → parse |
| **Compliance**      | DEV09R1–R12                         |
| **Golden**          | Known definitions → fixed GDM JSON  |

---

## 13. Build Pipeline

- GDM JSON Schema published as CI artifact
- Component Registry generated from canonical types
- Definition Manifest version in every build
- Graph Audit in integration tests

---

## 14. Release Strategy

| Change                         | Version bump                            |
| ------------------------------ | --------------------------------------- |
| **Breaking GDM field**         | Major — DEV09R9 migration path required |
| **New entity type**            | Minor — optional fields                 |
| **New component type mapping** | Component Registry minor                |
| **Parser fix**                 | Platform patch — GDM unchanged          |

---

## 15. Rules

### 15.1 Official pipelines

| Pipeline                         | Purpose                                   |
| -------------------------------- | ----------------------------------------- |
| **Parsing Pipeline**             | Native → raw graph                        |
| **Normalization Pipeline**       | Component type canonicalization — DEV09R2 |
| **Graph Assembly Pipeline**      | Build Definition DTO                      |
| **Semantic Validation Pipeline** | DEV09R4, DEV09R5                          |
| **Dependency Pipeline**          | Dependency Graph                          |
| **Execution Graph Pipeline**     | Order, cycles, branches                   |
| **Serialization Pipeline**       | DEV09R6                                   |

### 15.2 Public API

| API                     | Purpose                        |
| ----------------------- | ------------------------------ |
| **Definition API**      | CRUD GDM definitions — Runtime |
| **Node API**            | Query nodes by id              |
| **Connection API**      | Query edges                    |
| **Component API**       | Component Registry lookup      |
| **Execution Graph API** | Topological order, cycles      |
| **Validation API**      | Validate GDM                   |
| **Serialization API**   | Import/export GDM JSON         |

---

## 16. Constraints

| Constraint               | Descrição                                |
| ------------------------ | ---------------------------------------- |
| **Canonical only**       | DEV09R1 — no bypass                      |
| **No GH exposure**       | DEV09R2, DEV09R11                        |
| **Runtime gate**         | DEV09R10                                 |
| **Persistent identity**  | DEV09R3                                  |
| **Explicit graph**       | DEV09R4, DEV09R5                         |
| **Multi-platform ready** | DEV09R12                                 |
| **Schema evolution**     | DEV09R9 — backward compatible extensions |

---

## 17. Anti-Patterns

| Anti-pattern                             | Violation        | Correctivo                       |
| ---------------------------------------- | ---------------- | -------------------------------- |
| **GH GUID in Core SDK DTO**              | DEV09R2          | Component Type registry          |
| **Pass IGH_Document to Runtime**         | DEV09R11         | Parser → GDM                     |
| **Implicit wire inference in reasoning** | DEV09R5          | Connection entities              |
| **Mutable published definition**         | DEV09R7, DEV09R8 | Version bump                     |
| **Skip parser for "simple" graphs**      | DEV09R1          | Always convert                   |
| **Platform-specific types in GDM**       | DEV09R12         | Canonical enums                  |
| **Orphan nodes without ports**           | DEV09R4          | Validation Pipeline              |
| **Non-serializable runtime state**       | DEV09R6          | Solution as summary only         |
| **Duplicate schema in Platform**         | Single source    | packages/grasshopper/definition/ |
| **Reasoning on nicknames only**          | Semantic         | Component Type + Category        |

---

## 18. Future Evolution

| Horizon                         | Capability                                                                                       |
| ------------------------------- | ------------------------------------------------------------------------------------------------ |
| **Dynamo / Houdini / Node-RED** | Same GDM — new parsers — DEV09R12                                                                |
| **GDM ↔ Knowledge Graph sync**  | Entity alignment CA-02                                                                           |
| **AI-native graph generation**  | [Generation Engine](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) DEV17 outputs GDM + PSG       |
| **AI-native graph analysis**    | [Analysis Engine](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV18 reads GDM + PSG — read-only |
| **AI-native graph debug**       | [Debug Engine](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) DEV19 diagnoses failures — read-only    |
| **Semantic diff / merge**       | Collaborative editing                                                                            |
| **Performance profiling model** | Execution timing in Solution entity                                                              |
| **Formal verification hooks**   | Constraint annotations on Subgraph                                                               |

**Frozen:** DEV09R1–12, entities §5.1, definition/node/connection/port/component models §5.2–5.6, GDM Graph schema, pipelines §15.1.

---

## 19. Integration

### 19.1 Development stack

| Documento                                                                                                      | Integração                                         |
| -------------------------------------------------------------------------------------------------------------- | -------------------------------------------------- |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV-02                                                       | Transports GDM; cognition via PSG — DEV10          |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV-03                                                         | Definition API — DEV09R10                          |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV-08                               | Parser host, definition/ module                    |
| [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md) DEV-10                     | GDM → PSG — cognitive input                        |
| [Grasshopper Definition Lifecycle Architecture](GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md) DEV-11       | GDM state governance                               |
| [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md) DEV-14                               | Canonical events — DEV14R11                        |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md) DEV-12                 | GDM execution graph                                |
| [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) DEV-13                   | Component Type registry — PCM                      |
| [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) DEV-15 | Parametric Context Model from GDM                  |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) DEV-16                   | Canvas mutations — DEV16R1                         |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) DEV-17             | Synthesizes GDM + PSG — DEV17R1                    |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV-18                 | Evaluates GDM + PSG — DEV18R1 — read-only          |
| [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) DEV-19                       | Diagnoses GDM + PSG failures — DEV19R1 — read-only |
| [Rhino Context Synchronization Architecture](RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) DEV-07             | Shared context patterns                            |
| [Knowledge Graph Architecture](../architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md) CA-02                          | Graph semantics via PSG                            |
| [Memory Architecture](../architecture/MEMORY_ARCHITECTURE.md) CA-03                                            | Definition history                                 |
| [Reasoning Architecture](../architecture/REASONING_ARCHITECTURE.md) CA-04                                      | Graph reasoning on PSG                             |
| [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) CA-06                        | Planning over definitions                          |
| [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md)                                    | Domain — operates on PSG                           |

### 19.2 Ownership matrix

| Topic                       | Owner                              |
| --------------------------- | ---------------------------------- |
| **Definition Model schema** | **DEV09 (this doc)**               |
| **GDM Graph schema**        | **DEV09** (`GDM_*`)                |
| **GH Parser**               | DEV08 `definition/`                |
| **Component type registry** | **DEV13 PCM** — GDM references ids |
| **Graph reasoning**         | DEV02 Core SDK — over PSG — DEV10  |
| **Definition transport**    | DEV03 Runtime                      |

---

## 20. Epilogue

Um ficheiro `.gh` é um artefacto de editor. Um **GDM Definition** é um **documento semântico** — legível por agentes, versionável por pipelines, explicável por raciocínio.

Ao separar **parser** (plataforma) de **modelo** (canónico) de **cognição** (Core SDK), o PE AI Studio prepara-se para compreender programação visual **além do Grasshopper** — sem reescrever a arquitectura que já pensa em grafos, memória e conhecimento.

> _"O Grasshopper Definition Model estabelece uma representação canônica, independente da plataforma, para grafos paramétricos. Toda definição visual deverá ser traduzida para esse modelo antes de participar dos processos cognitivos do PE AI Studio."_

---

## Document History

| Version | Date       | Author                   | Changes                                                |
| ------- | ---------- | ------------------------ | ------------------------------------------------------ |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Grasshopper Definition Model — DEV09-PEAI-2026 |

## Related Documents

| Document                                                                                                  | Relationship                           |
| --------------------------------------------------------------------------------------------------------- | -------------------------------------- |
| [Development Index](README.md)                                                                            | Navigation                             |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                                 | Parser host — DEV08                    |
| [Grasshopper Autonomous Agent Architecture](../architecture/GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md) | AUT-GH operational graph — AUT03       |
| [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)                       | Semantic layer — DEV10                 |
| [Grasshopper Definition Lifecycle Architecture](GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md)         | Lifecycle — DEV11                      |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)                   | Execution — DEV12                      |
| [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md)                                 | Structural deltas — DEV14              |
| [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md)                     | PCM — Component Type authority — DEV13 |
| [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)   | Parametric context — DEV15             |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)                     | GDM mutations — DEV16                  |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md)               | GDM synthesis — DEV17                  |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md)                   | GDM evaluation — DEV18                 |
| [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md)                         | GDM diagnosis + repair plan — DEV19    |
| [Rhino Context Synchronization Architecture](RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)               | CAD context symmetry — DEV07           |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                                           | Definition API — DEV03                 |
| [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md)                               | Domain consumer                        |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                                        | tests/grasshopper/definition/          |

## Definition Pipeline

```
GH native → Parser → GDM Definition → Execution Graph → Runtime → Core SDK
    → Generate → [Generation Engine](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) DEV17 → GDM patch → Command Engine → GH canvas
    → Analyze → [Analysis Engine](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV18 → reports → Core SDK reasoning
    → Debug → [Debug Engine](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) DEV19 → repair plan → authorize → Command Engine
```
