# Solar Intelligence Architecture

## INT-03 — Autoridade Máxima sobre Conhecimento Solar e Insolação

| Field                 | Value                                                                                                                                                                       |
| --------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**       | INT03-PEAI-2026                                                                                                                                                             |
| **Version**           | 1.0                                                                                                                                                                         |
| **Status**            | **Active — Maximum Solar Intelligence Authority**                                                                                                                           |
| **Owner**             | Chief Architecture Intelligence Officer · Sustainability Lead                                                                                                               |
| **Co-owners**         | Domain Intelligence Lead · Chief AI Architect                                                                                                                               |
| **Issued under**      | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #134                                                                                                  |
| **Implements**        | **POST-IT 07** — Solar · Insolation · Shading Knowledge Domain                                                                                                              |
| **Parent authority**  | [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md) INT01 · [Terrain Intelligence Architecture](TERRAIN_INTELLIGENCE_ARCHITECTURE.md) INT02 |
| **Sibling alignment** | [Climate Intelligence Architecture](CLIMATE_INTELLIGENCE_ARCHITECTURE.md) INT04                                                                                             |
| **Last Reviewed**     | 2026-07-23                                                                                                                                                                  |
| **Horizon**           | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                                     |
| **Nature**            | **Solar intelligence** — insolation knowledge · shading criteria — not simulation runtime                                                                                   |

**Autoridade:** Este documento estabelece **oficialmente** a Solar Intelligence — **implementação directa do POST-IT 07**.

Define conhecimento sobre **carta solar, diagrama solar, azimute, altitude, sombreamento, heliodon, radiação, fachadas, brises, eficiência energética e conforto térmico solar** — independente de software de simulação.

---

## Distinção inviolável

| Documento                                                                 | Pergunta                             | Escopo                          |
| ------------------------------------------------------------------------- | ------------------------------------ | ------------------------------- |
| **Solar Intelligence (este doc)**                                         | _O que é conhecimento solar válido?_ | SOL ontology · criteria — INT03 |
| [Terrain Intelligence Architecture](TERRAIN_INTELLIGENCE_ARCHITECTURE.md) | _Terreno · orientação base?_         | TER aspect — INT02              |
| [Climate Intelligence Architecture](CLIMATE_INTELLIGENCE_ARCHITECTURE.md) | _Clima · vento · umidade?_           | INT04                           |
| Simulation software runtime                                               | _Execução?_                          | AUT · adapters                  |
| Ad-hoc sun angle guess                                                    | **Forbidden**                        | INT03R1                         |

---

## Princípio Arquitetural Oficial

> _"Sol não é efeito visual. É conhecimento geométrico e energético formal — azimute, altitude, sombreamento, radiação — que governa orientação, fachada e conforto."_

---

## 1. POST-IT 07 — Coverage

| ID         | Topic                  | SOL ref              |
| ---------- | ---------------------- | -------------------- |
| **SOL-01** | Carta Solar            | `SOL_CHART`          |
| **SOL-02** | Diagrama Solar         | `SOL_DIAGRAM`        |
| **SOL-03** | Azimute                | `SOL_AZIMUTH`        |
| **SOL-04** | Altitude solar         | `SOL_ALTITUDE`       |
| **SOL-05** | Sombreamento           | `SOL_SHADE`          |
| **SOL-06** | Heliodon               | `SOL_HELIODON`       |
| **SOL-07** | Radiação               | `SOL_RAD`            |
| **SOL-08** | Fachadas               | `SOL_FACADE`         |
| **SOL-09** | Brises                 | `SOL_SHADING_DEVICE` |
| **SOL-10** | Eficiência Energética  | `SOL_EFF`            |
| **SOL-11** | Conforto Térmico solar | `SOL_THERMAL`        |
| **SOL-12** | Orientação             | `SOL_ORIENT`         |
| **SOL-13** | Latitude               | `SOL_LAT`            |
| **SOL-14** | Longitude              | `SOL_LON`            |
| **SOL-15** | Estudos Anuais         | `SOL_ANNUAL`         |
| **SOL-16** | Estudos horários       | `SOL_HOURLY`         |

**INT03R2:** All SOL-* **must** register ontology + criteria.

---

## 2. Ontologia (`SOL_ONT_*`)

```
SolarKnowledge (root)
├── SolarPosition       # azimuth · altitude · sun path
├── SolarChart          # carta solar · diagram
├── ShadingAnalysis     # shadow · obstruction · hours
├── RadiationModel      # direct · diffuse · global
├── FacadeSolar         # orientation · WWR · exposure
├── ShadingDevice       # brise · louvre · overhang
├── EnergyPerformance   # solar gain · cooling load hint
├── ThermalComfort      # overheating risk · passive
└── StudyScope          # annual · hourly · date · time
```

