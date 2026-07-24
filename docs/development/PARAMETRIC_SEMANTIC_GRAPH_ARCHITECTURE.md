# Parametric Semantic Graph Architecture

## Parametric Semantic Graph (PSG) — Linguagem Semântica Paramétrica PE AI Studio

| Field                  | Value                                                                                                                                           |
| ---------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**        | DEV10-PEAI-2026                                                                                                                                 |
| **Version**            | 1.0                                                                                                                                             |
| **Status**             | **Active — Maximum Parametric Semantic Graph Authority**                                                                                        |
| **Owner**              | Chief AI Architect · Chief Software Architect                                                                                                   |
| **Co-owners**          | CTO · Chief Product Architect                                                                                                                   |
| **Issued under**       | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                                             |
| **Structural input**   | [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md) DEV09 — GDM                                                                     |
| **Parent authority**   | [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV02 · [Knowledge Graph Architecture](../architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md) CA-02 |
| **Platform alignment** | [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV08                                                                 |
| **Last Reviewed**      | 2026-07-23                                                                                                                                      |
| **Horizon**            | Permanent — evolves via ADR + versioned amendment only                                                                                          |
| **Nature**             | **Semantic interpretation layer** — meaning over structure — ontology-aligned — not platform parsing                                            |

**Autoridade:** Este documento define **oficialmente o Parametric Semantic Graph (PSG)** — a interpretação semântica do [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md) (GDM).

**Distinção inviolável:**

| Documento                                                                       | Pergunta                                                     | Escopo                                        |
| ------------------------------------------------------------------------------- | ------------------------------------------------------------ | --------------------------------------------- |
| **PSG (este doc)**                                                              | _Qual é o significado arquitectural/computacional do grafo?_ | Semântica, intenções, ontologia, KG mapping   |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md)                 | _Qual é a estrutura computacional?_                          | Nodes, ports, connections — DEV09             |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md)       | _Como integrar no GH?_                                       | Parser, UI — DEV08                            |
| [Knowledge Graph Architecture](../architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md) | _Como persiste conhecimento?_                                | KG — CA-02                                    |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)                               | _Como raciocinar?_                                           | Reasoning, Planning — consome **PSG** — DEV02 |

**Regras de isolamento:**

- GDM descreve **estrutura computacional** — DEV09
- PSG descreve **significado** arquitectural, geométrico, computacional e funcional
- **Nenhum serviço cognitivo acede directamente ao GDM** — DEV10R1
- **Toda interpretação** ocorre através do PSG — DEV10R12
- PSG **independente** do Grasshopper — DEV10R10

---

## Princípio Fundamental

O Parametric Semantic Graph representa a **interpretação semântica** do GDM.

Enquanto o GDM descreve **como** a definição computa, o PSG descreve **o que significa** — intenções, relações, objectivos, constraints e padrões arquitecturais.

O PE AI Studio **não raciocina sobre componentes**. Raciocina sobre **intenções**.

---

## Princípio Arquitetural Oficial

> _"O Parametric Semantic Graph converte estruturas computacionais em conhecimento semântico. A partir dele, o PE AI Studio deixa de compreender componentes e passa a compreender intenções, relações, objetivos e significado arquitetural."_

---

## Official Artifacts

| Artefacto                    | Definição                                       |
| ---------------------------- | ----------------------------------------------- |
| **Semantic Graph**           | Root PSG instance — linked to GDM Definition ID |
| **Ontology Map**             | PSG entity → official Ontology term — DEV10R6   |
| **Intent Report**            | Extracted intents — DEV10R9 explainable         |
| **Constraint Report**        | Semantic constraints detected                   |
| **Pattern Report**           | Recognized parametric patterns                  |
| **Semantic Audit**           | Conformidade DEV10R — traceability — DEV10R5    |
| **Knowledge Mapping Report** | PSG → KG projection summary                     |
| **PSG Manifest**             | Schema version, interpreters, ontology binding  |

---

## Official PSG Graph

O **Parametric Semantic Graph (PSG Graph)** — node type `PSG_*`:

```
Grasshopper (or future VPL)
    ↓
Definition Parser (DEV08)
    ↓
GDM (DEV09)
    ↓
Semantic Interpreter (DEV10)
    ↓
PSG (this doc)
    ↓
Knowledge Graph (CA-02)
    ↓
Core SDK (DEV02)
    ↓
Reasoning · Planning · Generation · Memory
```

**Cognitive path:**

```
GDM
    ↓
Semantic Interpreter
    ↓
PSG
    ↓
Knowledge Graph
    ↓
Reasoning
    ↓
Planning
    ↓
Generation
```

---

## GDM ↔ PSG Boundary

| Layer                    | Document    | Consumed by                           |
| ------------------------ | ----------- | ------------------------------------- |
| **Structural**           | GDM — DEV09 | Semantic Interpreter only             |
| **Semantic**             | PSG — DEV10 | Core SDK cognitive services — DEV10R1 |
| **Persistent knowledge** | KG — CA-02  | Memory, Reasoning, Agents             |

**DEV10R2:** Every GDM produces **exactly one** consistent PSG (for a given ontology + interpreter version).

---

## 1. Mission

Transformar grafos paramétricos em **conhecimento semântico** utilizável pelos serviços de Context, Memory, Knowledge, Reasoning, Planning e pelos **Agentes Cognitivos**.

**Objectivos:**

1. Linguagem semântica oficial para programação visual — DEV10R12
2. GDM → PSG pipeline obrigatório — DEV10R1, DEV10R2
3. Alinhamento Ontologia — DEV10R6
4. Explainability — DEV10R9
5. KG mapping — integração CA-02
6. Multi-plataforma VPL — DEV10R11

---

## 2. Vision

**Visão:** Estruturas computacionais tornam-se **significado**. Componentes tornam-se **operações semânticas**. Wires tornam-se **fluxos de intenção**.

| Dimensão                 | Estado alvo                        |
| ------------------------ | ---------------------------------- |
| **Semantic first**       | Meaning before component names     |
| **Knowledge oriented**   | PSG feeds KG                       |
| **Explainable**          | DEV10R9 — every entity explainable |
| **Ontology driven**      | DEV10R6 — no orphan categories     |
| **Traceable**            | DEV10R5 — interpretation lineage   |
| **Platform independent** | DEV10R10, DEV10R11                 |

---

## 3. Development Principles

### 3.1 PSG qualities (DEV10P1–11)

| ID           | Princípio                                             |
| ------------ | ----------------------------------------------------- |
| **DEV10P1**  | **Semantic first** — intent over syntax               |
| **DEV10P2**  | **Platform independent** — DEV10R10                   |
| **DEV10P3**  | **Knowledge oriented** — KG mapping first-class       |
| **DEV10P4**  | **Immutable identity** — DEV10R3                      |
| **DEV10P5**  | **Explainable** — DEV10R9                             |
| **DEV10P6**  | **Traceable** — DEV10R5                               |
| **DEV10P7**  | **Extensible** — DEV10R7                              |
| **DEV10P8**  | **Composable** — modules, clusters as Semantic Module |
| **DEV10P9**  | **Graph native** — semantic graphs, not flat lists    |
| **DEV10P10** | **Ontology driven** — DEV10R6                         |
| **DEV10P11** | **Auditable** — Semantic Report — DEV10R8             |

### 3.2 Inviolable rules (DEV10R1–12)

| ID           | Regra                                                                              |
| ------------ | ---------------------------------------------------------------------------------- |
| **DEV10R1**  | **Nenhum serviço cognitivo acede directamente ao GDM**                             |
| **DEV10R2**  | **Todo GDM deverá produzir exactamente um PSG consistente**                        |
| **DEV10R3**  | **Toda entidade semântica possui identidade persistente**                          |
| **DEV10R4**  | **Toda relação deverá ser explicitamente representada**                            |
| **DEV10R5**  | **Toda interpretação será rastreável**                                             |
| **DEV10R6**  | **Toda categoria pertence à Ontologia oficial**                                    |
| **DEV10R7**  | **Toda evolução preserva compatibilidade**                                         |
| **DEV10R8**  | **Toda interpretação gera Semantic Report**                                        |
| **DEV10R9**  | **Toda entidade pode ser explicada ao utilizador**                                 |
| **DEV10R10** | **O PSG é independente do Grasshopper**                                            |
| **DEV10R11** | **O PSG pode representar grafos de outras plataformas VPL**                        |
| **DEV10R12** | **O PSG é a linguagem oficial dos serviços cognitivos para sistemas paramétricos** |

