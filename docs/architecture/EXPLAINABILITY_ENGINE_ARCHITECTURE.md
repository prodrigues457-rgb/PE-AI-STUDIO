# Explainability Engine Architecture

## DEC-06 — Autoridade Máxima sobre Justificação de Decisões

| Field                   | Value                                                                                                                                                                                                                                                                                                                                                                                               |
| ----------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**         | DEC06-PEAI-2026                                                                                                                                                                                                                                                                                                                                                                                     |
| **Version**             | 1.0                                                                                                                                                                                                                                                                                                                                                                                                 |
| **Status**              | **Active — Maximum Decision Explainability Authority**                                                                                                                                                                                                                                                                                                                                              |
| **Owner**               | Chief Cognitive Architect · Chief AI Architect                                                                                                                                                                                                                                                                                                                                                      |
| **Co-owners**           | Regulatory Lead · Domain Intelligence Lead                                                                                                                                                                                                                                                                                                                                                          |
| **Issued under**        | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #143                                                                                                                                                                                                                                                                                                                          |
| **Parent authority**    | [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md) DEC01                                                                                                                                                                                                                                                                                                                   |
| **Consumer alignment**  | [Architectural Decision Engine Architecture](ARCHITECTURAL_DECISION_ENGINE_ARCHITECTURE.md) DEC02 · [Multi-Criteria Evaluation Engine Architecture](MULTI_CRITERIA_EVALUATION_ENGINE_ARCHITECTURE.md) DEC03 · [Architectural Constraint Engine Architecture](ARCHITECTURAL_CONSTRAINT_ENGINE_ARCHITECTURE.md) DEC04 · [Optimization Engine Architecture](OPTIMIZATION_ENGINE_ARCHITECTURE.md) DEC05 |
| **Reasoning alignment** | [Reasoning Architecture](REASONING_ARCHITECTURE.md) RA · [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md) KRN                                                                                                                                                                                                                                                                        |
| **Last Reviewed**       | 2026-07-23                                                                                                                                                                                                                                                                                                                                                                                          |
| **Horizon**             | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                                                                                                                                                                                                                                                             |
| **Nature**              | **Explainability engine** — justification · audit — never decides · never executes                                                                                                                                                                                                                                                                                                                  |

**Autoridade:** **Toda decisão deverá ser justificável.** DEC06 explica porquê escolheu, porquê descartou, regras aplicadas, conflitos resolvidos, normas, objectivos e pesos.

---

## Distinção inviolável

| Documento                                                                                   | Escopo                                   |
| ------------------------------------------------------------------------------------------- | ---------------------------------------- |
| **DEC06 (este doc)**                                                                        | Explanation · reason chain · audit trail |
| [Reasoning Architecture](REASONING_ARCHITECTURE.md)                                         | Hypothesis · inference process — RA      |
| [Architectural Decision Engine Architecture](ARCHITECTURAL_DECISION_ENGINE_ARCHITECTURE.md) | Commits selection — DEC02                |

**DEC06R1:** Explanation **follows** decision — never precedes commitment.

---

## Princípio Arquitetural Oficial

> _"Uma decisão sem explicação é uma opinião. O PE AI Studio produz decisões auditáveis — não respostas opacas."_

---

## 1. Explanation Scope (`XPL_SCOPE_*`)

| Question                    | Artifact block                        |
| --------------------------- | ------------------------------------- |
| Por que escolheu?           | `XPL_WHY_SEL_*`                       |
| Por que descartou?          | `XPL_WHY_REJ_*` per alternative       |
| Quais regras aplicou?       | `XPL_RULE_*` DEC02R · DEC03R · DEC04R |
| Quais conflitos resolveu?   | `XPL_CON_*` CON_RES refs              |
| Quais normas utilizou?      | `XPL_NORM_*` INT05 refs               |
| Quais objectivos priorizou? | `XPL_OBJ_*` objective stack           |
| Quais pesos utilizou?       | `XPL_WGT_*` weight snapshot           |

---

## 2. Reason Chain · Decision Tree · Evidence

