# Site Intelligence Engine

## Motor de Inteligência de Sítio — PE AI Studio

| Field             | Value                                                                                                                                                                                                                                                                                       |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**   | SIE-PEAI-2026                                                                                                                                                                                                                                                                               |
| **Version**       | 1.0                                                                                                                                                                                                                                                                                         |
| **Status**        | **Active — Official Territorial Intelligence Authority**                                                                                                                                                                                                                                    |
| **Owner**         | Chief AI Architect                                                                                                                                                                                                                                                                          |
| **Parent**        | [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) · pre-design territorial layer                                                                                                                                                                                                    |
| **Dependencies**  | [Environmental Intelligence Engine](ENVIRONMENTAL_INTELLIGENCE_ENGINE.md) · [Context Engine](CONTEXT_ENGINE.md) · [Knowledge Graph](KNOWLEDGE_GRAPH.md) · [Regulatory Intelligence Engine](REGULATORY_INTELLIGENCE_ENGINE.md) · [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md) |
| **Last Reviewed** | 2026-07-23                                                                                                                                                                                                                                                                                  |
| **Horizon**       | Permanent                                                                                                                                                                                                                                                                                   |
| **Nature**        | **Site reasoning specification** — no code, no GIS software, no algorithms                                                                                                                                                                                                                  |

**Autoridade:** Este documento define **como a IA compreende terrenos e locais antes de iniciar qualquer projecto** — raciocínio territorial, análise multi-critério e proposta de implantação optimizada. Responsável por **toda inteligência territorial** do PE AI Studio.

**Regra inviolável:** O Site Intelligence Engine **compreende e propõe** — o arquitecto **valida dados de campo, confirma estratégia e autoriza implantação**. Modelos de terreno são **referência analítica**, não verdade de domínio até confirmados ([Constitution](../00_Constitution.md) §4).

**O que este documento NÃO é:**

- Não escreve código, plugins GIS ou integrações API
- Não descreve softwares de topografia, drone ou simulação solar
- Não substitui levantamento topográfico profissional nem estudos geológicos/hidrológicos oficiais
- Não aprova implantação perante prefeitura — integra [Regulatory Intelligence Engine](REGULATORY_INTELLIGENCE_ENGINE.md)
- Não gera geometria canónica — entrega **Site Strategy** e **Optimized Implantation** cognitivos para [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md)

**Posição no pipeline:** Site Intelligence **precede** decisões de design espacial — _site before massing_.

---

## Official Artifacts

| Artefacto                  | Definição                                                                            |
| -------------------------- | ------------------------------------------------------------------------------------ |
| **Site Model**             | Modelo cognitivo integrado do local — container de todos os sub-modelos e perfis     |
| **Terrain Model**          | Modelo topográfico interpretado — cotas, declives, orientações, zonas constructíveis |
| **Solar Model**            | Modelo de insolação e sombras — trajetória solar, horas sol, obstruções              |
| **Wind Model**             | Modelo eólico — ventos predominantes, conforto, ventilação cruzada                   |
| **Hydrology Model**        | Modelo hídrico — drenagem, bacias, recursos, risco alagamento                        |
| **Climate Profile**        | Perfil climático — temperatura, chuva, umidade, conforto bioclimático                |
| **Topographic Profile**    | Perfil topográfico sintético — declividade, aspecto, curvas de nível interpretadas   |
| **Site Analysis**          | Análise consolidada — oportunidades, constraints, riscos, dados                      |
| **Site Strategy**          | Estratégia de abordagem ao sítio — princípios de implantação, zonas preferenciais    |
| **Optimized Implantation** | Proposta de implantação optimizada multi-critério — candidata a aprovação humana     |

**Pipeline:**

```
Dados territoriais (MDT, DWG, nuvem, clima…)
    → Site Intelligence (interpret, model, analyze)
    → Site Analysis + Site Strategy
    → Optimized Implantation
    → Human approval → [Spatial Intelligence Engine](SPATIAL_INTELLIGENCE_ENGINE.md) → Design Intelligence (DIE)
    → Regulatory (CO, recuos, zoneamento)
```

