# Grasshopper Definition Lifecycle Architecture

## Definition Lifecycle — Evolução Temporal Oficial de Definições Paramétricas

| Field                | Value                                                                                                                                                             |
| -------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**      | DEV11-PEAI-2026                                                                                                                                                   |
| **Version**          | 1.0                                                                                                                                                               |
| **Status**           | **Active — Maximum Definition Lifecycle Authority**                                                                                                               |
| **Owner**            | Chief Software Architect · Chief AI Architect                                                                                                                     |
| **Co-owners**        | CTO · Chief Product Architect                                                                                                                                     |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                                                               |
| **Parent authority** | [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV08 · [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV03                           |
| **Model alignment**  | [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md) DEV09 · [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md) DEV10 |
| **Memory alignment** | [Memory Architecture](../architecture/MEMORY_ARCHITECTURE.md) CA-03                                                                                               |
| **Last Reviewed**    | 2026-07-23                                                                                                                                                        |
| **Horizon**          | Permanent — evolves via ADR + versioned amendment only                                                                                                            |
| **Nature**           | **Lifecycle governance layer** — state machine, transitions, versioning — not cognition                                                                           |

**Autoridade:** Este documento define **oficialmente o ciclo de vida** de uma Definição Paramétrica no PE AI Studio — estados, transições, eventos e políticas desde criação até arquivamento.

**Distinção inviolável:**

| Documento                                                                           | Pergunta                                       | Escopo                            |
| ----------------------------------------------------------------------------------- | ---------------------------------------------- | --------------------------------- |
| **Definition Lifecycle (este doc)**                                                 | _Como evolui uma definição ao longo do tempo?_ | State machine, versions, recovery |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md)                     | _Qual é a estrutura do grafo?_                 | GDM schema — DEV09                |
| [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md) | _Qual é o significado?_                        | PSG — DEV10                       |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md)           | _Como integrar no GH?_                         | Platform modules — DEV08          |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                     | _Quem orquestra?_                              | Lifecycle via Runtime — DEV03     |

**Regras de isolamento:**

- Toda definição **obedece** ao ciclo de vida aqui especificado — DEV11R12
- **Exactamente um** estado corrente — DEV11R1
- Comunicação **exclusivamente** via Runtime — DEV11R11
- Lifecycle **independente** da implementação Grasshopper — DEV11R10

---

## Princípio Fundamental

Uma definição paramétrica **não é apenas um ficheiro**.

É um **artefacto vivo** — estado evolui continuamente, observável, analisável, explicável, versionável, optimizável e reproduzível.

O Lifecycle Architecture fornece um modelo **determinístico** para acompanhar essa evolução.

---

## Princípio Arquitetural Oficial

> _"O Grasshopper Definition Lifecycle estabelece a evolução temporal oficial das definições paramétricas do PE AI Studio, preservando rastreabilidade, consistência, versionamento e independência da plataforma."_

---

## Official Artifacts

| Artefacto              | Definição                                            |
| ---------------------- | ---------------------------------------------------- |
| **Lifecycle Manifest** | State machine version, allowed transitions, policies |
| **State Report**       | Current state + invariants — DEV11R1                 |
| **Transition Report**  | Last transition validation result — DEV11R2          |
| **Execution Timeline** | Ordered lifecycle events — DEV11R9                   |
| **Version History**    | Version chain — DEV11R4, DEV11R5                     |
| **Recovery Report**    | Recovery attempts — DEV11R6                          |
| **Lifecycle Audit**    | Conformidade DEV11R — DEV11R7                        |
| **Lifecycle Graph**    | GDL Graph instance — `GDL_*` nodes                   |

---

## Official Lifecycle Graph

O **Definition Lifecycle Graph (GDL Graph)** — node type `GDL_*`:

```
Definition (identity — DEV11R8)
    ↓
State Machine (DEV11)
    ↓
Lifecycle Manager
    ↓
Runtime (DEV03)
    ↓
Core SDK (DEV02)
    ↓
Memory · Reasoning · Planning
```

**Data path integration:**

```
Platform event → Lifecycle transition → GDM (DEV09) → PSG (DEV10) → Cognitive services
```

---

## Official Stack

