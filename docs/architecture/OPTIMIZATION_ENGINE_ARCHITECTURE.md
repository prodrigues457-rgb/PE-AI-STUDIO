# Optimization Engine Architecture

## DEC-05 — Autoridade Máxima sobre Otimização Arquitectónica

| Field                       | Value                                                                                                                                                                                                                                                                                                               |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**             | DEC05-PEAI-2026                                                                                                                                                                                                                                                                                                     |
| **Version**                 | 1.0                                                                                                                                                                                                                                                                                                                 |
| **Status**                  | **Active — Maximum Architectural Optimization Authority**                                                                                                                                                                                                                                                           |
| **Owner**                   | Chief Cognitive Architect · Parametric Lead                                                                                                                                                                                                                                                                         |
| **Co-owners**               | Chief Design Intelligence Officer · Platform Engineering Lead                                                                                                                                                                                                                                                       |
| **Issued under**            | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #142                                                                                                                                                                                                                                          |
| **Parent authority**        | [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md) DEC01                                                                                                                                                                                                                                   |
| **Sibling alignment**       | [Architectural Decision Engine Architecture](ARCHITECTURAL_DECISION_ENGINE_ARCHITECTURE.md) DEC02 · [Multi-Criteria Evaluation Engine Architecture](MULTI_CRITERIA_EVALUATION_ENGINE_ARCHITECTURE.md) DEC03 · [Architectural Constraint Engine Architecture](ARCHITECTURAL_CONSTRAINT_ENGINE_ARCHITECTURE.md) DEC04 |
| **Computational alignment** | [Computational Design Intelligence Architecture](COMPUTATIONAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) DES02 · [Grasshopper Autonomous Agent Architecture](GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md) AUT03                                                                                                         |
| **Last Reviewed**           | 2026-07-23                                                                                                                                                                                                                                                                                                          |
| **Horizon**                 | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                                                                                                                                                                             |
| **Nature**                  | **Optimization engine** — search · fitness · Pareto — never commits · AUT executes solvers                                                                                                                                                                                                                          |

**Autoridade:** Formaliza **toda a otimização arquitectónica** — algoritmos, goals, fitness, fronts.

DEC05 **define e supervisiona** optimização — **AUT-GH · DES02** executam solvers (Galapagos, Wallacei, etc.).

---

## Distinção inviolável

| Documento                                                                                           | Escopo                                                |
| --------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| **DEC05 (este doc)**                                                                                | Optimization policy · goals · fitness · orchestration |
| [Computational Design Intelligence Architecture](COMPUTATIONAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) | GH graphs · pipelines — DES02                         |
| [Optimization execution]                                                                            | Galapagos · Wallacei via AUT03 — **not DEC05**        |

---

## Princípio Arquitetural Oficial

> _"Optimizar não é adivinhar a forma perfeita. É explorar sistematicamente o espaço de soluções dentro de constraints explícitos."_

---

## 1. Algorithm Catalog (`OPT_ALG_*`)

| ID          | Algorithm           | Platform     | Use                          |
| ----------- | ------------------- | ------------ | ---------------------------- |
| **OPT-GAL** | Galapagos           | Grasshopper  | Single/multi objective GA    |
| **OPT-WAL** | Wallacei X          | Grasshopper  | MOEA · analytics             |
| **OPT-NSG** | NSGA-II             | Compute / GH | Pareto multi-objective       |
| **OPT-GA**  | Genetic Algorithm   | Generic      | Discrete · continuous params |
| **OPT-EVO** | Evolutionary Design | DES02        | Generative exploration       |
| **OPT-PSO** | Particle Swarm      | Compute      | Continuous landscapes        |
| **OPT-GRD** | Gradient            | Analytic     | Differentiable objectives    |
| **OPT-HC**  | Hill Climbing       | Local        | Fine-tune near optimum       |

**DEC05R1:** Algorithm selection **must** match objective type · dimensionality.

**DEC05R2:** P0 constraints **must** filter candidates — DEC04 integration.

---

## 2. Optimization Goals · Fitness · Pareto Front

| Construct        | Schema                                 |
| ---------------- | -------------------------------------- |
| Goal set         | `OPT_GOAL_*` minimize/maximize/target  |
| Fitness function | `OPT_FIT_*` composite · per-objective  |
| Pareto front     | `OPT_PARETO_*` non-dominated solutions |
| Generation log   | `OPT_GEN_*` iteration history          |

```
Goals: G1 minimize cost · G2 maximize daylight · G3 minimize cut-fill
Fitness = w1·f1 + w2·f2 + w3·f3  (single-objective collapse)
OR
Pareto front across (f1, f2, f3)  (multi-objective)
```

**DEC05R3:** Multi-objective default → **Pareto front** publish.

**DEC05R4:** Fitness **must** cite measurable metrics · INT · DES sources.

---

## 3. Generative Optimization Pipeline

```
Define search space (DES02 parameters)
    ↓ Apply DEC04 hard filter
    ↓ Select OPT_ALG_*
    ↓ Run solver (AUT03 · Rhino.Compute)
    ↓ Collect candidates
    ↓ Evaluate fitness · Pareto
    ↓ Re-score via DEC03
    ↓ Handoff DEC02 selection
```

**DEC05R5:** Max generations **declare** · default cap 500 GA · 100 PSO.

**DEC05R6:** Solver run **never** auto-commits — DEC02 selects.