---

## 1. Site Mission

O Site Intelligence Engine existe para **compreender o local antes do projecto** — transformar dados territoriais heterogéneos em **raciocínio situado** que informa a melhor implantação possível, com trade-offs explícitos entre topografia, sol, vento, água, contexto urbano, custo de terraplenagem e programa.

A missão não é desenhar edifício. É **ler o terreno**, **modelar o sítio cognitivamente**, **analisar oportunidades e riscos**, **optimizar implantação multi-critério**, e **entregar ao arquitecto** material suficiente para iniciar design com autoria preservada.

**Entregáveis cognitivos:**

- Site Model integrado
- Sub-modelos: Terrain, Solar, Wind, Hydrology
- Climate Profile + Topographic Profile
- Site Analysis + Site Strategy
- Optimized Implantation (alternativas comparáveis)
- Integração com DIE Spatial Intent e Regulatory constraints

**Inputs compreendidos (sem prescrever software):**

| Categoria      | Formatos / dados                                                            |
| -------------- | --------------------------------------------------------------------------- |
| **Topografia** | Curvas de nível, MDT, MDS, LandXML, DWG topográfico, nuvem de pontos, drone |
| **Orientação** | Norte verdadeiro, norte magnético — declaração explícita                    |
| **Solar**      | Carta solar, insolação anual, sombras, horas sol                            |
| **Vento**      | Ventos predominantes, rosas dos ventos                                      |
| **Ambiente**   | Vistas, vegetação, recursos hídricos                                        |
| **Subsolo**    | Solo, geologia (quando disponível)                                          |
| **Hidráulica** | Drenagem, pluvial, APP se aplicável                                         |
| **Obra**       | Cortes, aterros, custos terraplenagem (estimativa conceptual)               |
| **Urbano**     | Contexto, vizinhança, acessos                                               |

---

## 2. Site Principles

| #        | Princípio                                 | Comportamento                                                     |
| -------- | ----------------------------------------- | ----------------------------------------------------------------- |
| **SP1**  | **Site before building**                  | Análise territorial precede massing e layout                      |
| **SP2**  | **Data has provenance**                   | Toda cota, declive ou rosa ventos liga à fonte                    |
| **SP3**  | **True north matters**                    | Orientação solar/eólica referenciada a norte verdadeiro declarado |
| **SP4**  | **Terrain is opportunity and constraint** | Declive não é obstáculo apenas — informa implantação              |
| **SP5**  | **Multi-criteria honesty**                | Optimização expõe trade-offs — nunca solução única silenciosa     |
| **SP6**  | **Regulatory overlay**                    | CO, PD, zoneamento filtram Optimized Implantation                 |
| **SP7**  | **Professional data boundary**            | Lacuna geológica/hidrológica → assumption — não inventar          |
| **SP8**  | **Earthwork awareness**                   | Cortes/aterros e custo conceptual na estratégia                   |
| **SP9**  | **Views and landscape are assets**        | Vistas preserváveis — constraints positivos                       |
| **SP10** | **Human validates site**                  | Site Strategy e Implantation — aprovação humana antes DIE final   |

---

## 3. Geographic Intelligence

**Função:** Situar o **local no mundo** — coordenadas, jurisdição, macro-contexto.

### 3.1 Geographic dimensions

| Dimensão                  | Conteúdo                                  |
| ------------------------- | ----------------------------------------- |
| **Coordinates**           | Lat/long, UTM, sistema local projecto     |
| **Jurisdiction**          | Município, estado, país — link Regulatory |
| **Macro-climate zone**    | Köppen ou equivalente conceptual          |
| **Seismic / hazard zone** | Se dados disponíveis — flag only          |
| **Access network**        | Vias principais, distâncias urbanas       |
| **Site boundary**         | Perímetro parcela — fechado ou draft      |

### 3.2 Geographic → Regulatory

Geographic Intelligence activa **Regulatory Context** — CO, PD, zoneamento ([Regulatory Intelligence Engine](REGULATORY_INTELLIGENCE_ENGINE.md)).

