# Capability Routing Architecture

## DEC-07 — Autoridade Máxima sobre Roteamento de Capacidades

| Field                       | Value                                                                                                                                                                                                                                  |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**             | DEC07-PEAI-2026                                                                                                                                                                                                                        |
| **Version**                 | 1.0                                                                                                                                                                                                                                    |
| **Status**                  | **Active — Maximum Capability Routing Authority**                                                                                                                                                                                      |
| **Owner**                   | Chief Cognitive Architect · Chief Systems Architect                                                                                                                                                                                    |
| **Co-owners**               | Platform Engineering Lead · Integration Lead · Runtime Lead                                                                                                                                                                            |
| **Issued under**            | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #144                                                                                                                                                             |
| **Parent authority**        | [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md) DEC01 · [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md) · [Constitution](../00_Constitution.md)                                                        |
| **Decision alignment**      | [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md) DEC01                                                                                                                                                      |
| **Orchestration alignment** | [Software Orchestrator Architecture](SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md) AUT15                                                                                                                                                      |
| **Agent alignment**         | [Agent Coordination Architecture](../development/AGENT_COORDINATION_ARCHITECTURE.md) DEV23 · [Agent Coordination Engine Implementation Architecture](../implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP09 |
| **Tool alignment**          | [Tool Invocation Architecture](../development/TOOL_INVOCATION_ARCHITECTURE.md) DEV24 · [Tool Invocation Engine Implementation Architecture](../implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP10             |
| **Planning alignment**      | [Planning Architecture](../development/PLANNING_ARCHITECTURE.md) DEV21 · [Planning Engine Implementation Architecture](../implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP07                                         |
| **Execution alignment**     | [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) AUT01                                                                                                                                                        |
| **Last Reviewed**           | 2026-07-23                                                                                                                                                                                                                             |
| **Horizon**                 | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                                                                                                |
| **Nature**                  | **Capability routing architecture** — registry · matching · selection · assembly — not execution · not strategic commitment                                                                                                            |

**Autoridade:** Este documento estabelece **oficialmente** a Capability Routing Architecture do PE AI Studio.

Define **como a plataforma escolhe quais agentes, softwares e capacidades utilizar para cada objectivo** — após DEC-01 ter comprometido a estratégia, mas antes de AUT-01/AUT-05 executarem.

Este documento **NÃO executa**. **NÃO decide estratégia** (DEC-01). **Roteia recursos** — agentes · ferramentas · software · pipelines — com scores, políticas, fallbacks e rastreabilidade.

**Nenhum subsistema seleccionará agentes, softwares ou capacidades fora da autoridade definida neste documento.**

---

## Distinção inviolável

| Documento                                                                            | Pergunta                                       | Escopo                                           |
| ------------------------------------------------------------------------------------ | ---------------------------------------------- | ------------------------------------------------ |
| **Capability Routing (este doc)**                                                    | _Quem · o quê · onde executar cada objectivo?_ | Registry · matching · routing · assembly — DEC07 |
| [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md)          | _O que fazer e porquê?_                        | MCDA · commitment · Decision Plan — DEC01        |
| [Software Orchestrator Architecture](SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md)          | _Como executar pipeline multi-software?_       | Scheduler · queue · handoffs — AUT15             |
| [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md)            | _Como executar autonomamente?_                 | AEC · states · rollback — AUT01                  |
| [Agent Coordination Architecture](../development/AGENT_COORDINATION_ARCHITECTURE.md) | _Quem executa cada task em runtime?_           | Assignment · sync — DEV23                        |
| [Tool Invocation Architecture](../development/TOOL_INVOCATION_ARCHITECTURE.md)       | _Como invocar ferramenta?_                     | Registry · invoke · sandbox — DEV24              |
| [Planning Architecture](../development/PLANNING_ARCHITECTURE.md)                     | _Como decompor em tasks?_                      | Execution Graph — DEV21                          |
| [OpenAI Cognitive Runtime Architecture](OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md)    | _Como inferir?_                                | OCR · proposals — AUT14                          |
| Ad-hoc tool/agent pick                                                               | _Escolha improvisada?_                         | **Forbidden** — DEC07R1                          |

**Regra de fronteira:** DEC01 **compromete estratégia**. DEC07 **mapeia recursos**. IMP09 **atribui agente em runtime**. IMP10 **invoca tool**. AUT15 **orquestra pipeline**. DEC07 **publica Routing Plan** — nunca executa directamente.

---

## Princípio Fundamental

Decidir _modelar uma torre_ é DEC-01.  
Escolher _Rhino + AUT-RH + grasshopper.generate + Enscape + pipeline SOR_ é DEC-07.

Um arquiteto experiente não abre software ao acaso. Conhece **capacidades disponíveis**, **custos**, **dependências** e **alternativas de fallback** — e documenta a escolha.

> _"Capability Routing transforma compromissos de decisão em mapas de recursos determinísticos — nunca em atribuições ad-hoc nem em execução sem rota registada."_

---

## Princípio Arquitetural Oficial

> _"Cada objectivo aprovado deve saber exactamente quais agentes, softwares e capacidades o servirão — antes de qualquer linha ser desenhada ou qualquer fila ser iniciada."_

---

## 1. Objectives

| #      | Objective                                                         | Success criterion                         |
| ------ | ----------------------------------------------------------------- | ----------------------------------------- |
| **O1** | Manter registo autoritativo de todas as capacidades da plataforma | Capability Registry completo · versionado |
| **O2** | Descobrir capacidades relevantes para cada objectivo              | Discovery query · match evidence          |
| **O3** | Seleccionar agente · tool · software optimizados                  | Capability Score · routing trace          |
| **O4** | Montar pipelines multi-software coerentes com AUT15               | Pipeline Assembly manifest · SOR-ready    |
| **O5** | Resolver dependências entre capacidades                           | Dependency graph · no cycles              |
| **O6** | Estimar custo e confiança de cada rota                            | Cost · Confidence estimates published     |
| **O7** | Definir fallbacks para indisponibilidade                          | Fallback chain · policy compliance        |
| **O8** | Integrar com DEC01 · AUT15 · DEV23 · DEV24                        | DEC07R28–R30                              |

---

## 2. Scope

| In scope                                       | Out of scope                       |
| ---------------------------------------------- | ---------------------------------- |
| Capability Registry · Discovery                | Execução de tasks (AUT01 · IMP08)  |
| Skill Matching · Tool/Agent/Software Selection | Decisão estratégica (DEC01)        |
| Pipeline Assembly blueprint                    | Orquestração runtime SOR (AUT15)   |
| Dependency Resolution · Cost/Confidence        | Invocação directa de tools (IMP10) |
| Fallback Selection · Routing Policies          | Assignment runtime (IMP09)         |
| Capability Score · Routing Trace               | Compreensão briefing (DOC01)       |

**Baseline (Sprint 2):** Especificação normativa only — no `packages/capability-routing/` · integração documentada · **173 tests** existentes não cobrem DEC07 ainda.

---

## 3. Component Identity

| Field            | Value                                                 |
| ---------------- | ----------------------------------------------------- |
| **Component ID** | `CRT` — Capability Router                             |
| **Graph schema** | `CRT_*`                                               |
| **Parent cycle** | DEC01 — routing sub-layer                             |
| **Upstream**     | DEC01 Decision Plan · IMP07 Plan · objective envelope |
| **Downstream**   | IMP09 · IMP10 · AUT15 · IMP07                         |

### 3.1 Position in stack

```
DEC01 (strategy commitment)
    ↓
DEC07 (capability routing) ← este documento
    ↓
IMP07 (plan decomposition) · AUT15 (pipeline) · IMP09/10 (runtime)
    ↓
AUT01 (execution)
```

---

## 4. Capability Registry

### 4.1 Registry structure

Registo autoritativo — **fonte única de verdade** para capacidades routáveis.

| Registry partition        | Content                            | Owner ref        |
| ------------------------- | ---------------------------------- | ---------------- |
| **Agent Capabilities**    | AUT-RH · AUT-GH · domain agents    | DEV23 · AUT02/03 |
| **Tool Capabilities**     | grasshopper.* · rhino.* · render.* | DEV24 · IMP10    |
| **Software Capabilities** | SW-RH · SW-GH · SW-EN · …          | AUT15 catalog    |
| **Pipeline Templates**    | Pre-validated SOR sequences        | AUT15 · CRT      |
| **Skill Profiles**        | Domain × skill × proficiency       | CRT              |

### 4.2 Capability record schema (`CRT_CAP_*`)

```yaml
capability_id: CAP-RH-MODEL-3D
type: agent | tool | software | pipeline | skill
name: Rhino 3D Modeling
version: '1.0'
agents: [AUT-RH]
tools: [rhino.model.create, rhino.layer.manage]
software: SW-RH
skills: [geometry.modeling, massing, layers]
inputs: [.3dm, brep, mesh]
outputs: [.3dm, brep, mesh]
dependencies: [CAP-RH-SESSION]
cost_profile: { compute: low, license: medium, time: variable }
availability: { platforms: [win], min_version: '8.0' }
fallback: CAP-GH-BAKE-GEOM
policy_tags: [T2-autonomy, geo-mutable]
registered_at: 2026-07-23
```

**DEC07R2:** Toda capacidade routável **must** register in CRT Registry before use.

**DEC07R3:** Registry **immutable snapshot** per routing session — aligned with DEV24R1 capability registry discipline.

---

## 5. Capability Discovery

### 5.1 Discovery inputs

| Input              | Source                                 |
| ------------------ | -------------------------------------- |
| Objective envelope | DEC01 Decision Plan                    |
| Required skills    | Task decomposition · domain rules      |
| Constraints        | Budget · deadline · platform · policy  |
| Context            | Session · project · available licenses |

### 5.2 Discovery pipeline

```
Objective + Skills Required
    ↓
Registry Query (type · skill · I/O · policy)
    ↓
Candidate Set (filtered)
    ↓
Skill Matching
    ↓
Ranked Capabilities
```

### 5.3 Discovery modes

| Mode            | When                       | Scope                                              |
| --------------- | -------------------------- | -------------------------------------------------- |
| **Exact**       | Known capability ref       | Single lookup                                      |
| **Skill-based** | Objective describes skill  | Skill index query                                  |
| **Semantic**    | Natural language objective | Embedding + registry (AUT14 assist — propose only) |
| **Pipeline**    | Multi-step deliverable     | Template + composition                             |

**DEC07R4:** Semantic discovery via AUT14 **proposes candidates only** — CRT validates and selects.

---

## 6. Skill Matching

### 6.1 Skill taxonomy

| Category          | Examples                                    |
| ----------------- | ------------------------------------------- |
| **Geometry**      | modeling · massing · detailing · topology   |
| **Parametric**    | graph.build · graph.execute · bake          |
| **Visualization** | render.realtime · render.offline · postprod |
| **BIM**           | ifc.export · revit.sync · clash             |
| **GIS**           | site.analysis · crs.transform               |
| **Documentation** | sheet.gen · report · schedule               |
| **Analysis**      | solar · area · cost · structural-hint       |
| **Creative**      | ps.retouch · ai.vectorize                   |

### 6.2 Matching algorithm

```
MatchScore(cap, objective) =
    skill_overlap × 0.35
  + io_compatibility × 0.25
  + policy_compliance × 0.20
  + historical_success × 0.10
  + availability × 0.10
```

| Factor                 | Description                          |
| ---------------------- | ------------------------------------ |
| **skill_overlap**      | Jaccard(required_skills, cap.skills) |
| **io_compatibility**   | Input/output type match              |
| **policy_compliance**  | Autonomy tier · Constitution         |
| **historical_success** | Past routing outcomes · MA           |
| **availability**       | License · platform · load            |

**DEC07R5:** Skill match score **must** be logged for every candidate.

**DEC07R6:** Match below 0.40 → excluded unless no alternative · fallback triggered.

---

## 7. Tool Selection

### 7.1 Tool selection flow

```
Capability requirement (tool-type)
    ↓
Filter Tool Registry (DEV24)
    ↓
Score by MatchScore + tool metadata
    ↓
Select primary tool + fallback tool
    ↓
Publish tool_route in Routing Plan
```

### 7.2 Tool selection criteria

| Criterion              | Weight |
| ---------------------- | ------ |
| Capability exact match | 0.30   |
| Sandbox safety level   | 0.20   |
| Latency profile        | 0.15   |
| Cost profile           | 0.15   |
| Agent compatibility    | 0.10   |
| Version stability      | 0.10   |

**DEC07R7:** Tool selection **must** reference registered DEV24 capability — never ad-hoc API.

**DEC07R8:** High-risk tools (IFC publish · client export) → routing policy L4+ gate.

---

## 8. Agent Selection

### 8.1 Agent catalog

| Agent ID      | Platform    | Primary skills                 | Ref   |
| ------------- | ----------- | ------------------------------ | ----- |
| **AUT-RH**    | Rhino       | geometry · layers · validation | AUT02 |
| **AUT-GH**    | Grasshopper | parametric · bake · export     | AUT03 |
| **AUT-DOM-*** | Domain      | typology-specific              | DIA   |
| **AUT-OCR**   | Cognitive   | inference · propose            | AUT14 |

### 8.2 Agent selection flow

```
Task capability requirement
    ↓
Agent Capability Matrix (DEV23)
    ↓
Filter by availability · load · session
    ↓
Score agents
    ↓
Select primary + standby agent
```

### 8.3 Agent selection criteria

| Criterion                 | Weight |
| ------------------------- | ------ |
| Capability coverage       | 0.35   |
| Session affinity          | 0.20   |
| Current load              | 0.15   |
| Success rate              | 0.15   |
| Cost                      | 0.10   |
| Co-location with software | 0.05   |

**DEC07R9:** Agent selection publishes **routing intent** — IMP09 performs runtime assignment within that intent.

**DEC07R10:** AUT-RH and AUT-GH **must not** be selected for out-of-platform tasks.

---

## 9. Software Selection

### 9.1 Software selection matrix

Seleccionar software do catálogo AUT15 (`SW-*`) por objectivo:

| Objective pattern | Primary SW      | Alternatives    |
| ----------------- | --------------- | --------------- |
| 3D modeling       | SW-RH           | —               |
| Parametric design | SW-GH           | SW-RH (limited) |
| Real-time render  | SW-EN           | SW-RND          |
| Offline render    | SW-MAX · SW-RND | SW-EN           |
| Post-production   | SW-PS · SW-AI   | —               |
| BIM coordination  | SW-RVT · SW-IFC | —               |
| Site analysis     | SW-GIS          | —               |
| Documentation     | SW-DOC · SW-PDF | —               |

### 9.2 Software selection criteria

| Criterion                | Weight |
| ------------------------ | ------ |
| Deliverable format match | 0.30   |
| Pipeline position        | 0.25   |
| License availability     | 0.20   |
| Handoff compatibility    | 0.15   |
| Cost / time              | 0.10   |

**DEC07R11:** Software **must** exist in AUT15 catalog — DEC07R2 aligned.

**DEC07R12:** Multi-software objectives **must** produce ordered SW list for SOR handoff.

---

## 10. Pipeline Assembly

### 10.1 Assembly process

```
Objective deliverables
    ↓
Software Selection (ordered)
    ↓
Agent + Tool binding per step
    ↓
Dependency Resolution
    ↓
Pipeline Manifest (CRT_PIPELINE_*)
    ↓
Handoff AUT15 SOR
```

### 10.2 Pipeline manifest schema

```yaml
pipeline_id: CRT-PL-2026-0042
source_decision: DEC-2026-00142
steps:
    - order: 1
      software: SW-RH
      agent: AUT-RH
      tools: [rhino.model.create]
      output: .3dm
    - order: 2
      software: SW-GH
      agent: AUT-GH
      tools: [grasshopper.graph.execute]
      depends_on: [1]
      output: baked_geometry
    - order: 3
      software: SW-EN
      agent: render-adapter
      depends_on: [2]
      parallel_group: render-tier
policy: SOR-T2
estimated_cost: { time_min: 45, license_units: 2 }
```

**DEC07R13:** Pipeline Assembly **blueprint only** — AUT15 owns runtime orchestration.

**DEC07R14:** Pipeline manifest **immutable** after publish — amend = new CRT cycle.

---

## 11. Dependency Resolution

### 11.1 Dependency types

| Type         | Example                               |
| ------------ | ------------------------------------- |
| **Data**     | Step 2 requires .3dm from step 1      |
| **Software** | GH requires Rhino session             |
| **License**  | Enscape requires Rhino model open     |
| **Agent**    | AUT-GH requires AUT-RH session active |
| **Policy**   | IFC export requires Human Review gate |

### 11.2 Resolution algorithm

1. Build capability DAG from pipeline steps
2. Validate no cycles — DEC07R15
3. Topological sort → execution order
4. Identify parallel tiers (AUT15 aligned)
5. Flag blocking dependencies · missing capabilities

**DEC07R15:** Circular capability dependencies **forbidden**.

**DEC07R16:** Unresolved dependency → routing Failed · no handoff AUT15.

---

## 12. Cost Estimation

### 12.1 Cost dimensions

| Dimension    | Unit                | Source                  |
| ------------ | ------------------- | ----------------------- |
| **Compute**  | CPU-min · GPU-min   | Platform metrics        |
| **License**  | seat-hours          | License registry        |
| **Time**     | wall-clock min      | Historical · complexity |
| **Human**    | review-min          | Gate policy             |
| **External** | render farm credits | Farm adapter            |

### 12.2 Cost formula

```
RouteCost = Σ step_costs + gate_costs + fallback_reserve
step_cost = compute + license + time_weighted
```

### 12.3 Cost thresholds

| Range  | Label            | Action                     |
| ------ | ---------------- | -------------------------- |
| Low    | < budget × 0.5   | Auto-route                 |
| Medium | 0.5–0.9 × budget | Proceed · log              |
| High   | 0.9–1.1 × budget | Human Review recommended   |
| Over   | > budget × 1.1   | Human Review **mandatory** |

**DEC07R17:** Cost estimate **must** publish in Routing Plan.

**DEC07R18:** Over-budget route **cannot** handoff without approval.

---

## 13. Confidence Estimation

### 13.1 Routing confidence factors

| Factor                  | Weight |
| ----------------------- | ------ |
| Skill match quality     | 0.25   |
| Registry completeness   | 0.15   |
| Historical success rate | 0.20   |
| Dependency clarity      | 0.15   |
| Platform availability   | 0.15   |
| Fallback depth          | 0.10   |

### 13.2 Confidence thresholds

| Range     | Label            | Action                     |
| --------- | ---------------- | -------------------------- |
| 0.80–1.00 | **High**         | Route · handoff            |
| 0.60–0.79 | **Medium**       | Route · enhanced logging   |
| 0.40–0.59 | **Low**          | Human Review recommended   |
| 0.00–0.39 | **Insufficient** | Human Review **mandatory** |

**DEC07R19:** Routing Confidence **must** accompany every Routing Plan.

**DEC07R20:** Confidence < 0.40 → no AUT15 handoff without approval.

---

## 14. Fallback Selection

### 14.1 Fallback chain

Cada capacidade primária declara **ordered fallback chain**:

```
Primary: SW-EN (Enscape render)
  → Fallback 1: SW-RND (farm render)
  → Fallback 2: SW-MAX (offline)
  → Fallback 3: Human Review (manual render)
```

### 14.2 Fallback triggers

| Trigger                | Action                                   |
| ---------------------- | ---------------------------------------- |
| Capability unavailable | Next in chain                            |
| Match score < 0.40     | Next candidate                           |
| Cost overrun           | Cheaper alternative if confidence ≥ 0.60 |
| Agent load saturated   | Standby agent                            |
| Policy block           | Escalate Human Review                    |

**DEC07R21:** Every primary selection **must** declare ≥1 fallback or explicit none-with-justification.

**DEC07R22:** Fallback activation **must** log · update Routing Trace.

---

## 15. Capability Score

### 15.1 Composite Capability Score

Score único por rota candidata (0.0–1.0):

```
CapabilityScore =
    MatchScore × 0.30
  + Confidence × 0.25
  + (1 - normalized_cost) × 0.20
  + policy_fit × 0.15
  + fallback_robustness × 0.10
```

### 15.2 Selection rule

Select route with **highest CapabilityScore** among Pareto-non-dominated candidates.

Tie-break: lower cost → higher confidence → lower risk.

**DEC07R23:** Capability Score breakdown **must** be published in Routing Record.

**DEC07R24:** Score within 0.05 tie → Human Review if decision type DT-01/DT-04 (DEC01).

---

## 16. Routing Policies

### 16.1 Policy tiers

| Policy ID | Name               | Description                               |
| --------- | ------------------ | ----------------------------------------- |
| **RP-T1** | Minimal cost       | Prefer lowest cost · accept longer time   |
| **RP-T2** | Balanced           | Default — score-weighted                  |
| **RP-T3** | Quality first      | Prefer highest match · best software      |
| **RP-T4** | Speed first        | Prefer lowest latency · parallel max      |
| **RP-T5** | Compliance strict  | Normative · license · safety override all |
| **RP-T6** | Client deliverable | L5 gates · premium software · audit max   |

### 16.2 Policy binding

| Source               | Policy                     |
| -------------------- | -------------------------- |
| DEC01 Decision Plan  | Primary policy             |
| Constitution         | RP-T5 always active        |
| Project settings     | Override within tier       |
| AUT15 pipeline class | Isolation · parallel rules |

### 16.3 Policy rules

**DEC07R25:** RP-T5 **cannot** be disabled — normative veto supersedes cost/speed.

**DEC07R26:** RP-T6 routes **must** include full audit trail · Human Review steps.

**DEC07R27:** Policy violation → route rejected · no handoff.

---

## 17. Routing Lifecycle

```
Receive Decision Plan (DEC01)
    ↓
Parse objectives + deliverables
    ↓
Capability Discovery
    ↓
Skill Matching
    ↓
Tool · Agent · Software Selection
    ↓
Pipeline Assembly
    ↓
Dependency Resolution
    ↓
Cost + Confidence Estimation
    ↓
Fallback Binding
    ↓
Apply Routing Policies
    ↓
Compute Capability Score
    ↓
Publish Routing Plan
    ↓
Handoff IMP07 · AUT15 · IMP09
```

### 17.1 Routing Record package

```
RoutingRecord/
├── routing_plan.yaml           # CRT_* core
├── capability_matches.yaml
├── agent_selections.yaml
├── tool_selections.yaml
├── software_selections.yaml
├── pipeline_manifest.yaml      # SOR handoff
├── dependency_graph.json
├── cost_estimate.yaml
├── confidence_breakdown.yaml
├── fallback_chains.yaml
├── routing_trace.json
└── logs/
    └── routing_event_log.jsonl
```

---

## 18. Mermaid

### 18.1 Routing flow

```mermaid
flowchart TD
    D[DEC01 Decision Plan] --> P[Parse Objectives]
    P --> CD[Capability Discovery]
    CD --> SM[Skill Matching]
    SM --> TS[Tool Selection]
    SM --> AS[Agent Selection]
    SM --> SS[Software Selection]
    TS --> PA[Pipeline Assembly]
    AS --> PA
    SS --> PA
    PA --> DR[Dependency Resolution]
    DR --> CE[Cost Estimation]
    DR --> CF[Confidence Estimation]
    CE --> FB[Fallback Selection]
    CF --> FB
    FB --> POL[Routing Policies]
    POL --> CS[Capability Score]
    CS --> H{Gate?}
    H -->|Pass| RP[Publish Routing Plan]
    H -->|Review| HR[Human Review]
    HR -->|Approved| RP
    RP --> SOR[Handoff AUT15]
    RP --> IMP[Handoff IMP07/09]
```

### 18.2 DEC · CRT · AUT stack

```mermaid
flowchart LR
    subgraph DEC["DEC Domain"]
        DEC01[DEC-01 Decision]
        DEC07[DEC-07 Routing]
    end
    subgraph AUT["AUT Domain"]
        AUT15[AUT-05 SOR]
        AUT01[AUT-01 Execution]
    end
    subgraph IMP["Implementation"]
        IMP07[IMP07 Planning]
        IMP09[IMP09 Agents]
        IMP10[IMP10 Tools]
    end

    DEC01 --> DEC07
    DEC07 --> IMP07
    DEC07 --> AUT15
    DEC07 --> IMP09
    DEC07 --> IMP10
    AUT15 --> AUT01
    IMP07 --> AUT01
```

### 18.3 Capability selection sequence

```mermaid
sequenceDiagram
    participant DEC1 as DEC-01
    participant CRT as Capability Router
    participant REG as Capability Registry
    participant AUT5 as AUT-05 SOR
    participant IMP9 as IMP-09

    DEC1->>CRT: Decision Plan
    CRT->>REG: Discovery + Match
    REG-->>CRT: Candidates + scores
    CRT->>CRT: Select agent · tool · SW
    CRT->>CRT: Assemble pipeline · estimate
    CRT->>AUT5: Pipeline Manifest
    CRT->>IMP9: Agent routing intent
    AUT5-->>CRT: Ack pipeline_id
    IMP9-->>CRT: Ack routing_id
```

---

## 19. Rules — DEC07R1–DEC07R30

| Rule         | Statement                                                            |
| ------------ | -------------------------------------------------------------------- |
| **DEC07R1**  | Ad-hoc agent · tool · software selection **forbidden** — CRT only.   |
| **DEC07R2**  | Toda capacidade routável **must** register in CRT Registry.          |
| **DEC07R3**  | Registry **immutable snapshot** per routing session.                 |
| **DEC07R4**  | AUT14 semantic discovery **proposes only** — CRT selects.            |
| **DEC07R5**  | Skill match score **must** be logged per candidate.                  |
| **DEC07R6**  | Match < 0.40 → excluded · fallback unless sole option.               |
| **DEC07R7**  | Tool selection **must** reference DEV24 registered capability.       |
| **DEC07R8**  | High-risk tools → routing policy L4+ gate.                           |
| **DEC07R9**  | Agent selection = routing intent — IMP09 assigns runtime.            |
| **DEC07R10** | Platform agents **must not** route to foreign platforms.             |
| **DEC07R11** | Software **must** exist in AUT15 catalog.                            |
| **DEC07R12** | Multi-SW objectives **must** produce ordered list for SOR.           |
| **DEC07R13** | Pipeline Assembly = blueprint — AUT15 owns runtime.                  |
| **DEC07R14** | Pipeline manifest **immutable** after publish.                       |
| **DEC07R15** | Circular capability dependencies **forbidden**.                      |
| **DEC07R16** | Unresolved dependency → Failed · no AUT15 handoff.                   |
| **DEC07R17** | Cost estimate **must** publish in Routing Plan.                      |
| **DEC07R18** | Over-budget route **cannot** handoff without approval.               |
| **DEC07R19** | Routing Confidence **must** accompany Routing Plan.                  |
| **DEC07R20** | Confidence < 0.40 → no AUT15 handoff without approval.               |
| **DEC07R21** | Primary selection **must** declare ≥1 fallback or justification.     |
| **DEC07R22** | Fallback activation **must** log · update trace.                     |
| **DEC07R23** | Capability Score breakdown **must** publish.                         |
| **DEC07R24** | Score tie ±0.05 on strategic/normative → Human Review.               |
| **DEC07R25** | RP-T5 compliance policy **cannot** be disabled.                      |
| **DEC07R26** | RP-T6 routes **must** include audit · Human Review.                  |
| **DEC07R27** | Policy violation → route rejected.                                   |
| **DEC07R28** | DEC07 **fully compatible** with DEC01 — routes within Decision Plan. |
| **DEC07R29** | DEC07 **fully compatible** with AUT15 — pipeline manifest handoff.   |
| **DEC07R30** | DEC07 **does not alter** public contracts — conforme DEV30R12.       |

**Status:** Frozen — public Capability Routing contract changes require EDR + DEC07 amendment.

---

## 20. Compatibility Declaration

| Scope               | Reference                | Relationship                             |
| ------------------- | ------------------------ | ---------------------------------------- |
| **DEC01**           | Decision Intelligence    | Upstream — Decision Plan input           |
| **AUT15**           | Software Orchestrator    | Downstream — pipeline manifest           |
| **AUT01**           | Autonomous Execution     | Indirect — via IMP07 · AUT15             |
| **DEV23 · IMP09**   | Agent Coordination       | Runtime assignment within routing intent |
| **DEV24 · IMP10**   | Tool Invocation          | Tool registry · invoke                   |
| **CA-01 → CA-06**   | Cognitive stack          | Routing sub-layer of DEC domain          |
| **DEV-01 → DEV-30** | Development              | No frozen contract changes               |
| **ENG01 → ENG12**   | Engineering              | Observability · cost tracking            |
| **IMP01 → IMP13**   | Implementation           | IMP07 · IMP09 · IMP10 consumers          |
| **AR01**            | Architecture Release 1.0 | Extends DEC authority                    |
| **DEV30R12**        | Baseline compatibility   | Public API stability                     |

**Compatível com DEC01 · AUT15 · CA-01→CA-06 · DEV-01→DEV-30 · ENG01→ENG12 · IMP01→IMP13 · AR01 · DEV30R12.**

---

## 21. Integration Index

| Document                                                                                                                            | Integration                          |
| ----------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------ |
| [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md)                                                         | Parent — Decision Plan input — DEC01 |
| [Software Orchestrator Architecture](SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md)                                                         | Pipeline handoff — AUT15             |
| [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                                                           | Execution downstream — AUT01         |
| [Agent Coordination Architecture](../development/AGENT_COORDINATION_ARCHITECTURE.md)                                                | Agent matrix — DEV23                 |
| [Tool Invocation Architecture](../development/TOOL_INVOCATION_ARCHITECTURE.md)                                                      | Tool registry — DEV24                |
| [Planning Architecture](../development/PLANNING_ARCHITECTURE.md)                                                                    | Plan decomposition — DEV21           |
| [Planning Engine Implementation Architecture](../implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                     | IMP07                                |
| [Agent Coordination Engine Implementation Architecture](../implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | IMP09                                |
| [Tool Invocation Engine Implementation Architecture](../implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)       | IMP10                                |
| [Rhino Autonomous Agent Architecture](RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md)                                                       | AUT-RH capabilities — AUT02          |
| [Grasshopper Autonomous Agent Architecture](GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md)                                           | AUT-GH capabilities — AUT03          |
| [OpenAI Cognitive Runtime Architecture](OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md)                                                   | Discovery assist — AUT14             |
| [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                                                                                 | Parent cognitive stack               |
| [Architecture Baseline](../development/ARCHITECTURE_BASELINE_GOVERNANCE.md)                                                         | DEV30                                |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                                 | #130                                 |
| [Governance](../GOVERNANCE.md)                                                                                                      | Documentation hierarchy #90          |
| [Architectural Intent Language Architecture](ARCHITECTURAL_INTENT_LANGUAGE_ARCHITECTURE.md)                                         | AIL operations target — DEC08        |

---

## 22. Epilogue

Capability Routing não é "abrir o Rhino porque sim". Não é IMP09 a adivinhar agentes em runtime. Não é AUT15 a inventar pipelines.

É a **disciplina de mapear recursos antes da execução** — sabendo quem modela, quem parametriza, quem renderiza, quanto custa, quão confiante estamos, e o que fazer quando o Enscape falha.

> _"Capability Routing transforma compromissos de decisão em mapas de recursos determinísticos — nunca em atribuições ad-hoc nem em execução sem rota registada."_

**Objetivo final:** Materializar o subsistema oficial de roteamento de capacidades do PE AI Studio como a autoridade máxima sobre **quem · o quê · onde** — entre DEC-01 e AUT-05.

---

## Document History

| Version | Date       | Author                                                | Changes                                                   |
| ------- | ---------- | ----------------------------------------------------- | --------------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Cognitive Architect · Platform Engineering Lead | Initial Capability Routing Architecture — DEC07-PEAI-2026 |

**Retention:** Permanent — capability routing governance record.  
**Distribution:** All architecture · platform · integration engineering; audit on request.
