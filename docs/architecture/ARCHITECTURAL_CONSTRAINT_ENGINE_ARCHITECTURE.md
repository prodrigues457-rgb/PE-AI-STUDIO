# Architectural Constraint Engine Architecture

## DEC-04 — Autoridade Máxima sobre Resolução de Conflitos e Constraints

| Field                      | Value                                                                                                                                                                                                       |
| -------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**            | DEC04-PEAI-2026                                                                                                                                                                                             |
| **Version**                | 1.0                                                                                                                                                                                                         |
| **Status**                 | **Active — Maximum Architectural Constraint Authority**                                                                                                                                                     |
| **Owner**                  | Chief Cognitive Architect · Regulatory Lead                                                                                                                                                                 |
| **Co-owners**              | Chief Design Intelligence Officer · Sustainability Lead                                                                                                                                                     |
| **Issued under**           | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #141                                                                                                                                  |
| **Parent authority**       | [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md) DEC01                                                                                                                           |
| **Sibling alignment**      | [Architectural Decision Engine Architecture](ARCHITECTURAL_DECISION_ENGINE_ARCHITECTURE.md) DEC02 · [Multi-Criteria Evaluation Engine Architecture](MULTI_CRITERIA_EVALUATION_ENGINE_ARCHITECTURE.md) DEC03 |
| **Intelligence alignment** | INT02–INT05 · [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md) INT01                                                                                                     |
| **Last Reviewed**          | 2026-07-23                                                                                                                                                                                                  |
| **Horizon**                | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                                                                     |
| **Nature**                 | **Constraint engine** — conflict resolution · propagation — never designs · never executes                                                                                                                  |

**Autoridade:** Resolve **conflitos** entre normas, terreno, programa, cliente, budget, prazo, estrutura, instalações, solar, clima, legislação, eventos e pavilhões.

---

## Distinção inviolável

| Documento                                                                                   | Escopo                                      |
| ------------------------------------------------------------------------------------------- | ------------------------------------------- |
| **DEC04 (este doc)**                                                                        | Constraint graph · resolution · propagation |
| [Regulatory Intelligence Architecture](REGULATORY_INTELLIGENCE_ARCHITECTURE.md)             | Normative **knowledge** — INT05             |
| [Architectural Decision Engine Architecture](ARCHITECTURAL_DECISION_ENGINE_ARCHITECTURE.md) | Selection after clearance — DEC02           |

**DEC04R1:** INT05 **owns** norm text — DEC04 **applies** constraints to alternatives.

---

## Princípio Arquitetural Oficial

> _"Todo projecto é um campo de forças. Constraints não são obstáculos — são a geometria do possível."_

---

## 1. Constraint Domains (`CON_DOM_*`)

| Domain                   | Source                  | Priority default        |
| ------------------------ | ----------------------- | ----------------------- |
| **Normas · Legislação**  | INT05                   | P0 — hard               |
| **Terreno · Topografia** | INT02 · DES03           | P1                      |
| **Programa**             | DOC01 · DES01           | P1                      |
| **Cliente**              | DOC01                   | P2                      |
| **Budget**               | DOC01 · DEC01 DT-07     | P2                      |
| **Prazo**                | DEC01 DT-08             | P2                      |
| **Estrutura**            | INT01 · engineering ref | P1                      |
| **Instalações**          | INT01 · MEP ref         | P1                      |
| **Solar**                | INT03                   | P2                      |
| **Clima**                | INT04                   | P2                      |
| **Eventos · Pavilhões**  | Program · temporal      | P2 — soft unless safety |
| **Compatibilização**     | DES01 F16               | P1                      |

---

## 2. Constraint Graph (`CON_GRAPH_*`)

```mermaid
flowchart TB
    subgraph Hard["Hard P0"]
        REG[INT05 Norms]
        SAF[Safety]
    end
    subgraph Soft["Soft P1-P3"]
        PROG[Program]
        BUD[Budget]
        SOL[Solar]
        CLI[Climate]
    end
    REG -->|propagate| PROG
    PROG -->|conflict| BUD
    SOL --> CLI
    BUD -->|resolve| MCE[DEC03 Penalty]
```

**Nodes:** constraints · **Edges:** dependency · conflict · propagation

**DEC04R2:** Constraint graph **must** be acyclic for hard constraints.

**DEC04R3:** Every conflict **must** register resolution path or escalation.

---

## 3. Priority Levels · Hard · Soft

| Level  | ID          | Behaviour                                  |
| ------ | ----------- | ------------------------------------------ |
| **P0** | Hard        | Violation → block alternative              |
| **P1** | Strong soft | Heavy penalty · Human Review if unresolved |
| **P2** | Soft        | MCE penalty via DEC03                      |
| **P3** | Advisory    | Log only · no block                        |

**DEC04R4:** P0 **non-overridable** except Human L5 + legal review.

**DEC04R5:** Soft→hard promotion **requires** DEC01 policy + log.

---

## 4. Constraint Resolution · Propagation

```
Detect conflict (pair or chain)
    ↓ Classify P0–P3
    ↓ Propagate to dependent constraints
    ↓ Apply resolution strategy:
        - Relax soft (DEC03 penalty)
        - Redesign hint → DES01
        - Escalate Human Review
        - Reject alternative
    ↓ Publish CON_RES_* report
```

| Strategy      | ID            | When                   |
| ------------- | ------------- | ---------------------- |
| **Reject**    | `CON_RES-REJ` | P0 violation           |
| **Penalize**  | `CON_RES-PEN` | P2 · P3                |
| **Defer**     | `CON_RES-DEF` | Missing data           |
| **Negotiate** | `CON_RES-NEG` | Client · program clash |

