# Parametric Component Model Architecture

## Parametric Component Model (PCM) — Representação Canónica de Componentes Paramétricos

| Field                   | Value                                                                                                                                                   |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**         | DEV13-PEAI-2026                                                                                                                                         |
| **Version**             | 1.0                                                                                                                                                     |
| **Status**              | **Active — Maximum Parametric Component Model Authority**                                                                                               |
| **Owner**               | Chief Software Architect · Chief AI Architect                                                                                                           |
| **Co-owners**           | CTO · Chief Product Architect                                                                                                                           |
| **Issued under**        | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                                                     |
| **Parent authority**    | [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV08 · [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md) DEV09 |
| **Execution alignment** | [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md) DEV12                                                           |
| **Last Reviewed**       | 2026-07-23                                                                                                                                              |
| **Horizon**             | Permanent — evolves via ADR + versioned amendment only                                                                                                  |
| **Nature**              | **Canonical component registry layer** — capabilities, contracts — not platform types, not cognition                                                    |

**Autoridade:** Este documento define **oficialmente o Parametric Component Model (PCM)** — representação canónica de componentes paramétricos, **independente da plataforma de origem**.

**Distinção inviolável:**

| Documento                                                                               | Pergunta                                        | Escopo                                  |
| --------------------------------------------------------------------------------------- | ----------------------------------------------- | --------------------------------------- |
| **PCM (este doc)**                                                                      | _Como representar um componente canonicamente?_ | Capabilities, contracts, schemas        |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md)                         | _Como referenciar componentes num grafo?_       | GDM Component Type id — DEV09           |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md) | _Como executar nós?_                            | Node Executor usa PCM contracts — DEV12 |
| [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)     | _Qual o significado?_                           | Semantic Operation — DEV10              |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)                                       | _Como raciocinar?_                              | **Nunca** tipos nativos GH — DEV02      |

**Regras de isolamento:**

- **Nenhum** serviço Core SDK depende de componentes nativos GH ou bibliotecas terceiras — DEV13R2
- Todo componente **convertido para PCM** antes de execução, interpretação, geração ou análise — DEV13R1
- Comunicação **exclusivamente via Runtime** — DEV13R10

---

## Princípio Fundamental

O PE AI Studio **não compreende componentes específicos**.

Compreende **capacidades computacionais** descritas por um modelo canónico — entradas, saídas, contratos, políticas de execução e compatibilidade declaradas.

---

## Princípio Arquitetural Oficial

> _"O Parametric Component Model estabelece uma representação canônica para componentes paramétricos, permitindo que o PE AI Studio raciocine sobre capacidades computacionais em vez de implementações específicas, preservando independência de plataforma e evolução contínua do ecossistema."_

---

## Official Artifacts

| Artefacto                | Definição                         |
| ------------------------ | --------------------------------- |
| **Component Manifest**   | PCM schema version, registries    |
| **Capability Registry**  | Official capabilities taxonomy    |
| **Schema Registry**      | Input/Output schemas — DEV13R4    |
| **Compatibility Report** | Platform/library matrix — DEV13R6 |
| **Dependency Report**    | Component dependencies            |
| **Component Audit**      | Conformidade DEV13R               |
| **PCM Manifest**         | CI bundle — all registries        |

---

## Official PCM Graph

O **Parametric Component Graph (PCM Graph)** — node type `PCM_*`:

```
Native Component (GH, Dynamo, …)
    ↓
Component Adapter (DEV08)
    ↓
PCM (this doc)
    ↓
Runtime (DEV03)
    ↓
Core SDK (DEV02)
    ↓
GDM (DEV09) · Execution (DEV12) · PSG (DEV10)
```

---

## Parametric Stack Position

| Layer          | DEV           | Component role                              |
| -------------- | ------------- | ------------------------------------------- |
| Platform       | DEV08         | Discovery, adapters                         |
| **Components** | **DEV13 PCM** | **Canonical component representation**      |
| Structure      | DEV09 GDM     | Nodes reference PCM Component Type ids      |
| Semantics      | DEV10 PSG     | Maps operations to capabilities             |
| Lifecycle      | DEV11         | Component registry at Validated+            |
| Execution      | DEV12         | Node Executor honors PCM Execution Contract |

---

## 1. Mission

Representar componentes paramétricos por meio de um modelo **estruturado**, **versionável**, **extensível** e **independente de plataforma**.

**Objectivos:**