```
Grasshopper definition artifact
    ↓
Grasshopper Platform (DEV08)
    ↓
Lifecycle Manager (DEV11)
    ↓
GDM parse/normalize (DEV09)
    ↓
PSG interpret (DEV10) — on Contextualized+
    ↓
Runtime session + Memory (DEV03, CA-03)
```

---

## 1. Mission

Fornecer um modelo **determinístico** para acompanhar a evolução de definições paramétricas — garantindo **rastreabilidade**, **consistência**, **versionamento** e integração com Runtime e Core SDK.

**Objectivos:**

1. Autoridade oficial sobre evolução temporal — DEV11R12
2. State machine formal — DEV11R1, DEV11R2
3. Histórico imutável — DEV11R4
4. Snapshots versionados — DEV11R5
5. Recovery em falhas — DEV11R6
6. Integração GDM → PSG → cognição por estado

---

## 2. Vision

**Visão:** Observação, sincronização de contexto, geração, análise e depuração operam sobre **estados e transições padronizados** — não apenas ficheiros ou eventos isolados.

| Dimensão                 | Estado alvo                       |
| ------------------------ | --------------------------------- |
| **Lifecycle driven**     | All ops respect current state     |
| **State machine**        | Deterministic transitions         |
| **Event driven**         | DEV11R3 — every state emits event |
| **Immutable history**    | DEV11R4 — append-only             |
| **Version first**        | DEV11R5 — snapshots on Versioned  |
| **Recoverable**          | DEV11R6                           |
| **Observable**           | Timeline, telemetry               |
| **Platform independent** | DEV11R10                          |

---

## 3. Development Principles

### 3.1 Lifecycle qualities (DEV11P1–10)

| ID           | Princípio                                        |
| ------------ | ------------------------------------------------ |
| **DEV11P1**  | **Lifecycle driven** — no orphan operations      |
| **DEV11P2**  | **State machine** — explicit states — DEV11R1    |
| **DEV11P3**  | **Event driven** — DEV11R3                       |
| **DEV11P4**  | **Immutable history** — DEV11R4                  |
| **DEV11P5**  | **Version first** — DEV11R5                      |
| **DEV11P6**  | **Recoverable** — DEV11R6                        |
| **DEV11P7**  | **Observable** — Execution Timeline              |
| **DEV11P8**  | **Auditable** — DEV11R7                          |
| **DEV11P9**  | **Extensible** — new states via manifest version |
| **DEV11P10** | **Platform independent** — DEV11R10              |

### 3.2 Inviolable rules (DEV11R1–12)

| ID           | Regra                                                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------- |
| **DEV11R1**  | **Toda definição possui exactamente um estado corrente**                                             |
| **DEV11R2**  | **Toda transição é validada** — Transition Validator                                                 |
| **DEV11R3**  | **Todo estado gera evento**                                                                          |
| **DEV11R4**  | **Toda alteração preserva histórico imutável**                                                       |
| **DEV11R5**  | **Todo Snapshot é versionado**                                                                       |
| **DEV11R6**  | **Toda falha é recuperável quando possível**                                                         |
| **DEV11R7**  | **Todo estado é auditável**                                                                          |
| **DEV11R8**  | **Toda definição possui identidade persistente**                                                     |
| **DEV11R9**  | **Toda execução é rastreável**                                                                       |
| **DEV11R10** | **O Lifecycle é independente da implementação do Grasshopper**                                       |
| **DEV11R11** | **Toda comunicação ocorre exclusivamente através do Runtime**                                        |
| **DEV11R12** | **O Lifecycle constitui a autoridade oficial sobre a evolução temporal das definições paramétricas** |

---

## 4. Repository Architecture

### 4.1 Code locations

```
packages/grasshopper/
├── definition/                 # GDM — DEV09
├── psg/                        # PSG — DEV10
└── lifecycle/                  # DEV11 authority
    ├── state-machine/          # States, transitions
    ├── events/                 # Lifecycle events
    ├── versioning/             # Version Manager
    ├── snapshots/              # Snapshot Manager
    ├── recovery/               # Recovery Manager
    └── audit/                  # Audit Manager

apps/grasshopper-platform/
└── services/                   # Lifecycle facade → Runtime only
```

**Orchestration:** Runtime invokes Lifecycle Manager — Platform reports transitions — never bypasses Runtime — DEV11R11.

---

## 5. Package Architecture

### 5.1 Official components

