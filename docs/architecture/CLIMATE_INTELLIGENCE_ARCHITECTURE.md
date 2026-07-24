# Climate Intelligence Architecture

## INT-04 — Autoridade Máxima sobre Conhecimento Climático e Bioclimático

| Field                 | Value                                                                                                                                                         |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**       | INT04-PEAI-2026                                                                                                                                               |
| **Version**           | 1.0                                                                                                                                                           |
| **Status**            | **Active — Maximum Climate Intelligence Authority**                                                                                                           |
| **Owner**             | Chief Architecture Intelligence Officer · Sustainability Lead                                                                                                 |
| **Co-owners**         | Domain Intelligence Lead · Chief AI Architect                                                                                                                 |
| **Issued under**      | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #135                                                                                    |
| **Implements**        | **POST-IT 08** — Climate · Bioclimatic · Comfort Knowledge Domain                                                                                             |
| **Parent authority**  | [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md) INT01                                                                     |
| **Sibling alignment** | [Terrain Intelligence Architecture](TERRAIN_INTELLIGENCE_ARCHITECTURE.md) INT02 · [Solar Intelligence Architecture](SOLAR_INTELLIGENCE_ARCHITECTURE.md) INT03 |
| **Last Reviewed**     | 2026-07-23                                                                                                                                                    |
| **Horizon**           | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                       |
| **Nature**            | **Climate intelligence** — bioclimatic knowledge · comfort criteria — not weather API runtime                                                                 |

**Autoridade:** Este documento estabelece **oficialmente** a Climate Intelligence — **implementação directa do POST-IT 08**.

Define conhecimento sobre **temperatura, umidade, ventos, rosa dos ventos, ventilação cruzada, conforto ambiental, ilhas de calor, microclima, precipitação, evaporação, bioclimatologia, estratégias passivas e eficiência** — independente de software ou estação meteorológica específica.

---

## Distinção inviolável

| Documento                                                                 | Pergunta                                 | Escopo               |
| ------------------------------------------------------------------------- | ---------------------------------------- | -------------------- |
| **Climate Intelligence (este doc)**                                       | _O que é conhecimento climático válido?_ | CLI ontology — INT04 |
| [Solar Intelligence Architecture](SOLAR_INTELLIGENCE_ARCHITECTURE.md)     | _Insolação · sombreamento?_              | INT03                |
| [Terrain Intelligence Architecture](TERRAIN_INTELLIGENCE_ARCHITECTURE.md) | _Topografia · drenagem?_                 | INT02                |
| Weather API / simulation runtime                                          | _Execução?_                              | AUT · adapters       |
| Ad-hoc climate assumptions                                                | **Forbidden**                            | INT04R1              |

---

## Princípio Arquitetural Oficial

> _"Clima não é previsão do tempo. É conhecimento bioclimático formal — vento, umidade, conforto, estratégias passivas — que governa forma, envelope e orientação."_

---

## 1. POST-IT 08 — Coverage

| ID         | Topic                | CLI ref          |
| ---------- | -------------------- | ---------------- |
| **CLI-01** | Temperatura          | `CLI_TEMP`       |
| **CLI-02** | Umidade              | `CLI_RH`         |
| **CLI-03** | Ventos               | `CLI_WIND`       |
| **CLI-04** | Rosa dos Ventos      | `CLI_WIND_ROSE`  |
| **CLI-05** | Ventilação Cruzada   | `CLI_CROSS_VENT` |
| **CLI-06** | Conforto Ambiental   | `CLI_COMFORT`    |
| **CLI-07** | Ilhas de Calor       | `CLI_UHI`        |
| **CLI-08** | Microclima           | `CLI_MICRO`      |
| **CLI-09** | Precipitação         | `CLI_PRECIP`     |
| **CLI-10** | Evaporação           | `CLI_EVAP`       |
| **CLI-11** | Bioclimatologia      | `CLI_BIO`        |
| **CLI-12** | Estratégias Passivas | `CLI_PASSIVE`    |
| **CLI-13** | Eficiência           | `CLI_EFF`        |

**INT04R2:** All CLI-* **must** register ontology + criteria.

---

## 2. Ontologia (`CLI_ONT_*`)