1. Autoridade oficial sobre componentes — DEV13R12
2. Contract-first capabilities — DEV13R4
3. Zero exposição de tipos nativos ao Core SDK — DEV13R2
4. Bibliotecas externas adaptadas — DEV13R7
5. Multi-VPL readiness — DEV13R11
6. Base para geração, análise, execução determinística

---

## 2. Vision

**Visão:** Geração e análise de definições referenciam **capacidades PCM**, não GUIDs Grasshopper. Novos plugins registram-se no ecossistema sem alterar cognição.

| Dimensão                 | Estado alvo                          |
| ------------------------ | ------------------------------------ |
| **Platform independent** | DEV13R9                              |
| **Capability driven**    | Meaning = capability, not class name |
| **Contract first**       | DEV13R4, DEV13R5                     |
| **Schema based**         | Input/Output schemas                 |
| **Composable**           | Dependencies explicit                |
| **Versionable**          | DEV13R5                              |
| **Traceable**            | DEV13R8                              |
| **Deterministic**        | Same PCM → same contract validation  |

---

## 3. Development Principles

### 3.1 PCM qualities (DEV13P1–10)

| ID           | Princípio                                        |
| ------------ | ------------------------------------------------ |
| **DEV13P1**  | **Platform independent** — DEV13R9, DEV13R11     |
| **DEV13P2**  | **Capability driven** — not implementation names |
| **DEV13P3**  | **Contract first** — DEV13R4, DEV13R5            |
| **DEV13P4**  | **Schema based** — typed ports                   |
| **DEV13P5**  | **Composable** — dependency model                |
| **DEV13P6**  | **Versionable** — DEV13R5                        |
| **DEV13P7**  | **Traceable** — DEV13R8                          |
| **DEV13P8**  | **Extensible** — provider registration           |
| **DEV13P9**  | **Deterministic** — validation reproducible      |
| **DEV13P10** | **Auditable** — Component Audit                  |

### 3.2 Inviolable rules (DEV13R1–12)

| ID           | Regra                                                                                      |
| ------------ | ------------------------------------------------------------------------------------------ |
| **DEV13R1**  | **Todo componente é convertido para PCM antes de ser utilizado**                           |
| **DEV13R2**  | **Nenhum componente nativo é exposto ao Core SDK**                                         |
| **DEV13R3**  | **Todo componente possui identidade persistente**                                          |
| **DEV13R4**  | **Todo componente define explicitamente entradas, saídas e capacidades**                   |
| **DEV13R5**  | **Todo contrato é versionável**                                                            |
| **DEV13R6**  | **Toda compatibilidade é explicitamente declarada**                                        |
| **DEV13R7**  | **Toda biblioteca externa é adaptada ao PCM**                                              |
| **DEV13R8**  | **Toda alteração preserva rastreabilidade**                                                |
| **DEV13R9**  | **Toda representação é independente da plataforma**                                        |
| **DEV13R10** | **Toda comunicação ocorre exclusivamente via Runtime**                                     |
| **DEV13R11** | **O PCM pode representar componentes de qualquer ambiente VPL**                            |
| **DEV13R12** | **O PCM constitui a autoridade oficial sobre a representação de componentes paramétricos** |

---

## 4. Repository Architecture

### 4.1 Code locations

```
packages/grasshopper/
├── definition/                 # GDM — references PCM Component Type ids
├── pcm/                        # DEV13 authority
│   ├── schema/                 # Component, Port, Contract schemas
│   ├── registry/               # Capability, Schema, Component registries
│   ├── validation/             # Compatibility, schema validation
│   └── discovery/              # Discovery pipeline interfaces
└── execution/                  # DEV12 — consumes PCM Execution Contract

apps/grasshopper-platform/
├── components/                 # PE AI thin GH components
└── adapters/                   # Native → PCM Component Adapter — DEV13R7
```

---

## 5. Package Architecture

### 5.1 Official entities

| Entity               | Description                                            |
| -------------------- | ------------------------------------------------------ |
| **Component**        | Canonical component instance descriptor                |
| **Component Type**   | Stable type id — maps GDM DEV09                        |
| **Capability**       | Semantic capability tag — e.g. `geometry.curve.create` |
| **Input Port**       | Typed input — DEV13R4                                  |
| **Output Port**      | Typed output — DEV13R4                                 |
| **Parameter**        | Configurable parameter schema                          |
| **Contract**         | Execution + IO contract — DEV13R5                      |
| **Execution Policy** | Single, iterative, recursive — aligns DEV12            |
| **Metadata**         | Docs, tags, extensibility                              |
| **Dependency**       | Requires other Component Types                         |
| **Compatibility**    | Platform/library matrix — DEV13R6                      |
| **Provider**         | Adapter provider id                                    |
| **Library**          | Logical library — not raw GH package path              |
| **Version**          | Component + contract version                           |
| **Documentation**    | Human-readable spec — DEV13R4                          |
| **Diagnostics**      | Known failure modes                                    |