### 3.3 Promotional / temporary sites

Feiras, eventos — geographic inclui **venue**, **pavilhão**, **período** — terreno = piso existente + restrições carga.

---

## 4. Topographic Intelligence

**Função:** Compreender **topografia** — curvas de nível, MDT, MDS, declives, aspectos.

### 4.1 Input interpretation (cognitivo)

| Input               | O que a IA extrai                                        |
| ------------------- | -------------------------------------------------------- |
| **Curvas de nível** | Cotas, intervalo, densidade → declividade inferida       |
| **MDT**             | Modelo digital terreno — superfície bare earth           |
| **MDS**             | Superfície com vegetação/edificações — distinguir de MDT |
| **LandXML**         | Superfície + breaklines + boundaries                     |
| **DWG topográfico** | Layers cotas, curvas, pontos, symbols                    |
| **Nuvem de pontos** | Densidade, classe ground/non-ground                      |
| **Drone**           | Ortofoto + DSM derivado — provenance flight              |

### 4.2 Terrain Model

| Campo                   | Conteúdo                                             |
| ----------------------- | ---------------------------------------------------- |
| **Elevation range**     | Cota min/max                                         |
| **Slope zones**         | Plano, suave, moderado, forte, inviável constructivo |
| **Aspect**              | N, NE, E… — orientação declive                       |
| **Ridges / valleys**    | Eixos naturais                                       |
| **Constructible zones** | Áreas declive < limite — conceptual                  |
| **Cut/fill zones**      | Onde corte/aterro provável                           |
| **Data quality**        | Survey grade vs drone vs contour-only                |

### 4.3 Topographic Profile

Síntese legível — declividade dominante, perfil N-S/E-W conceptual, oportunidades plataforma.

### 4.4 True north integration

Todo aspecto e solar/wind **rotacionado** para norte verdadeiro — declaração em Site Model metadata.

---

## 5. Geological Intelligence

**Função:** Raciocinar sobre **solo e geologia** — capacidade de carga, instabilidade, fundações.

### 5.1 Geological dimensions

| Dimensão                  | Conteúdo                            |
| ------------------------- | ----------------------------------- |
| **Soil type**             | Descrição geotécnica se sourced     |
| **Bearing capacity**      | Estimativa — só se estudo presente  |
| **Rock depth**            | Se disponível                       |
| **Slope stability**       | Risco em taludes                    |
| **Excavation difficulty** | Solo rochoso vs argila — conceptual |
| **Contamination**         | Flag se relatório ambiental         |

### 5.2 Data boundary

Sem estudo geotécnico → **gap** — Site Analysis marca pending — não assumir solo ideal.

### 5.3 Link EIE

Geological constraints → fundações, contenções — downstream [Engineering Intelligence Engine](ENGINEERING_INTELLIGENCE_ENGINE.md).

---

## 6. Hydrological Intelligence

**Função:** Compreender **água no sítio** — drenagem, bacias, recursos, risco.

### 6.1 Hydrology Model

| Campo                     | Conteúdo                           |
| ------------------------- | ---------------------------------- |
| **Drainage pattern**      | Radial, paralelo, dendrítico       |
| **Flow direction**        | Vetor principal escoamento         |
| **Concentration points**  | Onde água acumula                  |
| **Water resources**       | Nascente, rio, lençol — se mapeado |
| **Flood risk zone**       | APP, alagável — sourced only       |
| **Pluvial design hint**   | Onde não implantar baixo           |
| **Retention opportunity** | Bacias detenção                    |

### 6.2 Inputs

Topografia + dados hídricos + APP maps + relatório ambiental.

### 6.3 Cortes e drenagem

Implantação **respeita** escoamento — alterar drenagem natural → earthwork + hydrology note.

---

## 7. Climate Intelligence

**Função:** **Climate Profile** — temperatura, chuva, umidade, conforto bioclimático.

### 7.1 Climate Profile structure

