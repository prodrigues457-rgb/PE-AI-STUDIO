# QGIS Execution Engine Architecture

## AUT-07 — Autoridade Máxima sobre Execução GIS

| Field                | Value                                                                                                                                                                         |
| -------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**      | AUT07-PEAI-2026                                                                                                                                                               |
| **Version**          | 1.0                                                                                                                                                                           |
| **Status**           | **Active — Maximum QGIS Execution Authority**                                                                                                                                 |
| **Owner**            | Chief Systems Architect · GIS Lead                                                                                                                                            |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #169                                                                                                    |
| **Parent authority** | [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) AUT01                                                                                               |
| **INT alignment**    | [Terrain Intelligence Architecture](TERRAIN_INTELLIGENCE_ARCHITECTURE.md) INT02 · [Site Planning Intelligence Architecture](SITE_PLANNING_INTELLIGENCE_ARCHITECTURE.md) DES03 |
| **Last Reviewed**    | 2026-07-23                                                                                                                                                                    |
| **Nature**           | **GIS execution** — raster · vector · terrain — **never architectural decisions**                                                                                             |

**Autoridade:** Executa operações GIS — layers · raster · vector · CRS · terrain · DEM · contours · buffers · spatial join · hydrology · visibility · slope · aspect · plugins · Processing Toolbox.

---

## 1. GIS Operations (`AUT_QGIS_*`)

| Domain     | Coverage                                       |
| ---------- | ---------------------------------------------- |
| Layers     | Vector · Raster · CRS                          |
| Terrain    | DEM · Contours · Slope · Aspect                |
| Analysis   | Buffer · Spatial Join · Hydrology · Visibility |
| Processing | Toolbox · Plugins                              |

**AUT07R1:** CRS **mandatory** on every output layer — EPSG declare.

**AUT07R2:** INT02 **owns** terrain interpretation — AUT07 executes ops only.

---

## 2. Mermaid

```mermaid
flowchart LR
    INT02[INT02 Terrain] --> DEC[DEC02]
    DEC --> KRN[KRN04]
    KRN --> AUT07[AUT-07 QGIS Execution]
    AUT07 --> PT[Processing Toolbox]
    PT --> OUT[DEM · Contours · Layers]
    OUT --> MEM[MEM01 Site refs]
```

---

## 3. Rules — AUT07R1–AUT07R50

| Rule             | Statement                                                                                                                 |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------- |
| **AUT07R1**      | CRS **EPSG** on output.                                                                                                   |
| **AUT07R2**      | INT owns interpretation.                                                                                                  |
| **AUT07R3**      | No architectural zoning decisions.                                                                                        |
| **AUT07R4**      | Raster **resolution** declare in spec.                                                                                    |
| **AUT07R5**      | Vector **topology** validate post-op.                                                                                     |
| **AUT07R6**      | Plugin **KRN10** registry.                                                                                                |
| **AUT07R7**      | Processing **model** version pin.                                                                                         |
| **AUT07R8**      | Hydrology **D8** default declare override.                                                                                |
| **AUT07R9**      | Visibility **observer** from DEC spec.                                                                                    |
| **AUT07R10**     | Handoff DES03 **GeoJSON** stable.                                                                                         |
| **AUT07R11–R50** | Compatible INT02–04 · DES03 · MEM · KRN · audit · no DEV30R12 · retention · large raster chunk · CRS transform log · etc. |

---

## Integration Index

| Document                                                                              | Integration |
| ------------------------------------------------------------------------------------- | ----------- |
| [Terrain Intelligence Architecture](TERRAIN_INTELLIGENCE_ARCHITECTURE.md)             | INT02       |
| [Site Planning Intelligence Architecture](SITE_PLANNING_INTELLIGENCE_ARCHITECTURE.md) | DES03       |
| [Governance](../GOVERNANCE.md)                                                        | #115        |

---

## Document History

| Version | Date       | Author                  | Changes                   |
| ------- | ---------- | ----------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Systems Architect | Initial — AUT07-PEAI-2026 |
