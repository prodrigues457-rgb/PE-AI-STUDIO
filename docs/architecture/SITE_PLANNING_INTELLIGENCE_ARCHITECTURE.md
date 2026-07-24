# Site Planning Intelligence Architecture

## DES-03 — Autoridade Máxima sobre Implantação e Planeamento de Site

| Field                      | Value                                                                                                                                                                                                                                                                                                                                   |
| -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**            | DES03-PEAI-2026                                                                                                                                                                                                                                                                                                                         |
| **Version**                | 1.0                                                                                                                                                                                                                                                                                                                                     |
| **Status**                 | **Active — Maximum Site Planning Authority**                                                                                                                                                                                                                                                                                            |
| **Owner**                  | Chief Design Intelligence Officer · GIS Lead                                                                                                                                                                                                                                                                                            |
| **Co-owners**              | Sustainability Lead · Regulatory Lead                                                                                                                                                                                                                                                                                                   |
| **Issued under**           | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #139                                                                                                                                                                                                                                                              |
| **Parent authority**       | [Architectural Design Intelligence Architecture](ARCHITECTURAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) DES01                                                                                                                                                                                                                               |
| **Intelligence alignment** | [Terrain Intelligence Architecture](TERRAIN_INTELLIGENCE_ARCHITECTURE.md) INT02 · [Solar Intelligence Architecture](SOLAR_INTELLIGENCE_ARCHITECTURE.md) INT03 · [Climate Intelligence Architecture](CLIMATE_INTELLIGENCE_ARCHITECTURE.md) INT04 · [Regulatory Intelligence Architecture](REGULATORY_INTELLIGENCE_ARCHITECTURE.md) INT05 |
| **Last Reviewed**          | 2026-07-23                                                                                                                                                                                                                                                                                                                              |
| **Horizon**                | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                                                                                                                                                                                                 |
| **Nature**                 | **Site planning process** — implantation · optimization — unifies INT02–05 into design action                                                                                                                                                                                                                                           |

**Autoridade:** Este documento **une INT02 · INT03 · INT04 · INT05** num processo de **implantação correcta** no terreno — leitura · constraints · alternativas · optimização · validação.

**INT define conhecimento. DES-03 define como implantar. DES-01 F07 consome DES-03.**

---

## Distinção inviolável

| Documento                                                                                           | Escopo                                             |
| --------------------------------------------------------------------------------------------------- | -------------------------------------------------- |
| **DES-03 (este doc)**                                                                               | Processo implantação · site planning               |
| INT02–INT05                                                                                         | Knowledge — terrain · solar · climate · regulatory |
| [Architectural Design Intelligence Architecture](ARCHITECTURAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) | F07 parent — DES01                                 |

---

## Princípio Arquitetural Oficial

> _"Implantação não é mover massing no plano. É orquestrar terreno, sol, clima e norma numa decisão de site rastreável."_

---

## 1. Coverage — Site Planning Topics

| ID        | Topic              | Primary INT   | DES03 phase |
| --------- | ------------------ | ------------- | ----------- |
| **SP-01** | Leitura do terreno | INT02         | Read        |
| **SP-02** | Topografia         | INT02         | Read        |
| **SP-03** | Orientação         | INT02 · INT03 | Analyze     |
| **SP-04** | Solar              | INT03         | Analyze     |
| **SP-05** | Clima · ventos     | INT04         | Analyze     |
| **SP-06** | Acessos            | DES03         | Plan        |
| **SP-07** | Mobilidade         | DES03         | Plan        |
| **SP-08** | Vegetação          | INT02         | Constrain   |
| **SP-09** | Preservação        | INT05 · INT02 | Constrain   |
| **SP-10** | Zoneamento         | INT05         | Constrain   |
| **SP-11** | Afastamentos       | INT05         | Constrain   |
| **SP-12** | Taxa ocupação      | INT05         | Constrain   |
| **SP-13** | Coeficiente        | INT05         | Constrain   |
| **SP-14** | Cortes · aterros   | INT02         | Earthwork   |
| **SP-15** | Drenagem           | INT02         | Hydrology   |
| **SP-16** | Implantação        | DES03         | Layout      |
| **SP-17** | Alternativas       | DES03         | Options     |
| **SP-18** | Otimização         | DES03         | Optimize    |
| **SP-19** | Validação          | ALL INT       | Validate    |