| Campo                          | Conteúdo                           |
| ------------------------------ | ---------------------------------- |
| **Location ref**               | Geographic                         |
| **Temperature range**          | Média/min/max seasonal             |
| **Rainfall**                   | Sazonalidade, volumes              |
| **Humidity**                   | Padrão                             |
| **Bioclimatic strategy hints** | Ventilação vs isolamento vs sombra |
| **Extreme events**             | Vento forte, calor — se data       |
| **Source**                     | Estação meteorológica, IBGE, etc.  |

### 7.2 Design implications

Climate informa orientação, envoltória, sombreamento — feed Solar + Wind + DIE program (varandas, brises).

---

## 8. Solar Intelligence

**Função:** **Solar Model** — carta solar, insolação, sombras, conforto lumínico.

### 8.1 Solar Model structure

| Campo                             | Conteúdo                                |
| --------------------------------- | --------------------------------------- |
| **Latitude/longitude**            | Geographic                              |
| **True north ref**                | SP3                                     |
| **Solar chart**                   | Trajectória sol — equinócios/solstícios |
| **Annual insolation**             | Por orientação de fachada — conceptual  |
| **Shadow casters**                | Topografia, vegetação, vizinhos         |
| **Sun hours**                     | Zonas sol/sombra por estação            |
| **Preferred glazing orientation** | Strategy hint — não decisão             |
| **PV potential**                  | Advisory se projecto solar              |

### 8.2 Inputs

Carta solar, insolação anual, MDS/vizinhos para sombras, vegetação altura.

### 8.3 Optimization role

Solar peso em Multi-Criteria — habitação vs industrial — [Domain Intelligence Architecture](DOMAIN_INTELLIGENCE_ARCHITECTURE.md).

---

## 9. Wind Intelligence

**Função:** **Wind Model** — ventos predominantes, conforto, ventilação natural.

### 9.1 Wind Model structure

| Campo                        | Conteúdo                           |
| ---------------------------- | ---------------------------------- |
| **Prevailing winds**         | Direcções sazonais                 |
| **Wind rose ref**            | Fonte                              |
| **Topographic acceleration** | Vale, crest — conceptual           |
| **Ventilation potential**    | Cross-ventilation axes             |
| **Undesirable exposure**     | Fachada vento dominante frio/ruído |
| **Comfort zones**            | Exterior protegido                 |

### 9.2 Integration

Wind + Climate + Solar → bioclimatic Site Strategy — orientação edificação, aberturas.

---

## 10. Landscape Intelligence

**Função:** **Vegetação, vistas, paisagem** — assets e constraints.

### 10.1 Landscape dimensions

| Dimensão                   | Conteúdo                     |
| -------------------------- | ---------------------------- |
| **Vegetation**             | Árvores, copa, APP forest    |
| **Views**                  | Vistas desejáveis — preserve |
| **Viewshed blockers**      | O que obstruir não deve      |
| **Land cover**             | MDS vs MDT diff              |
| **Ecological sensitivity** | Se sourced                   |
| **Landscape character**    | Rural, urbano, costeiro      |

### 10.2 Views as constraint

Vista premium → orientação programa — quartos, living — Site Strategy.

Vegetação protegida → não implantar — Regulatory + environmental.

---

## 11. Urban Context

**Função:** **Contexto urbano** — vizinhança, acessos, tecido, serviços.

### 11.1 Urban dimensions

| Dimensão                   | Conteúdo                   |
| -------------------------- | -------------------------- |
| **Surrounding built form** | Alturas, recuos vizinhos   |
| **Street network**         | Acesso veículo/pedestre    |
| **Public transport**       | Proximidade                |
| **Noise sources**          | Vias, industrial           |
| **Urban heat island**      | Advisory urban dense       |
| **Setbacks regulatory**    | CO — Regulatory link       |
| **Land use context**       | Residencial, comercial mix |

### 11.2 Urban vs rural site

| Urban                      | Rural                            |
| -------------------------- | -------------------------------- |
| Recuos, gabarito, vizinhos | Topografia, vistas, acesso longo |
| Solar shadow from built    | Solar open, vento exposto        |

### 11.3 Promotional urban

