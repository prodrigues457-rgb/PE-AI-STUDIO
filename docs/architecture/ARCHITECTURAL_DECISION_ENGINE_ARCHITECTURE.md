# Architectural Decision Engine Architecture

## DEC-02 — Autoridade Máxima sobre Selecção de Soluções Arquitectónicas

| Field                        | Value                                                                                                                                                           |
| ---------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**              | DEC02-PEAI-2026                                                                                                                                                 |
| **Version**                  | 1.0                                                                                                                                                             |
| **Status**                   | **Active — Maximum Architectural Decision Engine Authority**                                                                                                    |
| **Owner**                    | Chief Cognitive Architect · Chief Architecture Intelligence Officer                                                                                             |
| **Co-owners**                | Chief Design Intelligence Officer · Domain Intelligence Lead                                                                                                    |
| **Issued under**             | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #130                                                                                      |
| **Implements**               | **POST-IT 03** · **POST-IT 05** · **POST-IT 12** — Architectural Decision Domain                                                                                |
| **Parent authority**         | [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md) DEC01 · [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                         |
| **Evaluation alignment**     | [Multi-Criteria Evaluation Engine Architecture](MULTI_CRITERIA_EVALUATION_ENGINE_ARCHITECTURE.md) DEC03                                                         |
| **Constraint alignment**     | [Architectural Constraint Engine Architecture](ARCHITECTURAL_CONSTRAINT_ENGINE_ARCHITECTURE.md) DEC04                                                           |
| **Optimization alignment**   | [Optimization Engine Architecture](OPTIMIZATION_ENGINE_ARCHITECTURE.md) DEC05                                                                                   |
| **Explainability alignment** | [Explainability Engine Architecture](EXPLAINABILITY_ENGINE_ARCHITECTURE.md) DEC06                                                                               |
| **Design alignment**         | [Architectural Design Intelligence Architecture](ARCHITECTURAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) DES01                                                       |
| **Knowledge alignment**      | [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md) INT01 · [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md) KRN |
| **Last Reviewed**            | 2026-07-23                                                                                                                                                      |
| **Horizon**                  | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                         |
| **Nature**                   | **Architectural decision engine** — selection only — never draws · never models · never executes                                                                |

**Autoridade:** Este documento formaliza **como o PE AI Studio escolhe soluções arquitectónicas**.

Este motor **nunca desenha**. **Nunca modela**. **Nunca executa**. **Apenas escolhe.**

- **DES** projeta · **AUT** executa · **DEC02** selecciona entre alternativas arquitectónicas válidas.

---

## Distinção inviolável

| Documento                                                                                           | Pergunta                                | Escopo                                         |
| --------------------------------------------------------------------------------------------------- | --------------------------------------- | ---------------------------------------------- |
| **DEC02 (este doc)**                                                                                | _Qual solução arquitectónica escolher?_ | Selecção · ranking · commitment arquitectónico |
| [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md)                         | _Como decide o sistema em geral?_       | Umbrella · DT-* · policy — DEC01               |
| [Multi-Criteria Evaluation Engine Architecture](MULTI_CRITERIA_EVALUATION_ENGINE_ARCHITECTURE.md)   | _Como comparar alternativas?_           | MCDA · AHP · Pareto — DEC03                    |
| [Architectural Constraint Engine Architecture](ARCHITECTURAL_CONSTRAINT_ENGINE_ARCHITECTURE.md)     | _Quais constraints violados?_           | Constraint graph · resolution — DEC04          |
| [Optimization Engine Architecture](OPTIMIZATION_ENGINE_ARCHITECTURE.md)                             | _Como optimizar soluções?_              | GA · NSGA-II · fitness — DEC05                 |
| [Explainability Engine Architecture](EXPLAINABILITY_ENGINE_ARCHITECTURE.md)                         | _Porquê esta escolha?_                  | Reason chain · audit — DEC06                   |
| [Architectural Design Intelligence Architecture](ARCHITECTURAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) | _Como projectar?_                       | Processo F01–F17 — DES01                       |
| [Capability Routing Architecture](CAPABILITY_ROUTING_ARCHITECTURE.md)                               | _Quem executa?_                         | Routing · agents — DEC07                       |

**Regra de fronteira:** DEC02 **publica Architectural Decision Record (ADR-ARCH)** — DES01 **materializa** · AUT **executa**.

---

## Princípio Arquitetural Oficial

> _"Escolher uma solução arquitectónica não é desenhar. É comprometer-se com uma alternativa justificada entre muitas possíveis — com critérios explícitos e rastreabilidade total."_

---

## 1. Objectives

| #      | Objective                                                       | Success criterion                        |
| ------ | --------------------------------------------------------------- | ---------------------------------------- |
| **O1** | Seleccionar soluções arquitectónicas entre alternativas válidas | ADR-ARCH published · ranked alternatives |
| **O2** | Aplicar critérios eliminatórios e preferenciais                 | Knockout log · preferential score        |
| **O3** | Resolver conflitos via DEC04 antes de seleccionar               | Constraint clearance ref                 |
| **O4** | Quantificar trade-offs e publicar ranking                       | MCE ref · score breakdown                |
| **O5** | Integrar contexto · prioridades · objectivos do projecto        | Context envelope · priority stack        |
| **O6** | Explicar toda seleção via DEC06                                 | Explainability ref mandatory             |
| **O7** | Handoff determinístico para DES01 · AUT                         | ADR-ARCH immutable post-commit           |

---

## 2. Decision Process (`ADE_PROC_*`)

```
P1 Context Assembly      ← DOC01 · KRN · MA · session
    ↓
P2 Alternative Generation ← DES01 · INT01 · design alternatives
    ↓
P3 Knockout Screening     ← eliminatory criteria (DEC04 hard)
    ↓
P4 Multi-Criteria Score   ← DEC03 MCE
    ↓
P5 Conflict Resolution    ← DEC04 if residual conflicts
    ↓
P6 Trade-off Analysis     ← DEC03 Pareto · sensitivity
    ↓
P7 Heuristic Validation   ← decision trees · inference chain
    ↓
P8 Selection · Ranking    ← ADE rank · confidence
    ↓
P9 Explainability         ← DEC06 reason chain
    ↓
P10 Commitment            ← ADR-ARCH → DES01 · DEC01
```

**DEC02R1:** Process **must** complete P1–P10 — no skip without Human Review.

**DEC02R2:** P3 knockout fail → alternative **excluded** — not scored in P4.

---

## 3. Criteria Framework (`ADE_CR_*`)

| Type             | ID prefix  | Behaviour                          |
| ---------------- | ---------- | ---------------------------------- |
| **Eliminatório** | `ADE_CR-K` | Fail → knockout · no score         |
| **Preferencial** | `ADE_CR-P` | Weighted · contributes to rank     |
| **Objectivo**    | `ADE_CR-O` | Maps to project objectives         |
| **Normativo**    | `ADE_CR-N` | INT05 · DEC04 hard constraint      |
| **Heurístico**   | `ADE_CR-H` | Expert rules · decision tree nodes |

### 3.1 Weights · Priorities

| Layer              | Source              | Override            |
| ------------------ | ------------------- | ------------------- |
| Project objectives | DOC01 · DEC01 DT-01 | Human L4+           |
| Client priorities  | Briefing            | Logged              |
| Regulatory         | INT05               | **Non-overridable** |
| Phase              | DES01 F-phase       | Adaptive weights    |

**DEC02R3:** Weight sum **must** normalize to 1.0 per evaluation cycle.

**DEC02R4:** Regulatory criteria (`ADE_CR-N`) **cannot** receive weight 0.

---

## 4. Ranking · Score · Objectives

| Artifact             | Schema        | Description                             |
| -------------------- | ------------- | --------------------------------------- |
| **Rank**             | `ADE_RANK_*`  | Ordered alternatives post-MCE           |
| **Score**            | `ADE_SCORE_*` | Composite 0–1 · per-criterion breakdown |
| **Objective vector** | `ADE_OBJ_*`   | Mapped objectives · satisfaction %      |
| **Confidence**       | `ADE_CONF_*`  | Selection confidence 0–1                |

**DEC02R5:** Rank #1 vs #2 margin < 0.05 → Human Review mandatory (DT-01 · DT-04).

**DEC02R6:** Score **must** cite DEC03 MCE artifact ref.

---

## 5. Conflicts · Trade-offs

| Conflict type   | Resolver              | Escalation                        |
| --------------- | --------------------- | --------------------------------- |
| Hard constraint | DEC04                 | Block if unresolved               |
| Soft constraint | DEC04 · DEC03 utility | Log · penalize score              |
| Objective clash | DEC03 Pareto          | MCDA · Human if non-dominated tie |
| Norm vs design  | DEC04 · INT05         | DT-04 Human Review                |

**DEC02R7:** Unresolved hard conflict → **no ADR-ARCH commit**.

**DEC02R8:** Trade-off matrix **mandatory** when ≥2 objectives active.

---

## 6. Heuristics · Decision Trees · Inference Chain

### 6.1 Decision trees (`ADE_DT_*`)

```
Root: Decision question
  ├─ Branch: Criterion test
  │    ├─ Yes → sub-tree · evidence ref
  │    └─ No  → prune alternative
  └─ Leaf: Selection · rejection · defer
```

### 6.2 Inference chain (`ADE_INF_*`)

```
Evidence (KRN · INT · DOC)
  → Hypothesis (RA)
  → Criterion evaluation (DEC03)
  → Constraint check (DEC04)
  → Selection inference
  → Explainability (DEC06)
```

**DEC02R9:** Every selection **must** publish inference chain ref.

**DEC02R10:** Heuristic override of MCE rank → Human Review · justification logged.

---

## 7. Multi-criteria · Iterative · Adaptive Process

| Mode              | Trigger                          | Behaviour                         |
| ----------------- | -------------------------------- | --------------------------------- |
| **Multicritério** | Default                          | DEC03 full MCE pipeline           |
| **Iterativo**     | Score instability · new evidence | Re-run P4–P8 · max 4 iterations   |
| **Adaptativo**    | Phase change · context shift     | Re-weight criteria · notify DEC01 |

**DEC02R11:** Iteration max **4** auto — then Human Review.

**DEC02R12:** Adaptive re-weight **must** log prior vs new weights.

---

## 8. Context · Explainability

| Context block      | Source                   |
| ------------------ | ------------------------ |
| Briefing facts     | DOC01                    |
| Knowledge claims   | KRN · INT01              |
| Design phase       | DES01                    |
| Constraints active | DEC04                    |
| Prior decisions    | DEC01 · ADR-ARCH history |

**DEC02R13:** Every ADR-ARCH **must** include DEC06 explainability ref.

**DEC02R14:** Explainability level L3+ for DT-01 · DT-04 · DT-07.

---

## 9. Mermaid

### 9.1 Architectural decision pipeline

```mermaid
flowchart TB
    subgraph Input["Input"]
        DOC[DOC01 Briefing]
        INT[INT01–05 Knowledge]
        DES[DES01 Alternatives]
        KRN[KRN Claims]
    end
    subgraph DEC02["DEC-02 Architectural Decision Engine"]
        P1[Context Assembly]
        P3[Knockout Screening]
        P4[MCE Score]
        P7[Heuristic Trees]
        P8[Selection Ranking]
    end
    subgraph Sibling["DEC Siblings"]
        DEC03[DEC03 MCE]
        DEC04[DEC04 Constraints]
        DEC06[DEC06 Explainability]
    end
    subgraph Out["Output"]
        ADR[ADR-ARCH]
        DES01[DES01 Handoff]
    end
    DOC & INT & DES & KRN --> P1
    P1 --> P3
    P3 --> DEC04
    P3 --> P4
    P4 --> DEC03
    P4 --> P7
    P7 --> P8
    P8 --> DEC06
    P8 --> ADR
    ADR --> DES01
```

### 9.2 Inference chain

```mermaid
flowchart LR
    E[Evidence KRN INT DOC] --> H[Hypothesis RA]
    H --> C[Criterion DEC03]
    C --> X[Constraint DEC04]
    X --> S[Selection]
    S --> XPL[Explain DEC06]
```

---

## 10. Rules — DEC02R1–DEC02R50

| Rule         | Statement                                                    |
| ------------ | ------------------------------------------------------------ |
| **DEC02R1**  | Process P1–P10 **mandatory** — no skip without Human Review. |
| **DEC02R2**  | Knockout fail → **excluded** — not scored.                   |
| **DEC02R3**  | Weights **normalize** to 1.0 per cycle.                      |
| **DEC02R4**  | Regulatory criteria **weight ≠ 0**.                          |
| **DEC02R5**  | Rank margin < 0.05 → Human Review DT-01/04.                  |
| **DEC02R6**  | Score **must** cite DEC03 MCE ref.                           |
| **DEC02R7**  | Unresolved hard conflict → **no commit**.                    |
| **DEC02R8**  | Trade-off matrix **mandatory** ≥2 objectives.                |
| **DEC02R9**  | Inference chain ref **mandatory**.                           |
| **DEC02R10** | Heuristic override MCE → Human Review.                       |
| **DEC02R11** | Max **4** iterative cycles auto.                             |
| **DEC02R12** | Adaptive re-weight **logged**.                               |
| **DEC02R13** | ADR-ARCH **must** include DEC06 ref.                         |
| **DEC02R14** | Explainability L3+ DT-01/04/07.                              |
| **DEC02R15** | DEC02 **never** draws · models · executes.                   |
| **DEC02R16** | DEC02 **subordinate** DEC01 policy.                          |
| **DEC02R17** | Alternatives **≥2** when feasible.                           |
| **DEC02R18** | Single alternative → explicit justification.                 |
| **DEC02R19** | ADR-ARCH **immutable** post-commit.                          |
| **DEC02R20** | Amend = new ADE cycle · link prior.                          |
| **DEC02R21** | LLM **proposes** — DEC02 **commits**.                        |
| **DEC02R22** | Knockout criteria **declare** before scoring.                |
| **DEC02R23** | Preferential criteria **max 12** per cycle.                  |
| **DEC02R24** | Objective mapping **100%** brief objectives.                 |
| **DEC02R25** | DEC04 clearance **before** P8.                               |
| **DEC02R26** | DEC05 optimization **optional** pre-P8.                      |
| **DEC02R27** | Optimized alt **re-scored** via DEC03.                       |
| **DEC02R28** | Context envelope **versioned**.                              |
| **DEC02R29** | Priority stack **explicit** order.                           |
| **DEC02R30** | Client priority override → Human L4+.                        |
| **DEC02R31** | Heritage · hospital DT-04 → Human L5.                        |
| **DEC02R32** | Promotional project **may** relax soft criteria — logged.    |
| **DEC02R33** | Event · pavilion **time-box** criteria declare.              |
| **DEC02R34** | Budget criterion **DEC01 DT-07** alignment.                  |
| **DEC02R35** | Schedule criterion **DEC01 DT-08** alignment.                |
| **DEC02R36** | Geometry decisions **handoff** AIL metadata.                 |
| **DEC02R37** | Partido arquitectónico **DES01 F04** triggers ADE.           |
| **DEC02R38** | Implantação **DES03** alternatives scored here.              |
| **DEC02R39** | Style **DES06** advisory — not knockout alone.               |
| **DEC02R40** | DEC02 **compatible** DOC01 · INT · DES · AUT · KRN.          |
| **DEC02R41** | DEC02 **compatible** DEC03 · DEC04 · DEC05 · DEC06.          |
| **DEC02R42** | DEC02 **does not** route capabilities — DEC07.               |
| **DEC02R43** | Human architect **owns** final selection L4+.                |
| **DEC02R44** | Deterministic score **same inputs**.                         |
| **DEC02R45** | Sensitivity trigger **DEC03** re-run.                        |
| **DEC02R46** | Rejected alternatives **retained** in ADR-ARCH.              |
| **DEC02R47** | DEC02 artifacts **CRS** when geometric.                      |
| **DEC02R48** | Audit trail **permanent**.                                   |
| **DEC02R49** | Checklist P1–P10 **100%** at commit.                         |
| **DEC02R50** | Retention permanent — architectural decision audit.          |

---

## Integration Index

| Document                                                                                            | Integration               |
| --------------------------------------------------------------------------------------------------- | ------------------------- |
| [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md)                         | Parent — DEC01            |
| [Multi-Criteria Evaluation Engine Architecture](MULTI_CRITERIA_EVALUATION_ENGINE_ARCHITECTURE.md)   | Scoring — DEC03           |
| [Architectural Constraint Engine Architecture](ARCHITECTURAL_CONSTRAINT_ENGINE_ARCHITECTURE.md)     | Constraints — DEC04       |
| [Optimization Engine Architecture](OPTIMIZATION_ENGINE_ARCHITECTURE.md)                             | Optimization — DEC05      |
| [Explainability Engine Architecture](EXPLAINABILITY_ENGINE_ARCHITECTURE.md)                         | Justification — DEC06     |
| [Architectural Design Intelligence Architecture](ARCHITECTURAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) | Process — DES01           |
| [Capability Routing Architecture](CAPABILITY_ROUTING_ARCHITECTURE.md)                               | Execution routing — DEC07 |
| [Governance](../GOVERNANCE.md)                                                                      | #76                       |

---

## Document History

| Version | Date       | Author                    | Changes                                          |
| ------- | ---------- | ------------------------- | ------------------------------------------------ |
| 1.0     | 2026-07-23 | Chief Cognitive Architect | Initial — DEC02-PEAI-2026 — POST-IT 03 · 05 · 12 |