---

## 4. Repository Architecture

### 4.1 Code locations

```
packages/grasshopper/
├── definition/                 # GDM schema — DEV09
└── psg/                        # PSG schema + interpreters — DEV10 authority
    ├── schema/                 # PSG entity models
    ├── interpreters/           # Geometry, Topology, Intent, …
    ├── ontology/               # Ontology mapping tables
    ├── mapping/                # PSG → KG projection
    └── validation/             # Semantic validation

packages/core-sdk/              # Cognitive services consume PSG DTOs only — DEV10R1
```

**Semantic Interpreter** runs in Core SDK boundary (domain package `grasshopper/psg/`) — invoked by Runtime after GDM delivery — output PSG to cognitive pipeline.

### 4.2 Processing boundary

| Stage           | Owner                      | Output            |
| --------------- | -------------------------- | ----------------- |
| Native → GDM    | DEV08 parser               | GDM DTO           |
| GDM → PSG       | DEV10 Semantic Interpreter | PSG DTO           |
| PSG → KG        | CA-02 mapping              | KG entities       |
| PSG → Reasoning | DEV02                      | Hypotheses, plans |

---

## 5. Package Architecture

### 5.1 Official semantic entities

| Entity                      | Description                                         |
| --------------------------- | --------------------------------------------------- |
| **Semantic Definition**     | Root semantic view of a parametric system           |
| **Semantic Node**           | Meaningful unit mapped from GDM Node                |
| **Semantic Operation**      | Computational intent of a node group                |
| **Semantic Relationship**   | Meaningful edge — data, control, dependency         |
| **Semantic Geometry**       | Geometry-producing semantic role                    |
| **Semantic Constraint**     | Design rule, bound, limit                           |
| **Semantic Dependency**     | Upstream/downstream meaning                         |
| **Semantic Transformation** | Morph, remap, transform intent                      |
| **Semantic Pattern**        | Recognized idiom — grid, attractor, panelization, … |
| **Semantic Intent**         | High-level design goal inferred or declared         |
| **Semantic Parameter**      | Driving parameter with semantic role                |
| **Semantic Rule**           | If-then semantic logic                              |
| **Semantic Flow**           | Data/intent flow path                               |
| **Semantic Cluster**        | Encapsulated semantic module                        |
| **Semantic Module**         | Reusable semantic subgraph                          |
| **Semantic Goal**           | Target outcome — area, performance, fabrication     |
| **Semantic Result**         | Output artifact role — mesh, brep, analysis values  |

### 5.2 Semantic categories (official)

Every category **must** map to Ontology — DEV10R6:

| Category             | Typical role                        |
| -------------------- | ----------------------------------- |
| **Geometry**         | Shape creation                      |
| **Topology**         | Connectivity, adjacency             |
| **Transformation**   | Move, rotate, morph                 |
| **Analysis**         | Metrics, evaluation                 |
| **Simulation**       | Physical / environmental sim        |
| **Optimization**     | Search, fitness                     |
| **Fabrication**      | CNC, panels, nesting                |
| **Documentation**    | Annotation, scheduling              |
| **Visualization**    | Display, preview                    |
| **Environmental**    | Climate, ecology                    |
| **Structural**       | Loads, structure                    |
| **Data Processing**  | Lists, trees, filtering             |
| **Machine Learning** | ML inference nodes                  |
| **Utilities**        | Math, logic helpers                 |
| **Custom**           | Ontology-registered extensions only |

### 5.3 Official interpreters

