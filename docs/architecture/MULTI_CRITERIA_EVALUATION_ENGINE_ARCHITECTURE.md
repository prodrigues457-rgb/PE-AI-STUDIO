# Multi-Criteria Evaluation Engine Architecture

## DEC-03 — Autoridade Máxima sobre Avaliação Multicritério

| Field                        | Value                                                                                                 |
| ---------------------------- | ----------------------------------------------------------------------------------------------------- |
| **Document ID**              | DEC03-PEAI-2026                                                                                       |
| **Version**                  | 1.0                                                                                                   |
| **Status**                   | **Active — Maximum Multi-Criteria Evaluation Authority**                                              |
| **Owner**                    | Chief Cognitive Architect · Decision Science Lead                                                     |
| **Co-owners**                | Chief AI Architect · Domain Intelligence Lead                                                         |
| **Issued under**             | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #131                            |
| **Parent authority**         | [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md) DEC01                     |
| **Consumer alignment**       | [Architectural Decision Engine Architecture](ARCHITECTURAL_DECISION_ENGINE_ARCHITECTURE.md) DEC02     |
| **Constraint alignment**     | [Architectural Constraint Engine Architecture](ARCHITECTURAL_CONSTRAINT_ENGINE_ARCHITECTURE.md) DEC04 |
| **Explainability alignment** | [Explainability Engine Architecture](EXPLAINABILITY_ENGINE_ARCHITECTURE.md) DEC06                     |
| **Last Reviewed**            | 2026-07-23                                                                                            |
| **Horizon**                  | Permanent — evolves via EDR + ADR + versioned amendment                                               |
| **Nature**                   | **Multi-criteria evaluation engine** — compare alternatives — never select · never execute            |

**Autoridade:** Ensina o sistema a **comparar alternativas** com rigor quantitativo e qualitativo.

DEC03 **rankeia e pontua** — DEC02 **selecciona** · DEC06 **explica**.

---

## Distinção inviolável

| Documento                                                                                       | Escopo                                       |
| ----------------------------------------------------------------------------------------------- | -------------------------------------------- |
| **DEC03 (este doc)**                                                                            | Comparação · scoring · ranking · sensitivity |
| [Architectural Decision Engine Architecture](ARCHITECTURAL_DECISION_ENGINE_ARCHITECTURE.md)     | Selecção arquitectónica · commitment — DEC02 |
| [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md)                     | Policy · DT-* · umbrella — DEC01             |
| [Architectural Constraint Engine Architecture](ARCHITECTURAL_CONSTRAINT_ENGINE_ARCHITECTURE.md) | Hard/soft feasibility — DEC04                |

---

## Princípio Arquitetural Oficial

> _"Comparar alternativas exige método — não intuição. Todo ranking deve ser reproduzível, sensível e auditável."_

---

## 1. Methods Catalog (`MCE_METHOD_*`)

| ID          | Method                     | Use case                                 |
| ----------- | -------------------------- | ---------------------------------------- |
| **MCE-AHP** | Analytic Hierarchy Process | Hierarchical criteria · pairwise weights |
| **MCE-WSM** | Weighted Sum Model         | Default composite score                  |
| **MCE-WPM** | Weighted Product Model     | Penalize low scores strongly             |
| **MCE-DM**  | Decision Matrix            | Tabular criteria × alternatives          |
| **MCE-PAR** | Pareto Analysis            | Non-dominated set                        |
| **MCE-DOM** | Dominance Check            | Strict · weak dominance                  |
| **MCE-UTL** | Utility Functions          | Non-linear preference curves             |
| **MCE-SEN** | Sensitivity Analysis       | Weight perturbation · rank stability     |

**DEC03R1:** Default method **MCE-WSM** unless DEC01 policy specifies other.

**DEC03R2:** ≥3 criteria with hierarchy → **MCE-AHP** recommended.

---

## 2. Decision Matrix · Scoring

```
                Alt A    Alt B    Alt C
Criterion C1     0.82     0.65     0.91
Criterion C2     0.70     0.88     0.55
...
Weight W         0.35     0.25     0.40
Composite        0.76     0.79     0.74
Rank             2        1        3
```