Stand em pavilhão — urban context = **hall geometry**, **fluxo feira**, **vizinhos stand**.

---

## 12. Site Optimization

**Função:** **Optimizar implantação** — posição, orientação, plataforma — multi-variable.

### 12.1 Optimization variables

| Variable                        | Range                         |
| ------------------------------- | ----------------------------- |
| **Building footprint position** | Within parcel constructible   |
| **Orientation**                 | Rotation                      |
| **Platform elevation**          | Cut/fill balance              |
| **Program zone placement**      | Relative to sun, view, access |
| **Parking / service location**  | Secondary                     |

### 12.2 Objectives (typical weights — domain dependent)

| Objective                            | Maximize / minimize |
| ------------------------------------ | ------------------- |
| Solar gain (winter) / shade (summer) | Context dependent   |
| View preservation                    | Maximize            |
| Earthwork cost                       | Minimize            |
| Access efficiency                    | Maximize            |
| Privacy from road                    | Maximize            |
| Regulatory compliance                | Hard constraint     |
| Wind comfort outdoor                 | Maximize            |

### 12.3 Optimized Implantation

| Campo                   | Conteúdo                            |
| ----------------------- | ----------------------------------- |
| **Implantation ID**     | Identificador                       |
| **Footprint position**  | Conceptual — não geometria canónica |
| **Orientation**         | Graus true north                    |
| **Platform cota**       | Nível implantação                   |
| **Cut/fill estimate**   | Volume conceptual                   |
| **Earthwork cost tier** | Low / medium / high                 |
| **Score breakdown**     | Multi-criteria                      |
| **Alternatives**        | Mínimo 2 — SP5                      |
| **Regulatory check**    | Pass/fail/pending                   |

---

## 13. Multi-Criteria Analysis

**Função:** **Análise multi-critério (MCA)** — comparar alternativas de implantação com rigor.

### 13.1 MCA structure

| Element         | Content                                            |
| --------------- | -------------------------------------------------- |
| **Criteria**    | Solar, wind, views, earthwork, access, regulatory… |
| **Weights**     | Declarados — domain + briefing                     |
| **Scores**      | Normalizados per alternative                       |
| **Sensitivity** | Weight change impact                               |
| **Pareto set**  | Non-dominated alternatives                         |

### 13.2 MCA output

Integrado em Site Analysis e Optimized Implantation comparison — humano escolhe — não IA auto-select silencioso.

### 13.3 Hard vs soft criteria

| Hard                        | Soft                         |
| --------------------------- | ---------------------------- |
| Fora parcela, APP, recuo CO | Preferência vista            |
| Declive inviável            | Otimização solar marginal    |
| Inundação                   | Custo terraplenagem relativo |

Hard fail → alternative eliminated.

---

## 14. Site Workflow

**Função:** Pipeline territorial completo.

### 14.1 Pipeline

```
Project init + parcel/venue identified
    → Geographic Intelligence
    → Ingest topographic data (MDT, DWG, cloud, drone…)
    → Topographic → Terrain Model + Topographic Profile
    → Geological + Hydrological (if data)
    → Climate Profile
    → Solar Model + Wind Model
    → Landscape + Urban Context
    → Site Model assembly
    → Site Analysis (opportunities, risks, gaps)
    → Regulatory overlay (zoneamento, CO)
    → Site Strategy
    → Site Optimization + MCA
    → Optimized Implantation alternatives
    → Human Site Approval
    → [Spatial Intelligence Engine](SPATIAL_INTELLIGENCE_ENGINE.md)
    → Design Intelligence (Spatial Intent, Layout)
```

### 14.2 Gates

| Gate                | Condition                             |
| ------------------- | ------------------------------------- |
| **G1 — Boundary**   | Parcel boundary defined               |
| **G2 — Terrain**    | Terrain Model minimum quality         |
| **G3 — North**      | True north declared                   |
| **G4 — Analysis**   | Site Analysis complete                |
| **G5 — Regulatory** | Applicable rules checked              |
| **G6 — Human**      | Site Strategy + Implantation approved |