### 5.2 Component model (canonical)

| Field                  | Required    | Notes                         |
| ---------------------- | ----------- | ----------------------------- |
| **Component ID**       | Yes         | UUID — DEV13R3                |
| **Component Type**     | Yes         | Stable canonical id — GDM ref |
| **Version**            | Yes         | Semver — DEV13R5              |
| **Capabilities**       | Yes         | Array — DEV13R4               |
| **Input Schema**       | Yes         | Port definitions              |
| **Output Schema**      | Yes         | Port definitions              |
| **Execution Contract** | Yes         | Policy, constraints           |
| **Compatibility**      | Yes         | DEV13R6                       |
| **Provider**           | Yes         | Adapter source                |
| **Library**            | Optional    | Logical grouping              |
| **Dependencies**       | Optional    | Component Type refs           |
| **Documentation**      | Recommended | Explainability                |
| **Trace**              | Yes         | DEV13R8 — adapter mapping     |

### 5.3 Official models

| Model                    | Purpose                      |
| ------------------------ | ---------------------------- |
| **Component Schema**     | Root PCM entity              |
| **Input Schema**         | Port + type + optional       |
| **Output Schema**        | Port + type                  |
| **Capability Model**     | Taxonomy + registry          |
| **Execution Contract**   | DEV12 Node Executor input    |
| **Compatibility Matrix** | Platform × library × version |
| **Version Model**        | Contract lineage — DEV13R5   |
| **Dependency Model**     | Requires / conflicts         |

### 5.4 Capability taxonomy (examples)

| Capability prefix | Domain                                   |
| ----------------- | ---------------------------------------- |
| `geometry.*`      | Shape operations                         |
| `math.*`          | Numeric                                  |
| `list.*`          | Data trees                               |
| `transform.*`     | Spatial transforms                       |
| `analysis.*`      | Metrics                                  |
| `input.*`         | User parameters                          |
| `output.*`        | Sinks                                    |
| `utility.*`       | Helpers                                  |
| `custom.*`        | Registered extensions — ontology-aligned |

---

## 6. Application Architecture

### 6.1 Registration flow

```
Native component discovered (GH plugin, package)
    → Component Adapter (DEV08)
    → Normalization Pipeline
    → Schema Validation Pipeline — DEV13R4
    → Capability Mapping Pipeline
    → Compatibility Validation — DEV13R6
    → Registration Pipeline → Component Registry
    → PCM Manifest update
    → Runtime Registry API — DEV13R10
    → Available to GDM parser, Execution, PSG, Core SDK
```

### 6.2 Usage in GDM (DEV09)

GDM **Node.Component Type** **must** resolve to registered PCM Component Type — parser rejects unknown types unless `custom.*` registered — DEV13R1.

### 6.3 Usage in Execution (DEV12)

Node Executor loads **Execution Contract** from PCM for each node — never GH `IGH_Component` metadata in execution core — DEV13R2.

### 6.4 Usage in PSG (DEV10)

Semantic interpreters map PCM **Capabilities** to Semantic Operations — not native component names.

---

## 7. SDK Architecture

PCM DTOs — `PeAiStudio.Parametric.Component.*`:

| DTO                        | Consumer             |
| -------------------------- | -------------------- |
| **ComponentDto**           | Registry queries     |
| **CapabilityDto**          | Generation, analysis |
| **ExecutionContractDto**   | DEV12                |
| **CompatibilityMatrixDto** | Validation UI        |

**DEV13R2:** Core SDK interfaces use PCM DTOs only — never `Grasshopper.Kernel` types.

---

## 8. Runtime Architecture

### 8.1 Runtime Component Registry API — DEV13R10

| Operation                 | Responsibility        |
| ------------------------- | --------------------- |
| **RegisterComponent**     | Adapter submits PCM   |
| **GetComponent**          | By Component Type id  |
| **ListCapabilities**      | Capability Registry   |
| **ValidateCompatibility** | DEV13R6               |
| **ResolveContract**       | For execution — DEV12 |