---

## 4. Mermaid

```mermaid
flowchart TB
    subgraph Policy["DEC-05 Policy"]
        GOAL[Optimization Goals]
        FIT[Fitness Functions]
        ALG[Algorithm Select]
    end
    subgraph Execute["Execution DES02 AUT03"]
        GH[Grasshopper Graph]
        GAL[Galapagos]
        WAL[Wallacei]
        NSG[NSGA-II]
    end
    subgraph Evaluate["Evaluation"]
        DEC4[DEC04 Filter]
        DEC3[DEC03 Re-score]
        DEC2[DEC02 Select]
    end
    GOAL --> ALG
    ALG --> GH
    GH --> GAL & WAL & NSG
    GAL & WAL & NSG --> DEC4
    DEC4 --> FIT
    FIT --> DEC3
    DEC3 --> DEC2
```

---

## 5. Rules — DEC05R1–DEC05R50

| Rule         | Statement                                      |
| ------------ | ---------------------------------------------- |
| **DEC05R1**  | Algorithm **match** objective type.            |
| **DEC05R2**  | P0 filter **before** fitness.                  |
| **DEC05R3**  | Multi-objective → **Pareto** publish.          |
| **DEC05R4**  | Fitness **cite** metrics source.               |
| **DEC05R5**  | Generation cap **declare**.                    |
| **DEC05R6**  | Solver **never** auto-commit.                  |
| **DEC05R7**  | DEC05 **policy only** — AUT executes.          |
| **DEC05R8**  | Galapagos **single GH definition** ref.        |
| **DEC05R9**  | Wallacei **MOEA** when ≥2 goals.               |
| **DEC05R10** | NSGA-II **default** multi-objective headless.  |
| **DEC05R11** | Gradient **only** differentiable objectives.   |
| **DEC05R12** | Hill climbing **local** post-GA optional.      |
| **DEC05R13** | PSO **continuous** params only.                |
| **DEC05R14** | Evolutionary **exploration** not final commit. |
| **DEC05R15** | Search space **bounds** mandatory.             |
| **DEC05R16** | Random seed **log** reproducibility.           |
| **DEC05R17** | Timeout **declare** per run.                   |
| **DEC05R18** | Cost budget **AUT14** when LLM in loop.        |
| **DEC05R19** | Optimized set **max 50** candidates to DEC03.  |
| **DEC05R20** | Duplicate geometry **dedupe**.                 |
| **DEC05R21** | Invalid geometry **discard** pre-fitness.      |
| **DEC05R22** | OPT artifact **versioned**.                    |
| **DEC05R23** | Pareto **hypervolume** optional metric.        |
| **DEC05R24** | Sensitivity **link** DEC03 post-opt.           |
| **DEC05R25** | Site opt **DES03** goals integrate.            |
| **DEC05R26** | Solar opt **INT03** fitness terms.             |
| **DEC05R27** | Climate opt **INT04** fitness terms.           |
| **DEC05R28** | Structural opt **conceptual** not cert.        |
| **DEC05R29** | Promotional **fast** GA profile allowed.       |
| **DEC05R30** | Event pavilion **time-box** generations.       |
| **DEC05R31** | DEC05 **subordinate** DEC01 · DEC02.           |
| **DEC05R32** | DEC05 **compatible** DES02 · AUT03.            |
| **DEC05R33** | DEC05 **compatible** DEC04 · DEC06.            |
| **DEC05R34** | Human stop **anytime** — preserve best-so-far. |
| **DEC05R35** | Early stop **convergence** rule declare.       |
| **DEC05R36** | Parallel runs **isolated** seeds.              |
| **DEC05R37** | Rhino.Compute **queue** via AUT05.             |
| **DEC05R38** | Hops **headless** when batch.                  |
| **DEC05R39** | LLM **never** sets fitness without metric.     |
| **DEC05R40** | Export OPT_* **JSON** stable.                  |
| **DEC05R41** | Audit trail **permanent**.                     |
| **DEC05R42** | Checklist algorithms **100%** registered.      |
| **DEC05R43** | DEC05 **does not alter** DEV30R12.             |
| **DEC05R44** | Generative **exploration** flag in artifact.   |
| **DEC05R45** | Overfitting **single metric** warn Human.      |
| **DEC05R46** | Multi-phase opt **declare** phase scope.       |
| **DEC05R47** | Budget fitness **DEC01 DT-07**.                |
| **DEC05R48** | Deterministic **same seed + inputs**.          |
| **DEC05R49** | Failed run **log** reason.                     |
| **DEC05R50** | Retention permanent — optimization audit.      |

---

## Integration Index

| Document                                                                                            | Integration         |
| --------------------------------------------------------------------------------------------------- | ------------------- |
| [Computational Design Intelligence Architecture](COMPUTATIONAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) | Graphs — DES02      |
| [Grasshopper Autonomous Agent Architecture](GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md)           | Solver exec — AUT03 |
| [Architectural Decision Engine Architecture](ARCHITECTURAL_DECISION_ENGINE_ARCHITECTURE.md)         | Selection — DEC02   |
| [Governance](../GOVERNANCE.md)                                                                      | #88                 |

---

## Document History

| Version | Date       | Author                    | Changes                   |
| ------- | ---------- | ------------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Cognitive Architect | Initial — DEC05-PEAI-2026 |