| Component                 | Responsibility                                             |
| ------------------------- | ---------------------------------------------------------- |
| **Lifecycle Manager**     | Orchestrate state machine — single current state — DEV11R1 |
| **State Machine**         | States + allowed transitions                               |
| **Transition Validator**  | Validate transition pre/post conditions — DEV11R2          |
| **Event Dispatcher**      | Emit lifecycle events — DEV11R3                            |
| **Version Manager**       | Version chain — DEV11R5                                    |
| **Snapshot Manager**      | GDM/PSG snapshots at Versioned — DEV11R5                   |
| **Recovery Manager**      | Failed → recover path — DEV11R6                            |
| **Consistency Validator** | State vs GDM/PSG consistency                               |
| **Telemetry Manager**     | Metrics per state/transition                               |
| **Audit Manager**         | Lifecycle Audit — DEV11R7                                  |

### 5.2 Official states

| State              | Meaning                                    |
| ------------------ | ------------------------------------------ |
| **Created**        | Identity allocated — DEV11R8               |
| **Loaded**         | Native artifact loaded in platform         |
| **Parsed**         | GDM produced — DEV09                       |
| **Normalized**     | GDM canonical normalization complete       |
| **Validated**      | GDM validation passed                      |
| **Contextualized** | Linked to session/project context          |
| **Observed**       | Observers active — DEV08 observers/        |
| **Executing**      | Solution/recompute in progress             |
| **Solved**         | Solution pass complete                     |
| **Succeeded**      | End-state success path                     |
| **Failed**         | Error — recovery eligible — DEV11R6        |
| **Optimized**      | Optimization run applied                   |
| **Generated**      | Cognitively generated definition committed |
| **Modified**       | User/system modification detected          |
| **Versioned**      | Snapshot + version recorded — DEV11R5      |
| **Archived**       | Terminal — read-only retention             |

### 5.3 Official transitions

| Transition        | From (typical)                            | To (typical)       |
| ----------------- | ----------------------------------------- | ------------------ |
| **Create**        | —                                         | Created            |
| **Load**          | Created                                   | Loaded             |
| **Parse**         | Loaded                                    | Parsed             |
| **Normalize**     | Parsed                                    | Normalized         |
| **Validate**      | Normalized                                | Validated          |
| **Contextualize** | Validated                                 | Contextualized     |
| **Observe**       | Contextualized                            | Observed           |
| **Execute**       | Observed                                  | Executing          |
| **Solve**         | Executing                                 | Solved             |
| **Optimize**      | Solved                                    | Optimized          |
| **Generate**      | Validated+                                | Generated          |
| **Modify**        | Most states                               | Modified           |
| **Version**       | Modified, Optimized, Generated, Succeeded | Versioned          |
| **Archive**       | Versioned, Failed                         | Archived           |
| **Restore**       | Archived, Failed                          | Loaded / Versioned |

**Note:** Exact transition matrix defined in Lifecycle Manifest — invalid transitions **rejected** — DEV11R2.

### 5.4 Official lifecycle events

| Event                   | Emitted on         |
| ----------------------- | ------------------ |
| **DefinitionCreated**   | Created            |
| **DefinitionLoaded**    | Loaded             |
| **DefinitionParsed**    | Parsed             |
| **DefinitionValidated** | Validated          |
| **DefinitionSolved**    | Solved             |
| **DefinitionFailed**    | Failed             |
| **DefinitionModified**  | Modified           |
| **DefinitionOptimized** | Optimized          |
| **DefinitionGenerated** | Generated          |
| **DefinitionArchived**  | Archived           |
| **DefinitionRestored**  | Restore transition |

All events include `definition_id`, `state`, `timestamp`, `trace_id` — DEV11R9.

### 5.5 Official models

| Model                 | Purpose                         |
| --------------------- | ------------------------------- |
| **Lifecycle State**   | Current state + metadata        |
| **Transition Graph**  | Allowed edges — GDL schema      |
| **Execution History** | Immutable append-only — DEV11R4 |
| **Version Chain**     | Snapshot lineage — DEV11R5      |
| **Snapshot Timeline** | Temporal snapshots              |
| **Recovery Graph**    | Recovery paths from Failed      |

---

## 6. Application Architecture

### 6.1 Happy-path lifecycle