**DES03R2:** All SP topics **must** have process step + validation rule.

---

## 2. Site Planning Process

```
S01 Site Reading        ← INT02 terrain
    ↓
S02 Constraint Harvest  ← INT05 zoning · INT02 preserve
    ↓
S03 Environmental Analyze ← INT03 solar · INT04 wind
    ↓
S04 Access · Mobility Plan
    ↓
S05 Layout Alternatives  (≥2)
    ↓
S06 Earthwork · Drainage ← INT02
    ↓
S07 Optimization         ← DEC01 MCDA
    ↓
S08 Validation           ← ALL INT
    ↓
S09 Site Plan Handoff    → DES01 F07 · AIL
```

**DES03R3:** Minimum **2** layout alternatives when site constraints allow.

**DES03R4:** Optimization **must** use DEC01 when trade-offs normative vs environmental.

---

## 3. Integration Matrix INT02–05

| INT       | Inputs to DES03                   | Outputs used         |
| --------- | --------------------------------- | -------------------- |
| **INT02** | MDT · slope · drainage · cut/fill | Platform · earthwork |
| **INT03** | Sun path · shading                | Building orientation |
| **INT04** | Wind rose · ventilation           | Opening layout hint  |
| **INT05** | FAR · setbacks · zoning           | Envelope limit       |

**DES03R5:** Missing INT05 jurisdiction → **block** S08 validation.

**DES03R6:** INT conflicts → flag · DEC01 resolve.

---

## 4. Metrics · Validation

| Metric                    | ID       | Source |
| ------------------------- | -------- | ------ |
| Occupancy rate compliance | SP-QM-01 | INT05  |
| Setback compliance        | SP-QM-02 | INT05  |
| Cut-fill balance          | SP-QM-03 | INT02  |
| Solar exposure score      | SP-QM-04 | INT03  |
| Cross-vent potential      | SP-QM-05 | INT04  |

**DES03R7:** Any SP-QM critical fail → no handoff DES01.

---

## 5. Mermaid

### 5.1 INT unification

```mermaid
flowchart TB
    subgraph INT["INT Knowledge"]
        I2[INT02 Terrain]
        I3[INT03 Solar]
        I4[INT04 Climate]
        I5[INT05 Regulatory]
    end
    subgraph DES03["DES-03 Site Planning"]
        READ[Site Reading]
        ANAL[Environmental Analyze]
        LAYOUT[Layout Alternatives]
        OPT[Optimization]
        VAL[Validation]
    end
    subgraph Out["Output"]
        DES01[DES01 F07]
        AIL[AIL Site ops]
        DEC[DEC01]
    end
    I2 --> READ
    I5 --> READ
    I3 --> ANAL
    I4 --> ANAL
    READ --> LAYOUT
    ANAL --> LAYOUT
    LAYOUT --> OPT
    I2 --> OPT
    OPT --> DEC
    OPT --> VAL
    I2 & I3 & I4 & I5 --> VAL
    VAL --> DES01
    VAL --> AIL
```

### 5.2 Alternative evaluation

```mermaid
flowchart LR
    A[Alt A] --> MCDA[MCDA DEC01]
    B[Alt B] --> MCDA
    C[Alt C] --> MCDA
    MCDA --> SEL[Selected Layout]
    SEL --> VAL[SP Validation]
```

---

## 6. Rules — DES03R1–DES03R50