```
ClimateKnowledge (root)
├── ClimateZone           # Köppen · ASHRAE ref · local
├── TemperatureProfile    # dry bulb · range · design conditions
├── HumidityProfile       # RH · absolute · dew point
├── WindProfile           # speed · direction · rose
├── VentilationStrategy   # cross · stack · mechanical hint
├── ComfortModel          # thermal · adaptive · criteria
├── UrbanHeatIsland       # UHI intensity · mitigation
├── Microclimate          # site-specific modifier
├── PrecipitationProfile  # annual · intensity · season
├── BioclimaticStrategy   # passive · hybrid
└── EfficiencyTarget      # envelope · systems hint
```

**INT04R3:** Climate data **must** cite source · period · station or grid ref.

**INT04R4:** Design conditions **must** declare return period (typical · extreme).

---

## 3. Conceitos · Critérios · Vocabulário

### 3.1 Ventilation

| Concept           | Criterion hint                         |
| ----------------- | -------------------------------------- |
| Cross ventilation | Opening alignment ±45° prevailing wind |
| Stack ventilation | Atrium · shaft · height differential   |
| Mixed mode        | Passive primary · mechanical backup    |

### 3.2 Comfort (conceptual)

| Index                 | Use                        |
| --------------------- | -------------------------- |
| Adaptive comfort      | Context-dependent bounds   |
| Overheating hours     | Annual count threshold     |
| Humidity comfort band | RH 40–60% typical interior |

### 3.3 Criteria (`CLI_CR_*`)

| ID         | Criterion                       | Example                     |
| ---------- | ------------------------------- | --------------------------- |
| CLI-CR-001 | Prevailing wind facade openings | align within 45°            |
| CLI-CR-002 | Cross-ventilation path          | min two openings opposing   |
| CLI-CR-003 | UHI mitigation — site           | albedo · vegetation · shade |
| CLI-CR-004 | Design temp cooling             | 0.4% dry bulb declared      |
| CLI-CR-005 | Bioclimatic strategy declared   | passive before active       |

### 3.4 Passive strategies (`CLI_PASSIVE`)

| Strategy              | CLI ref       |
| --------------------- | ------------- |
| Shading (links INT03) | `CLI_P_SHADE` |
| Thermal mass          | `CLI_P_MASS`  |
| Natural ventilation   | `CLI_P_VENT`  |
| Evaporative cooling   | `CLI_P_EVAP`  |
| Insulation · envelope | `CLI_P_ENV`   |

**INT04R5:** Passive strategy **must** reference climate data evidence.

**INT04R6:** UHI claims **must** declare baseline · scenario.

---

## 4. Validação

```
Climate claim / study
    ↓ Source · period · location
    ↓ CLI_VOC
    ↓ Consistency INT02 · INT03
    ↓ CLI_CR criteria
    ↓ CLI_VAL report
```

**INT04R7:** Contradiction INT03 solar vs CLI comfort → flag · resolve.

**INT04R8:** Missing climate zone → warning · register zone.

---

## 5. Mermaid

### 5.1 Climate stack

```mermaid
flowchart TB
    subgraph Data["Climate Data"]
        TEMP[Temperature]
        RH[Humidity]
        WIND[Wind · Rose]
        PRECIP[Precipitation]
    end
    subgraph Analysis["INT-04"]
        BIO[Bioclimatology]
        COMF[Comfort]
        UHI[UHI · Microclimate]
        PASS[Passive Strategies]
    end
    subgraph Siblings["Siblings"]
        INT02[INT02 Terrain]
        INT03[INT03 Solar]
    end
    Data --> BIO
    INT02 --> UHI
    INT03 --> PASS
    BIO --> COMF
    PASS --> DEC[DEC01 · AIL]
```

### 5.2 Ventilation cross-check

```mermaid
flowchart LR
    ROSE[Rosa dos Ventos] --> PREV[Prevailing Direction]
    PREV --> OPEN[Opening Layout]
    OPEN --> CROSS{Cross Vent OK?}
    CROSS -->|Yes| CLI_CR_PASS[CLI-CR-002 pass]
    CROSS -->|No| REV[Design Review]
```

---

## 6. Rules — INT04R1–INT04R50