---

## 9. State Management

### 9.1 Component lifecycle (registry)

```
Discovered → Normalized → Validated → Registered → Deprecated → Archived
```

### 9.2 Versioning — DEV13R5

| Change                 | Version bump |
| ---------------------- | ------------ |
| **Breaking IO schema** | Major        |
| **New optional port**  | Minor        |
| **Documentation only** | Patch        |

Deprecated components remain in registry for replay — DEV13R8.

---

## 10. Dependency Rules

### 10.1 Dependency matrix

| From                    | To               | Allowed                |
| ----------------------- | ---------------- | ---------------------- |
| Component Adapter       | PCM schema       | Produces               |
| GDM parser              | PCM Registry     | Resolve Component Type |
| Execution Node Executor | PCM Contract     | Yes — DEV12            |
| Core SDK                | PCM DTOs         | Yes — via Runtime      |
| Core SDK                | Native GH types  | **No** — DEV13R2       |
| PSG                     | PCM Capabilities | Read capabilities      |
| Platform UI             | PCM Registry     | Via Runtime — DEV13R10 |

---

## 11. Coding Standards

| Standard               | Rule                                           |
| ---------------------- | ---------------------------------------------- |
| **Namespace**          | `PeAiStudio.Parametric.Component.*`            |
| **Component Type ids** | `provider.library.name` — stable               |
| **Capabilities**       | Lowercase dot notation                         |
| **Schemas**            | JSON Schema in registry                        |
| **Adapters**           | One provider module per library pack — DEV13R7 |
| **Tests**              | Golden native → PCM fixtures                   |

---

## 12. Testing Strategy

**Locations:**

- `packages/grasshopper/pcm/tests/` — schema, registry, compatibility
- `tests/grasshopper/pcm/` — adapter round-trip

| Test type                | Scope                                   |
| ------------------------ | --------------------------------------- |
| **Schema validation**    | DEV13R4                                 |
| **Compatibility matrix** | DEV13R6                                 |
| **Versioning**           | DEV13R5                                 |
| **Identity stability**   | DEV13R3                                 |
| **Boundary**             | Core SDK rejects native types — DEV13R2 |
| **Compliance**           | DEV13R1–R12                             |

---

## 13. Build Pipeline

- PCM Manifest + Capability Registry CI artifacts
- Compatibility Report on standard library packs
- Component Audit in integration tests

---

## 14. Release Strategy

| Change                   | Policy                    |
| ------------------------ | ------------------------- |
| **New capability term**  | Capability Registry minor |
| **Breaking contract**    | Major + migration guide   |
| **New provider adapter** | Provider registration doc |

---

## 15. Rules

### 15.1 Official pipelines

| Pipeline                     | Purpose                   |
| ---------------------------- | ------------------------- |
| **Component Discovery**      | Find native components    |
| **Normalization**            | Native → PCM candidate    |
| **Schema Validation**        | DEV13R4                   |
| **Capability Mapping**       | Assign capabilities       |
| **Compatibility Validation** | DEV13R6                   |
| **Registration**             | Registry insert           |
| **Telemetry**                | Usage, validation metrics |

### 15.2 Public API

| API                   | Purpose                    |
| --------------------- | -------------------------- |
| **Component API**     | CRUD/query components      |
| **Capability API**    | Capability Registry        |
| **Contract API**      | Execution Contract — DEV12 |
| **Schema API**        | Input/Output schemas       |
| **Compatibility API** | Matrix queries             |
| **Registry API**      | Bulk manifest access       |

---

## 16. Constraints

| Constraint                     | Descrição |
| ------------------------------ | --------- |
| **PCM before use**             | DEV13R1   |
| **No native in Core SDK**      | DEV13R2   |
| **Explicit IO + capabilities** | DEV13R4   |
| **Declared compatibility**     | DEV13R6   |
| **Runtime only**               | DEV13R10  |
| **Official authority**         | DEV13R12  |

---

## 17. Anti-Patterns

