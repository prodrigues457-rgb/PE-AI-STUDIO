# Computational Design Intelligence Architecture

## DES-02 — Autoridade Máxima sobre Design Computacional e Paramétrico

| Field                     | Value                                                                                                                                                                                 |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**           | DES02-PEAI-2026                                                                                                                                                                       |
| **Version**               | 1.0                                                                                                                                                                                   |
| **Status**                | **Active — Maximum Computational Design Authority**                                                                                                                                   |
| **Owner**                 | Chief Design Intelligence Officer · Parametric Lead                                                                                                                                   |
| **Co-owners**             | Platform Engineering Lead · Chief Systems Architect                                                                                                                                   |
| **Issued under**          | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #138                                                                                                            |
| **Implements**            | **POST-IT 04** · **POST-IT 11** — Computational Design Domain                                                                                                                         |
| **Parent authority**      | [Architectural Design Intelligence Architecture](ARCHITECTURAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) DES01                                                                             |
| **Platform alignment**    | [Grasshopper Autonomous Agent Architecture](GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md) AUT03 · [Rhino Autonomous Agent Architecture](RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md) AUT02 |
| **Development alignment** | [Grasshopper Platform Architecture](../development/GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV08 · DEV09–DEV19                                                                          |
| **Last Reviewed**         | 2026-07-23                                                                                                                                                                            |
| **Horizon**               | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                                               |
| **Nature**                | **Computational design intelligence** — graphs · solvers · algorithms — not plugin code                                                                                               |

**Autoridade:** Este documento formaliza **toda a inteligência de Design Computacional** do PE AI Studio — Grasshopper · modelagem paramétrica · algorítmica · optimização · geometria procedural.

**INT define conhecimento. DES-01 define processo. DES-02 define computação projetual. AUT-GH executa.**

---

## Distinção inviolável

| Documento                                                                                           | Escopo                                  |
| --------------------------------------------------------------------------------------------------- | --------------------------------------- |
| **DES-02 (este doc)**                                                                               | Computational design · graphs · solvers |
| [Architectural Design Intelligence Architecture](ARCHITECTURAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) | Processo geral — DES01                  |
| [Grasshopper Autonomous Agent Architecture](GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md)           | Execução GH — AUT03                     |
| [Parametric Semantic Graph Architecture](../development/PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)  | PSG schema — DEV10                      |

---

## Princípio Arquitetural Oficial

> _"Design computacional não é script. É arquitectura de grafos — dependências, constraints, solvers, validação — formalizada e reproduzível."_

---

## 1. POST-IT 04 · 11 — Coverage Domains

| Domain                   | CD ref     | Key topics                                                                             |
| ------------------------ | ---------- | -------------------------------------------------------------------------------------- |
| **Grasshopper**          | `CD_GH`    | graphs · components · execution                                                        |
| **Parametric Design**    | `CD_PARAM` | parameters · dependencies                                                              |
| **Algorithmic Modeling** | `CD_ALG`   | rules · procedures                                                                     |
| **Graph Computing**      | `CD_GRAPH` | nodes · edges · DAG                                                                    |
| **Rule-based Design**    | `CD_RULE`  | constraints · logic                                                                    |
| **Constraint Solving**   | `CD_SOLVE` | Kangaroo · goals                                                                       |
| **Optimization**         | `CD_OPT`   | Galapagos · Wallacei                                                                   |
| **Evolutionary Design**  | `CD_EVO`   | fitness · generations                                                                  |
| **Generative Design**    | `CD_GEN`   | explore · rank                                                                         |
| **Shape Grammar**        | `CD_GRAM`  | rules · transforms                                                                     |
| **Procedural Geometry**  | `CD_PROC`  | pipelines                                                                              |
| **Geometry Types**       | `CD_GEO`   | NURBS · SubD · Mesh · Implicit                                                         |
| **Topology**             | `CD_TOPO`  | Weaverbird · operations                                                                |
| **Graph Theory**         | `CD_GT`    | trees · networks                                                                       |
| **Data Structures**      | `CD_TREE`  | data trees · recursion                                                                 |
| **Solver Pipelines**     | `CD_PIPE`  | multi-solver                                                                           |
| **Component Graphs**     | `CD_COMP`  | clusters · custom                                                                      |
| **Runtime**              | `CD_RT`    | Python · C# · RhinoCommon · Compute · Hops                                             |
| **Plugins**              | `CD_PLUG`  | LunchBox · Pufferfish · Human · Elefront · Karamba · Ladybug · Honeybee · Rhino.Inside |

**DES02R2:** All CD domains **must** register in CD catalog.

---

## 2. Architecture (`CD_ARCH_*`)

```
ComputationalDesignStack
├── Graph Layer           # component graph · PSG alignment
├── Parameter Layer       # sliders · domains · dependencies
├── Rule Layer            # shape grammar · constraints
├── Solver Layer          # Kangaroo · Galapagos · Wallacei
├── Geometry Layer        # NURBS · Mesh · SubD · implicit
├── Analysis Layer        # Karamba · Ladybug · Honeybee
├── Optimization Layer    # single · multi-objective
├── Runtime Layer         # GH · Python · C# · Compute · Hops
└── Validation Layer      # graph check · bake verify
```

**DES02R3:** Component graph **must** be DAG — cycles require solver declaration.

**DES02R4:** Data tree structure **must** be explicit in graph metadata.

---

## 3. Fluxos · Pipelines · Algoritmos

### 3.1 Standard pipelines

| Pipeline               | Flow                                           |
| ---------------------- | ---------------------------------------------- |
| **P1 Parametric**      | Params → Rules → Geometry → Validate → Bake    |
| **P2 Generative**      | Seed → Generate → Evaluate → Optimize → Select |
| **P3 Structural hint** | Geometry → Karamba → Feedback → Refine         |
| **P4 Environmental**   | Geometry → Ladybug/Honeybee → Criteria → DEC   |
| **P5 Evolutionary**    | Population → Fitness → Breed → Converge        |

### 3.2 Dependency rules

| Rule             | Statement                  |
| ---------------- | -------------------------- |
| Parameter change | Propagates downstream only |
| Solver iteration | Isolated subgraph          |
| Bake             | Terminal — AUT03 owns      |

**DES02R5:** Optimization **must** declare fitness functions · bounds.

**DES02R6:** Generative explore **must** log rejected candidates.

---

## 4. Boas Práticas · Validação

| Practice                     | ID        |
| ---------------------------- | --------- |
| Name components semantically | CD-BP-001 |
| Cluster reusable logic       | CD-BP-002 |
| Avoid unbounded recursion    | CD-BP-003 |
| Version graph on DEC change  | CD-BP-004 |
| Validate before bake         | CD-BP-005 |

```
Graph → Syntax check → Cycle check → Param bounds → Solver convergence → Bake gate
```

**DES02R7:** Failed graph validation **blocks** AUT-GH execute.

**DES02R8:** Python/C# scripts **sandbox** per DEV24/IMP10.

---

## 5. Mermaid

### 5.1 Computational stack

```mermaid
flowchart TB
    subgraph DES02["DES-02"]
        G[Component Graph]
        P[Parameters · Trees]
        R[Rules · Constraints]
        S[Solvers]
    end
    subgraph Runtime["Runtime"]
        GH[Grasshopper]
        PY[Python · C#]
        COMP[Rhino.Compute · Hops]
    end
    subgraph Plugins["Analysis · Opt"]
        K[Kangaroo · Galapagos · Wallacei]
        E[Ladybug · Honeybee · Karamba]
    end
    subgraph AUT["Execution"]
        AUT3[AUT-GH]
        AUT2[AUT-RH]
    end
    G --> P --> R --> S
    S --> GH
    GH --> Plugins
    GH --> AUT3
    AUT3 --> AUT2
```

### 5.2 Generative loop

```mermaid
flowchart LR
    GEN[Generate] --> EVAL[Evaluate Fitness]
    EVAL --> SEL{Converged?}
    SEL -->|No| BREED[Breed · Mutate]
    BREED --> GEN
    SEL -->|Yes| DEC[DEC01 Select]
    DEC --> BAKE[Bake via AUT-GH]
```

---

## 6. Rules — DES02R1–DES02R50

| Rule         | Statement                                                 |
| ------------ | --------------------------------------------------------- |
| **DES02R1**  | Ad-hoc GH graphs **forbidden** — CD catalog + validation. |
| **DES02R2**  | POST-IT 04·11 domains **must** register.                  |
| **DES02R3**  | Graph **must** be DAG or declare solver cycle.            |
| **DES02R4**  | Data tree structure **explicit**.                         |
| **DES02R5**  | Optimization **must** declare fitness · bounds.           |
| **DES02R6**  | Generative **must** log rejected candidates.              |
| **DES02R7**  | Validation fail **blocks** AUT-GH.                        |
| **DES02R8**  | Scripts **sandbox** per IMP10.                            |
| **DES02R9**  | DES02 **subordinate** DES01 process gates.                |
| **DES02R10** | PSG alignment **mandatory** — DEV10.                      |
| **DES02R11** | NURBS **primary** for precision surfaces.                 |
| **DES02R12** | Mesh **declare** tolerance · resolution.                  |
| **DES02R13** | SubD **declare** continuity target.                       |
| **DES02R14** | Implicit **declare** field resolution.                    |
| **DES02R15** | Kangaroo **goals** documented per simulation.             |
| **DES02R16** | Galapagos/Wallacei **seed** logged.                       |
| **DES02R17** | Karamba **advisory** — not structural sign-off.           |
| **DES02R18** | Ladybug/Honeybee **cite** climate source — INT04.         |
| **DES02R19** | Rhino.Inside **declare** host app boundary.               |
| **DES02R20** | Hops/Compute **declare** remote dependency.               |
| **DES02R21** | Custom components **versioned**.                          |
| **DES02R22** | Clusters **must** have single responsibility.             |
| **DES02R23** | Recursion depth **bounded** — CD-BP-003.                  |
| **DES02R24** | Parametric deps **no** hidden globals.                    |
| **DES02R25** | Shape grammar **rules** numbered · traceable.             |
| **DES02R26** | Evolutionary **population size** declared.                |
| **DES02R27** | Multi-objective **Pareto** log mandatory.                 |
| **DES02R28** | Graph amend after DEC **new version**.                    |
| **DES02R29** | LLM **never** executes GH — proposes graph to DES02.      |
| **DES02R30** | AUT03 **consumes** validated graph only.                  |
| **DES02R31** | Bake **Human Review** when DEC DT-05 geometric L4+.       |
| **DES02R32** | Plugin dependency **declared** in manifest.               |
| **DES02R33** | Topological ops **preserve** manifold where required.     |
| **DES02R34** | Graph theory metrics **optional** debug only.             |
| **DES02R35** | CD Knowledge Package **versioned**.                       |
| **DES02R36** | Validation reports **retained**.                          |
| **DES02R37** | DES02 **compatible** DES01 · DES03 · DES06.               |
| **DES02R38** | DES02 **compatible** AUT02 · AUT03 · DEV08–19.            |
| **DES02R39** | DES02 **compatible** DEC01 · DEC03 · AIL.                 |
| **DES02R40** | DES02 **compatible** INT01 — not replace.                 |
| **DES02R41** | Failed solver **max 3 retries**.                          |
| **DES02R42** | Timeout on Compute/Hops **mandatory**.                    |
| **DES02R43** | Procedural geometry **trace** to parameters.              |
| **DES02R44** | Constraint conflict → DEC or Human Review.                |
| **DES02R45** | DES02 **does not alter** public contracts — DEV30R12.     |
| **DES02R46** | Human architect **owns** final parametric design.         |
| **DES02R47** | Deterministic replay **same seed** — goal.                |
| **DES02R48** | CD graph **export** with AIL operation ref.               |
| **DES02R49** | POST-IT 04·11 checklist **100%**.                         |
| **DES02R50** | Retention permanent — graph audit.                        |

---

## Integration Index

| Document                                                                                            | Integration            |
| --------------------------------------------------------------------------------------------------- | ---------------------- |
| [Architectural Design Intelligence Architecture](ARCHITECTURAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) | Parent process — DES01 |
| [Grasshopper Autonomous Agent Architecture](GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md)           | AUT-GH                 |
| [Parametric Semantic Graph Architecture](../development/PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)  | DEV10                  |
| [Governance](../GOVERNANCE.md)                                                                      | #84                    |

---

## Document History

| Version | Date       | Author                            | Changes                                     |
| ------- | ---------- | --------------------------------- | ------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Design Intelligence Officer | Initial — DES02-PEAI-2026 · POST-IT 04 · 11 |