### 2.1 Reason chain (`XPL_CHAIN_*`)

```
Step 1: Context fact (DOC01 ref)
Step 2: Knowledge claim (KRN ref)
Step 3: Criterion evaluation (DEC03 cell ref)
Step 4: Constraint clearance (DEC04 ref)
Step 5: Rank outcome (MCE ref)
Step 6: Selection inference (DEC02 ref)
Step 7: Conclusion statement
```

**DEC06R2:** Chain **min 3 steps** · **max 50** · each step cites source.

### 2.2 Decision tree export (`XPL_TREE_*`)

Mirrors DEC02 `ADE_DT_*` with visited path highlighted.

### 2.3 Evidence · Sources · Confidence

| Field      | Schema                                 |
| ---------- | -------------------------------------- |
| Evidence   | `XPL_EVD_*` KRN · INT · DOC · RA       |
| Sources    | `XPL_SRC_*` provenance list            |
| Confidence | `XPL_CONF_*` 0–1 per claim · aggregate |
| Validation | `XPL_VAL_*` cross-check status         |

**DEC06R3:** Confidence < 0.50 on critical step → flag Human Review.

**DEC06R4:** Unsourced claim **forbidden** in L3+ explanations.

---

## 3. Audit Trail · Validation

```
Decision event (DEC02 ADR-ARCH)
    ↓ Assemble inputs snapshot
    ↓ Build reason chain
    ↓ Attach MCE · constraint · optimization refs
    ↓ Validate completeness checklist
    ↓ Sign XPL_AUDIT_* record
    ↓ Retain permanent
```

**DEC06R5:** Audit trail **immutable** · append-only amendments.

**DEC06R6:** Validation checklist **100%** before ADR-ARCH publish.

---

## 4. Explainability Levels

| Level  | Audience      | Content                                |
| ------ | ------------- | -------------------------------------- |
| **L1** | Operator      | One-line summary                       |
| **L2** | Architect     | Rank table · top reasons               |
| **L3** | Review board  | Full chain · weights · norms           |
| **L4** | Audit · legal | Complete audit · sensitivity · sources |
| **L5** | Forensic      | Raw artifacts · traces · replay        |

**DEC06R7:** DT-04 · DT-07 → **min L4**.

**DEC06R8:** Public sector · heritage → **min L3**.

---

## 5. Mermaid

```mermaid
flowchart TB
    subgraph Inputs["Decision Artifacts"]
        ADR[DEC02 ADR-ARCH]
        MCE[DEC03 MCE]
        CON[DEC04 Clearance]
        OPT[DEC05 OPT optional]
        RA[RA Traces]
        KRN[KRN Claims]
    end
    subgraph DEC06["DEC-06 Explainability"]
        CHAIN[Reason Chain]
        TREE[Decision Tree Export]
        AUD[Audit Trail]
        VAL[Validation]
    end
    subgraph Out["Output"]
        L1[L1 Summary]
        L3[L3 Report]
        L4[L4 Audit Pack]
    end
    ADR & MCE & CON & OPT & RA & KRN --> CHAIN
    CHAIN --> TREE
    CHAIN --> AUD
    AUD --> VAL
    VAL --> L1 & L3 & L4
```

---

## 6. Rules — DEC06R1–DEC06R50