Schema: `MCE_MATRIX_*` · `MCE_SCORE_*` · `MCE_RANK_*`

**DEC03R3:** Matrix **must** include evidence ref per cell score.

**DEC03R4:** Missing score → **block** rank publish.

---

## 3. Constraints in Evaluation

| Type           | Treatment in MCE                     |
| -------------- | ------------------------------------ |
| **Hard**       | Pre-filter via DEC04 — not in matrix |
| **Soft**       | Penalty function · utility reduction |
| **Confidence** | `MCE_CONF_*` per cell · propagated   |

**DEC03R5:** Hard constraint violation → alternative **excluded** before matrix.

**DEC03R6:** Soft penalty **must** declare formula.

---

## 4. Pareto · Dominance · Trade-offs

| Analysis     | Output                             |
| ------------ | ---------------------------------- |
| Pareto front | `MCE_PARETO_*` non-dominated set   |
| Dominance    | Pairwise dominance graph           |
| Trade-off    | `MCE_TRADE_*` sacrifice/gain pairs |

**DEC03R7:** Pareto set size > 1 → flag DEC02 for Human Review.

**DEC03R8:** Trade-off pairs **mandatory** when objectives conflict.

---

## 5. Objective Functions · Risk · Utility

| Construct           | Schema        | Notes                             |
| ------------------- | ------------- | --------------------------------- |
| Objective function  | `MCE_OBJ_F_*` | Minimize cost · maximize daylight |
| Utility function    | `MCE_UTL_*`   | S-curve · threshold               |
| Risk score          | `MCE_RISK_*`  | Per alternative · criterion       |
| Decision confidence | `MCE_DCONF_*` | Aggregate 0–1                     |

**DEC03R9:** Risk > 0.6 on DT-04 criterion → flag DEC01 Human Review.

**DEC03R10:** Decision confidence **must** publish with every rank.

---

## 6. Sensitivity Analysis

```
For each weight w_i ± δ (default δ=0.10):
  Recompute rank
  Record rank changes
  Stability index = unchanged ranks / total perturbations
```

**DEC03R11:** Stability index < 0.70 → Human Review mandatory.

**DEC03R12:** Sensitivity report **retained** with MCE artifact.

---

## 7. Mermaid

```mermaid
flowchart TB
    subgraph Input["Input"]
        ALT[Alternatives]
        CR[Criteria + Weights]
        DEC4[DEC04 Feasibility]
    end
    subgraph DEC03["DEC-03 MCE Engine"]
        FIL[Hard Filter]
        MAT[Decision Matrix]
        WSM[Weighted Score]
        PAR[Pareto]
        SEN[Sensitivity]
    end
    subgraph Out["Output"]
        RANK[Rank + Scores]
        CONF[Decision Confidence]
        DEC2[DEC02 Selection]
        DEC6[DEC06 Explain]
    end
    ALT & CR --> FIL
    DEC4 --> FIL
    FIL --> MAT
    MAT --> WSM
    WSM --> PAR
    WSM --> SEN
    PAR & SEN --> RANK
    RANK --> CONF
    RANK --> DEC2
    RANK --> DEC6
```

---

## 8. Rules — DEC03R1–DEC03R50

