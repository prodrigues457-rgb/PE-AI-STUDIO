# Grasshopper Autonomous Agent Architecture

## AUT-03 — Autoridade Máxima sobre o Agente Autônomo Grasshopper

| Field                    | Value                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**          | AUT03-PEAI-2026                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| **Version**              | 1.0                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Status**               | **Active — Maximum Grasshopper Autonomous Agent Authority**                                                                                                                                                                                                                                                                                                                                                                                               |
| **Owner**                | Chief Systems Architect · Chief Product Architect                                                                                                                                                                                                                                                                                                                                                                                                         |
| **Co-owners**            | Platform Engineering Lead · Parametric Lead                                                                                                                                                                                                                                                                                                                                                                                                               |
| **Issued under**         | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #126                                                                                                                                                                                                                                                                                                                                                                                |
| **Parent authority**     | [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) AUT01 · [Constitution](../00_Constitution.md)                                                                                                                                                                                                                                                                                                                                   |
| **Platform alignment**   | [Grasshopper Platform Architecture](../development/GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV08 · [Grasshopper Definition Model](../development/GRASSHOPPER_DEFINITION_MODEL.md) DEV09 · [Parametric Semantic Graph Architecture](../development/PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md) DEV10                                                                                                                                                          |
| **Execution alignment**  | [Grasshopper Command Engine Architecture](../development/GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) DEV16 · [Grasshopper Execution Model Architecture](../development/GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md) DEV12 · [Grasshopper Observer Architecture](../development/GRASSHOPPER_OBSERVER_ARCHITECTURE.md) DEV14 · [Grasshopper Context Synchronization Architecture](../development/GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) DEV15 |
| **Generation alignment** | [Grasshopper Generation Engine Architecture](../development/GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) DEV17 · [Grasshopper Analysis Engine Architecture](../development/GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV18 · [Grasshopper Debug Engine Architecture](../development/GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) DEV19                                                                                                                  |
| **Component alignment**  | [Parametric Component Model Architecture](../development/PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) DEV13 · [Grasshopper Definition Lifecycle Architecture](../development/GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md) DEV11                                                                                                                                                                                                                       |
| **Sibling alignment**    | [Rhino Autonomous Agent Architecture](RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md) AUT02                                                                                                                                                                                                                                                                                                                                                                       |
| **Domain alignment**     | [Rhino & Grasshopper Copilot Framework](../ai/RHINO_GRASSHOPPER_COPILOT_FRAMEWORK.md) · [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md) GHIE                                                                                                                                                                                                                                                                                  |
| **Last Reviewed**        | 2026-07-23                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| **Horizon**              | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                                                                                                                                                                                                                                                                                                                   |
| **Nature**               | **Grasshopper autonomous agent architecture** — parametric definition workflow — not cognition · not canvas UI                                                                                                                                                                                                                                                                                                                                            |

**Autoridade:** Este documento estabelece **oficialmente** a Grasshopper Autonomous Agent Architecture do PE AI Studio.

Define **como a plataforma cria, modifica, executa e corrige definições Grasshopper** — operando o canvas **como um parametricista profissional**: component graph · factory · connections · parameters · clusters · scripts · hops · loops · dependencies · execution · validation · graph repair · generative design · versioning · audit.

**Nenhum subsistema controlará Grasshopper autonomamente fora da autoridade definida neste documento e em AUT-01.**

---

## Distinção inviolável

| Documento                                                                                                  | Pergunta                                                   | Escopo                                          |
| ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------- | ----------------------------------------------- |
| **Grasshopper Autonomous Agent (este doc)**                                                                | _Como o agente opera GH como parametricista profissional?_ | AUT-GH · graph ops · execution · repair — AUT03 |
| [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                                  | _Como funciona execução autônoma genérica?_                | AEC · AESM · rollback — AUT01                   |
| [Rhino Autonomous Agent Architecture](RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md)                              | _Como o agente opera Rhino?_                               | AUT-RH — AUT02                                  |
| [Grasshopper Definition Model](../development/GRASSHOPPER_DEFINITION_MODEL.md)                             | _Como representar grafos canonicamente?_                   | GDM schema — DEV09                              |
| [Parametric Semantic Graph Architecture](../development/PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)         | _Qual o significado do grafo?_                             | PSG — DEV10                                     |
| [Grasshopper Command Engine Architecture](../development/GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)       | _Como materializar mutações no canvas?_                    | GCE Graph — DEV16                               |
| [Grasshopper Execution Model Architecture](../development/GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)     | _Como computar soluções?_                                  | Solution resolution — DEV12                     |
| [Grasshopper Generation Engine Architecture](../development/GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) | _Como sintetizar grafos?_                                  | GDM synthesis — DEV17                           |
| [Grasshopper Debug Engine Architecture](../development/GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md)           | _Como diagnosticar grafos?_                                | GDE — DEV19                                     |
| Direct Grasshopper SDK calls                                                                               | _Como aceder API nativa?_                                  | **Forbidden outside Adapters** — DEV16R1        |

**Regra de fronteira:** AUT03 **orquestra** o parametricista. DEV16 **muta** canvas via GDM/PCM. DEV12 **executa** soluções. DEV10 **semantiza** — AUT03 **não substitui** PSG. GHIE **informa** upstream — AUT03 **não raciocina**.

---

## Princípio Fundamental

Um parametricista profissional no Grasshopper:

- Constrói **grafos legíveis** — grupos · clusters · naming
- Respeita **tipos de dados** nas ligações
- **Executa** incrementalmente — valida antes de bake
- **Repara** grafos quebrados — não abandona o ficheiro
- **Versiona** definições antes de experimentos generativos

O **Grasshopper Autonomous Agent (AUT-GH)** reproduz esta disciplina — nó a nó, wire a wire.

> _"O Grasshopper Autonomous Agent cria e corrige definições paramétricas com a disciplina de um parametricista sénior: grafos legíveis, execução validada, reparação automática e rastreabilidade completa."_

---

## 1. Architecture Overview

### 1.1 Agent identity

| Field                | Value                                                                 |
| -------------------- | --------------------------------------------------------------------- |
| **Agent ID**         | `AUT-GH`                                                              |
| **Platform**         | McNeel Grasshopper (Rhino 8+)                                         |
| **Graph schema**     | `GAH_*` — Grasshopper Autonomous Agent Graph                          |
| **Canonical model**  | GDM — DEV09                                                           |
| **Semantic overlay** | PSG — DEV10 (read/consult only from AUT-GH)                           |
| **Parent cycle**     | [Autonomous Execution Cycle](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) §5 |
| **Command path**     | IMP10 → DEV24 → DEV16 → GDM/PCM Adapters                              |
| **Execution path**   | DEV12 → Solution Manager                                              |
| **Observer path**    | DEV14 → DEV15 → AUT-GH Validator                                      |

### 1.2 Component stack

| Layer             | Component                                 | Authority     |
| ----------------- | ----------------------------------------- | ------------- |
| **Orchestration** | AUT-GH Agent Kernel                       | AUT03         |
| **Definition**    | Definition Controller · Version Manager   | AUT03 · DEV11 |
| **Graph**         | Component Graph · Connection Manager      | AUT03 · DEV09 |
| **Factory**       | Component Factory · PCM Registry          | AUT03 · DEV13 |
| **Structure**     | Cluster · Group · Layout Manager          | AUT03         |
| **Scripts**       | Python · C# · C# Component · Hops Manager | AUT03 · DEV16 |
| **Execution**     | Dependency Resolver · Solution Runner     | AUT03 · DEV12 |
| **Optimization**  | Performance · Graph Optimizer             | AUT03         |
| **Validation**    | Graph Validator · Error Detector          | AUT03         |
| **Repair**        | Graph Repair · Auto Reconstruction        | AUT03 · DEV19 |
| **Generative**    | Generative Design · Algorithm Selector    | AUT03 · DEV17 |
| **Recovery**      | Rollback · History Manager                | AUT03 · AUT01 |
| **Observability** | Logs · Audit                              | AUT03 · AUT01 |

### 1.3 Official graph

```mermaid
flowchart TB
    subgraph AUT03["AUT-GH Agent"]
        AK[Agent Kernel]
        DC[Definition Controller]
        CG[Component Graph]
        CF[Component Factory]
        CM[Connection Manager]
        PM[Parameter Manager]
        EX[Execution Engine]
        GV[Graph Validator]
        ED[Error Detector]
        GR[Graph Repair]
        AR[Auto Reconstruction]
        GD[Generative Design]
        VM[Version Manager]
    end

    subgraph DEV["Grasshopper Stack"]
        DEV09[DEV09 GDM]
        DEV10[DEV10 PSG]
        DEV12[DEV12 Execution]
        DEV14[DEV14 Observer]
        DEV15[DEV15 Context Sync]
        DEV16[DEV16 Command Engine]
        DEV17[DEV17 Generation]
        DEV19[DEV19 Debug]
    end

    AK --> DC --> CG
    CG --> CF & CM & PM
    CF --> DEV16
    CM --> DEV16
    DEV16 --> DEV09
    EX --> DEV12
    DEV14 --> GV & ED
    ED --> GR --> AR
    GR --> DEV19
    GD --> DEV17
    VM --> DC
    DEV15 --> AK
```

---

## 2. Component Graph

### 2.1 Graph model

O **Component Graph** é a visão operacional AUT-GH sobre GDM (DEV09):

| Entity       | GDM mapping                         | AUT-GH role                  |
| ------------ | ----------------------------------- | ---------------------------- |
| **Node**     | `GDM_Node`                          | Component instance on canvas |
| **Edge**     | `GDM_Connection`                    | Wire between parameters      |
| **Meta**     | Groups · clusters · annotations     | Layout · readability         |
| **State**    | Enabled · preview · bake state      | Execution control            |
| **Identity** | Stable `node_id` + GH instance GUID | Traceability                 |

### 2.2 Graph invariants

| Invariant          | Rule                                       |
| ------------------ | ------------------------------------------ |
| **Acyclic data**   | No data cycles unless loop construct — §10 |
| **Typed edges**    | Parameter type compatibility — DEV09       |
| **Unique node_id** | Within definition scope                    |
| **Orphan policy**  | Orphan nodes flagged · never silent        |
| **Reachability**   | Output nodes reachable from inputs         |

### 2.3 Graph operations

| Operation          | Description                       |
| ------------------ | --------------------------------- |
| **Add node**       | Factory create + canvas placement |
| **Remove node**    | Rewire or orphan policy           |
| **Rewire**         | Change connection source/target   |
| **Enable/disable** | Skip in execution                 |
| **Flatten**        | Cluster expansion                 |
| **Clone subgraph** | Duplicate with new ids            |

**AUT03R1:** Toda mutação de grafo **must** produce GDM delta before DEV16 commit.

---

## 3. Component Factory

### 3.1 Factory responsibilities

| Function                  | Detail                                |
| ------------------------- | ------------------------------------- |
| **Instantiate**           | PCM type → GH component via adapter   |
| **Configure defaults**    | Sensible defaults per component class |
| **Validate availability** | Plugin · version · license            |
| **Place**                 | Canvas coordinates · snap to grid     |
| **Name**                  | Nickname · optional description       |
| **Register**              | Add to Component Graph + GDM          |

### 3.2 PCM integration

Component Factory **consumes** [Parametric Component Model](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) (DEV13):

```yaml
factory_request:
    pcm_type_id: PCM.Curve.Offset
    nickname: 'wall_offset'
    position: { x: 120, y: 340 }
    parameters:
        distance: 0.15
    policy: create_enabled | create_disabled
```

### 3.3 Component categories

| Category      | Examples                                        |
| ------------- | ----------------------------------------------- |
| **Input**     | Number Slider · Panel · Point · Curve · Surface |
| **Transform** | Move · Rotate · Scale · Orient                  |
| **Curve**     | Offset · Fillet · Join · Explode                |
| **Surface**   | Loft · Sweep · Network · Patch                  |
| **Solid**     | Extrude · Cap · Boolean                         |
| **Analysis**  | Area · Volume · Distance · Curvature            |
| **Display**   | Preview · Custom Preview · Bake                 |
| **Utility**   | Stream Filter · Gate · Data Dam                 |
| **Script**    | GhPython · C# Script · C# Component             |
| **Remote**    | Hops · HTTP · REST                              |

**AUT03R2:** Factory **forbidden** from creating unregistered PCM types — DEV13 registry only.

---

## 4. Connections

### 4.1 Connection manager

| Operation          | Validation                           |
| ------------------ | ------------------------------------ |
| **Connect**        | Type match · list access · tree path |
| **Disconnect**     | Log orphan downstream                |
| **Replace source** | Same type or promotion               |
| **Insert relay**   | Param · flatten · graft when needed  |
| **Merge streams**  | Graft/flatten policy explicit        |

### 4.2 Data tree handling

| Policy          | When                               |
| --------------- | ---------------------------------- |
| **Flatten**     | Single-item downstream expectation |
| **Graft**       | Per-branch processing              |
| **Simplify**    | Remove redundant paths — logged    |
| **Path mapper** | Explicit remap — not silent        |

**AUT03R3:** Tree structure change **must** log before/after path signature.

**AUT03R4:** Implicit flatten/graft **forbidden** — explicit component or documented policy.

---

## 5. Parameters

### 5.1 Parameter manager

| Concern           | Behavior                                |
| ----------------- | --------------------------------------- |
| **Set value**     | Literal · expression · linked           |
| **Type coercion** | Only via explicit conversion components |
| **Persistent**    | Internalise vs linked — tracked         |
| **Expression**    | `#` expressions — validated             |
| **List length**   | Match policy for downstream             |
| **Units**         | Document units awareness — Rhino link   |

### 5.2 Parameter validation

| Check         | Fail action            |
| ------------- | ---------------------- |
| Out of range  | Block · suggest bounds |
| Null input    | Error detect · repair  |
| Type mismatch | Rewire or convert      |
| Empty list    | Warn · block bake      |

---

## 6. Clusters

| Operation          | Rule                                     |
| ------------------ | ---------------------------------------- |
| **Create cluster** | From selection · preserve external wires |
| **Edit cluster**   | Enter cluster scope · sub-graph id       |
| **Expose**         | Input/output parameters on boundary      |
| **Explode**        | Flatten to parent · rewire               |
| **Nested cluster** | Max depth policy — default 5             |
| **Name cluster**   | Semantic name required — AUT03R5         |

**AUT03R5:** Cluster without semantic name → validation warn · block export.

---

## 7. Groups

| Operation        | Purpose                                |
| ---------------- | -------------------------------------- |
| **Create group** | Visual organization · color            |
| **Add/remove**   | Nodes in group                         |
| **Group label**  | Phase · discipline · status            |
| **Collapse**     | Hide for readability — non-destructive |

Groups **do not** affect execution — layout and audit only.

---

## 8. Scripts

### 8.1 Script types

| Type             | Runtime                             | Policy               |
| ---------------- | ----------------------------------- | -------------------- |
| **GhPython**     | IronPython / CPython per GH version | Registered templates |
| **C# Script**    | GH C# script component              | Signed snippets      |
| **C# Component** | Compiled GHA · PCM registered       | DEV13 + signed       |
| **VB Script**    | Legacy — discourage                 | Human Review         |

### 8.2 Script governance

**AUT03R6:** Arbitrary script injection **forbidden** — registry + audit hash only.

**AUT03R7:** Script with file I/O · network · `Process` → Human Review — AUT01R1 aligned.

---

## 9. Python

| Use                    | Path                           |
| ---------------------- | ------------------------------ |
| **GhPython component** | DEV16 script executor          |
| **rhino.scriptsyntax** | Via AUT-RH when baking — AUT02 |
| **Script library**     | Versioned `scripts/gh/python/` |
| **Input validation**   | All `x` inputs typed           |

| Constraint                    | Rule                        |
| ----------------------------- | --------------------------- |
| **No pip install at runtime** | Pre-bundled libs only       |
| **Timeout**                   | Per execution — default 30s |
| **Memory cap**                | Policy per script class     |

---

## 10. C#

| Use                     | Path                              |
| ----------------------- | --------------------------------- |
| **C# Script component** | Inline · compiled on save         |
| **C# Component (GHA)**  | PCM-registered custom component   |
| **Command executors**   | DEV16 executor classes            |
| **SDK access**          | GH API via adapter only — DEV16R1 |

**AUT03R8:** C# Component deployment **requires** PCM registration + signature.

---

## 11. C# Components

Custom compiled components — first-class in AUT-GH:

| Lifecycle    | Step                            |
| ------------ | ------------------------------- |
| **Design**   | PCM spec · inputs/outputs       |
| **Build**    | CI-signed GHA                   |
| **Register** | DEV13 Component Registry        |
| **Deploy**   | Plugin path · version pin       |
| **Use**      | Factory instantiate by PCM id   |
| **Update**   | Version bump · migration script |

**AUT03R9:** Custom C# Component without PCM registration **forbidden** in autonomous mode.

---

## 12. Hops

[Hops](https://developer.rhino3d.com/guides/grasshopper/hops/) — remote definition execution:

| Concern               | Policy                                 |
| --------------------- | -------------------------------------- |
| **Register endpoint** | Approved URLs only — DEV24             |
| **Definition ref**    | Versioned `.gh` path                   |
| **Async execution**   | Timeout · retry                        |
| **Result validation** | Type check on return                   |
| **Fallback**          | Local definition if hops fail — logged |
| **Security**          | TLS · auth · no credential in graph    |

**AUT03R10:** Hops to external URL **requires** network policy approval + Human Review on first use.

---

## 13. Loops

| Construct                | Handling                                         |
| ------------------------ | ------------------------------------------------ |
| **Anemone loops**        | Explicit loop components — max iterations policy |
| **Data recursion**       | Tree depth limit — default 20                    |
| **Feedback wires**       | Flagged in dependency graph                      |
| **Infinite loop detect** | Execution timeout · cycle detector               |

**AUT03R11:** Loop without max iteration bound → block execution — AUT01R6 aligned.

---

## 14. Dependencies

### 14.1 Dependency graph

Built from GDM — aligns DEV09 Dependency Graph:

| Edge type    | Meaning                          |
| ------------ | -------------------------------- |
| **Data**     | Output → input wire              |
| **Control**  | Gate · stream filter             |
| **External** | Rhino doc · referenced file      |
| **Plugin**   | Third-party component dependency |
| **Remote**   | Hops · file path                 |

### 14.2 Dependency resolution

```
Topological sort → Identify parallel tiers → Schedule execution
    → Detect missing plugins → Block or substitute
```

**AUT03R12:** Missing plugin dependency → Failed or Human Review — never silent substitute.

---

## 15. Execution

### 15.1 Execution modes

| Mode              | Use                       |
| ----------------- | ------------------------- |
| **Full solution** | Entire definition         |
| **Incremental**   | From node downstream      |
| **Preview only**  | No bake                   |
| **Bake selected** | Handoff to AUT-RH — AUT02 |
| **Disabled skip** | Respect enable flags      |

### 15.2 Execution pipeline

```mermaid
sequenceDiagram
    participant GAH as AUT-GH
    participant DEV12 as Execution Model
    participant DEV16 as Command Engine
    participant DEV14 as Observer
    participant GH as Grasshopper Canvas

    GAH->>DEV12: Build execution plan
    DEV12->>GH: Resolve solution
    GH-->>DEV14: Solution events
    DEV14-->>GAH: Output tree snapshot
    GAH->>GAH: Validate outputs
    alt pass
        GAH->>DEV16: Bake optional
    else fail
        GAH->>GAH: Graph Repair
    end
```

### 15.3 Integration DEV12

[Grasshopper Execution Model](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md) owns computation semantics. AUT-GH **requests** execution — does not reimplement solver.

**AUT03R13:** Bake to Rhino **must** route through AUT-RH when combined session — AUT02 coordination.

---

## 16. Performance

| Metric                    | Default budget |
| ------------------------- | -------------- |
| Full solution < 200 nodes | < 10s          |
| Incremental single branch | < 2s           |
| GhPython script           | < 30s          |
| Hops round-trip           | < 60s          |
| Graph repair attempt      | < 15s          |

| Strategy            | Application                     |
| ------------------- | ------------------------------- |
| **Disable preview** | Heavy branches during iteration |
| **Data dam**        | Isolate expensive subgraph      |
| **Stream gate**     | Limit active branch             |
| **Cluster cache**   | Hops/local                      |
| **Parallel tiers**  | Independent branches — DEV12    |

---

## 17. Optimization

### 17.1 Graph optimizer

| Optimization               | Trigger                      |
| -------------------------- | ---------------------------- |
| **Remove dead nodes**      | Unreachable from outputs     |
| **Merge redundant**        | Duplicate constant chains    |
| **Simplify tree ops**      | Excessive graft/flatten      |
| **Relayout**               | Readability — groups aligned |
| **Component substitution** | Faster equivalent PCM type   |

**AUT03R14:** Dead node removal **requires** validation pass after — no silent delete of client nodes without policy.

### 17.2 Performance report

Emitted per optimization pass — node count · wire count · estimated solution cost.

---

## 18. Validation

### 18.1 Validation suite

| Check                   | Scope                        |
| ----------------------- | ---------------------------- |
| **Graph structure**     | Acyclic · reachable outputs  |
| **Type compatibility**  | All connections              |
| **Parameter bounds**    | Sliders · domains            |
| **Plugin availability** | All PCM types resolvable     |
| **Script registry**     | All scripts approved         |
| **Cluster integrity**   | Boundary wires               |
| **Hops reachability**   | Endpoint health              |
| **Loop bounds**         | Max iterations set           |
| **Naming**              | Clusters · key outputs named |
| **Solution smoke**      | Incremental exec on sample   |

### 18.2 Validation report

```yaml
gh_validation_report:
    definition_id: GDM-{uuid}
    timestamp: ISO8601
    checks:
        - id: type_compat
          result: pass | fail | warn
          node_ids: [...]
    overall: pass | fail | review_required
```

**AUT03R15:** `Completed` **forbidden** without overall validation pass — AUT01R8 · AUT02R25 aligned.

---

## 19. Error Detection

| Error class          | Source                  |
| -------------------- | ----------------------- |
| **Component error**  | Red bubble · exception  |
| **Null data**        | Empty branch            |
| **Type error**       | Conversion failure      |
| **Plugin missing**   | Load failure            |
| **Script exception** | Python/C# runtime       |
| **Hops failure**     | HTTP · timeout          |
| **Loop overflow**    | Iteration cap           |
| **Rhino bake fail**  | AUT-RH handoff          |
| **Solution stale**   | Context drift — DEV15   |
| **Version mismatch** | GDM schema · GH version |

### Severity matrix

| Severity     | Response                |
| ------------ | ----------------------- |
| **LOW**      | Warn · continue         |
| **MEDIUM**   | Graph repair attempt    |
| **HIGH**     | Rollback · replan slice |
| **CRITICAL** | Human Review            |
| **FATAL**    | Failed + audit          |

---

## 20. Graph Repair

### 20.1 Repair strategies

| Strategy              | When                            |
| --------------------- | ------------------------------- |
| **Rewire**            | Type mismatch fixable           |
| **Insert converter**  | Explicit Param · cast component |
| **Replace component** | PCM equivalent                  |
| **Reset parameter**   | Default safe value              |
| **Disable branch**    | Isolate failure                 |
| **Remove dead node**  | Unreachable error source        |
| **Plugin substitute** | Approved alternate — logged     |
| **Script rollback**   | Prior script version            |

### 20.2 Repair loop

**AUT03R16:** Max 5 repair attempts per error — AUT01R6 · AUT02R26 aligned.

**AUT03R17:** Every repair **must** log strategy + graph diff.

---

## 21. Auto Reconstruction

When repair insufficient — **reconstruct** subgraph from intent:

| Input                       | Output                                             |
| --------------------------- | -------------------------------------------------- |
| PSG semantic intent — DEV10 | Target subgraph spec                               |
| Failed node ids             | Rebuild scope                                      |
| DEV17 Generation Engine     | New GDM subgraph                                   |
| Validation                  | Equivalence check — outputs match within tolerance |

### Reconstruction pipeline

```mermaid
flowchart TD
    FAIL[Validation fail] --> REP{Repair sufficient?}
    REP -->|Yes| VAL[Re-validate]
    REP -->|No| PSG[Read PSG intent]
    PSG --> GEN[DEV17 generate subgraph]
    GEN --> MERGE[Merge into definition]
    MERGE --> VAL
    VAL -->|Pass| OK[Continue]
    VAL -->|Fail| HR[Human Review]
```

**AUT03R18:** Auto reconstruction **requires** PSG reference or sealed operation spec — no blind rebuild.

**AUT03R19:** Reconstruction **must** preserve external cluster interfaces.

---

## 22. Generative Design

| Capability          | Description                          |
| ------------------- | ------------------------------------ |
| **Parameter space** | Sliders · domains · steps            |
| **Goals**           | Min/max · multi-objective            |
| **Constraints**     | Filter branches                      |
| **Sampler**         | Grid · random · Sobol · evolutionary |
| **Recorder**        | Results table · geometry cache       |
| **Pareto front**    | Non-dominated set                    |

### Generative workflow

1. Validate base definition
2. Version checkpoint — §24
3. Configure design space
4. Execute batch — DEV12 parallel tiers
5. Analyze — DEV18
6. Select solution — Human Review for production

**AUT03R20:** Generative batch > 1000 iterations → Human Review before start.

---

## 23. Algorithm Selection

| Decision                    | Inputs                          |
| --------------------------- | ------------------------------- |
| **Component choice**        | PSG intent · PCM catalog · GHIE |
| **Tree strategy**           | Data structure analysis         |
| **Loop vs list processing** | Branch count · depth            |
| **Native vs script**        | Performance · maintainability   |
| **Hops vs local**           | Latency · IP · reuse            |
| **Bake strategy**           | AUT-RH timing — AUT02           |

Algorithm Selector **consulta** GHIE + PSG — **não decide** arquitectura — recomenda PCM chain.

**AUT03R21:** Algorithm change on client definition → checkpoint + Human Review.

---

## 24. History

| History type           | Content                 |
| ---------------------- | ----------------------- |
| **Graph edit history** | All GDM mutations       |
| **Execution history**  | Solution runs · timings |
| **Repair history**     | Strategies applied      |
| **Version history**    | Checkpoints — §25       |
| **Bake history**       | AUT-RH cross-ref        |

---

## 25. Rollback

| Level                          | Mechanism                            |
| ------------------------------ | ------------------------------------ |
| **R1 — Undo**                  | GH native undo via DEV16 transaction |
| **R2 — GDM snapshot**          | Version checkpoint restore           |
| **R3 — Subgraph revert**       | Replace subgraph from version        |
| **R4 — Full definition abort** | Restore initial `.gh` checkpoint     |

**AUT03R22:** Checkpoint **mandatory** before generative batch · auto reconstruction · mass delete.

**AUT03R23:** Rollback **preferred** over forward repair when client definition integrity at risk — AUT01R12 aligned.

---

## 26. Versioning

### 26.1 Version model

```yaml
definition_version:
  id: VER-{uuid}
  definition_id: GDM-{uuid}
  sequence: n
  parent_version: VER-{uuid} | null
  gdm_snapshot_ref: storage://...
  gh_file_hash: sha256
  label: "pre_generative_batch" | "client_baseline" | "deliverable"
  created_at: ISO8601
  created_by: AUT-GH | human
```

### 26.2 Version policies

| Event                | Version action   |
| -------------------- | ---------------- |
| Open client `.gh`    | VER-0 baseline   |
| Pre-generative       | VER-n checkpoint |
| Post-validation pass | VER-n seal       |
| Deliverable          | VER-final tag    |

**AUT03R24:** Version snapshots **immutable** after seal.

---

## 27. Audit

### 27.1 GAH Audit Package (extends AAP)

| Artefact                        | Content                 |
| ------------------------------- | ----------------------- |
| **Definition Summary**          | Nodes · wires · plugins |
| **Graph Mutation Timeline**     | All GDM edits           |
| **Execution Log**               | Solution runs           |
| **Validation Index**            | All validation reports  |
| **Repair/Reconstruction Index** | Strategies · outcomes   |
| **Generative Run Report**       | If applicable           |
| **Version Index**               | VER-* registry          |
| **Script Invocation Log**       | Python · C# hashes      |
| **Hops Access Log**             | URLs · results          |
| **Compliance**                  | AUT03R1–R30 attestation |

---

## 28. Mermaid — End-to-End AUT-GH Flow

```mermaid
flowchart TB
    subgraph Input
        GOAL[Execution Goal]
        PLAN[Published Plan]
        PSG[PSG Intent]
    end

    subgraph AUTGH["AUT-GH"]
        DEF[Open/Create Definition]
        BUILD[Component Factory + Wire]
        EXEC[Execute Solution]
        VAL[Validate]
        REP[Graph Repair]
        REC[Auto Reconstruct]
        BAKE[Bake via AUT-RH]
    end

    subgraph Output
        GHFILE[.gh Deliverable]
        AUD[GAH Audit Package]
    end

    GOAL --> DEF
    PLAN --> BUILD
    PSG --> BUILD
    BUILD --> EXEC --> VAL
    VAL -->|fail| REP
    REP -->|insufficient| REC
    REC --> EXEC
    REP --> EXEC
    VAL -->|pass| BAKE
    BAKE --> GHFILE
    VAL --> AUD
```

---

## 29. States (AUT-GH specialization)

| State                  | Description                    |
| ---------------------- | ------------------------------ |
| **Idle**               | No definition bound            |
| **DefinitionLoading**  | Parse `.gh` → GDM              |
| **GraphEditing**       | Factory · wire · parameter ops |
| **Executing**          | DEV12 solution running         |
| **Observing**          | DEV14 read outputs             |
| **Validating**         | Graph + solution validation    |
| **Repairing**          | Graph repair active            |
| **Reconstructing**     | DEV17 subgraph generation      |
| **GenerativeRunning**  | Batch exploration              |
| **Baking**             | AUT-RH handoff                 |
| **Versioning**         | Snapshot create/restore        |
| **Waiting**            | Hops · human · resource        |
| **HumanReview**        | Escalation                     |
| **Failed / Completed** | Terminal                       |

States **inherit** AUT01 AESM logging — AUT03R25.

---

## 30. Rules — AUT03R1–AUT03R30

| Rule         | Statement                                                                  |
| ------------ | -------------------------------------------------------------------------- |
| **AUT03R1**  | Toda mutação de grafo **must** produce GDM delta before DEV16 commit.      |
| **AUT03R2**  | Factory **forbidden** from creating unregistered PCM types.                |
| **AUT03R3**  | Tree structure change **must** log before/after path signature.            |
| **AUT03R4**  | Implicit flatten/graft **forbidden** — explicit policy only.               |
| **AUT03R5**  | Cluster without semantic name → validation warn · block export.            |
| **AUT03R6**  | Arbitrary script injection **forbidden** — registry only.                  |
| **AUT03R7**  | Script with I/O · network · Process → Human Review.                        |
| **AUT03R8**  | C# Component deployment **requires** PCM registration + signature.         |
| **AUT03R9**  | Custom C# Component without PCM registration **forbidden**.                |
| **AUT03R10** | Hops external URL **requires** network policy + first-use Human Review.    |
| **AUT03R11** | Loop without max iteration → block execution.                              |
| **AUT03R12** | Missing plugin → Failed or Human Review — no silent substitute.            |
| **AUT03R13** | Bake to Rhino **must** route through AUT-RH when combined session.         |
| **AUT03R14** | Dead node removal **requires** post-validation — client node policy.       |
| **AUT03R15** | Completed **forbidden** without validation pass — AUT01R8.                 |
| **AUT03R16** | Max 5 repair attempts per error — AUT01R6.                                 |
| **AUT03R17** | Every repair **must** log strategy + graph diff.                           |
| **AUT03R18** | Auto reconstruction **requires** PSG or sealed operation spec.             |
| **AUT03R19** | Reconstruction **must** preserve external cluster interfaces.              |
| **AUT03R20** | Generative batch > 1000 iterations → Human Review before start.            |
| **AUT03R21** | Algorithm change on client definition → checkpoint + Human Review.         |
| **AUT03R22** | Checkpoint mandatory before generative · reconstruction · mass delete.     |
| **AUT03R23** | Rollback preferred when client definition integrity at risk.               |
| **AUT03R24** | Version snapshots **immutable** after seal.                                |
| **AUT03R25** | State transitions inherit AUT01R5 · AUT01R17 logging.                      |
| **AUT03R26** | Direct Grasshopper SDK from AUT-GH kernel **forbidden** — DEV16 only.      |
| **AUT03R27** | PSG **read-only** for AUT-GH — no semantic mutation — DEV10R1.             |
| **AUT03R28** | Recovery **must** produce Recovery Report — AUT01R28 aligned.              |
| **AUT03R29** | Logging **cannot be disabled** during autonomous GH execution — AUT01R15.  |
| **AUT03R30** | AUT03 **fully compatible** with AUT01 — no contradiction with AUT01R1–R20. |

**Status:** Frozen — public Grasshopper Autonomous Agent contract changes require EDR + AUT03 amendment.

---

## 31. Compatibility with AUT-01

| AUT01 concept      | AUT03 implementation                      |
| ------------------ | ----------------------------------------- |
| **AEC cycle**      | AUT-GH implements parametric phases       |
| **AESM states**    | §29 specialization                        |
| **Autonomy tiers** | Inherited                                 |
| **Checkpoints**    | GDM + `.gh` snapshots — §25–§26           |
| **Rollback**       | R1–R4 — §25                               |
| **Auto-save**      | `.gh` incremental — definition controller |
| **Logs · Audit**   | GAH Audit Package — §27                   |
| **AUT01R1–R20**    | Extended by AUT03R1–R30                   |

**Declaration:** AUT03 **extends** AUT01 for Grasshopper. AUT-GH is agent type **AUT-GH** from AUT01 §3.3. Stricter parametric rules apply where specified.

**Cross-agent:** Combined Rhino+GH sessions coordinate via AUT02 §28.3 bake handoff — AUT03R13.

---

## 32. Integration Index

| Document                                                                                                               | Integration                          |
| ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------ |
| [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                                              | Parent — AUT01                       |
| [Rhino Autonomous Agent Architecture](RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md)                                          | Sibling · bake handoff — AUT02       |
| [Grasshopper Platform Architecture](../development/GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                               | Platform host — DEV08                |
| [Grasshopper Definition Model](../development/GRASSHOPPER_DEFINITION_MODEL.md)                                         | Canonical graph — DEV09              |
| [Parametric Semantic Graph Architecture](../development/PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)                     | Semantic intent — DEV10              |
| [Grasshopper Definition Lifecycle Architecture](../development/GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md)       | State machine — DEV11                |
| [Grasshopper Execution Model Architecture](../development/GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)                 | Solution — DEV12                     |
| [Parametric Component Model Architecture](../development/PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md)                   | Component types — DEV13              |
| [Grasshopper Observer Architecture](../development/GRASSHOPPER_OBSERVER_ARCHITECTURE.md)                               | Perception — DEV14                   |
| [Grasshopper Context Synchronization Architecture](../development/GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) | Context — DEV15                      |
| [Grasshopper Command Engine Architecture](../development/GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)                   | Mutations — DEV16                    |
| [Grasshopper Generation Engine Architecture](../development/GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md)             | Synthesis — DEV17                    |
| [Grasshopper Analysis Engine Architecture](../development/GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md)                 | Analysis — DEV18                     |
| [Grasshopper Debug Engine Architecture](../development/GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md)                       | Diagnosis — DEV19                    |
| [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md)                                            | Domain — GHIE                        |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                    | #126                                 |
| [OpenAI Cognitive Runtime Architecture](OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md)                                      | Cognitive inference upstream — AUT14 |
| [Software Orchestrator Architecture](SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md)                                            | SOR pipeline consumer — AUT15        |
| [Governance](../GOVERNANCE.md)                                                                                         | Documentation hierarchy #72          |

---

## 33. Epilogue

Grasshopper Autonomous Agent não é "arrastar componentes aleatoriamente". É **engenharia paramétrica disciplinada** — grafos legíveis, tipos correctos, loops limitados, scripts registados, versões preservadas, e reparação automática quando algo quebra.

O PE AI Studio, no Grasshopper, **pensa como parametricista** e **age como engenheiro** — com diff, checkpoint e auditoria em cada mutação.

> _"O Grasshopper Autonomous Agent cria, executa e corrige definições paramétricas com a disciplina de um parametricista sénior — nunca entregando um grafo que não compila, não valida ou não pode ser revertido."_

---

## Document History

| Version | Date       | Author                                    | Changes                                                             |
| ------- | ---------- | ----------------------------------------- | ------------------------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Systems Architect · Parametric Lead | Initial Grasshopper Autonomous Agent Architecture — AUT03-PEAI-2026 |

**Retention:** Permanent — Grasshopper autonomous agent governance record.