| Interpreter                    | Input (GDM)      | Output (PSG)            |
| ------------------------------ | ---------------- | ----------------------- |
| **Geometry Interpreter**       | Geometry nodes   | Semantic Geometry       |
| **Topology Interpreter**       | Connectivity     | Topology relationships  |
| **Constraint Interpreter**     | Bounds, limits   | Semantic Constraint     |
| **Dependency Interpreter**     | Wires, order     | Semantic Dependency     |
| **Transformation Interpreter** | Transform ops    | Semantic Transformation |
| **Pattern Interpreter**        | Subgraph shapes  | Semantic Pattern        |
| **Intent Interpreter**         | Graph + metadata | Semantic Intent         |
| **Execution Interpreter**      | Execution graph  | Semantic Flow           |
| **Relationship Interpreter**   | Connections      | Semantic Relationship   |
| **Ontology Interpreter**       | All entities     | Ontology Map — DEV10R6  |

### 5.4 Official graph models

| Model                       | Purpose                             |
| --------------------------- | ----------------------------------- |
| **Semantic Graph**          | Primary PSG — all semantic entities |
| **Intent Graph**            | Goals, intents, outcomes            |
| **Dependency Graph**        | Semantic dependencies               |
| **Execution Graph**         | Semantic execution order            |
| **Knowledge Graph Mapping** | PSG → KG entity links               |
| **Relationship Graph**      | Explicit relations — DEV10R4        |
| **Constraint Graph**        | Constraints network                 |
| **Pattern Graph**           | Detected patterns                   |

### 5.5 Semantic Definition model (canonical)

| Field                      | Required | Notes                        |
| -------------------------- | -------- | ---------------------------- |
| **PSG ID**                 | Yes      | UUID — DEV10R3               |
| **GDM Definition ID**      | Yes      | Source structural ref        |
| **Version**                | Yes      | PSG version — DEV10R7        |
| **Ontology Version**       | Yes      | Bound ontology release       |
| **Semantic Nodes**         | Yes      | Array                        |
| **Semantic Relationships** | Yes      | DEV10R4                      |
| **Intents**                | Optional | Intent Graph                 |
| **Constraints**            | Optional | Constraint Graph             |
| **Patterns**               | Optional | Pattern Graph                |
| **Categories**             | Yes      | Ontology-validated — DEV10R6 |
| **Interpretation Trace**   | Yes      | DEV10R5                      |
| **Semantic Report ref**    | Yes      | DEV10R8                      |

---

## 6. Application Architecture

### 6.1 Interpretation flow

```
GDM Definition (DEV09)
    → Semantic Parsing Pipeline
    → Ontology Mapping Pipeline — DEV10R6
    → Intent Extraction Pipeline
    → Relationship Assembly Pipeline — DEV10R4
    → Constraint Assembly Pipeline
    → Knowledge Mapping Pipeline → KG projection
    → Validation Pipeline
    → PSG DTO published
    → Semantic Report (DEV10R8)
    → Runtime → Core SDK services — DEV10R1
```

### 6.2 Cognitive consumption flow

```
PSG
    → Memory Service — episodic semantic snapshots
    → Knowledge Service — KG upsert from mapping
    → Reasoning Service — graph reasoning — CA-04
    → Planning Service — parametric plans
    → [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md) — domain operations
    → Agents — MAOA collaboration over intents
```

**Forbidden:** `IReasoningService` reading GDM directly — DEV10R1.

### 6.3 Explainability — DEV10R9

Every Semantic Node exposes:

| Field               | Purpose                     |
| ------------------- | --------------------------- |
| **Human label**     | User-facing name            |
| **Explanation**     | Why this semantic role      |
| **Source GDM refs** | Traceability — DEV10R5      |
| **Ontology term**   | Official category — DEV10R6 |

---

## 7. SDK Architecture

PSG DTOs exposed via public SDK — `PeAiStudio.Parametric.Semantic.*`:

| DTO                    | Consumer               |
| ---------------------- | ---------------------- |
| **SemanticGraphDto**   | All cognitive services |
| **SemanticIntentDto**  | Planning, Agents       |
| **SemanticPatternDto** | Reasoning, GHIE        |
| **OntologyMapDto**     | Knowledge Service      |

GDM DTOs (`PeAiStudio.Definition.*`) **must not** appear in Reasoning, Planning, Memory service interfaces — DEV10R1.

---

## 8. Runtime Architecture

### 8.1 Runtime Semantic Pipeline

| Operation          | Flow                             |
| ------------------ | -------------------------------- |
| **SubmitGdm**      | Platform → GDM stored            |
| **InterpretGdm**   | GDM → Semantic Interpreter → PSG |
| **GetPsg**         | PSG by id — cognitive services   |
| **MapToKnowledge** | PSG → KG projection job          |

Runtime orchestrates GDM → PSG — cognitive services **request PSG**, never GDM — DEV10R10, DEV10R1.

### 8.2 Session binding

PSG links to Definition session (DEV08), GDM id (DEV09), and KG project scope (CA-02).

---

## 9. State Management

### 9.1 PSG lifecycle

```
GDM received → Interpreting → Validated → Published → Mapped (KG)
                          ↘ Failed → Semantic Report with errors
```

### 9.2 Versioning — DEV10R7

| Version              | Semantics                           |
| -------------------- | ----------------------------------- |
| **PSG.Version**      | Semantic graph version              |
| **Ontology Version** | Interpreter compatibility           |
| **Parent PSG ID**    | Re-interpretation lineage — DEV10R5 |

### 9.3 Persistence Pipeline

Published PSG persisted with Interpretation Trace — immutable after publish (new version on re-interpret).

---

## 10. Dependency Rules

### 10.1 Dependency matrix

| From                 | To        | Allowed                      |
| -------------------- | --------- | ---------------------------- |
| Semantic Interpreter | GDM       | Reads — only interpreter     |
| Core SDK cognitive   | PSG       | Yes — DEV10R12               |
| Core SDK cognitive   | GDM       | **No** — DEV10R1             |
| PSG                  | Ontology  | Required mapping — DEV10R6   |
| PSG                  | KG        | Via mapping pipeline — CA-02 |
| Platform             | PSG       | **No** direct — via Runtime  |
| GDM                  | KG direct | **No** — must pass PSG       |

### 10.2 Ontology rule — DEV10R6

```
∀ semantic entity e : ∃ ontology term t such that maps(e, t)
```

No **Custom** category without Ontology registration.

---

## 11. Coding Standards

| Standard           | Rule                                                  |
| ------------------ | ----------------------------------------------------- |
| **Namespace**      | `PeAiStudio.Parametric.Semantic.*`                    |
| **IDs**            | Stable across re-interpret when GDM node id unchanged |
| **Interpreters**   | Pure over GDM + Ontology — no GH types                |
| **Explainability** | Every entity implements `IExplainableSemantic`        |
| **Reports**        | Semantic Report on every interpret — DEV10R8          |
| **Tests**          | Golden GDM → fixed PSG fixtures                       |

---

## 12. Testing Strategy

**Locations:**

- `packages/grasshopper/psg/tests/` — interpreters, ontology, validation
- `tests/grasshopper/psg/` — end-to-end GDM → PSG

| Test type               | Scope                                   |
| ----------------------- | --------------------------------------- |
| **Interpreter unit**    | Each interpreter — golden GDM in        |
| **Determinism**         | Same GDM → same PSG — DEV10R2           |
| **Ontology compliance** | DEV10R6 — no unmapped categories        |
| **Explainability**      | DEV10R9 — all entities have explanation |
| **KG mapping**          | Projection smoke tests                  |
| **Compliance**          | DEV10R1–R12                             |
| **Boundary**            | Cognitive service mocks reject GDM      |

---

## 13. Build Pipeline

- PSG JSON Schema + Ontology Map artifact in CI
- PSG Manifest version pinned to ontology release
- Semantic Audit in integration tests
- Knowledge Mapping Report on sample definitions

---