```
Create → Load → Parse → Normalize → Validate → Contextualize
    → Observe → Execute → Solve → Succeeded
    → (optional) Optimize → Version → (optional) Archive
```

### 6.2 GDM / PSG binding by state

| State               | DEV09 GDM             | DEV10 PSG               |
| ------------------- | --------------------- | ----------------------- |
| **Parsed+**         | GDM instance required | —                       |
| **Validated+**      | GDM validated         | —                       |
| **Contextualized+** | GDM + session binding | PSG interpret triggered |
| **Versioned**       | GDM snapshot          | PSG snapshot            |
| **Archived**        | Frozen snapshot refs  | Frozen PSG ref          |

### 6.3 Failure and recovery — DEV11R6

```
Executing → Failed
    → Recovery Manager.evaluate()
    → Restore (last Versioned snapshot) | Retry Execute | Archive
    → Recovery Report + Lifecycle Audit
```

### 6.4 Modify loop

```
Modified → re-Validate → (Contextualize if needed) → Observe → …
    → Version (immutable history preserved — DEV11R4)
```

---

## 7. SDK Architecture

Lifecycle DTOs — `PeAiStudio.Parametric.Lifecycle.*`:

| DTO                      | Purpose                  |
| ------------------------ | ------------------------ |
| **LifecycleStateDto**    | Current state — DEV11R1  |
| **TransitionRequestDto** | Requested transition     |
| **VersionChainDto**      | Version history          |
| **SnapshotRefDto**       | GDM/PSG snapshot pointer |

Platform and Core SDK **request transitions via Runtime** — never mutate state directly — DEV11R11.

---

## 8. Runtime Architecture

### 8.1 Runtime Lifecycle API

| Operation                | Responsibility             |
| ------------------------ | -------------------------- |
| **RegisterDefinition**   | Create — DEV11R8           |
| **GetLifecycleState**    | Current state              |
| **RequestTransition**    | Validate + apply — DEV11R2 |
| **GetVersionHistory**    | Version chain              |
| **RestoreSnapshot**      | Recovery — DEV11R6         |
| **GetExecutionTimeline** | DEV11R9                    |

Runtime owns **session-scoped** lifecycle instances — coordinates with DEV09 Definition API and DEV10 PSG interpret jobs.

### 8.2 Event routing — DEV11R11

```
Platform → Runtime.RequestTransition → Lifecycle Manager
    → Event Dispatcher → Runtime Event Bus
    → Memory (CA-03) · Observers · Context Sync · Core SDK hooks
```

---

## 9. State Management

### 9.1 State invariants — DEV11R1

```
∀ definition d : |current_state(d)| = 1
∀ transition t : valid(source_state, target_state) ∨ reject
```

### 9.2 Versioning — DEV11R5

| Artifact                   | Versioned                     |
| -------------------------- | ----------------------------- |
| **GDM Definition**         | Yes — on Version transition   |
| **PSG**                    | Yes — if interpreted          |
| **Lifecycle State record** | Append-only history — DEV11R4 |

### 9.3 Archive policy

**Archived** definitions: read-only — Restore only via validated transition — audit required — DEV11R7.

---

## 10. Dependency Rules

### 10.1 Dependency matrix

| From              | To                     | Allowed                         |
| ----------------- | ---------------------- | ------------------------------- |
| Lifecycle Manager | GDM (DEV09)            | Read/write per state            |
| Lifecycle Manager | PSG (DEV10)            | Trigger on Contextualized+      |
| Platform          | Lifecycle direct       | **No** — via Runtime — DEV11R11 |
| Core SDK          | Lifecycle state direct | **No** — via Runtime            |
| Memory            | Lifecycle events       | Subscribe via Runtime           |
| Observers         | Lifecycle              | Report → transition requests    |

### 10.2 Transition validation — DEV11R2

Preconditions examples:

| Transition        | Precondition                                    |
| ----------------- | ----------------------------------------------- |
| **Parse**         | Loaded + native doc available                   |
| **Validate**      | Normalized GDM present                          |
| **Contextualize** | Validated + active session                      |
| **Execute**       | Observed + not Archived                         |
| **Version**       | Modified \| Optimized \| Generated \| Succeeded |

---

## 11. Coding Standards

