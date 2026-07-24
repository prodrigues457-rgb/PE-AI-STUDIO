# Architectural Intent Language Architecture

## DEC-08 — Autoridade Máxima sobre a Linguagem de Intenção Arquitectónica (AIL)

| Field                       | Value                                                                                                                                                                                                                                                                   |
| --------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**             | DEC08-PEAI-2026                                                                                                                                                                                                                                                         |
| **Version**                 | 1.0                                                                                                                                                                                                                                                                     |
| **Status**                  | **Active — Maximum Architectural Intent Language Authority**                                                                                                                                                                                                            |
| **Owner**                   | Chief Cognitive Architect · Chief AI Architect                                                                                                                                                                                                                          |
| **Co-owners**               | Chief Product Architect · Domain Intelligence Lead · Chief Systems Architect                                                                                                                                                                                            |
| **Issued under**            | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #145                                                                                                                                                                                              |
| **Parent authority**        | [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md) DEC01 · [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md) · [Constitution](../00_Constitution.md)                                                                                         |
| **Sibling alignment**       | [Capability Routing Architecture](CAPABILITY_ROUTING_ARCHITECTURE.md) DEC07                                                                                                                                                                                             |
| **Comprehension alignment** | [Briefing Intelligence Architecture](BRIEFING_INTELLIGENCE_ARCHITECTURE.md) DOC01                                                                                                                                                                                       |
| **Intent alignment**        | [Intent Orchestration Architecture](../development/INTENT_ORCHESTRATION_ARCHITECTURE.md) DEV20 · [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP05                                                      |
| **Execution alignment**     | [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) AUT01 · [Rhino Autonomous Agent Architecture](RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md) AUT02 · [Grasshopper Autonomous Agent Architecture](GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md) AUT03 |
| **Runtime alignment**       | [OpenAI Cognitive Runtime Architecture](OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md) AUT14                                                                                                                                                                                 |
| **Last Reviewed**           | 2026-07-23                                                                                                                                                                                                                                                              |
| **Horizon**                 | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                                                                                                                                 |
| **Nature**                  | **Architectural intent language** — canonical representation · platform-neutral · model-neutral — not execution · not NL parsing                                                                                                                                        |

**Autoridade:** Este documento estabelece **oficialmente** a Architectural Intent Language (AIL) do PE AI Studio.

A **AIL** é a **linguagem intermediária** utilizada pela plataforma para representar **intenções arquitectónicas** de forma **independente de modelos de IA** e **independente de softwares** — Rhino · Revit · Grasshopper · QGIS · ou qualquer ferramenta específica.

A AIL é o **contrato oficial entre raciocínio e execução** — permitindo desacoplamento total entre modelos de IA, motores cognitivos e ferramentas de projecto.

**Nenhum subsistema representará intenções arquitectónicas fora da gramática e semântica definidas neste documento.**

---

## Distinção inviolável

| Documento                                                                                                   | Pergunta                                                      | Escopo                                      |
| ----------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------- |
| **Architectural Intent Language (este doc)**                                                                | _Como representar intenção arquitectónica de forma canónica?_ | AIL grammar · entities · operations — DEC08 |
| [Briefing Intelligence Architecture](BRIEFING_INTELLIGENCE_ARCHITECTURE.md)                                 | _Como compreender briefings?_                                 | Compreensão · inferência — DOC01            |
| [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md)                         | _O que é conhecimento arquitectónico?_                        | Ontology · criteria — INT01                 |
| [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md)                                 | _Como decidir o quê fazer?_                                   | MCDA · commitment — DEC01                   |
| [Capability Routing Architecture](CAPABILITY_ROUTING_ARCHITECTURE.md)                                       | _Quem · o quê · onde executar?_                               | Routing · registry — DEC07                  |
| [Intent Orchestration Architecture](../development/INTENT_ORCHESTRATION_ARCHITECTURE.md)                    | _Como transformar pedidos em planos?_                         | IOG · Execution Plan — DEV20                |
| [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | _Como parsear entrada humana?_                                | Parse · classify — IMP05                    |
| [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                                   | _Como executar?_                                              | AEC · states — AUT01                        |
| [OpenAI Cognitive Runtime Architecture](OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md)                           | _Como inferir com GPT?_                                       | Proposals → AIL — AUT14                     |
| Rhino/GH/Revit native formats                                                                               | _Formato de ficheiro?_                                        | **Not AIL** — adapter target only           |
| Prompt / chat text                                                                                          | _Texto conversacional?_                                       | **Not AIL** — must serialize to AIL         |

**Regra de fronteira:** DOC01 **compreende** e pode **emitir AIL**. DEC01/DEC02 **enriquecem** AIL com decisões e routing refs. AUT **consome** AIL validada — nunca interpreta NL directamente. Qualquer modelo de IA **deve produzir AIL** — nunca comandos Rhino nativos.

---

## Princípio Fundamental

Raciocínio sem representação canónica é **inexecutável**.  
Execução sem representação canónica é **irreproduzível**.

A AIL traduz _"quero um lobby de dupla altura com luz natural"_ em entidades, relações, restrições e operações que **qualquer agente AUT** pode consumir — sem saber se o output final será Rhino, Revit ou IFC.

> _"A AIL é o contrato silencioso que permite ao PE AI Studio trocar modelos de IA amanhã sem reescrever agentes de execução hoje."_

---

## Princípio Arquitetural Oficial

> _"Toda intenção arquitectónica materializada em software profissional deve passar pela Architectural Intent Language — a única representação autorizada entre cognição e execução."_

---

## 1. Objectives e Escopo

### 1.1 Objectives

| #      | Objective                                                            | Success criterion                       |
| ------ | -------------------------------------------------------------------- | --------------------------------------- |
| **O1** | Representar intenções de projecto de forma canónica                  | AIL document válido · entidades tipadas |
| **O2** | Descrever decisões de forma estruturada                              | Decision blocks em AIL · trace refs     |
| **O3** | Ser consumida por agentes AUT sem ambiguidade                        | AUT02/03 parse AIL · zero NL residual   |
| **O4** | Ser independente de Rhino · Revit · GH · QGIS                        | Zero platform-specific refs in AIL core |
| **O5** | Permitir que diferentes modelos de IA produzam a mesma representação | GPT · Claude · local — same schema      |
| **O6** | Validar sintaxe e semântica antes de handoff                         | Validator pass · error register         |
| **O7** | Versionar evolução sem quebrar consumidores                          | Semver · migration rules                |
| **O8** | Integrar DOC · DEC · AUT · adaptadores futuros                       | DEC08R28–R30                            |

### 1.2 Scope

| In scope                                | Out of scope                    |
| --------------------------------------- | ------------------------------- |
| AIL grammar · entities · operations     | Execução CAD/BIM (AUT01)        |
| Controlled vocabulary                   | Parsing NL bruto (IMP05)        |
| Priority · constraint · decision blocks | Orquestração SOR (AUT15)        |
| Serialization formats (conceptual)      | Formato `.3dm` · `.rvt` · `.gh` |
| Syntactic · semantic validation         | Rendering · geometry kernels    |
| Versioning · migration                  | Prompt engineering              |
| Adapter contract surface                | Adapter implementation          |

**Baseline (Sprint 2):** Especificação normativa only — no `packages/ail/` · integração documentada · **173 tests** existentes não cobrem DEC08 ainda.

---

## 2. Princípios da Linguagem

| #       | Principle                              | Rule                                                         |
| ------- | -------------------------------------- | ------------------------------------------------------------ |
| **P1**  | **Platform neutrality**                | AIL core **never** references Rhino · Revit · GH APIs        |
| **P2**  | **Model neutrality**                   | Any AI model outputs AIL — not proprietary JSON              |
| **P3**  | **Explicit over implicit**             | No silent defaults — declare or mark UNKNOWN                 |
| **P4**  | **Typed entities**                     | Every node has declared type from AIL taxonomy               |
| **P5**  | **Traceable provenance**               | Every claim has `source_ref` · `confidence`                  |
| **P6**  | **Composable**                         | Documents nest · reference · extend                          |
| **P7**  | **Validated before handoff**           | Invalid AIL **cannot** reach AUT                             |
| **P8**  | **Immutable published intent**         | Amend = new version · `supersedes` ref                       |
| **P9**  | **Human-readable + machine-parseable** | YAML/JSON canonical · narrative optional                     |
| **P10** | **Separation intent / operation**      | Intent describes _what_ · Operation describes _action class_ |

**DEC08R1:** AIL documents **must** validate before AUT handoff.

**DEC08R2:** Platform-specific commands **forbidden** in AIL core — adapters only.

---

## 3. Estrutura Hierárquica da AIL

### 3.1 Document root (`AIL_DOC_*`)

```
AILDocument
├── metadata
├── project
├── spaces[]
├── elements[]
├── objectives[]
├── constraints[]
├── criteria[]
├── relations[]
├── operations[]
├── decisions[]          # optional — from DEC01
├── routing_refs[]       # optional — from DEC02
└── extensions[]         # domain adapters · future
```

### 3.2 Hierarchy levels

| Level  | Entity                             | Contains                                |
| ------ | ---------------------------------- | --------------------------------------- |
| **L0** | Document                           | Full project intent envelope            |
| **L1** | Project                            | Identity · typology · phase             |
| **L2** | Space                              | Spatial zones · program                 |
| **L3** | Element                            | Building components · systems           |
| **L4** | Relation                           | Spatial · functional · structural links |
| **L5** | Operation                          | Action requests on entities             |
| **L6** | Constraint / Objective / Criterion | Rules · goals · evaluation              |

### 3.3 Nesting rules

| Rule                                                   | Statement |
| ------------------------------------------------------ | --------- |
| Project **must** exist — exactly one per document      |
| Space **may** contain Element refs                     |
| Element **may** belong to multiple Spaces via Relation |
| Operation **must** target Project · Space · or Element |
| Constraint **may** scope to any level                  |

**DEC08R3:** Orphan entities (unreferenced Element) → semantic warning · not error unless policy strict.

---

## 4. Entidades

### 4.1 Project (`AIL_PROJECT_*`)

| Field         | Type     | Required | Description                               |
| ------------- | -------- | -------- | ----------------------------------------- |
| `project_id`  | UUID     | yes      | Stable identifier                         |
| `name`        | string   | yes      | Human label                               |
| `typology`    | enum     | yes      | BT-* ref from DOC01                       |
| `phase`       | enum     | yes      | concept · schematic · detailed · as-built |
| `domain_tags` | string[] | no       | DOM-* refs                                |
| `metadata`    | object   | no       | Client · site · locale                    |

### 4.2 Space (`AIL_SPACE_*`)

| Field         | Type     | Required | Description                                 |
| ------------- | -------- | -------- | ------------------------------------------- |
| `space_id`    | UUID     | yes      | Stable identifier                           |
| `name`        | string   | yes      | e.g. "Lobby" · "Suite 401"                  |
| `space_type`  | enum     | yes      | circulation · room · zone · site · exterior |
| `program`     | string   | no       | Functional program label                    |
| `area_target` | quantity | no       | m² · with unit                              |
| `level_ref`   | string   | no       | Vertical position                           |
| `properties`  | object   | no       | Extensible typed attrs                      |

### 4.3 Element (`AIL_ELEMENT_*`)

| Field             | Type   | Required | Description                                                           |
| ----------------- | ------ | -------- | --------------------------------------------------------------------- |
| `element_id`      | UUID   | yes      | Stable identifier                                                     |
| `name`            | string | yes      | e.g. "Curtain Wall North"                                             |
| `element_type`    | enum   | yes      | wall · slab · column · roof · facade · stair · MEP · furniture · site |
| `discipline`      | enum   | no       | architecture · structure · MEP · landscape                            |
| `geometry_intent` | object | no       | Abstract geom desc — not platform geom                                |
| `material_intent` | string | no       | Material class — not vendor SKU                                       |
| `properties`      | object | no       | Typed extensions                                                      |

**DEC08R4:** `geometry_intent` **must** remain abstract — no Rhino GUID · Revit ElementId.

### 4.4 Constraint (`AIL_CONSTRAINT_*`)

| Field           | Type   | Required | Description                                 |
| --------------- | ------ | -------- | ------------------------------------------- |
| `constraint_id` | UUID   | yes      | Identifier                                  |
| `kind`          | enum   | yes      | hard · soft · normative · budget · schedule |
| `scope_ref`     | ref    | yes      | Project · Space · Element                   |
| `expression`    | string | yes      | Controlled vocabulary predicate             |
| `priority`      | int    | yes      | 1–100                                       |
| `source_ref`    | string | no       | DOC01 · regulation · client                 |
| `confidence`    | float  | no       | 0.0–1.0                                     |

### 4.5 Objective (`AIL_OBJECTIVE_*`)

| Field          | Type    | Required | Description                             |
| -------------- | ------- | -------- | --------------------------------------- |
| `objective_id` | UUID    | yes      | Identifier                              |
| `statement`    | string  | yes      | Declarative goal                        |
| `scope_ref`    | ref     | yes      | Target entity                           |
| `priority`     | int     | yes      | 1–100                                   |
| `measurable`   | boolean | yes      | Has criterion refs                      |
| `status`       | enum    | yes      | proposed · approved · achieved · waived |

### 4.6 Criterion (`AIL_CRITERION_*`)

| Field           | Type   | Required | Description                             |
| --------------- | ------ | -------- | --------------------------------------- |
| `criterion_id`  | UUID   | yes      | Identifier                              |
| `name`          | string | yes      | e.g. "Daylight factor"                  |
| `metric`        | enum   | yes      | area · ratio · count · boolean · custom |
| `target`        | value  | yes      | Threshold or target                     |
| `operator`      | enum   | yes      | eq · gt · lt · gte · lte · range        |
| `objective_ref` | ref    | no       | Parent objective                        |

### 4.7 Relation (`AIL_RELATION_*`)

| Field         | Type   | Required | Description                                                  |
| ------------- | ------ | -------- | ------------------------------------------------------------ |
| `relation_id` | UUID   | yes      | Identifier                                                   |
| `type`        | enum   | yes      | contains · adjacent · supports · serves · aligns · conflicts |
| `source_ref`  | ref    | yes      | Entity A                                                     |
| `target_ref`  | ref    | yes      | Entity B                                                     |
| `properties`  | object | no       | Distance · offset · note                                     |

### 4.8 Operation (`AIL_OPERATION_*`)

| Field              | Type   | Required | Description                   |
| ------------------ | ------ | -------- | ----------------------------- |
| `operation_id`     | UUID   | yes      | Identifier                    |
| `verb`             | enum   | yes      | From controlled vocabulary §6 |
| `target_ref`       | ref    | yes      | Project · Space · Element     |
| `parameters`       | object | no       | Typed per verb                |
| `preconditions`    | ref[]  | no       | Constraint refs               |
| `expected_outcome` | string | no       | Abstract deliverable          |
| `autonomy_tier`    | enum   | yes      | T0–T5                         |

**DEC08R5:** Operation verbs **must** come from controlled vocabulary — no free-text verbs.

---

## 5. Vocabulário Controlado

### 5.1 Spatial vocabulary

| Term          | Definition               |
| ------------- | ------------------------ |
| `space`       | Bounded functional zone  |
| `zone`        | Group of spaces          |
| `level`       | Vertical datum           |
| `site`        | Parcel · terrain context |
| `circulation` | Movement path space      |

### 5.2 Element vocabulary

| Term       | Definition                           |
| ---------- | ------------------------------------ |
| `envelope` | Building skin system                 |
| `core`     | Vertical circulation · services core |
| `bay`      | Structural · spatial module          |
| `module`   | Repeat unit                          |
| `assembly` | Composite element group              |

### 5.3 Intent vocabulary

| Term         | Definition                |
| ------------ | ------------------------- |
| `create`     | Introduce new entity      |
| `modify`     | Change existing entity    |
| `remove`     | Delete or deprecate       |
| `analyze`    | Evaluate without mutation |
| `validate`   | Check against constraints |
| `document`   | Produce deliverable       |
| `coordinate` | Cross-discipline sync     |

### 5.4 Normative vocabulary

| Term        | Definition                         |
| ----------- | ---------------------------------- |
| `must`      | Hard constraint — violation = fail |
| `should`    | Soft constraint — deviation logged |
| `may`       | Optional guidance                  |
| `shall_not` | Prohibition                        |

### 5.5 Extension registry

New terms **must** register in `AIL_VOCAB_*` with:

- term · definition · domain · introduced_version · deprecated_version

**DEC08R6:** Unregistered vocabulary terms → validation error.

**DEC08R7:** Deprecated terms **must** map to successor via migration table.

---

## 6. Operações Permitidas

### 6.1 Operation verb catalog

| Verb           | Target            | Description                         | AUT consumer      |
| -------------- | ----------------- | ----------------------------------- | ----------------- |
| **CREATE**     | Space · Element   | Introduce entity                    | AUT-RH · AUT-GH   |
| **MODIFY**     | Space · Element   | Change attributes · geometry intent | AUT-RH · AUT-GH   |
| **REMOVE**     | Space · Element   | Remove or archive                   | AUT-RH            |
| **DEFINE**     | Project · Space   | Set properties · program            | AUT-RH            |
| **RELATE**     | Relation          | Establish link                      | AUT-RH · AUT-GH   |
| **ANALYZE**    | Any               | Run analysis — read-only            | AUT-GH · adapters |
| **VALIDATE**   | Any               | Check constraints                   | AUT-RH · AUT-GH   |
| **GENERATE**   | Element · Space   | Parametric generation               | AUT-GH            |
| **EXPORT**     | Project · Element | Abstract export intent              | CRT → AUT15       |
| **DOCUMENT**   | Project           | Produce sheets · reports            | AUT15 SW-DOC      |
| **COORDINATE** | Project           | Cross-discipline                    | AUT15             |

### 6.2 Operation constraints

| Rule                                                     | Statement       |
| -------------------------------------------------------- | --------------- |
| **CREATE** before **MODIFY** on same id                  | Lifecycle order |
| **REMOVE** requires `confirm` flag for T3+               | Safety          |
| **EXPORT** **must** declare format class — not file path | DEC08R8         |
| **ANALYZE** **must not** mutate — read-only              | DEC08R9         |

**DEC08R8:** EXPORT operations declare `format_class` (mesh · bim · drawing · image) — never platform path.

**DEC08R9:** ANALYZE operations **immutable** — violation = semantic error.

---

## 7. Representação de Prioridades e Restrições

### 7.1 Priority model

| Range  | Label        | Behavior                   |
| ------ | ------------ | -------------------------- |
| 90–100 | **Critical** | Hard stop on violation     |
| 70–89  | **High**     | Human Review on violation  |
| 40–69  | **Medium**   | Log · proceed with warning |
| 1–39   | **Low**      | Advisory only              |

### 7.2 Constraint evaluation order

```
1. kind=hard · normative (priority desc)
2. kind=hard · non-normative
3. kind=soft
4. kind=budget · schedule
```

### 7.3 Constraint expression syntax (controlled)

```
area(space.lobby) >= 120 m²
height(element.facade) <= 80 m
adjacent(space.office, space.corridor) == true
normative(fire egress, space.suite) must comply NBR-9077
budget(capex) <= 45000000 BRL
```

**DEC08R10:** Constraint expressions **must** parse against AIL expression grammar.

**DEC08R11:** Conflicting hard constraints → semantic error · Human Review required.

---

## 8. Representação de Decisões

Decisions from DEC-01 embed as **`AIL_DECISION_*`** blocks:

```yaml
decision:
    decision_id: DEC-2026-00142
    decision_ref: DEC_DECISION_RECORD.yaml
    statement: 'Adopt single tower 80m typology A'
    decision_type: DT-01 # strategic
    confidence: 0.82
    risk: 0.35
    supersedes: null
    affects:
        - ref: element.tower-main
          operation: MODIFY
        - ref: space.program-residential
          operation: DEFINE
    trace_ref: DEC_TRACE_00142
```

| Field          | Purpose                             |
| -------------- | ----------------------------------- |
| `decision_ref` | Link to DEC01 Decision Record       |
| `affects[]`    | Entities + operation intent changed |
| `trace_ref`    | Full audit chain                    |

**DEC08R12:** Strategic decisions (DT-01) **must** appear in AIL before AUT handoff.

**DEC08R13:** Decision blocks **immutable** — amend via `supersedes` only.

---

## 9. Versionamento da Linguagem

### 9.1 Version scheme

```
AIL MAJOR.MINOR.PATCH
```

| Component | Meaning                             |
| --------- | ----------------------------------- |
| **MAJOR** | Breaking schema · entity removal    |
| **MINOR** | Additive entities · vocabulary      |
| **PATCH** | Clarifications · non-breaking fixes |

Current: **`AIL 1.0.0`**

### 9.2 Document version binding

Every AIL document declares:

```yaml
metadata:
    ail_version: '1.0.0'
    document_id: AIL-2026-0042
    created_at: 2026-07-23T21:00:00Z
    supersedes: AIL-2026-0041
    producer: DOC01 | DEC01 | IMP05 | AUT14
    producer_model: null # optional — model-neutral
```

### 9.3 Migration rules

| Change type | Migration                                            |
| ----------- | ---------------------------------------------------- |
| MAJOR bump  | Migration script · dual-read period                  |
| MINOR bump  | Forward compatible — old consumers ignore new fields |
| PATCH bump  | Transparent                                          |

**DEC08R14:** Consumers **must** declare supported `ail_version` range.

**DEC08R15:** MAJOR migration **requires** EDR + DEC08 amendment.

---

## 10. Serialização (Conceitual)

### 10.1 Canonical formats

| Format       | Use                                      |
| ------------ | ---------------------------------------- |
| **YAML**     | Human authoring · review · diff          |
| **JSON**     | API transport · agent consumption        |
| **AIL-PACK** | Zip bundle — doc + refs + vocab snapshot |

### 10.2 AIL document example (abbreviated)

```yaml
ail_version: '1.0.0'
document_id: AIL-2026-0042
producer: DOC01

project:
    project_id: prj-001
    name: 'Torre Residencial Alpha'
    typology: BT-01
    phase: concept

spaces:
    - space_id: sp-lobby
      name: Lobby
      space_type: circulation
      area_target: { value: 120, unit: m² }

elements:
    - element_id: el-tower
      name: Main Tower
      element_type: assembly
      geometry_intent:
          form: extruded_mass
          height: { value: 80, unit: m }

constraints:
    - constraint_id: c-001
      kind: hard
      scope_ref: sp-lobby
      expression: 'area(sp-lobby) >= 120 m²'
      priority: 95

objectives:
    - objective_id: obj-001
      statement: 'Double-height lobby with natural light'
      scope_ref: sp-lobby
      priority: 85
      measurable: true
      status: approved

operations:
    - operation_id: op-001
      verb: CREATE
      target_ref: sp-lobby
      autonomy_tier: T2
      expected_outcome: 'Modeled lobby space meeting area constraint'
```

### 10.3 Reference resolution

Internal refs: `project.{id}` · `space.{id}` · `element.{id}`  
External refs: `decision.{id}` · `briefing.{id}` · `routing.{id}`

**DEC08R16:** Serialization **must** preserve entity id stability across versions.

---

## 11. Validação Sintática e Semântica

### 11.1 Validation pipeline

```
AIL Document
    ↓
Syntactic Validator (schema · types · required fields)
    ↓
Vocabulary Validator (registered terms · verbs)
    ↓
Semantic Validator (refs · constraints · conflicts)
    ↓
Policy Validator (Constitution · autonomy tiers)
    ↓
Validated AIL → handoff queue
```

### 11.2 Syntactic rules

| Check                        | Error level |
| ---------------------------- | ----------- |
| Schema compliance            | Error       |
| Required fields              | Error       |
| UUID format                  | Error       |
| Enum values                  | Error       |
| Unknown fields (strict mode) | Warning     |

### 11.3 Semantic rules

| Check                       | Error level |
| --------------------------- | ----------- |
| Ref resolution              | Error       |
| Orphan elements             | Warning     |
| Constraint conflicts        | Error       |
| Operation on missing target | Error       |
| Autonomy tier vs operation  | Error       |
| Platform-specific leak      | Error       |

### 11.4 Validation output

```yaml
validation_report:
    document_id: AIL-2026-0042
    status: passed | failed | warning
    syntactic: { errors: 0, warnings: 1 }
    semantic: { errors: 0, warnings: 0 }
    policy: { errors: 0, gates: [HumanReview-L4] }
    timestamp: 2026-07-23T21:05:00Z
```

**DEC08R17:** Failed validation **blocks** AUT handoff.

**DEC08R18:** Validation reports **must** be retained — permanent audit.

---

## 12. Compatibilidade com DOC · DEC · AUT e Adaptadores

### 12.1 Producer / consumer matrix

| Layer               | Role     | AIL interaction                                      |
| ------------------- | -------- | ---------------------------------------------------- |
| **DOC01**           | Producer | BIR → AIL seed (objectives · constraints · entities) |
| **RA**              | Enricher | Hypotheses → annotated properties · confidence       |
| **DEC01**           | Enricher | Decision blocks · commitment                         |
| **DEC02**           | Enricher | `routing_refs[]` · pipeline intent                   |
| **IMP05**           | Producer | Parsed intent → AIL normalization                    |
| **AUT14**           | Producer | Structured output → AIL (validated)                  |
| **DEV20**           | Consumer | AIL → Execution Plan decomposition                   |
| **AUT01**           | Consumer | AIL operations → execution goals                     |
| **AUT02/03**        | Consumer | Platform-neutral ops → adapter mapping               |
| **AUT15**           | Consumer | EXPORT · DOCUMENT ops → SOR                          |
| **Future adapters** | Consumer | AIL → Revit · IFC · QGIS mapping                     |

### 12.2 Adapter contract

Future platform adapters **must**:

1. Accept validated AIL document
2. Map `AIL_OPERATION_*` → platform commands
3. Never mutate AIL — produce platform artifacts only
4. Report outcome refs back to AUT audit

```
AIL (platform-neutral)
    ↓
Adapter (Rhino | Revit | GH | QGIS | IFC)
    ↓
Platform artifact (.3dm | .rvt | .gh | .ifc)
```

**DEC08R19:** Adapters **must not** embed platform IDs into AIL core.

**DEC08R20:** Multiple AI models **must** converge to identical AIL for identical intent — determinism goal.

---

## 13. Diagramas Mermaid

### 13.1 AIL as contract layer

```mermaid
flowchart TB
    subgraph Producers["Producers"]
        DOC01[DOC01 Briefing]
        IMP05[IMP05 Intent]
        AUT14[AUT14 OCR]
        DEC01[DEC01 Decision]
    end
    subgraph AIL["AIL — DEC-08"]
        VAL[Validator]
        DOC[AIL Document]
    end
    subgraph Consumers["Consumers"]
        DEC02[DEC02 Routing]
        DEV20[DEV20 Orchestration]
        AUT01[AUT01 Execution]
        ADP[Platform Adapters]
    end

    DOC01 --> DOC
    IMP05 --> DOC
    AUT14 --> DOC
    DEC01 --> DOC
    DOC --> VAL
    VAL --> DEC02
    VAL --> DEV20
    VAL --> AUT01
    AUT01 --> ADP
```

### 13.2 Entity hierarchy

```mermaid
flowchart TD
    P[Project] --> S1[Space: Lobby]
    P --> S2[Space: Office]
    S1 --> E1[Element: Facade]
    S2 --> E2[Element: Partition]
    E1 ---|adjacent| E2
    O1[Objective: Natural light] --> S1
    C1[Constraint: area >= 120m²] --> S1
    OP1[Operation: CREATE] --> S1
```

### 13.3 Validation and handoff

```mermaid
sequenceDiagram
    participant P as Producer (DOC/IMP/OCR)
    participant AIL as AIL Validator
    participant DEC as DEC-01/02
    participant AUT as AUT-01

    P->>AIL: Submit AIL document
    AIL->>AIL: Syntactic check
    AIL->>AIL: Semantic check
    alt Validation failed
        AIL-->>P: Error report
    else Validation passed
        AIL->>DEC: Enriched handoff
        DEC->>AUT: AIL + decisions + routing
        AUT-->>AIL: Execution ack · outcome refs
    end
```

---

## 14. Rules — DEC08R1–DEC08R30

| Rule         | Statement                                                                   |
| ------------ | --------------------------------------------------------------------------- |
| **DEC08R1**  | AIL documents **must** validate before AUT handoff.                         |
| **DEC08R2**  | Platform-specific commands **forbidden** in AIL core.                       |
| **DEC08R3**  | Orphan entities → warning · strict policy may elevate to error.             |
| **DEC08R4**  | `geometry_intent` **must** remain abstract — no platform IDs.               |
| **DEC08R5**  | Operation verbs **must** come from controlled vocabulary.                   |
| **DEC08R6**  | Unregistered vocabulary terms → validation error.                           |
| **DEC08R7**  | Deprecated terms **must** map to successor.                                 |
| **DEC08R8**  | EXPORT declares `format_class` — never platform path.                       |
| **DEC08R9**  | ANALYZE operations **immutable** — semantic error on mutation.              |
| **DEC08R10** | Constraint expressions **must** parse against AIL grammar.                  |
| **DEC08R11** | Conflicting hard constraints → error · Human Review.                        |
| **DEC08R12** | Strategic decisions **must** appear in AIL before AUT.                      |
| **DEC08R13** | Decision blocks **immutable** — amend via `supersedes`.                     |
| **DEC08R14** | Consumers **must** declare supported `ail_version` range.                   |
| **DEC08R15** | MAJOR migration **requires** EDR + DEC08 amendment.                         |
| **DEC08R16** | Serialization **must** preserve entity id stability.                        |
| **DEC08R17** | Failed validation **blocks** AUT handoff.                                   |
| **DEC08R18** | Validation reports **must** be retained permanently.                        |
| **DEC08R19** | Adapters **must not** embed platform IDs into AIL core.                     |
| **DEC08R20** | Multiple AI models **must** converge to identical AIL for identical intent. |
| **DEC08R21** | NL · chat · prompts **never** reach AUT — serialize to AIL first.           |
| **DEC08R22** | AIL **never** replaces DOC01 comprehension — DOC produces AIL seed.         |
| **DEC08R23** | AIL **never** replaces DEC01 commitment — decisions embed as blocks.        |
| **DEC08R24** | Autonomy tier on Operation **must** align with Constitution gates.          |
| **DEC08R25** | `producer_model` field **optional** — AIL content model-neutral.            |
| **DEC08R26** | Extensions **must** register namespace — no collision with core.            |
| **DEC08R27** | AIL-PACK bundles **must** include vocab snapshot version.                   |
| **DEC08R28** | DEC08 **fully compatible** with DOC01 · DEC01 · DEC02.                      |
| **DEC08R29** | DEC08 **fully compatible** with AUT01–AUT15 · DEV20 · IMP05.                |
| **DEC08R30** | DEC08 **does not alter** public contracts — conforme DEV30R12.              |

**Status:** Frozen — AIL schema changes require EDR + DEC08 amendment.

---

## 15. Compatibility Declaration

| Scope               | Reference                | Relationship                              |
| ------------------- | ------------------------ | ----------------------------------------- |
| **DOC01**           | Briefing Intelligence    | Primary AIL producer — BIR seed           |
| **DEC01**           | Decision Intelligence    | Decision blocks embed                     |
| **DEC02**           | Capability Routing       | routing_refs enrich                       |
| **AUT01–05**        | Execution domain         | Primary AIL consumers                     |
| **DEV20 · IMP05**   | Intent stack             | Parse → AIL · AIL → Plan                  |
| **CA-01 → CA-06**   | Cognitive stack          | AIL = reasoning ↔ execution contract      |
| **DEV-01 → DEV-30** | Development              | Adapter contracts — no frozen API changes |
| **ENG01 → ENG12**   | Engineering              | Validation CI · schema registry           |
| **IMP01 → IMP13**   | Implementation           | IMP05 produce · AUT consume               |
| **AR01**            | Architecture Release 1.0 | Extends DEC authority                     |
| **DEV30R12**        | Baseline compatibility   | Public API stability                      |

**Compatível com DOC01 · DEC01 · DEC02 · AUT01→AUT15 · DEV20 · IMP05 · CA-01→CA-06 · AR01 · DEV30R12.**

---

## 16. Integration Index

| Document                                                                                                    | Integration                          |
| ----------------------------------------------------------------------------------------------------------- | ------------------------------------ |
| [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md)                                 | Decision blocks — DEC01              |
| [Capability Routing Architecture](CAPABILITY_ROUTING_ARCHITECTURE.md)                                       | routing_refs — DEC07                 |
| [Briefing Intelligence Architecture](BRIEFING_INTELLIGENCE_ARCHITECTURE.md)                                 | AIL seed producer — DOC01            |
| [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md)                         | Vocabulary · criteria source — INT01 |
| [Intent Orchestration Architecture](../development/INTENT_ORCHESTRATION_ARCHITECTURE.md)                    | AIL → Execution Plan — DEV20         |
| [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | Parse → AIL — IMP05                  |
| [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                                   | AIL consumer — AUT01                 |
| [Rhino Autonomous Agent Architecture](RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md)                               | Adapter consumer — AUT02             |
| [Grasshopper Autonomous Agent Architecture](GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md)                   | Adapter consumer — AUT03             |
| [OpenAI Cognitive Runtime Architecture](OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md)                           | Structured AIL producer — AUT14      |
| [Software Orchestrator Architecture](SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md)                                 | EXPORT/DOCUMENT ops — AUT15          |
| [Planning Architecture](../development/PLANNING_ARCHITECTURE.md)                                            | Plan decomposition — DEV21           |
| [Reasoning Architecture](REASONING_ARCHITECTURE.md)                                                         | Hypothesis enrichment — RA           |
| [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                                                         | Parent cognitive stack               |
| [Architecture Baseline](../development/ARCHITECTURE_BASELINE_GOVERNANCE.md)                                 | DEV30                                |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                         | #131                                 |
| [Governance](../GOVERNANCE.md)                                                                              | Documentation hierarchy #91          |

---

## 17. Epilogue

A Architectural Intent Language não é JSON improvisado. Não é output de prompt. Não é script Rhino disfarçado.

É o **contrato silencioso** que permite ao PE AI Studio pensar em arquitectura — não em APIs — e executar amanhã em qualquer software, com qualquer modelo de IA, sem reescrever o passado.

> _"A AIL é o contrato oficial entre raciocínio e execução — a única representação autorizada entre cognição e software profissional."_

**Objetivo final:** Materializar a linguagem intermediária canónica do PE AI Studio — **platform-neutral · model-neutral · auditável** — como fundamento de todo desacoplamento cognitivo-operacional.

---

## Document History

| Version | Date       | Author                                               | Changes                                                             |
| ------- | ---------- | ---------------------------------------------------- | ------------------------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Cognitive Architect · Domain Intelligence Lead | Initial Architectural Intent Language — DEC08-PEAI-2026 · AIL 1.0.0 |

**Retention:** Permanent — AIL governance record.  
**Distribution:** All architecture · AI · platform engineering; audit on request.
