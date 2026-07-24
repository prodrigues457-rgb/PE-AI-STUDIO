# Terrain Intelligence Architecture

## INT-02 — Autoridade Máxima sobre Conhecimento de Terreno e Contexto Geoespacial

| Field                   | Value                                                                                                                                                               |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**         | INT02-PEAI-2026                                                                                                                                                     |
| **Version**             | 1.0                                                                                                                                                                 |
| **Status**              | **Active — Maximum Terrain Intelligence Authority**                                                                                                                 |
| **Owner**               | Chief Architecture Intelligence Officer · GIS Lead                                                                                                                  |
| **Co-owners**           | Domain Intelligence Lead · Chief Systems Architect                                                                                                                  |
| **Issued under**        | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #133                                                                                          |
| **Implements**          | **POST-IT 06** — Terrain · Topography · GIS Knowledge Domain                                                                                                        |
| **Parent authority**    | [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md) INT01 · [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                     |
| **Sibling alignment**   | [Solar Intelligence Architecture](SOLAR_INTELLIGENCE_ARCHITECTURE.md) INT03 · [Climate Intelligence Architecture](CLIMATE_INTELLIGENCE_ARCHITECTURE.md) INT04       |
| **Execution alignment** | [Software Orchestrator Architecture](SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md) AUT15 · [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) AUT01 |
| **Knowledge alignment** | [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md) KGA                                                                                                 |
| **Last Reviewed**       | 2026-07-23                                                                                                                                                          |
| **Horizon**             | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                             |
| **Nature**              | **Terrain intelligence** — geospatial knowledge · analysis criteria — not GIS runtime                                                                               |

**Autoridade:** Este documento estabelece **oficialmente** a Terrain Intelligence do PE AI Studio — **implementação directa do POST-IT 06**.

Define todo o **conhecimento de terreno, topografia, modelos digitais, hidrologia, geotecnia conceitual e análise espacial** utilizado pela plataforma — independente de QGIS, Rhino ou qualquer software específico.

**Nenhum subsistema analisará, representará ou validará terreno fora da ontologia definida neste documento.**

---

## Distinção inviolável

| Documento                                                                           | Pergunta                                     | Escopo                                 |
| ----------------------------------------------------------------------------------- | -------------------------------------------- | -------------------------------------- |
| **Terrain Intelligence (este doc)**                                                 | _O que é conhecimento válido sobre terreno?_ | Ontology · criteria · datasets — INT02 |
| [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md) | _Conhecimento arquitectónico geral?_         | INT01 parent                           |
| [Solar Intelligence Architecture](SOLAR_INTELLIGENCE_ARCHITECTURE.md)               | _Conhecimento solar?_                        | INT03                                  |
| [Climate Intelligence Architecture](CLIMATE_INTELLIGENCE_ARCHITECTURE.md)           | _Conhecimento climático?_                    | INT04                                  |
| QGIS / Rhino terrain ops                                                            | _Execução?_                                  | AUT15 · platform adapters              |
| Ad-hoc DEM analysis                                                                 | _Análise improvisada?_                       | **Forbidden** — INT02R1                |

---

## Princípio Arquitetural Oficial

> _"Terreno não é mesh. É conhecimento geoespacial formal — elevação, declividade, drenagem, geotecnia — que precede qualquer massing ou corte de plataforma."_

---

## 1. Objectives e Escopo

| #      | Objective                                     | Success criterion               |
| ------ | --------------------------------------------- | ------------------------------- |
| **O1** | Ontologia completa terreno · GIS              | TER_ONT_* · POST-IT 06 coverage |
| **O2** | Critérios análise topográfica                 | Slope · cut/fill · drainage     |
| **O3** | Vocabulário MDT · MDE · TIN · raster · vector | TER_VOC_*                       |
| **O4** | Integração INT01 · INT03 · INT04 · DEC · AUT  | INT02R46–R50                    |
| **O5** | Validação datasets · CRS · resolução          | TER_VAL_*                       |

| In scope                            | Out of scope                      |
| ----------------------------------- | --------------------------------- |
| Topografia · MDT/MDE · TIN · curvas | QGIS plugin code                  |
| Declividade · orientação · taludes  | Geotechnical engineering sign-off |
| Corte · aterro · volumes · bacias   | LiDAR acquisition hardware        |
| Drenagem · hidrologia conceitual    | Real-time hydrological simulation |
| GIS · SIG · cartografia · satélite  | SRTM/Topodata download infra      |
| LiDAR · raster · vector semantics   | AUT execution                     |

---

## 2. POST-IT 06 — Coverage Map

| ID         | Topic                                | TER ref           | Data type                 |
| ---------- | ------------------------------------ | ----------------- | ------------------------- |
| **TER-01** | Topografia                           | `TER_TOPO`        | survey · model            |
| **TER-02** | MDT (Modelo Digital de Terreno)      | `TER_MDT`         | raster                    |
| **TER-03** | MDE (Modelo Digital de Elevação)     | `TER_MDE`         | raster                    |
| **TER-04** | TIN (Triangulated Irregular Network) | `TER_TIN`         | vector mesh               |
| **TER-05** | Curvas de nível                      | `TER_CONTOUR`     | vector                    |
| **TER-06** | Declividade                          | `TER_SLOPE`       | derived raster            |
| **TER-07** | Orientação (aspect)                  | `TER_ASPECT`      | derived raster            |
| **TER-08** | Taludes                              | `TER_SLOPE_CLASS` | classification            |
| **TER-09** | Volumes                              | `TER_VOLUME`      | cut · fill · net          |
| **TER-10** | Corte                                | `TER_CUT`         | earthwork                 |
| **TER-11** | Aterro                               | `TER_FILL`        | earthwork                 |
| **TER-12** | Bacias hidrográficas                 | `TER_BASIN`       | vector · raster           |
| **TER-13** | Drenagem                             | `TER_DRAIN`       | network                   |
| **TER-14** | Hidrologia conceitual                | `TER_HYDRO`       | flow · accumulation       |
| **TER-15** | Geotecnia conceitual                 | `TER_GEO`         | soil class · bearing hint |
| **TER-16** | GIS / SIG                            | `TER_GIS`         | framework                 |
| **TER-17** | QGIS (adapter ref)                   | `TER_QGIS`        | SW-GIS mapping            |
| **TER-18** | LiDAR                                | `TER_LIDAR`       | point cloud source        |
| **TER-19** | Topodata                             | `TER_TOPODATA`    | BR dataset ref            |
| **TER-20** | SRTM                                 | `TER_SRTM`        | global DEM ref            |
| **TER-21** | Raster                               | `TER_RASTER`      | grid semantics            |
| **TER-22** | Vetores                              | `TER_VECTOR`      | feature semantics         |
| **TER-23** | Cartografia                          | `TER_MAP`         | base map                  |
| **TER-24** | Imagens de Satélite                  | `TER_SAT`         | imagery                   |
| **TER-25** | Análises espaciais                   | `TER_SPA`         | overlay · buffer · zonal  |
| **TER-26** | Modelos digitais                     | `TER_DM`          | unified digital model     |

**INT02R2:** All TER-* topics **must** have ontology entry + validation rules.

---

## 3. Ontologia (`TER_ONT_*`)

```
TerrainKnowledge (root)
├── ElevationModel      # MDT · MDE · TIN · LiDAR
├── TopographicFeature  # contour · slope · aspect
├── Earthwork           # cut · fill · volume · balance
├── Hydrology           # basin · drainage · flow
├── GeotechnicalConcept # soil · bearing · stability class
├── GeospatialLayer     # raster · vector · CRS
├── SpatialAnalysis     # overlay · buffer · watershed
└── DataSource          # SRTM · Topodata · survey · satellite
```

### 3.1 Core entities

| Entity               | Key attributes                                        |
| -------------------- | ----------------------------------------------------- |
| **ElevationModel**   | resolution · vertical_datum · CRS · source · accuracy |
| **SlopeMap**         | min/max slope · class breaks · units (%)              |
| **CutFillBalance**   | cut_m³ · fill_m³ · net · platform_level               |
| **DrainageNetwork**  | flow_direction · accumulation · outlets               |
| **Basin**            | area · perimeter · time_of_concentration hint         |
| **GeotechnicalZone** | soil_class · recommendation · confidence              |

**INT02R3:** CRS **must** be explicit on every geospatial entity — WGS84 or SIRGAS2000 declared.

**INT02R4:** Vertical datum **must** be declared — geoid · orthometric · ellipsoidal.

---

## 4. Taxonomia · Conceitos · Vocabulário

### 4.1 Slope classification (default)

| Class        | Slope % | Buildability                |
| ------------ | ------- | --------------------------- |
| **Flat**     | 0–3     | Optimal                     |
| **Gentle**   | 3–8     | Good                        |
| **Moderate** | 8–15    | Requires design             |
| **Steep**    | 15–30   | Taludes · retaining         |
| **Critical** | >30     | Restricted · geotech review |

### 4.2 Controlled vocabulary (sample)

| Term PT                       | Term EN               | TER_VOC     |
| ----------------------------- | --------------------- | ----------- |
| curva de nível                | contour line          | TER-VOC-001 |
| declividade                   | slope                 | TER-VOC-002 |
| cota de plataforma            | platform elevation    | TER-VOC-003 |
| balanço de movimento de terra | cut-fill balance      | TER-VOC-004 |
| bacía hidrográfica            | watershed basin       | TER-VOC-005 |
| modelo digital de terreno     | digital terrain model | TER-VOC-006 |

**INT02R5:** Production terrain claims **must** use TER_VOC terms.

---

## 5. Critérios · Boas Práticas · Relações

### 5.1 Criteria (`TER_CR_*`)

| ID         | Criterion           | Example                   |
| ---------- | ------------------- | ------------------------- |
| TER-CR-001 | Max slope buildable | ≤ 15% without retaining   |
| TER-CR-002 | Cut-fill ratio      | net balance ±10% target   |
| TER-CR-003 | Min drainage slope  | ≥ 0.5% paved · ≥ 2% green |
| TER-CR-004 | LiDAR resolution    | ≤ 0.5m for detail design  |
| TER-CR-005 | SRTM suitability    | concept only — not detail |

### 5.2 Best practices (`TER_BP_*`)

| ID         | Practice                                     |
| ---------- | -------------------------------------------- |
| TER-BP-001 | Always validate CRS before overlay           |
| TER-BP-002 | Prefer survey MDT over SRTM for DD           |
| TER-BP-003 | Model drainage before earthwork balance      |
| TER-BP-004 | Document vertical datum in every deliverable |

### 5.3 Relations

| Relation         | Example                            |
| ---------------- | ---------------------------------- |
| **derives_from** | SlopeMap derives_from MDT          |
| **feeds**        | MDT feeds CutFillAnalysis          |
| **constrains**   | Basin constrains platform location |
| **overlays**     | Cartography overlays Satellite     |

**INT02R6:** Criteria feed DEC01 when earthwork decisions — DT-05 geometric.

---

## 6. Validação

```
Terrain dataset / analysis claim
    ↓ CRS validator
    ↓ Resolution · datum check
    ↓ TER_VOC vocabulary
    ↓ TER_CR criteria
    ↓ TER_VAL report
```

| Level | Check                  |
| ----- | ---------------------- |
| L1    | Schema · CRS present   |
| L2    | Vocabulary             |
| L3    | Resolution vs phase    |
| L4    | Criteria · cut/fill    |
| L5    | Human Review — geotech |

**INT02R7:** SRTM-only at DD phase → validation warning · Human Review.

**INT02R8:** Missing CRS → validation **fail**.

---

## 7. Mermaid

### 7.1 Terrain knowledge stack

```mermaid
flowchart TB
    subgraph Sources["Data Sources"]
        LIDAR[LiDAR]
        SRTM[SRTM]
        TOPO[Topodata]
        SURVEY[Survey]
        SAT[Satellite]
    end
    subgraph Models["Digital Models"]
        MDT[MDT]
        MDE[MDE]
        TIN[TIN]
    end
    subgraph Analysis["Analysis"]
        SLOPE[Slope · Aspect]
        VOL[Cut · Fill · Volume]
        HYD[Drainage · Basins]
        GEO[Geotech Concept]
    end
    subgraph INT02["INT-02 Terrain Intelligence"]
        ONT[Ontology · Criteria]
    end
    Sources --> Models
    Models --> Analysis
    Analysis --> ONT
    ONT --> DEC[DEC01 · AUT15 QGIS]
```

### 7.2 Earthwork flow

```mermaid
flowchart LR
    MDT[MDT] --> PLAT[Platform Level]
    PLAT --> CUT[Cut Volume]
    PLAT --> FILL[Fill Volume]
    CUT --> BAL[Balance]
    FILL --> BAL
    BAL --> VAL{TER_CR pass?}
    VAL -->|Yes| AIL[AIL Operation]
    VAL -->|No| HR[Human Review]
```

---

## 8. Rules — INT02R1–INT02R50

| Rule         | Statement                                                           |
| ------------ | ------------------------------------------------------------------- |
| **INT02R1**  | Ad-hoc terrain analysis **forbidden** — TER ontology only.          |
| **INT02R2**  | All POST-IT 06 topics **must** register in TER ontology.            |
| **INT02R3**  | CRS **must** be explicit on every geospatial entity.                |
| **INT02R4**  | Vertical datum **must** be declared.                                |
| **INT02R5**  | Production claims **must** use TER_VOC.                             |
| **INT02R6**  | Earthwork criteria feed DEC01 DT-05.                                |
| **INT02R7**  | SRTM-only at DD → warning · Human Review.                           |
| **INT02R8**  | Missing CRS → validation fail.                                      |
| **INT02R9**  | LiDAR point cloud **must** cite acquisition date.                   |
| **INT02R10** | TIN **must** declare edge constraints.                              |
| **INT02R11** | Contour interval **must** match scale · phase.                      |
| **INT02R12** | Cut/fill **must** publish net balance.                              |
| **INT02R13** | Drainage analysis **before** platform finalization — TER-BP-003.    |
| **INT02R14** | Basin delineation **must** preserve outlet refs.                    |
| **INT02R15** | Geotechnical concepts **advisory only** — not engineering sign-off. |
| **INT02R16** | QGIS referenced as adapter — not ontology owner.                    |
| **INT02R17** | Raster **must** declare cell size · NoData.                         |
| **INT02R18** | Vector **must** declare geometry type · topology rules.             |
| **INT02R19** | Satellite imagery **must** cite sensor · date · cloud cover.        |
| **INT02R20** | Spatial overlay **must** verify CRS match.                          |
| **INT02R21** | Slope classes **use** §4.1 defaults unless project override.        |
| **INT02R22** | Aspect feeds INT03 solar — handoff ref mandatory.                   |
| **INT02R23** | Elevation feeds INT04 microclimate — ref mandatory.                 |
| **INT02R24** | Topodata preferred over SRTM for BR projects — concept+             |
| **INT02R25** | LLM **never** invents elevation values.                             |
| **INT02R26** | Terrain Knowledge Package **versioned** semver.                     |
| **INT02R27** | TER graph **syncs** to KGA — INT01R21 aligned.                      |
| **INT02R28** | AIL geometry_intent **may** reference TER entities — abstract only. |
| **INT02R29** | AUT15 SW-GIS **consumes** validated TER analysis — not raw claims.  |
| **INT02R30** | Steep slope (>30%) → Human Review before build commitment.          |
| **INT02R31** | Cut > 5000 m³ → Human Review L4.                                    |
| **INT02R32** | Hydrology **must not** claim flood certification — conceptual only. |
| **INT02R33** | Cartography **must** cite source · license.                         |
| **INT02R34** | Deprecated datasets **must** map successor.                         |
| **INT02R35** | Multi-source DEM **must** declare merge method.                     |
| **INT02R36** | Platform level **must** reference benchmark.                        |
| **INT02R37** | Talude design **must** reference slope class.                       |
| **INT02R38** | INT02 **subordinate** to INT01 — no typology override.              |
| **INT02R39** | INT02 **feeds** INT03 aspect · shading context.                     |
| **INT02R40** | INT02 **feeds** INT04 wind · ventilation context.                   |
| **INT02R41** | Validation reports **retained** permanently.                        |
| **INT02R42** | Failed TER validation **blocks** massing AUT handoff.               |
| **INT02R43** | POST-IT 06 checklist **100%** before domain package publish.        |
| **INT02R44** | INT02 **does not override** Constitution · INT05 norms.             |
| **INT02R45** | Human override **logged** — advisory criteria.                      |
| **INT02R46** | INT02 **compatible** with INT01 · KGA · MA.                         |
| **INT02R47** | INT02 **compatible** with INT03 · INT04 · INT05.                    |
| **INT02R48** | INT02 **compatible** with DOC01 · DEC01 · DEC03.                    |
| **INT02R49** | INT02 **compatible** with AUT01 · AUT15.                            |
| **INT02R50** | INT02 **does not alter** public contracts — DEV30R12.               |

---

## 9. Integration Index

| Document                                                                            | Integration              |
| ----------------------------------------------------------------------------------- | ------------------------ |
| [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md) | Parent — INT01           |
| [Solar Intelligence Architecture](SOLAR_INTELLIGENCE_ARCHITECTURE.md)               | Aspect · shading — INT03 |
| [Climate Intelligence Architecture](CLIMATE_INTELLIGENCE_ARCHITECTURE.md)           | Microclimate — INT04     |
| [Software Orchestrator Architecture](SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md)         | SW-GIS — AUT15           |
| [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md)                     | KGA                      |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                 | #133                     |
| [Governance](../GOVERNANCE.md)                                                      | #79                      |

---

## Document History

| Version | Date       | Author                                             | Changes                                |
| ------- | ---------- | -------------------------------------------------- | -------------------------------------- |
| 1.0     | 2026-07-23 | Chief Architecture Intelligence Officer · GIS Lead | Initial — INT02-PEAI-2026 · POST-IT 06 |