| Standard          | Rule                                                    |
| ----------------- | ------------------------------------------------------- |
| **Namespace**     | `PeAiStudio.Parametric.Lifecycle.*`                     |
| **Definition ID** | UUID — immutable — DEV11R8                              |
| **State enum**    | Official list §5.2 only — manifest versioned            |
| **Events**        | Immutable records — append-only                         |
| **Transitions**   | Single-threaded per definition id                       |
| **Logging**       | `definition_id`, `from_state`, `to_state`, `trace_id`   |
| **Tests**         | State machine table-driven — all invalid edges rejected |

---

## 12. Testing Strategy

**Locations:**

- `packages/grasshopper/lifecycle/tests/` — state machine, versioning, recovery
- `tests/grasshopper/lifecycle/` — Runtime integration

| Test type             | Scope                                        |
| --------------------- | -------------------------------------------- |
| **State machine**     | All valid/invalid transitions — DEV11R2      |
| **Single state**      | DEV11R1 — concurrency                        |
| **Event emission**    | DEV11R3 — every transition                   |
| **Immutable history** | DEV11R4 — no mutation                        |
| **Version chain**     | DEV11R5                                      |
| **Recovery**          | Failed → Restore — DEV11R6                   |
| **Compliance**        | DEV11R1–R12                                  |
| **Runtime boundary**  | No direct platform state mutation — DEV11R11 |

---

## 13. Build Pipeline

- Lifecycle Manifest (transition matrix) as CI artifact
- State machine compliance tests in `make ci`
- Lifecycle Audit on integration scenarios

---

## 14. Release Strategy

| Change                     | Policy                                |
| -------------------------- | ------------------------------------- |
| **New state**              | Lifecycle Manifest minor + migration  |
| **Removed transition**     | Major — DEV11R7 audit trail preserved |
| **Recovery policy change** | Documented in Recovery Report schema  |

---

## 15. Rules

### 15.1 Official pipelines

| Pipeline                  | Purpose                       |
| ------------------------- | ----------------------------- |
| **Creation Pipeline**     | Create → Load                 |
| **Validation Pipeline**   | Parse → Validate — ties DEV09 |
| **Execution Pipeline**    | Execute → Solve               |
| **Versioning Pipeline**   | Version + Snapshot — DEV11R5  |
| **Optimization Pipeline** | Optimize transition           |
| **Archiving Pipeline**    | Archive terminal              |
| **Recovery Pipeline**     | Failed → Restore — DEV11R6    |
| **Telemetry Pipeline**    | State duration metrics        |

### 15.2 Public API

| API                | Purpose                               |
| ------------------ | ------------------------------------- |
| **Lifecycle API**  | Register, query lifecycle             |
| **State API**      | Get/set via validated transition only |
| **Transition API** | RequestTransition                     |
| **Version API**    | History, snapshot refs                |
| **Recovery API**   | Restore, retry                        |
| **Audit API**      | Lifecycle Audit, timeline             |

---

## 16. Constraints

| Constraint                | Descrição |
| ------------------------- | --------- |
| **Single current state**  | DEV11R1   |
| **Validated transitions** | DEV11R2   |
| **Runtime only**          | DEV11R11  |
| **Immutable history**     | DEV11R4   |
| **Persistent identity**   | DEV11R8   |
| **Platform agnostic**     | DEV11R10  |
| **Official authority**    | DEV11R12  |

---

## 17. Anti-Patterns

| Anti-pattern                      | Violation        | Correctivo                |
| --------------------------------- | ---------------- | ------------------------- |
| **Direct state mutation**         | DEV11R1, DEV11R2 | RequestTransition         |
| **Skip Parse/Validate**           | Lifecycle order  | Enforce transition matrix |
| **Mutable version history**       | DEV11R4          | Append-only store         |
| **Platform sets state**           | DEV11R11         | Runtime API               |
| **Orphan file without lifecycle** | DEV11R12         | RegisterDefinition        |
| **Silent Failed state**           | DEV11R3, DEV11R6 | Event + Recovery          |
| **Unversioned snapshot**          | DEV11R5          | Version transition        |
| **Cognition bypasses lifecycle**  | DEV11R11         | Runtime hooks             |
| **GH-specific state names**       | DEV11R10         | Official enum §5.2        |
| **Multiple current states**       | DEV11R1          | Lifecycle Manager lock    |

---

## 18. Future Evolution