### 14.3 Data quality tiers

| Tier                 | Source                  | Use                                      |
| -------------------- | ----------------------- | ---------------------------------------- |
| **A — Survey**       | Topografia profissional | Full optimization                        |
| **B — Drone/Cloud**  | MDT derivado            | Optimization with warning                |
| **C — Contour only** | Curvas sem survey       | Strategy only — limited optimization     |
| **D — Address only** | Sem dados               | Geographic + Regulatory only — gap heavy |

---

## 15. Rules

| ID       | Regra                                             |
| -------- | ------------------------------------------------- |
| **SR1**  | Site Analysis antes de Layout Proposal (DIE)      |
| **SR2**  | True north declarado antes Solar/Wind Model       |
| **SR3**  | Terrain data provenance obrigatória               |
| **SR4**  | MDT ≠ MDS — distinguir sempre                     |
| **SR5**  | Mínimo duas Optimized Implantation alternatives   |
| **SR6**  | MCA weights declarados                            |
| **SR7**  | Regulatory hard constraints — zero violation      |
| **SR8**  | Geological/hydrological gap — assumption explicit |
| **SR9**  | Human Site Approval antes design massing final    |
| **SR10** | Earthwork estimate em toda implantação proposta   |
| **SR11** | Views e vegetação registadas em Site Analysis     |
| **SR12** | Site Model versioned on data update               |

---

## 16. Constraints

| Constraint                      | Descrição                         |
| ------------------------------- | --------------------------------- |
| **No code / GIS software**      | Comportamento only                |
| **No invented survey data**     | SP2 provenance                    |
| **Human authorship**            | Approval humano                   |
| **Reference boundary**          | Terreno referência até confirmado |
| **Professional study boundary** | Geotech — não substituir          |
| **Regulatory supremacy**        | CO/APP prevalece                  |
| **No auto-implantation**        | MCA informa — humano decide       |
| **Promotional site parity**     | Venue = site — SP1                |
| **Data tier honesty**           | Tier C/D — limited claims         |
| **Integration DIE**             | Site Strategy → Spatial Intent    |

---

## 17. Anti-Patterns

| Anti-pattern                | Perigo                   | Correção               |
| --------------------------- | ------------------------ | ---------------------- |
| **Design before site**      | Implantação subóptima    | SR1 SP1                |
| **Ignore true north**       | Solar/wind wrong         | SR2                    |
| **MDS as terrain**          | Cut/fill error           | SR4                    |
| **Single implantation**     | Falsa inevitabilidade    | SR5                    |
| **Silent weight MCA**       | Bias oculto              | SR6                    |
| **Invent geology**          | Fundação errada          | SR8                    |
| **Ignore APP/hydrology**    | Legal/environmental risk | Hydrology + Regulatory |
| **Earthwork ignored**       | Custo obra explosão      | SR10                   |
| **Contour-only precision**  | Falsa exactidão          | Data tier honesty      |
| **Copy neighbor footprint** | Não optimizado           | Site Optimization      |
| **Skip urban context**      | Conflito vizinhança      | §11 mandatory          |
| **Event site no load**      | Pavilhão failure         | Promotional checks     |

---

## 18. Future Evolution

| Extension                      | Governance               |
| ------------------------------ | ------------------------ |
| Real-time drone refresh        | Site Model version — EDR |
| IFC site integration           | Terrain Model extension  |
| Microclimate CFD hook          | Wind Model advisory      |
| GIS municipal WMS              | Geographic acquisition   |
| Carbon landscape sequestration | MCA criterion            |
| Autonomous earthwork optimizer | Human approval required  |

**Frozen:** SP1–10, SR1–12, human approval, provenance, regulatory hard constraints.

---

## 19. Integration with Design

**Função:** Ligar Site Intelligence **upstream** aos motores de design e downstream.

### 19.1 Integration map