| Rule         | Statement                                              |
| ------------ | ------------------------------------------------------ |
| **DES03R1**  | Site planning **process only** — INT owns knowledge.   |
| **DES03R2**  | SP topics **must** register steps.                     |
| **DES03R3**  | ≥2 layout alternatives when feasible.                  |
| **DES03R4**  | Trade-offs **via** DEC01 MCDA.                         |
| **DES03R5**  | Missing INT05 jurisdiction → block S08.                |
| **DES03R6**  | INT conflicts → DEC resolve.                           |
| **DES03R7**  | SP-QM critical fail → no DES01 handoff.                |
| **DES03R8**  | Leitura terreno **mandatory** INT02 MDT ref.           |
| **DES03R9**  | Preservação **must** map INT02 + INT05.                |
| **DES03R10** | Vegetação **survey** before clear layout.              |
| **DES03R11** | Acessos **separate** vehicular · pedestrian.           |
| **DES03R12** | Mobilidade **declare** modes.                          |
| **DES03R13** | Afastamentos **from** INT05 REG_CR.                    |
| **DES03R14** | TO · CA **from** municipal zone.                       |
| **DES03R15** | Cut/fill **from** INT02 — not estimate.                |
| **DES03R16** | Drenagem **before** platform finalize.                 |
| **DES03R17** | Solar **orientation** INT03 study min concept.         |
| **DES03R18** | Wind **INT04** cross-vent check residential+.          |
| **DES03R19** | Optimization **document** rejected layouts.            |
| **DES03R20** | Site plan **CRS** mandatory.                           |
| **DES03R21** | Handoff AIL **EXPORT** format_class site.              |
| **DES03R22** | Human Review L4+ heritage · steep slope sites.         |
| **DES03R23** | Promotional **temporary** may relax SP-QM-04 — logged. |
| **DES03R24** | Masterplan **multi-parcel** declare each INT05.        |
| **DES03R25** | LLM **never** invents setback distances.               |
| **DES03R26** | Site alternatives **immutable** after DEC select.      |
| **DES03R27** | Validation report **retained**.                        |
| **DES03R28** | DES03 **subordinate** DES01 F07.                       |
| **DES03R29** | DES03 **does not** execute QGIS — AUT15.               |
| **DES03R30** | AUT15 SW-GIS **consumes** validated site plan.         |
| **DES03R31** | Iteration max 4 site layouts auto.                     |
| **DES03R32** | Flood zone **conceptual** — not certification.         |
| **DES03R33** | UHI mitigation **INT04** when urban site.              |
| **DES03R34** | Parking ratio **program** + norm.                      |
| **DES03R35** | Loading **service** separate circulation.              |
| **DES03R36** | DES03 artifacts **versioned**.                         |
| **DES03R37** | Phase transitions **logged**.                          |
| **DES03R38** | DES03 **compatible** INT02–05.                         |
| **DES03R39** | DES03 **compatible** DES01 · DEC01 · DEC03.            |
| **DES03R40** | DES03 **compatible** AUT01 · AUT15.                    |
| **DES03R41** | DES03 **compatible** DOC01 site briefing.              |
| **DES03R42** | DES03 **does not override** INT05 normative.           |
| **DES03R43** | Human architect **owns** implant decision.             |
| **DES03R44** | Deterministic layout score **same inputs**.            |
| **DES03R45** | DES03 **does not alter** DEV30R12.                     |
| **DES03R46** | Greenfield vs retrofit **declare** S01.                |
| **DES03R47** | Contaminated site **flag** — Human Review.             |
| **DES03R48** | Utilities easement **map** when available.             |
| **DES03R49** | Checklist SP-01–19 **100%** at handoff.                |
| **DES03R50** | Retention permanent — site planning audit.             |

---

## Integration Index

| Document                                                                                            | Integration |
| --------------------------------------------------------------------------------------------------- | ----------- |
| [Architectural Design Intelligence Architecture](ARCHITECTURAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) | F07 — DES01 |
| [Terrain Intelligence Architecture](TERRAIN_INTELLIGENCE_ARCHITECTURE.md)                           | INT02       |
| [Solar Intelligence Architecture](SOLAR_INTELLIGENCE_ARCHITECTURE.md)                               | INT03       |
| [Climate Intelligence Architecture](CLIMATE_INTELLIGENCE_ARCHITECTURE.md)                           | INT04       |
| [Regulatory Intelligence Architecture](REGULATORY_INTELLIGENCE_ARCHITECTURE.md)                     | INT05       |
| [Governance](../GOVERNANCE.md)                                                                      | #85         |

---

## Document History

| Version | Date       | Author                            | Changes                   |
| ------- | ---------- | --------------------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Design Intelligence Officer | Initial — DES03-PEAI-2026 |