**INT03R3:** Latitude · longitude **mandatory** on every solar study envelope.

**INT03R4:** Timezone **must** be declared for hourly studies.

---

## 3. Conceitos · Vocabulário · Critérios

### 3.1 Sun path parameters

| Parameter   | Unit    | Range              |
| ----------- | ------- | ------------------ |
| Azimuth     | degrees | 0–360 from North   |
| Altitude    | degrees | 0–90 above horizon |
| Declination | degrees | seasonal           |
| Hour angle  | degrees | time-based         |

### 3.2 Shading metrics

| Metric            | Description                       |
| ----------------- | --------------------------------- |
| **Shading hours** | Hours sun blocked per facade/date |
| **Shadow angle**  | Obstruction elevation             |
| **FSV**           | Facade sun exposure fraction      |

### 3.3 Criteria (`SOL_CR_*`)

| ID         | Criterion                     | Example                     |
| ---------- | ----------------------------- | --------------------------- |
| SOL-CR-001 | Min winter sun hours — living | ≥ 3h Jun 21                 |
| SOL-CR-002 | Max summer overheating risk   | facade solar gain threshold |
| SOL-CR-003 | Brise depth vs orientation    | equator-facing depth rule   |
| SOL-CR-004 | WWR vs orientation            | N facade ≤ 40% typical      |
| SOL-CR-005 | Annual radiation study        | required at schematic+      |

### 3.4 Vocabulary (sample)

| PT           | EN                 | SOL_VOC     |
| ------------ | ------------------ | ----------- |
| carta solar  | sun chart          | SOL-VOC-001 |
| heliodon     | heliodon           | SOL-VOC-002 |
| brise soleil | sun shading device | SOL-VOC-003 |
| insolação    | insolation         | SOL-VOC-004 |

**INT03R5:** Heliodon parameters **must** match latitude declared.

**INT03R6:** Shading claims **must** cite obstruction geometry ref or survey.

---

## 4. Estudos Anuais vs Horários

| Study type   | Scope                                                  | Phase               |
| ------------ | ------------------------------------------------------ | ------------------- |
| **Annual**   | Sun path · cumulative radiation · orientation strategy | concept · schematic |
| **Hourly**   | Specific dates · shadow cast · brise sizing            | DD · CD             |
| **Seasonal** | Solstices · equinoxes                                  | all phases          |

**INT03R7:** Concept phase **requires** annual study minimum.

**INT03R8:** Brise sizing **requires** hourly solstice study.

---

## 5. Validação

```
Solar study / claim
    ↓ Lat/lon · timezone
    ↓ SOL_VOC
    ↓ Position math consistency
    ↓ SOL_CR criteria
    ↓ SOL_VAL report
```

**INT03R9:** Invalid sun position math → fail.

**INT03R10:** Missing orientation on facade analysis → fail.

---

## 6. Mermaid

### 6.1 Solar intelligence flow

```mermaid
flowchart TB
    subgraph Input["Inputs"]
        LAT[Latitude · Longitude]
        TER[INT02 Aspect · Context]
        FAC[Facade Geometry Intent]
    end
    subgraph SOL["INT-03 Solar"]
        PATH[Sun Path · Az/Alt]
        CHART[Carta · Diagrama Solar]
        SHADE[Shading · Heliodon]
        RAD[Radiation]
    end
    subgraph Output["Consumers"]
        ORIENT[Orientation Strategy]
        BRISE[Brise Design]
        DEC[DEC01 · AIL]
        INT04[INT04 Climate]
    end
    Input --> PATH
    PATH --> CHART
    PATH --> SHADE
    SHADE --> RAD
    SOL --> Output
```

### 6.2 Annual vs hourly

```mermaid
flowchart LR
    A[Annual Study] --> STRAT[Orientation Strategy]
    H[Hourly Study] --> DET[Brise · Shading Detail]
    STRAT --> DEC[Decision]
    DET --> DEC
```

---

## 7. Rules — INT03R1–INT03R50