## 14. Release Strategy

| Change                 | Policy                                              |
| ---------------------- | --------------------------------------------------- |
| **Breaking PSG field** | Major — DEV10R7 migration                           |
| **New interpreter**    | Minor                                               |
| **Ontology addition**  | Ontology release + PSG minor                        |
| **GDM-only change**    | DEV09 — triggers re-interpret, not PSG schema break |

---

## 15. Rules

### 15.1 Official pipelines

| Pipeline                  | Purpose                        |
| ------------------------- | ------------------------------ |
| **Semantic Parsing**      | GDM → raw semantic candidates  |
| **Ontology Mapping**      | Category assignment — DEV10R6  |
| **Intent Extraction**     | Intent Graph                   |
| **Relationship Assembly** | DEV10R4                        |
| **Constraint Assembly**   | Constraint Graph               |
| **Knowledge Mapping**     | PSG → KG — CA-02               |
| **Validation**            | Schema + ontology + invariants |
| **Persistence**           | Immutable published PSG        |

### 15.2 Public API

| API                    | Purpose                        |
| ---------------------- | ------------------------------ |
| **Semantic Graph API** | CRUD/query PSG                 |
| **Interpreter API**    | Register/run interpreters      |
| **Ontology API**       | Term lookup, validate category |
| **Intent API**         | Query Intent Graph             |
| **Relationship API**   | Query Relationship Graph       |
| **Pattern API**        | Pattern detection results      |

---

## 16. Constraints

| Constraint              | Descrição               |
| ----------------------- | ----------------------- |
| **No GDM in cognition** | DEV10R1                 |
| **One PSG per GDM**     | DEV10R2 — given version |
| **Ontology only**       | DEV10R6                 |
| **Explicit relations**  | DEV10R4                 |
| **Explainable**         | DEV10R9                 |
| **Platform agnostic**   | DEV10R10, DEV10R11      |
| **Traceable**           | DEV10R5, DEV10R8        |

---

## 17. Anti-Patterns

| Anti-pattern                              | Violation | Correctivo                 |
| ----------------------------------------- | --------- | -------------------------- |
| **Reasoning on GDM nodes**                | DEV10R1   | Semantic Interpreter first |
| **Skip ontology mapping**                 | DEV10R6   | Ontology Interpreter       |
| **Implicit semantic relations**           | DEV10R4   | Relationship Graph         |
| **Ad-hoc category strings**               | DEV10R6   | Ontology registry          |
| **Non-deterministic interpret**           | DEV10R2   | Fixed interpreter version  |
| **Silent interpret failure**              | DEV10R8   | Semantic Report            |
| **Opaque semantic nodes**                 | DEV10R9   | Explanation field          |
| **Platform types in PSG**                 | DEV10R10  | GDM boundary only          |
| **Direct GDM → KG**                       | DEV10R1   | PSG mapping pipeline       |
| **Multiple inconsistent PSG per GDM**     | DEV10R2   | Single publish gate        |
| **Cognitive service imports GDM package** | DEV10R1   | PSG DTO only               |

---

## 18. Future Evolution

| Horizon                       | Capability                                           |
| ----------------------------- | ---------------------------------------------------- |
| **Cross-VPL PSG**             | Dynamo, Houdini parsers → GDM → PSG — DEV10R11       |
| **Learned interpreters**      | ML-assisted pattern detection — still ontology-bound |
| **Semantic diff**             | PSG v1 vs v2 — design evolution                      |
| **Graph Intelligence Engine** | Advanced graph analytics on PSG                      |
| **User-declared intents**     | Merge with inferred Intent Graph                     |
| **Rhino ↔ GH unified PSG**    | Multi-platform project semantic model                |

**Frozen:** DEV10R1–12, entities §5.1, categories §5.2, interpreters §5.3, graph models §5.4, PSG Graph schema, pipelines §15.1.

---

## 19. Integration

### 19.1 Development stack