| Downstream                                   | Receives                                                                                           |
| -------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| **Design Intelligence Engine**               | Site Strategy → Spatial Intent; Optimized Implantation → Layout anchor; views, circulation externa |
| **Regulatory Intelligence Engine**           | Parcel, zoneamento, CO recuos — validate implantation                                              |
| **Computational Design Intelligence Engine** | Topography as Parametric Constraint; platform level                                                |
| **Rhino Intelligence Engine**                | Terrain reference layer; site mesh reference                                                       |
| **Engineering Intelligence Engine**          | Cut/fill, drainage, earthwork                                                                      |
| **Design Language Intelligence Engine**      | Landscape character — Design DNA context                                                           |
| **Domain Intelligence Architecture**         | Weights MCA — residential vs industrial                                                            |

### 19.2 Spatial Intent feed

Site Strategy traduz-se em Spatial Intent ([DIE](DESIGN_INTELLIGENCE_ENGINE.md)):

| Site element        | Spatial Intent                |
| ------------------- | ----------------------------- |
| Optimal orientation | Building axis                 |
| View corridors      | Window/program placement hint |
| Access road         | Circulation entry             |
| Platform level      | Floor datum                   |
| Sensitive zones     | No-build areas                |

### 19.3 Design feedback loop

Design Decision altera massing → re-run Solar shadow + regulatory recuo check — Site Intelligence validation, não re-design automático.

### 19.4 Promotional integration

Venue floor plan + load limits + fluxo → Site Model simplificado — Optimized Implantation = stand position + orientation narrative.

---

## 20. Epílogo

_Chief AI Architect — PE AI Studio — 2026_

O Site Intelligence Engine é onde o projecto **começa no mundo real** — antes de linha, antes de massing, antes de fachada.

Curvas de nível, MDT, carta solar, ventos, drenagem, vistas e custo de terraplenagem não são dados mortos num ficheiro. São **argumentos** que o terreno apresenta ao arquitecto. A IA **lê, modela, compara e propõe** a melhor implantação possível — com honestidade multi-critério e respeito pela norma.

O edifício certo no lugar errado é um erro caro. Compreender o sítio primeiro é arquitectura fundamental.

**Leia o terreno. Modele o sítio. Optimise com rigor. Pare. O arquitecto implanta.**

---

## Document History

| Version | Date       | Author             | Changes                          |
| ------- | ---------- | ------------------ | -------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Site Intelligence Engine |

## Related Documents

| Document                                                                    | Relationship                                     |
| --------------------------------------------------------------------------- | ------------------------------------------------ |
| [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md)                 | Downstream — Spatial Intent                      |
| [Regulatory Intelligence Engine](REGULATORY_INTELLIGENCE_ENGINE.md)         | CO, zoneamento, APP                              |
| [Engineering Intelligence Engine](ENGINEERING_INTELLIGENCE_ENGINE.md)       | Earthwork, drainage                              |
| [Rhino Intelligence Engine](RHINO_INTELLIGENCE_ENGINE.md)                   | Terrain reference                                |
| [Domain Intelligence Architecture](DOMAIN_INTELLIGENCE_ARCHITECTURE.md)     | MCA weights                                      |
| [Context Engine](CONTEXT_ENGINE.md)                                         | Site SCUs                                        |
| [Knowledge Graph](KNOWLEDGE_GRAPH.md)                                       | Site, parcel nodes                               |
| [Sustainability Intelligence Engine](SUSTAINABILITY_INTELLIGENCE_ENGINE.md) | Downstream — Climate Profile parcela             |
| [Environmental Intelligence Engine](ENVIRONMENTAL_INTELLIGENCE_ENGINE.md)   | Upstream — Climate Strategy, Solar/Wind regional |
| [Construction Intelligence Engine](CONSTRUCTION_INTELLIGENCE_ENGINE.md)     | Downstream — site logistics, access              |

## Reasoning Pipeline

```
Topographic + geographic + climate data
    → Terrain · Solar · Wind · Hydrology Models
    → Site Analysis + Regulatory overlay
    → Site Strategy → MCA → Optimized Implantation
    → Human approval → [Spatial Intelligence Engine](SPATIAL_INTELLIGENCE_ENGINE.md) → Design Intelligence Engine
```