| Rule         | Statement                                                           |
| ------------ | ------------------------------------------------------------------- |
| **INT03R1**  | Ad-hoc solar claims **forbidden** — SOL ontology only.              |
| **INT03R2**  | POST-IT 07 topics **must** register.                                |
| **INT03R3**  | Lat/lon **mandatory** on study envelope.                            |
| **INT03R4**  | Timezone **mandatory** for hourly studies.                          |
| **INT03R5**  | Heliodon **must** match latitude.                                   |
| **INT03R6**  | Shading **must** cite obstruction ref.                              |
| **INT03R7**  | Concept **requires** annual study minimum.                          |
| **INT03R8**  | Brise sizing **requires** hourly solstice study.                    |
| **INT03R9**  | Invalid sun math → fail.                                            |
| **INT03R10** | Missing facade orientation → fail.                                  |
| **INT03R11** | Carta solar **must** use North reference declared.                  |
| **INT03R12** | Diagrama solar **must** declare projection type.                    |
| **INT03R13** | Radiation values **must** cite climate data source.                 |
| **INT03R14** | SOL feeds INT04 bioclimatic — ref mandatory.                        |
| **INT03R15** | INT02 aspect **preferred** input for orientation.                   |
| **INT03R16** | LLM **never** invents sun angles.                                   |
| **INT03R17** | WWR claims **must** pair with orientation.                          |
| **INT03R18** | Overheating risk **triggers** DEC Human Review when high.           |
| **INT03R19** | Passive strategy **must** reference SOL_CR.                         |
| **INT03R20** | Energy efficiency claims **must** separate solar vs HVAC.           |
| **INT03R21** | Thermal comfort solar **advisory** — not PMV certification.         |
| **INT03R22** | Annual + hourly **must not** contradict — resolve or flag.          |
| **INT03R23** | Shading device **must** declare type in SOL_VOC.                    |
| **INT03R24** | Facade solar study **per cardinal exposure** minimum.               |
| **INT03R25** | SOL Knowledge Package **versioned**.                                |
| **INT03R26** | SOL **syncs** to KGA.                                               |
| **INT03R27** | AIL **may** reference SOL study id.                                 |
| **INT03R28** | Validation reports **retained**.                                    |
| **INT03R29** | Failed SOL validation **blocks** orientation DEC auto-commit.       |
| **INT03R30** | Equator-facing **enhanced** criteria set — project lat ±15°.        |
| **INT03R31** | High-rise **requires** mutual shading analysis.                     |
| **INT03R32** | Retrofit **must** declare existing brise condition.                 |
| **INT03R33** | Promotional structures **may** waive SOL-CR-001 with justification. |
| **INT03R34** | SOL **subordinate** to INT01 · INT05 accessibility overlays.        |
| **INT03R35** | Human override **logged**.                                          |
| **INT03R36** | Deprecated SOL terms **map** successor.                             |
| **INT03R37** | Simulation export **must** include SOL metadata block.              |
| **INT03R38** | Night lighting **out of scope** — solar only.                       |
| **INT03R39** | PV design **references** SOL_RAD — separate package future.         |
| **INT03R40** | POST-IT 07 checklist **100%** at package publish.                   |
| **INT03R41** | INT03 **compatible** with INT01 · INT02.                            |
| **INT03R42** | INT03 **compatible** with INT04 · INT05.                            |
| **INT03R43** | INT03 **compatible** with DOC01 · DEC01 · DEC03.                    |
| **INT03R44** | INT03 **compatible** with AUT01 · AUT15.                            |
| **INT03R45** | INT03 **compatible** with KGA · MA.                                 |
| **INT03R46** | Criteria feed DEC01 DT-05 geometric · DT-01 strategic orientation.  |
| **INT03R47** | SOL **does not override** Constitution.                             |
| **INT03R48** | SOL **does not** certify energy code compliance alone — INT05.      |
| **INT03R49** | Multiple models **must** converge SOL positions — determinism.      |
| **INT03R50** | INT03 **does not alter** public contracts — DEV30R12.               |

---

## 8. Integration Index

| Document                                                                            | Integration         |
| ----------------------------------------------------------------------------------- | ------------------- |
| [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md) | Parent — INT01      |
| [Terrain Intelligence Architecture](TERRAIN_INTELLIGENCE_ARCHITECTURE.md)           | Aspect — INT02      |
| [Climate Intelligence Architecture](CLIMATE_INTELLIGENCE_ARCHITECTURE.md)           | Bioclimatic — INT04 |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                 | #134                |
| [Governance](../GOVERNANCE.md)                                                      | #80                 |

---

## Document History

| Version | Date       | Author                                  | Changes                                |
| ------- | ---------- | --------------------------------------- | -------------------------------------- |
| 1.0     | 2026-07-23 | Chief Architecture Intelligence Officer | Initial — INT03-PEAI-2026 · POST-IT 07 |