| Documento                                                                                                      | Integração                                         |
| -------------------------------------------------------------------------------------------------------------- | -------------------------------------------------- |
| [Knowledge Graph Architecture](../architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md) CA-02                          | PSG → KG mapping                                   |
| [Memory Architecture](../architecture/MEMORY_ARCHITECTURE.md) CA-03                                            | Semantic episodic memory                           |
| [Reasoning Architecture](../architecture/REASONING_ARCHITECTURE.md) CA-04                                      | Graph reasoning on PSG                             |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV-02                                                       | Cognitive consumer — DEV10R1                       |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV-03                                                         | GDM → PSG orchestration                            |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV-08                               | GDM source                                         |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md) DEV-09                                         | Structural input                                   |
| [Grasshopper Definition Lifecycle Architecture](GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md) DEV-11       | Lifecycle states bind GDM/PSG                      |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md) DEV-12                 | Executes validated GDM                             |
| [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) DEV-13                   | Semantic interpreters map PCM Capabilities         |
| [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md) DEV-14                               | **Not** semantic source — DEV14R6                  |
| [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) DEV-15 | Parametric context — **not** PSG builder — DEV15R3 |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) DEV-17             | Co-generates PSG — DEV17R3                         |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV-18                 | PSG input — DEV18R2 — read-only                    |
| [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) DEV-19                       | PSG input — DEV19R6 — read-only                    |
| [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md)                                    | Domain — operates on PSG                           |
| [Knowledge Graph](../ai/KNOWLEDGE_GRAPH.md)                                                                    | ENG-01 operational ontology                        |
| [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) CA-06                        | Planning over intents                              |

### 19.2 Ownership matrix

| Topic                    | Owner                             |
| ------------------------ | --------------------------------- |
| **PSG schema**           | **DEV10 (this doc)**              |
| **PSG Graph schema**     | **DEV10** (`PSG_*`)               |
| **GDM structural model** | DEV09                             |
| **Semantic Interpreter** | DEV10 `packages/grasshopper/psg/` |
| **Ontology authority**   | CA-02 + ENG-01 Knowledge Graph    |
| **Cognitive reasoning**  | DEV02 — over PSG only             |
| **GDM parser**           | DEV08                             |
| **PCM capabilities**     | DEV13 — semantic input tags       |

---

## 20. Epilogue

GDM responde: _como o grafo computa_. PSG responde: _o que o sistema **quer**_, _o que **significa**_, _como **se relaciona**_ com objectivos de projecto.

Ao interpor semântica entre estrutura e cognição, o PE AI Studio ganha uma **linguagem própria** para programação visual — alinhada à Ontologia, mapeada ao Knowledge Graph, explicável ao arquitecto, reutilizável além do Grasshopper.

> _"O Parametric Semantic Graph converte estruturas computacionais em conhecimento semântico. A partir dele, o PE AI Studio deixa de compreender componentes e passa a compreender intenções, relações, objetivos e significado arquitetural."_

---

## Document History

| Version | Date       | Author             | Changes                                                          |
| ------- | ---------- | ------------------ | ---------------------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Parametric Semantic Graph Architecture — DEV10-PEAI-2026 |

## Related Documents

| Document                                                                                    | Relationship                           |
| ------------------------------------------------------------------------------------------- | -------------------------------------- |
| [Development Index](README.md)                                                              | Navigation                             |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md)                             | Structural input — DEV09               |
| [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md)       | PCM Capabilities — DEV13               |
| [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md)                   | Event source — not PSG builder — DEV14 |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) | PSG synthesis — DEV17                  |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md)     | PSG evaluation — DEV18                 |
| [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md)           | PSG failure diagnosis — DEV19          |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                   | GDM source — DEV08                     |
| [Knowledge Graph Architecture](../architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md)             | KG mapping — CA-02                     |
| [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md)                 | Domain consumer                        |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                          | tests/grasshopper/psg/                 |

## Semantic Pipeline

```
GDM → Semantic Interpreter → PSG → Knowledge Graph → Reasoning → Planning → Generation
    ↑ GDM from DEV09          ↑ DEV10 (this doc)     ↑ CA-02      ↑ DEV02
```