| Rule         | Statement                                         |
| ------------ | ------------------------------------------------- |
| **DEC06R1**  | Explanation **follows** decision.                 |
| **DEC06R2**  | Reason chain **3–50** steps · sourced.            |
| **DEC06R3**  | Critical step conf < 0.50 → Human Review.         |
| **DEC06R4**  | L3+ **no** unsourced claims.                      |
| **DEC06R5**  | Audit trail **immutable**.                        |
| **DEC06R6**  | Checklist **100%** pre-publish.                   |
| **DEC06R7**  | DT-04/07 → **min L4**.                            |
| **DEC06R8**  | Public · heritage → **min L3**.                   |
| **DEC06R9**  | Rejected alts **each** get XPL_WHY_REJ.           |
| **DEC06R10** | Weight snapshot **exact** decimals.               |
| **DEC06R11** | Norm refs **INT05** article level when available. |
| **DEC06R12** | Conflict resolution **step-by-step**.             |
| **DEC06R13** | Optimization **optional** section when DEC05 ran. |
| **DEC06R14** | Sensitivity **summary** when DEC03 ran.           |
| **DEC06R15** | LLM narrative **must** map to chain steps.        |
| **DEC06R16** | Narrative **cannot** contradict chain.            |
| **DEC06R17** | DEC06 **never** changes decision.                 |
| **DEC06R18** | DEC06 **subordinate** DEC01 · DEC02.              |
| **DEC06R19** | Export XPL_* **JSON + human MD**.                 |
| **DEC06R20** | Portuguese **primary** L2–L3.                     |
| **DEC06R21** | Replay pack **L5** on request.                    |
| **DEC06R22** | PII **redact** L1–L2.                             |
| **DEC06R23** | Client confidential **access control**.           |
| **DEC06R24** | Amendment **links** prior XPL audit.              |
| **DEC06R25** | Counterfactual **optional** L4 — "if weight X..." |
| **DEC06R26** | DEC06 **compatible** DOC · INT · DES · AUT · KRN. |
| **DEC06R27** | DEC06 **feeds** Human Review UI.                  |
| **DEC06R28** | Board pack **auto** L3 on DT-01 commit.           |
| **DEC06R29** | Promotional **L2** minimum.                       |
| **DEC06R30** | Event decision **time-stamp** chain.              |
| **DEC06R31** | Pavilion **egress norm** steps mandatory L3+.     |
| **DEC06R32** | Budget trade-off **explicit** L3+.                |
| **DEC06R33** | Schedule trade-off **explicit** L3+.              |
| **DEC06R34** | Geometry choice **AIL** ref in chain.             |
| **DEC06R35** | Style **DES06** principles cited not works.       |
| **DEC06R36** | Anti-hallucination **cross-check** KRN.           |
| **DEC06R37** | Missing evidence → **unknown** not invented.      |
| **DEC06R38** | Validation fail → **block** ADR publish.          |
| **DEC06R39** | Retention **permanent**.                          |
| **DEC06R40** | DEC06 **does not alter** DEV30R12.                |
| **DEC06R41** | CI **schema validate** XPL export.                |
| **DEC06R42** | Hash **artifact bundle** L4+.                     |
| **DEC06R43** | Third-party audit **export** format stable.       |
| **DEC06R44** | Reason tree **visual** Mermaid optional.          |
| **DEC06R45** | Aggregate confidence **min** step conf.           |
| **DEC06R46** | Multi-decision **session** index.                 |
| **DEC06R47** | DEC06 **no execution**.                           |
| **DEC06R48** | Checklist scope **100%** questions.               |
| **DEC06R49** | Human override **append** explanation.            |
| **DEC06R50** | Retention permanent — explainability audit.       |

---

## Integration Index

| Document                                                                                          | Integration              |
| ------------------------------------------------------------------------------------------------- | ------------------------ |
| [Architectural Decision Engine Architecture](ARCHITECTURAL_DECISION_ENGINE_ARCHITECTURE.md)       | Primary consumer — DEC02 |
| [Multi-Criteria Evaluation Engine Architecture](MULTI_CRITERIA_EVALUATION_ENGINE_ARCHITECTURE.md) | Score explain — DEC03    |
| [Architectural Constraint Engine Architecture](ARCHITECTURAL_CONSTRAINT_ENGINE_ARCHITECTURE.md)   | Conflict explain — DEC04 |
| [Optimization Engine Architecture](OPTIMIZATION_ENGINE_ARCHITECTURE.md)                           | Opt explain — DEC05      |
| [Reasoning Architecture](REASONING_ARCHITECTURE.md)                                               | Traces — RA              |
| [Governance](../GOVERNANCE.md)                                                                    | #89                      |

---

## Document History

| Version | Date       | Author                    | Changes                   |
| ------- | ---------- | ------------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Cognitive Architect | Initial — DEC06-PEAI-2026 |