| Anti-pattern                         | Violation | Correctivo           |
| ------------------------------------ | --------- | -------------------- |
| **GH GUID in Core SDK**              | DEV13R2   | PCM Component Type   |
| **Skip adapter for plugin**          | DEV13R7   | Component Adapter    |
| **Implicit capabilities**            | DEV13R4   | Capability Registry  |
| **Undeclared compatibility**         | DEV13R6   | Compatibility Matrix |
| **Mutable contract without version** | DEV13R5   | Version bump         |
| **Direct registry from UI**          | DEV13R10  | Runtime API          |
| **Execution reads GH metadata**      | DEV13R2   | PCM Contract         |
| **Duplicate Component Type ids**     | DEV13R3   | Registry uniqueness  |
| **GDM node without PCM ref**         | DEV13R1   | Parser validation    |

---

## 18. Future Evolution

| Horizon                             | Capability                       |
| ----------------------------------- | -------------------------------- |
| **Dynamo / Houdini PCM adapters**   | DEV13R11                         |
| **Community component marketplace** | Signed PCM manifests             |
| **AI-suggested capabilities**       | Human-approved registration only |
| **Cross-project component sharing** | Registry federation              |

**Frozen:** DEV13R1–12, entities §5.1, component model §5.2, models §5.3, pipelines §15.1, PCM Graph schema.

---

## 19. Integration

### 19.1 Development stack

| Documento                                                                                                      | Integração                     |
| -------------------------------------------------------------------------------------------------------------- | ------------------------------ |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV-08                               | Component Registry, adapters   |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md) DEV-09                                         | Component Type refs            |
| [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md) DEV-10                     | Capability → semantic ops      |
| [Grasshopper Definition Lifecycle Architecture](GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md) DEV-11       | Validated registry gate        |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md) DEV-12                 | Execution Contract             |
| [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md) DEV-14                               | ComponentAdded/Removed events  |
| [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) DEV-15 | Component Context layer        |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) DEV-17             | Component Selector — DEV17R2   |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV-18                 | Dependency Analysis — DEV18R2  |
| [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) DEV-19                       | Constraint Inspector — DEV19R6 |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV-03                                                         | Registry API — DEV13R10        |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV-02                                                       | PCM DTOs only — DEV13R2        |

### 19.2 Ownership matrix

| Topic                         | Owner                |
| ----------------------------- | -------------------- |
| **PCM schema**                | **DEV13 (this doc)** |
| **PCM Graph schema**          | **DEV13** (`PCM_*`)  |
| **GDM graph**                 | DEV09                |
| **Native adapters**           | DEV08                |
| **Execution contracts usage** | DEV12                |
| **Semantic mapping**          | DEV10                |

### 19.3 Extended parametric stack

| Layer          | DEV                  |
| -------------- | -------------------- |
| Platform       | DEV08                |
| **Perception** | **DEV14 Observer**   |
| **Context**    | **DEV15 Sync**       |
| **Actuation**  | **DEV16**            |
| **Synthesis**  | **DEV17 Generation** |
| **Evaluation** | **DEV18 Analysis**   |
| **Diagnosis**  | **DEV19 Debug**      |
| **Components** | **DEV13 PCM**        |
| Structure      | DEV09 GDM            |
| Semantics      | DEV10 PSG            |
| Lifecycle      | DEV11                |
| Execution      | DEV12                |

---

## 20. Epilogue

Um componente Grasshopper é uma classe num plugin. Um **componente PCM** é uma **capacidade contratada** — portável, versionada, auditável.

Ao separar implementação nativa de representação canónica, o PE AI Studio ganha um ecossistema que evolui sem quebrar cognição — geração referencia capacidades, execução honra contratos, análise compreende schemas — **não** assemblies McNeel.

> _"O Parametric Component Model estabelece uma representação canônica para componentes paramétricos, permitindo que o PE AI Studio raciocine sobre capacidades computacionais em vez de implementações específicas, preservando independência de plataforma e evolução contínua do ecossistema."_

---

## Document History

| Version | Date       | Author                   | Changes                                                           |
| ------- | ---------- | ------------------------ | ----------------------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Parametric Component Model Architecture — DEV13-PEAI-2026 |

## Related Documents

| Document                                                                                                | Relationship              |
| ------------------------------------------------------------------------------------------------------- | ------------------------- |
| [Development Index](README.md)                                                                          | Navigation                |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                               | Adapters — DEV08          |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md)                                         | GDM refs — DEV09          |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)                 | Contracts — DEV12         |
| [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md)                               | Component events — DEV14  |
| [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) | Component Context — DEV15 |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                                         | Registry API — DEV03      |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                                      | tests/grasshopper/pcm/    |

## Component Pipeline

```
Native component → Adapter → PCM → Registry → GDM · Execution · PSG · Cognition
```