| Horizon                            | Capability                      |
| ---------------------------------- | ------------------------------- |
| **Branching versions**             | Parallel Version chains         |
| **Lifecycle policies per project** | Policy packs in manifest        |
| **Cross-platform lifecycle**       | Same GDL for Dynamo definitions |
| **Predictive recovery**            | ML-suggested Restore point      |
| **Collaborative lifecycle**        | Multi-user transition locks     |

**Frozen:** DEV11R1–12, states §5.2, transitions §5.3, events §5.4, GDL Graph schema, pipelines §15.1.

---

## 19. Integration

### 19.1 Development stack

| Documento                                                                                                      | Integração                           |
| -------------------------------------------------------------------------------------------------------------- | ------------------------------------ |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV-02                                                       | Hooks on Generated, Optimized states |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV-03                                                         | Lifecycle orchestration — DEV11R11   |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV-08                               | Platform reports transitions         |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md) DEV-09                                         | GDM at Parsed+ states                |
| [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md) DEV-10                     | PSG at Contextualized+               |
| [Memory Architecture](../architecture/MEMORY_ARCHITECTURE.md) CA-03                                            | Version history, episodic            |
| [Reasoning Architecture](../architecture/REASONING_ARCHITECTURE.md) CA-04                                      | Planning triggers on Validated+      |
| [Rhino Context Synchronization Architecture](RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) DEV-07             | CAD context symmetry                 |
| [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) DEV-15 | Lifecycle Context on Contextualized  |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md) DEV-12                 | Execute/Solved execution layer       |
| [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) DEV-13                   | Component contracts at Execute       |
| [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md) DEV-14                               | SolutionStarted/Completed events     |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) DEV-17             | Generated state — DEV17R1            |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV-18                 | Validated+ analysis — DEV18R1        |
| [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) DEV-19                       | Failed state trigger — DEV19R9       |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) DEV-16                   | Apply after Generated                |

### 19.2 Ownership matrix

| Topic                    | Owner                |
| ------------------------ | -------------------- |
| **Definition Lifecycle** | **DEV11 (this doc)** |
| **GDL Graph schema**     | **DEV11** (`GDL_*`)  |
| **GDM structural model** | DEV09                |
| **PSG semantic model**   | DEV10                |
| **Platform integration** | DEV08                |
| **Orchestration**        | DEV03 Runtime        |
| **Execution compute**    | DEV12                |

---

## 20. Epilogue

Ficheiros nascem e morrem no disco. **Definições** no PE AI Studio **vivem** — com estado, histórico, versões e recuperação.

Ao governar a evolução temporal, o Lifecycle transforma observação, contexto, geração e análise em operações sobre um **contrato formal** — não sobre suposições sobre o que um `.gh` "deve" estar a fazer.

> _"O Grasshopper Definition Lifecycle estabelece a evolução temporal oficial das definições paramétricas do PE AI Studio, preservando rastreabilidade, consistência, versionamento e independência da plataforma."_

---

## Document History

| Version | Date       | Author                   | Changes                                                                 |
| ------- | ---------- | ------------------------ | ----------------------------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Grasshopper Definition Lifecycle Architecture — DEV11-PEAI-2026 |

## Related Documents

| Document                                                                                                | Relationship                  |
| ------------------------------------------------------------------------------------------------------- | ----------------------------- |
| [Development Index](README.md)                                                                          | Navigation                    |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                               | Platform integration — DEV08  |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md)                                         | GDM — DEV09                   |
| [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)                     | PSG — DEV10                   |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)                 | Execution — DEV12             |
| [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md)                   | PCM — DEV13                   |
| [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md)                               | Lifecycle triggers — DEV14    |
| [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) | Lifecycle Context — DEV15     |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md)             | Generated state — DEV17       |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md)                 | Validated+ analysis — DEV18   |
| [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md)                       | Failed state — DEV19          |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)                   | Apply after Generated — DEV16 |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                                         | Orchestration — DEV03         |
| [Memory Architecture](../architecture/MEMORY_ARCHITECTURE.md)                                           | Version memory — CA-03        |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                                      | tests/grasshopper/lifecycle/  |

## Lifecycle Pipeline

```
Create → Load → Parse (GDM) → Validate → Contextualize → Observe
    → Execute → Solve → Version (snapshot) → Archive
    ↳ Failed → Recovery → Restore
```