| Rule         | Statement                                                              |
| ------------ | ---------------------------------------------------------------------- |
| **INT04R1**  | Ad-hoc climate claims **forbidden** — CLI ontology only.               |
| **INT04R2**  | POST-IT 08 topics **must** register.                                   |
| **INT04R3**  | Climate data **must** cite source · period.                            |
| **INT04R4**  | Design conditions **must** declare return period.                      |
| **INT04R5**  | Passive strategy **must** cite climate evidence.                       |
| **INT04R6**  | UHI **must** declare baseline · scenario.                              |
| **INT04R7**  | INT03 contradiction → flag · resolve.                                  |
| **INT04R8**  | Missing climate zone → warning.                                        |
| **INT04R9**  | Wind rose **must** pair with opening strategy.                         |
| **INT04R10** | Cross ventilation **must** trace path geometry.                        |
| **INT04R11** | Microclimate **must** declare modifiers vs macro climate.              |
| **INT04R12** | Precipitation **must** inform drainage — INT02 handoff.                |
| **INT04R13** | Evaporation **must** cite method · data.                               |
| **INT04R14** | Bioclimatic chart **must** declare axes · zones.                       |
| **INT04R15** | Efficiency claims **must** separate passive vs active.                 |
| **INT04R16** | LLM **never** invents design temperatures.                             |
| **INT04R17** | Comfort **advisory** — not PMV/PPD certification alone.                |
| **INT04R18** | Ilha de calor **urban scale** — site mitigation required L3+.          |
| **INT04R19** | Humidity **must** pair with ventilation strategy.                      |
| **INT04R20** | CLI Knowledge Package **versioned**.                                   |
| **INT04R21** | CLI **syncs** to KGA.                                                  |
| **INT04R22** | Validation reports **retained**.                                       |
| **INT04R23** | Failed CLI validation **blocks** passive-only DEC commitment.          |
| **INT04R24** | Hospitalar **enhanced** ventilation criteria — INT-T05 ref.            |
| **INT04R25** | Industrial **enhanced** exhaust criteria — INT-T04 ref.                |
| **INT04R26** | Promotional **may** waive long-term comfort — event duration declared. |
| **INT04R27** | CLI **subordinate** INT01 · INT05 energy codes.                        |
| **INT04R28** | Human override **logged**.                                             |
| **INT04R29** | Deprecated CLI terms **map** successor.                                |
| **INT04R30** | Multi-year data **preferred** over single year.                        |
| **INT04R31** | Climate change scenario **optional** future extension field.           |
| **INT04R32** | Night purge ventilation **declare** strategy type.                     |
| **INT04R33** | Thermal mass **must** cite material · exposure.                        |
| **INT04R34** | AIL **may** reference CLI study id.                                    |
| **INT04R35** | POST-IT 08 checklist **100%** at publish.                              |
| **INT04R36** | INT04 **compatible** INT01 · INT02 · INT03.                            |
| **INT04R37** | INT04 **compatible** INT05 regulatory energy.                          |
| **INT04R38** | INT04 **compatible** DOC01 · DEC01 · DEC03.                            |
| **INT04R39** | INT04 **compatible** AUT01 · AUT15.                                    |
| **INT04R40** | INT04 **compatible** KGA · MA.                                         |
| **INT04R41** | Criteria feed DEC01 DT-01 · DT-05.                                     |
| **INT04R42** | CLI **does not override** Constitution.                                |
| **INT04R43** | CLI **does not** replace INT03 solar studies.                          |
| **INT04R44** | CLI **does not** certify code alone — INT05.                           |
| **INT04R45** | Deterministic comfort bounds **same inputs** — INT04R46 aligned.       |
| **INT04R46** | Same location + period → same design conditions.                       |
| **INT04R47** | Coastal projects **declare** salt · corrosion zone.                    |
| **INT04R48** | Highland projects **declare** altitude correction.                     |
| **INT04R49** | CLI feeds INT03 overheating cross-check.                               |
| **INT04R50** | INT04 **does not alter** public contracts — DEV30R12.                  |

---

## 7. Integration Index

| Document                                                                            | Integration              |
| ----------------------------------------------------------------------------------- | ------------------------ |
| [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md) | Parent — INT01           |
| [Terrain Intelligence Architecture](TERRAIN_INTELLIGENCE_ARCHITECTURE.md)           | Drainage · micro — INT02 |
| [Solar Intelligence Architecture](SOLAR_INTELLIGENCE_ARCHITECTURE.md)               | Shading · gain — INT03   |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                 | #135                     |
| [Governance](../GOVERNANCE.md)                                                      | #81                      |

---

## Document History

| Version | Date       | Author                                  | Changes                                |
| ------- | ---------- | --------------------------------------- | -------------------------------------- |
| 1.0     | 2026-07-23 | Chief Architecture Intelligence Officer | Initial — INT04-PEAI-2026 · POST-IT 08 |