| Rule         | Statement                                             |
| ------------ | ----------------------------------------------------- |
| **DEC03R1**  | Default **MCE-WSM**.                                  |
| **DEC03R2**  | Hierarchical criteria → **MCE-AHP** recommended.      |
| **DEC03R3**  | Matrix cells **must** cite evidence.                  |
| **DEC03R4**  | Missing score → **block** rank.                       |
| **DEC03R5**  | Hard violation → **exclude** pre-matrix.              |
| **DEC03R6**  | Soft penalty **declare** formula.                     |
| **DEC03R7**  | Pareto > 1 → Human Review flag.                       |
| **DEC03R8**  | Conflicting objectives → trade-off pairs.             |
| **DEC03R9**  | DT-04 risk > 0.6 → Human Review flag.                 |
| **DEC03R10** | Decision confidence **mandatory**.                    |
| **DEC03R11** | Stability < 0.70 → Human Review.                      |
| **DEC03R12** | Sensitivity report **retained**.                      |
| **DEC03R13** | DEC03 **never** commits selection.                    |
| **DEC03R14** | DEC03 **subordinate** DEC01 · DEC02.                  |
| **DEC03R15** | Weights from DEC02 · DEC01 — not invented.            |
| **DEC03R16** | Normalization method **declare** (linear · vector).   |
| **DEC03R17** | Min-max scale **default** 0–1.                        |
| **DEC03R18** | Qualitative criteria **map** to rubric.               |
| **DEC03R19** | LLM scores **provisional** — evidence required.       |
| **DEC03R20** | Deterministic **same inputs**.                        |
| **DEC03R21** | Matrix **max 20** alternatives · **max 15** criteria. |
| **DEC03R22** | Tie break **document** rule.                          |
| **DEC03R23** | Dominance **transitive** check.                       |
| **DEC03R24** | Pareto **3D+** use hypervolume proxy.                 |
| **DEC03R25** | Utility curves **versioned**.                         |
| **DEC03R26** | Risk **aggregate** weighted.                          |
| **DEC03R27** | Confidence **propagate** min cell conf.               |
| **DEC03R28** | MCE artifact **immutable** post-publish.              |
| **DEC03R29** | Re-run = new artifact · link prior.                   |
| **DEC03R30** | DEC03 **compatible** DOC · INT · DES · KRN.           |
| **DEC03R31** | DEC03 **compatible** DEC04 · DEC06.                   |
| **DEC03R32** | Budget objective **DEC01 DT-07**.                     |
| **DEC03R33** | Schedule objective **DEC01 DT-08**.                   |
| **DEC03R34** | Solar · climate scores **INT03/04** sourced.          |
| **DEC03R35** | Regulatory scores **INT05** sourced.                  |
| **DEC03R36** | Site scores **DES03** sourced.                        |
| **DEC03R37** | Promotional **may** reduce criteria count — logged.   |
| **DEC03R38** | Event pavilion **time** criterion mandatory.          |
| **DEC03R39** | Sensitivity δ **configurable** 0.05–0.20.             |
| **DEC03R40** | AHP consistency ratio **< 0.15**.                     |
| **DEC03R41** | AHP fail → revise weights · Human Review.             |
| **DEC03R42** | WPM **only** when explicit policy.                    |
| **DEC03R43** | Export MCE **JSON** schema stable.                    |
| **DEC03R44** | Human override rank → log · DEC06.                    |
| **DEC03R45** | DEC03 **does not alter** DEV30R12.                    |
| **DEC03R46** | Monte Carlo sensitivity **optional** L4+.             |
| **DEC03R47** | Checklist methods **100%** registered.                |
| **DEC03R48** | Audit trail **permanent**.                            |
| **DEC03R49** | MCE **no execution** side effects.                    |
| **DEC03R50** | Retention permanent — MCE audit.                      |

---

## Integration Index

| Document                                                                                        | Integration               |
| ----------------------------------------------------------------------------------------------- | ------------------------- |
| [Architectural Decision Engine Architecture](ARCHITECTURAL_DECISION_ENGINE_ARCHITECTURE.md)     | Consumer — DEC02          |
| [Architectural Constraint Engine Architecture](ARCHITECTURAL_CONSTRAINT_ENGINE_ARCHITECTURE.md) | Feasibility — DEC04       |
| [Explainability Engine Architecture](EXPLAINABILITY_ENGINE_ARCHITECTURE.md)                     | Score explanation — DEC06 |
| [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md)                     | Parent — DEC01            |
| [Governance](../GOVERNANCE.md)                                                                  | #77                       |

---

## Document History

| Version | Date       | Author                    | Changes                   |
| ------- | ---------- | ------------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Cognitive Architect | Initial — DEC03-PEAI-2026 |