**DEC04R6:** Propagation **must** complete before DEC02 P8.

**DEC04R7:** Unresolved P0 → **block** DEC02 commit.

---

## 5. Mermaid — Resolution pipeline

```mermaid
flowchart LR
    ALT[Alternative] --> CG[Constraint Graph]
    CG --> DET[Detect Conflicts]
    DET --> PROP[Propagate]
    PROP --> RES{Resolution}
    RES -->|P0 fail| REJ[Reject Alt]
    RES -->|Soft| PEN[DEC03 Penalty]
    RES -->|Escalate| HR[Human Review]
    RES -->|OK| CLR[Clearance Cert]
    CLR --> DEC2[DEC02]
```

---

## 6. Rules — DEC04R1–DEC04R50

| Rule         | Statement                                         |
| ------------ | ------------------------------------------------- |
| **DEC04R1**  | INT05 owns norm text — DEC04 applies.             |
| **DEC04R2**  | Hard graph **acyclic**.                           |
| **DEC04R3**  | Conflicts **register** resolution or escalation.  |
| **DEC04R4**  | P0 **non-overridable** except L5+legal.           |
| **DEC04R5**  | Soft→hard promotion **policy + log**.             |
| **DEC04R6**  | Propagation **before** DEC02 P8.                  |
| **DEC04R7**  | Unresolved P0 → **block** commit.                 |
| **DEC04R8**  | Clearance cert **mandatory** for scored alts.     |
| **DEC04R9**  | Budget conflict **DEC01 DT-07**.                  |
| **DEC04R10** | Schedule conflict **DEC01 DT-08**.                |
| **DEC04R11** | Structure **conceptual** — not calc cert.         |
| **DEC04R12** | MEP **zoning** not routing design.                |
| **DEC04R13** | Event **temporal** scope declare.                 |
| **DEC04R14** | Pavilion **load · egress** P0 when public.        |
| **DEC04R15** | Compatibilização **DES01 F16** feeds graph.       |
| **DEC04R16** | LLM **never** invents constraint values.          |
| **DEC04R17** | Constraint values **cite** INT · DOC.             |
| **DEC04R18** | Multi-jurisdiction **declare** each INT05.        |
| **DEC04R19** | Conflict chain **max depth 8**.                   |
| **DEC04R20** | Resolution timeout → Human Review.                |
| **DEC04R21** | CON_GRAPH **versioned** per alternative.          |
| **DEC04R22** | Propagation log **retained**.                     |
| **DEC04R23** | Client change **rebuild** affected subgraph.      |
| **DEC04R24** | DEC04 **never** designs geometry.                 |
| **DEC04R25** | DEC04 **never** executes.                         |
| **DEC04R26** | DEC04 **subordinate** DEC01.                      |
| **DEC04R27** | DEC04 **feeds** DEC03 penalties.                  |
| **DEC04R28** | DEC04 **feeds** DEC06 explain.                    |
| **DEC04R29** | Heritage overlay **P0** when listed.              |
| **DEC04R30** | Flood zone **P0** conceptual.                     |
| **DEC04R31** | Setback **INT05** numeric.                        |
| **DEC04R32** | TO · CA **INT05** numeric.                        |
| **DEC04R33** | Slope limit **INT02**.                            |
| **DEC04R34** | Solar min **INT03** when policy.                  |
| **DEC04R35** | Ventilation **INT04** soft default.               |
| **DEC04R36** | Program area **hard** unless DEC override.        |
| **DEC04R37** | Parking ratio **jurisdiction + program**.         |
| **DEC04R38** | Promotional **may** relax P2 — not P0.            |
| **DEC04R39** | Constraint catalog **100%** domains.              |
| **DEC04R40** | DEC04 **compatible** DOC · INT · DES · AUT · KRN. |
| **DEC04R41** | DEC04 **compatible** DEC02 · DEC03 · DEC06.       |
| **DEC04R42** | Optimization **DEC05** respects P0.               |
| **DEC04R43** | Human architect **owns** P1 negotiation.          |
| **DEC04R44** | Deterministic resolution **same graph**.          |
| **DEC04R45** | DEC04 **does not alter** DEV30R12.                |
| **DEC04R46** | Export CON_* **JSON** stable.                     |
| **DEC04R47** | Audit trail **permanent**.                        |
| **DEC04R48** | Checklist domains **100%** scanned.               |
| **DEC04R49** | Clearance **expires** on context change.          |
| **DEC04R50** | Retention permanent — constraint audit.           |

---

## Integration Index

| Document                                                                                          | Integration       |
| ------------------------------------------------------------------------------------------------- | ----------------- |
| [Architectural Decision Engine Architecture](ARCHITECTURAL_DECISION_ENGINE_ARCHITECTURE.md)       | Clearance — DEC02 |
| [Multi-Criteria Evaluation Engine Architecture](MULTI_CRITERIA_EVALUATION_ENGINE_ARCHITECTURE.md) | Penalties — DEC03 |
| [Regulatory Intelligence Architecture](REGULATORY_INTELLIGENCE_ARCHITECTURE.md)                   | Norms — INT05     |
| [Site Planning Intelligence Architecture](SITE_PLANNING_INTELLIGENCE_ARCHITECTURE.md)             | Site — DES03      |
| [Governance](../GOVERNANCE.md)                                                                    | #87               |

---

## Document History

| Version | Date       | Author                    | Changes                   |
| ------- | ---------- | ------------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Cognitive Architect | Initial — DEC04-PEAI-2026 |
