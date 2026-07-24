# Sustainability Intelligence Engine

## Motor de Inteligência de Sustentabilidade — PE AI Studio

| Field             | Value                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**   | SUSIE-PEAI-2026                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| **Version**       | 1.3                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Status**        | **Active — Official Sustainability Performance Authority**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| **Owner**         | Chief AI Architect                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| **Registry ID**   | **ENG-13**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| **Parent**        | [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) · environmental cognition layer                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| **Dependencies**  | [Acoustics Intelligence Engine](ACOUSTICS_INTELLIGENCE_ENGINE.md) · [Lighting Intelligence Engine](LIGHTING_INTELLIGENCE_ENGINE.md) · [Material Intelligence Engine](MATERIAL_INTELLIGENCE_ENGINE.md) · [Environmental Intelligence Engine](ENVIRONMENTAL_INTELLIGENCE_ENGINE.md) · [Site Intelligence Engine](SITE_INTELLIGENCE_ENGINE.md) · [Spatial Intelligence Engine](SPATIAL_INTELLIGENCE_ENGINE.md) · [Regulatory Intelligence Engine](REGULATORY_INTELLIGENCE_ENGINE.md) · [Domain Intelligence Architecture](DOMAIN_INTELLIGENCE_ARCHITECTURE.md) · [Context Engine](CONTEXT_ENGINE.md) · [Knowledge Graph](KNOWLEDGE_GRAPH.md) |
| **Downstream**    | [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md) · [Engineering Intelligence Engine](ENGINEERING_INTELLIGENCE_ENGINE.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Last Reviewed** | 2026-07-23                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| **Horizon**       | Permanent                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| **Nature**        | **Environmental & sustainability reasoning specification** — no code, no EnergyPlus, no LCA software                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |

**Autoridade:** Este documento define **como o PE AI Studio incorpora sustentabilidade de edificação desde a concepção** — impactos ambientais do projecto construído, eficiência energética, conforto, materiais, circularidade, carbono edificação e **certificações internacionais**. Governa **inteligência de sustentabilidade edificação** — downstream de [Environmental Intelligence Engine](ENVIRONMENTAL_INTELLIGENCE_ENGINE.md).

**Filosofia:** Sustentabilidade **é consequência** da correcta compreensão ambiental (ENVIE) — este motor **optimiza performance edificação** e certificação.

**Distinção inviolável:**

| Motor                                  | Pergunta                                   | Papel                                                                 |
| -------------------------------------- | ------------------------------------------ | --------------------------------------------------------------------- |
| **Environmental Intelligence Engine**  | _Qual é o ambiente natural e climático?_   | Climatologia, ecologia, Climate Strategy                              |
| **Site Intelligence Engine**           | _Como aplicar ao terreno?_                 | Solar, vento, hidrologia parcela, implantação                         |
| **Spatial Intelligence Engine**        | _Como zonas espaciais organizam conforto?_ | Comfort Profile espacial por zona                                     |
| **Regulatory Intelligence Engine**     | _O que a lei exige?_                       | Compliance legal, RTAC, CO mínimos                                    |
| **Material Intelligence Engine**       | _Como este material comporta-se?_          | Ciência, propriedades, compatibilidade — classe                       |
| **Lighting Intelligence Engine**       | _Como a luz comporta-se no projecto?_      | Natural + artificial, conforto visual, estratégia — LTIE              |
| **Acoustics Intelligence Engine**      | _Como o som comporta-se no projecto?_      | RT, STI, isolamento, soundscape — ACOIE                               |
| **Sustainability Intelligence Engine** | _Qual a performance sustentável?_          | Energia, carbono projecto, circularidade — consome MIE + LTIE + ACOIE |
| **Certification Intelligence Engine**  | _Como mapear certificação voluntária?_     | LEED, WELL, créditos, gaps, roadmap                                   |
| **Engineering Intelligence Engine**    | _Como executar e documentar?_              | Detalhe construtivo, quantitativos obra                               |

Sustainability **mede performance**. Certification **mapeia créditos voluntários**. Regulatory **garante lei**.

**O que este documento NÃO é:**

- Não executa simulação térmica, energética ou LCA em software
- Não substitui consultor ambiental certificado nem auditor LEED/WELL/BREEAM
- Não duplica [Regulatory Intelligence Engine](REGULATORY_INTELLIGENCE_ENGINE.md) — **complementa** com performance voluntária e ESG
- Não certifica projecto — [Certification Intelligence Engine](CERTIFICATION_INTELLIGENCE_ENGINE.md) **mapeia créditos** — SUSIE fornece métricas performance
- Não prescreve produtos comerciais — Material Profile sustentabilidade **consome** [Material Intelligence Engine](MATERIAL_INTELLIGENCE_ENGINE.md)

**Horizonte:** Activo **desde concepção** até entrega — re-entrada em cada fase via [Orchestration Intelligence Engine](ORCHESTRATION_INTELLIGENCE_ENGINE.md).

---

## Official Artifacts

| Artefacto                  | Definição                                                                                     |
| -------------------------- | --------------------------------------------------------------------------------------------- |
| **Sustainability Profile** | Perfil sustentabilidade projecto — objectivos, targets, sistemas, trade-offs, alinhamento ESG |
| **Carbon Report**          | Relatório carbono — incorporado, operacional, ciclo de vida cognitivo, hotspots, redução      |
| **Energy Report**          | Relatório energético — demanda, estratégias passiva/activa, renováveis, eficiência            |
| **Material Profile**       | Perfil materiais — seleção, impacto, origem, circularidade, especificação sustentável         |
| **Water Strategy**         | Estratégia hídrica — consumo, reutilização, chuva, paisagismo, eficiência                     |
| **Comfort Report**         | Relatório conforto — térmico, visual, acústico, ventilação e iluminação natural               |
| **Optimization Session**   | Sessão optimização — cenários, trade-offs, recomendações priorizadas                          |
| **Sustainability Report**  | Relatório consolidado — entrega oficial para Design e Engineering Intelligence                |

_Nota:_ Artefactos de certificação voluntária (Credits Report, Gap Analysis, Certification Session) — [Certification Intelligence Engine](CERTIFICATION_INTELLIGENCE_ENGINE.md).

**Pipeline:**

```
Briefing + Site/Spatial outputs + Regulatory context
    → Sustainability Intelligence
    → Sustainability Profile + Environmental Analysis
    → Carbon / Energy / Water / Material / Comfort Reports
    → Optimization Session → Sustainability Report
    → [Certification Intelligence Engine](CERTIFICATION_INTELLIGENCE_ENGINE.md) (when targeted)
    → Design Intelligence · Engineering Intelligence
```

---

## 1. Mission

O Sustainability Intelligence Engine existe para **integrar sustentabilidade no ADN do projecto** — não como checklist final, mas como **raciocínio contínuo** desde briefing até especificação, avaliando impactos, conforto, recursos e estratégias compatíveis com **normas e certificações internacionais**.

A missão não é substituir simulação especializada. É **estrategizar**, **quantificar cognitivamente**, **identificar oportunidades bioclimáticas**, **mapear caminho certificação**, **optimizar trade-offs** e **entregar ao arquitecto** material ambiental para decisão informada.

**Entregáveis cognitivos:**

- Sustainability Profile alinhado a objectivos e ESG
- Carbon Report + Energy Report + Water Strategy + Material Profile
- Comfort Report — térmico, visual, acústico, natural ventilation/light
- Certification Session — LEED, WELL, BREEAM, AQUA quando aplicável
- Environmental Analysis + Optimization Session + Sustainability Report

**Certificações e frameworks compatíveis:**

| Sistema    | Foco                                                  |
| ---------- | ----------------------------------------------------- |
| **LEED**   | Edifício sustentável — energia, água, materiais, IEQ  |
| **WELL**   | Saúde e bem-estar — ar, água, luz, conforto, mente    |
| **BREEAM** | Sustentabilidade edificação — UK/internacional        |
| **AQUA**   | Sustentabilidade — contexto Brasil                    |
| **ESG**    | Ambiental, Social, Governance — reporting corporativo |

---

## 2. Sustainability Principles

| #         | Princípio                        | Significado                                               |
| --------- | -------------------------------- | --------------------------------------------------------- |
| **SuP1**  | **Sustainability from day zero** | Briefing inclui targets — não add-on tardio               |
| **SuP2**  | **Passive before active**        | Ventilação natural, sol, sombra — antes de HVAC oversized |
| **SuP3**  | **Whole life thinking**          | Incorporado + operacional + fim de vida                   |
| **SuP4**  | **Comfort is sustainability**    | Conforto = eficiência + bem-estar — WELL alignment        |
| **SuP5**  | **Materials matter**             | Carbono incorporado — escolha material estratégica        |
| **SuP6**  | **Water is resource**            | Estratégia hídrica integrada — não só contador            |
| **SuP7**  | **Circular by design**           | Reuso, desmontagem, adaptabilidade                        |
| **SuP8**  | **Certification is path**        | Certificação = roteiro — não marketing                    |
| **SuP9**  | **ESG traceable**                | Métricas reportáveis — audit trail                        |
| **SuP10** | **Human approves strategy**      | IA propõe — arquitecto decide targets                     |

---

## 3. Environmental Strategy

**Função:** **Sustainability Profile** — estratégia ambiental integrada do projecto.

### 3.1 Strategy components

| Componente             | Conteúdo                                                         |
| ---------------------- | ---------------------------------------------------------------- |
| **Vision**             | Objectivo sustentabilidade — net zero, LEED Gold, WELL, ESG tier |
| **Targets**            | KPIs — kWh/m², kgCO₂e/m², L/m², % renovável                      |
| **Priorities**         | Ordem — carbono vs conforto vs custo — declarada                 |
| **Systems**            | Passiva, activa, renovável, circular                             |
| **Phase alignment**    | Concepção → design → engenharia → obra                           |
| **Certification path** | Sistema(s) seleccionados — opcional                              |
| **ESG mapping**        | Métricas E/S/G ligadas a decisões                                |

### 3.2 Domain calibration

| Domínio         | Ênfase estratégica                                   |
| --------------- | ---------------------------------------------------- |
| **Corporativo** | ESG reporting, WELL, eficiência operacional          |
| **Hospitalar**  | IEQ, WELL, consumo energético 24/7                   |
| **Educacional** | Luz natural, conforto acústico, durabilidade         |
| **Retail**      | Operacional + experiência — conforto visitante       |
| **Residencial** | Passivo, conforto térmico, materiais saudáveis       |
| **Promocional** | Impacto temporário, reuso, carbono incorporado baixo |
| **Urbanismo**   | Escala bairro — água, verde, mobilidade              |

### 3.3 Environmental Analysis

Environmental Analysis consolida oportunidades e riscos — input Site + clima + programa + norma.

---

## 4. Climate Intelligence

**Função:** Inteligência climática edificação — consome [Environmental Intelligence Engine](ENVIRONMENTAL_INTELLIGENCE_ENGINE.md) e refina com Site IE.

### 4.1 Climate inputs

| Fonte                | Input                                                  |
| -------------------- | ------------------------------------------------------ |
| **Environmental IE** | Climate Analysis, Climate Strategy, Solar/Wind Reports |
| **Site IE**          | Climate Profile parcela, microclima local              |

### 4.2 Climate strategy dimensions

| Dimensão                | Decisão estratégica               |
| ----------------------- | --------------------------------- |
| **Orientation**         | Faixas sol preferenciais          |
| **Envelope**            | Transmissão, inércia, shading     |
| **Microclimate**        | Pátios, brises, vegetação         |
| **Seasonal adaptation** | Verão vs inverno — conforto anual |
| **Extreme events**      | Resiliência — calor, chuva, vento |

### 4.3 Distinção ENVIE vs SUSIE

Environmental IE **compreende ambiente**. SUSIE **traduz compreensão em performance edificação** — Energy Report, Comfort Report, certificação.

---

## 5. Energy Intelligence

**Função:** **Energy Report** — eficiência energética e estratégias.

### 5.1 Energy analysis dimensions

| Dimensão               | Análise                                             |
| ---------------------- | --------------------------------------------------- |
| **Demand estimate**    | Carga térmica, iluminação, equipamentos — cognitivo |
| **Passive reduction**  | Envelope, orientação, natural ventilation/light     |
| **Active systems**     | HVAC strategy, eficiência equipamentos              |
| **Renewables**         | Solar PV, solar térmico, geotermia — viabilidade    |
| **Operational carbon** | kgCO₂e operacional anual — Carbon Report link       |
| **Benchmarks**         | ASHRAE, RTAC, LEED EA — comparativo                 |

### 5.2 Energy hierarchy

```
1. Reduce demand (passive design)
2. Efficient systems (active)
3. Renewables (on-site)
4. Offsets (last resort — declared)
```

### 5.3 Design phase integration

Energy Report alimenta DIE — massing, envelope, zoning HVAC — e CDIE — parametric energy fields quando aplicável.

---

## 6. Water Intelligence

**Função:** **Water Strategy** — gestão hídrica integrada.

### 6.1 Water strategy components

| Componente               | Conteúdo                         |
| ------------------------ | -------------------------------- |
| **Consumption baseline** | Potável, processos, irrigação    |
| **Efficiency fixtures**  | Redução consumo — LEED WE        |
| **Rainwater harvest**    | Captación — Site Hydrology input |
| **Greywater reuse**      | Reutilização — quando aplicável  |
| **Landscape water**      | Paisagismo xérico, nativo        |
| **Stormwater**           | Drenagem sustentável — Site link |
| **Operational targets**  | L/m²/ano — benchmark             |

### 6.2 Domain water sensitivity

Hospitalar, hotel, industrial — consumo elevado — Water Strategy **peso crítico**.

---

## 7. Material Intelligence

**Função:** **Material Profile (Sustainability View)** — impacto sustentável dos materiais do projecto.

**Autoridade ciência material:** [Material Intelligence Engine](MATERIAL_INTELLIGENCE_ENGINE.md) (ENG-18) — propriedades, classes, compatibilidade, Lifecycle Assessment. SUSIE **consome** MIE Material Profile + Lifecycle Assessment e produz **vista sustentabilidade** para Carbon Report, certificação MR e optimização.

### 7.1 Material Profile structure (SUSIE layer)

| Campo                   | Conteúdo                                                       |
| ----------------------- | -------------------------------------------------------------- |
| **MIE source**          | Material Profile + Lifecycle Assessment por classe (MAT-XX)    |
| **Material categories** | Estrutura, envelope, acabamentos, MEP                          |
| **Embodied carbon**     | kgCO₂e por material — rollup Carbon Report                     |
| **Source**              | Local, reciclado, certificado (FSC, EPD)                       |
| **Health**              | VOC, emissões — WELL Materials                                 |
| **Durability**          | Vida útil, manutenção — herdado MIE                            |
| **Circularity**         | Reciclável, desmontável — §9                                   |
| **Alternatives**        | Opções A/B impacto — MIE Recommendation + SUSIE carbon compare |

### 7.2 Material selection hierarchy

```
1. Avoid — reduzir quantidade
2. Reduce — menos impacto
3. Reuse — materiais existentes
4. Recycle — conteúdo reciclado
5. Renew — renovável certificado
```

### 7.3 Engineering handoff

Material Profile (SUSIE) → Engineering IE — especificação executiva sustentável; Material Specification base → MIE.

---

## 8. Carbon Intelligence

**Função:** **Carbon Report** — carbono incorporado e operacional.

### 8.1 Carbon scopes (building context)

| Tipo                     | Definição                                     | Fase                   |
| ------------------------ | --------------------------------------------- | ---------------------- |
| **Embodied carbon**      | A1–A3 materiais construção                    | Concepção → engenharia |
| **Operational carbon**   | Energia operação                              | Design systems         |
| **Whole life carbon**    | Incorporado + operação + fim vida             | Estratégia global      |
| **ESG reporting carbon** | Scope 1/2/3 corporativo — quando briefing ESG |

### 8.2 Carbon Report structure

| Secção                 | Conteúdo                                  |
| ---------------------- | ----------------------------------------- |
| **Baseline**           | Estimativa referência — tipologia         |
| **Design estimate**    | Por sistema — estrutura, envelope, MEP    |
| **Hotspots**           | Maiores contribuintes — optimização focus |
| **Reduction pathways** | Cenários redução — Optimization Session   |
| **Targets**            | Net zero, carbon neutral — declarados     |
| **Uncertainty**        | Confidence — dados EPD vs genéricos       |

### 8.3 Carbon vs Regulatory

Regulatory pode exigir mínimos energéticos. SUSIE **vai além** — carbono explícito, whole life, ESG.

---

## 9. Circular Economy

**Função:** Circularidade, reuso, economia circular no projecto.

### 9.1 Circular principles

| Princípio                  | Aplicação                                |
| -------------------------- | ---------------------------------------- |
| **Design for disassembly** | Conexões reversíveis — Engineering link  |
| **Reuse existing**         | Retrofit, adaptação — menos incorporado  |
| **Material passports**     | Rastreabilidade — Material Profile       |
| **Waste reduction**        | Obra — prefabricação, optimização corte  |
| **Adaptive reuse**         | Programa flexível — longevidade edifício |
| **Temporary structures**   | Promocional — reuso módulos              |

### 9.2 Circular metrics

| Métrica                   | Uso                |
| ------------------------- | ------------------ |
| **Recycled content %**    | Material Profile   |
| **Reuse rate**            | Retrofit projects  |
| **Waste diversion %**     | Construction — ESG |
| **Design life extension** | Adaptabilidade     |

### 9.3 Promotional / temporary emphasis

Estandes, cenografia — circularidade **crítica** — reuso, desmontagem, impacto temporário.

---

## 10. Comfort Intelligence

**Função:** **Comfort Report** — conforto térmico, visual, acústico, ventilação e iluminação.

**Autoridade conforto visual:** [Lighting Intelligence Engine](LIGHTING_INTELLIGENCE_ENGINE.md) (ENG-19) — Visual Comfort Report. **Autoridade conforto acústico:** [Acoustics Intelligence Engine](ACOUSTICS_INTELLIGENCE_ENGINE.md) (ENG-21) — Speech Intelligibility Report, Performance Evaluation, Soundscape Report. SUSIE Comfort Report **consome** LTIE + ACOIE + agrega térmico, ventilação, certificação.

### 10.1 Distinção SPIE vs SUSIE vs LTIE vs ACOIE

| SPIE Comfort Profile  | LTIE Visual Comfort   | ACOIE Acoustic Profile | SUSIE Comfort Report            |
| --------------------- | --------------------- | ---------------------- | ------------------------------- |
| Zonas espaciais       | Glare, lux, circadian | RT, STI, isolation     | Performance edificação agregada |
| Requisitos funcionais | Estratégia luz        | Estratégia som         | Certificação WELL               |
| Layout-driven         | Render semantics      | Soundscape             | Envelope + systems rollup       |

Comfort Report **aprofunda** Comfort Profile — integra LTIE visual + certificação e simulação cognitiva.

### 10.2 Comfort dimensions

| Dimensão                | Análise                                                              |
| ----------------------- | -------------------------------------------------------------------- |
| **Thermal comfort**     | PMV/PPD conceptual, zonas, season                                    |
| **Visual comfort**      | LTIE Visual Comfort Report — glare, daylight, circadian — WELL Light |
| **Acoustic comfort**    | ACOIE Performance Evaluation, Soundscape — WELL Sound                |
| **Indoor air quality**  | Ventilação natural/mecânica — WELL Air                               |
| **Natural ventilation** | Cross ventilation, stack, operable windows                           |
| **Daylighting**         | Lux, uniformity, depth — LEED/WELL                                   |

### 10.3 Passive comfort priority

SuP2 — maximizar ventilação natural e iluminação natural **antes** sistemas mecânicos intensivos.

---

## 11. Certification Systems

**Função:** Certificação voluntária — autoridade **[Certification Intelligence Engine](CERTIFICATION_INTELLIGENCE_ENGINE.md) (ENG-16)**.

SUSIE **fornece métricas** (Energy Report, Water Strategy, Carbon Report, Material Profile, Comfort Report) → CERTIE mapeia créditos LEED, WELL, BREEAM, AQUA, PROCEL, etc.

| SUSIE entrega          | CERTIE usa           |
| ---------------------- | -------------------- |
| Energy Report          | EA / Ene credits     |
| Water Strategy         | WE credits           |
| Carbon Report          | Carbon credits       |
| Material Profile       | MR credits           |
| Comfort Report         | IEQ / WELL features  |
| Environmental Analysis | SS / ecology credits |

SuP8, SuR7, SuR8 — ver CERTIE CeP2, CeR4, CeR8.

---

## 12. Environmental Simulation

**Função:** Simulação ambiental **cognitiva** — não execução software.

**Coordenação meta:** Métricas energy/daylight/thermal → [Simulation Intelligence Engine](SIMULATION_INTELLIGENCE_ENGINE.md) (ENG-23) para Scenario Comparison e certificação evidence rollup.

### 12.1 Simulation types (conceptual)

| Tipo              | Input                       | Output cognitivo                           |
| ----------------- | --------------------------- | ------------------------------------------ |
| **Energy model**  | Envelope, clima, uso        | Demand estimate — Energy Report            |
| **Daylight**      | Geometria conceptual, clima | Lux zones — Comfort Report                 |
| **Thermal**       | Envelope, ventilação        | Comfort hours — Comfort Report             |
| **CFD airflow**   | Aberturas, vento            | Ventilation effectiveness — quando crítico |
| **LCA**           | Material Profile            | Embodied carbon — Carbon Report            |
| **Water balance** | Chuva, consumo              | Water Strategy validation                  |

### 12.2 Simulation confidence

| Nível                  | Quando                                               |
| ---------------------- | ---------------------------------------------------- |
| **Conceptual**         | Concepção — ordens de magnitude                      |
| **Design development** | Layout definido — refinamento                        |
| **Pre-certification**  | Modelo detalhado — specialist validation recommended |

### 12.3 External validation gate

Simulação cognitiva **high-stakes** (certificação, net zero claim) → recomendar validação consultor/simulador externo — declarado em Sustainability Report.

---

## 13. Sustainability Optimization

**Função:** **Optimization Session** — optimizar performance ambiental.

### 13.1 Optimization targets

| Target                        | Lever                               |
| ----------------------------- | ----------------------------------- |
| **Reduce embodied carbon**    | Material swap, structure efficiency |
| **Reduce operational energy** | Envelope, passive, systems          |
| **Improve comfort**           | Daylight, ventilation, acoustic     |
| **Water reduction**           | Fixtures, reuse, landscape          |
| **Certification credits**     | Gap closure — Certification Session |
| **ESG metrics**               | Reporting KPIs                      |
| **Cost-carbon balance**       | Trade-off explícito                 |

### 13.2 Optimization Session workflow

```
Baseline (Reports)
    → Scenario A / B / C
    → Trade-off matrix — carbon vs cost vs comfort
    → Recommendations prioritized
    → Human Sustainability Strategy approval
    → Feedback SPIE / DIE / CDIE / EIE
```

### 13.3 Parametric linkage

[Computational Design Intelligence Engine](COMPUTATIONAL_DESIGN_INTELLIGENCE_ENGINE.md) — envelope, shading, orientation como **parametric drivers** — Optimization Session triggers CDIE quando PIF activo.

---

## 14. Workflow

**Função:** Workflow oficial Sustainability Intelligence.

### 14.1 Activation phases

| Fase              | Actividade SUSIE                                 |
| ----------------- | ------------------------------------------------ |
| **Briefing**      | Sustainability Profile draft — targets           |
| **Site**          | Climate Intelligence — consume Site IE           |
| **Spatial**       | Comfort linkage — Comfort Profile input          |
| **Design**        | Reports update — massing, envelope decisions     |
| **Computational** | Parametric optimization — energy/daylight fields |
| **Engineering**   | Material Profile final — embodied carbon refine  |
| **Pre-delivery**  | Certification Session — evidence checklist       |

### 14.2 Standard session flow

```
Orchestration activates ENG-13
    → Load briefing targets + Site/Spatial outputs
    → Sustainability Profile + Environmental Analysis
    → Carbon / Energy / Water / Material / Comfort Reports
    → Certification Session (if targeted)
    → Optimization Session
    → Human approval → Sustainability Report
    → Handoff DIE / EIE
```

### 14.3 Gates

| Gate                             | Condição                                   |
| -------------------------------- | ------------------------------------------ |
| **G1 — Targets declared**        | Briefing or Sustainability Profile         |
| **G2 — Climate input**           | Site Climate Profile or equivalent         |
| **G3 — Reports complete**        | Core reports for phase                     |
| **G4 — Certification path**      | System selected if claiming                |
| **G5 — Human strategy approval** | Arquitecto confirma Sustainability Profile |
| **G6 — Handoff**                 | Sustainability Report delivered            |

### 14.4 Re-entry triggers

Alteração massing, envelope, materiais, sistemas → SUSIE **re-analyse** — Orchestration sync.

---

## 15. Rules

| ID        | Regra                                                     |
| --------- | --------------------------------------------------------- |
| **SuR1**  | Sustainability Profile — activo desde briefing            |
| **SuR2**  | Environmental Report — input Climate Intelligence (ENVIE) |
| **SuR3**  | Passive strategies — avaliadas antes active (SuP2)        |
| **SuR4**  | Carbon Report — incorporado + operacional separados       |
| **SuR5**  | Material Profile — embodied carbon declarado              |
| **SuR6**  | Comfort Report — consome SPIE Comfort Profile             |
| **SuR7**  | Certification Session — gap analysis honesta              |
| **SuR8**  | Não claim certificação sem auditor externo                |
| **SuR9**  | ESG metrics — traceáveis a decisões                       |
| **SuR10** | Optimization propõe — não altera design silenciosamente   |
| **SuR11** | Regulatory mínimos — input obrigatório                    |
| **SuR12** | Sustainability Report — artefacto consolidado único       |

---

## 16. Constraints

| Constraint                     | Descrição                                 |
| ------------------------------ | ----------------------------------------- |
| **No simulation software**     | Raciocínio cognitivo — não EnergyPlus/IES |
| **No certification authority** | Prepara — não certifica                   |
| **Human approval**             | SuR10, strategy gates                     |
| **Site dependency**            | Climate inputs                            |
| **Regulatory boundary**        | Legal vs voluntary performance            |
| **Uncertainty declared**       | Estimates — confidence levels             |
| **No product endorsement**     | Material categories — not brands          |
| **Scale adaptive**             | Quiosque a campus                         |
| **Constitution**               | Knowledge before geometry                 |
| **Re-entrant**                 | Whole project lifecycle                   |

---

## 17. Anti-Patterns

| Anti-pattern                   | Perigo               | Correção               |
| ------------------------------ | -------------------- | ---------------------- |
| **Greenwashing**               | Claims sem evidência | SuR7, SuR8             |
| **LEED checkbox late**         | Créditos impossíveis | SuP1 day zero          |
| **HVAC before passive**        | Ineficiência         | SuP2, SuR3             |
| **Ignore embodied carbon**     | Whole life fail      | SuR4, SuR5             |
| **Duplicate Regulatory**       | Conflito             | Distinction table      |
| **Fake precision**             | Falsa simulação      | Confidence levels      |
| **Comfort ignored**            | WELL fail            | Comfort Report         |
| **Water afterthought**         | LEED WE fail         | Water Strategy early   |
| **Certification without path** | Marketing            | Certification Session  |
| **ESG unlinked**               | Reporting gap        | SuR9                   |
| **Material green label only**  | Sem LCA              | Material Profile depth |
| **Skip Site climate**          | Wrong strategy       | SuR2                   |

---

## 18. Future Evolution

| Extension                       | Vision                       |
| ------------------------------- | ---------------------------- |
| EPD database integration        | Material Profile precision   |
| Real simulation tool bridge     | External validation pipeline |
| Operational monitoring feedback | Post-occupancy calibration   |
| GH parametric energy fields     | CDIE linkage                 |
| Carbon budget per phase         | Project governance           |
| EU Taxonomy alignment           | ESG expansion                |
| Biodiversity metrics            | Site + landscape             |

**Frozen:** SuP1–10, SuR1–12, ENG-13 registry, certification boundary, passive-first.

---

## 19. Integration

**Função:** Integração com motores PE AI Studio.

### 19.1 Upstream

| Motor                                | Provides                                                       |
| ------------------------------------ | -------------------------------------------------------------- |
| **Material Intelligence Engine**     | Material Profile, Lifecycle Assessment — embodied carbon class |
| **Site Intelligence Engine**         | Climate Profile, Solar, Wind, Hydrology                        |
| **Spatial Intelligence Engine**      | Comfort Profile, zoning, orientation                           |
| **Regulatory Intelligence Engine**   | Energy codes, environmental law minimums                       |
| **Domain Intelligence Architecture** | Domain weights, typology benchmarks                            |
| **Context Engine / KG**              | Briefing targets, ESG requirements                             |
| **Behavioral Intelligence Engine**   | Occupancy patterns — operational energy                        |

### 19.2 Downstream

| Motor                                        | Receives                                                   |
| -------------------------------------------- | ---------------------------------------------------------- |
| **Design Intelligence Engine**               | Sustainability Report, strategy — Design Approval evidence |
| **Engineering Intelligence Engine**          | Material Profile, systems — executive spec                 |
| **Computational Design Intelligence Engine** | Optimization drivers — envelope, shading                   |
| **Spatial Intelligence Engine**              | Comfort feedback — layout refinement                       |
| **Site Intelligence Engine**                 | Microclimate strategy — implantation feedback              |
| **Rhino & Grasshopper Copilot Framework**    | Live sustainability alerts                                 |
| **Orchestration Intelligence Engine**        | ENG-13 transversal activation                              |

### 19.3 DIE handoff contract

| SUSIE artifact         | DIE use                       |
| ---------------------- | ----------------------------- |
| Sustainability Profile | Design intent — environmental |
| Energy Report          | Massing, envelope decisions   |
| Comfort Report         | Spatial quality validation    |
| Carbon Report          | Alternative comparison        |
| Certification Session  | Design review checklist       |

### 19.4 Pipeline position

ENG-13 **transversal** — activo em paralelo com Regulatory desde Context:

```
Context → Domain → Regulatory (ENG-03) + Sustainability (ENG-13)
    → Site → Spatial → Behavioral → Design
    → [SUSIE re-entry each phase]
    → Engineering [Material Profile final]
```

### 19.5 Ownership matrix

| Topic                       | Owner          |
| --------------------------- | -------------- |
| Climate data regional       | ENVIE          |
| Climate data parcel         | Site IE        |
| Comfort zoning spatial      | SPIE           |
| Comfort performance         | SUSIE          |
| Legal energy minimum        | Regulatory IE  |
| Voluntary certification     | SUSIE          |
| Material specification exec | Engineering IE |
| Embodied carbon strategy    | SUSIE → EIE    |

---

## 20. Epílogo

_Chief AI Architect — PE AI Studio — 2026_

Sustentabilidade não é logótipo no relatório final. É **orientação desde a primeira pergunta do briefing** — quanto carbono aceitamos, quanta luz natural exigimos, que materiais deixam legado leve, que certificação merece o investimento.

O Sustainability Intelligence Engine existe para que cada decisão de implantação, envelope, material e sistema seja **vista através do clima, do conforto, do carbono e do futuro** — com LEED, WELL, BREEAM, AQUA e ESG como **roteiros**, não como decoração.

A IA **estrategiza, quantifica, mapeia certificação, optimiza trade-offs**. O arquitecto **define targets e decide**. O planeta **agradece**.

**Sustentabilidade desde concepção. Passivo antes de activo. Carbono visível. Conforto integral.**

---

## Document History

| Version | Date       | Author             | Changes                                                  |
| ------- | ---------- | ------------------ | -------------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Sustainability Intelligence Engine — ENG-13      |
| 1.1     | 2026-07-23 | Chief AI Architect | §7 Material Profile — upstream MIE (ENG-18) authority    |
| 1.2     | 2026-07-23 | Chief AI Architect | §10 Comfort — upstream LTIE (ENG-19) visual authority    |
| 1.3     | 2026-07-23 | Chief AI Architect | §10 Comfort — upstream ACOIE (ENG-21) acoustic authority |

## Related Documents

| Document                                                                  | Relationship                                          |
| ------------------------------------------------------------------------- | ----------------------------------------------------- |
| [Material Intelligence Engine](MATERIAL_INTELLIGENCE_ENGINE.md)           | Upstream — Material Profile, Lifecycle Assessment     |
| [Lighting Intelligence Engine](LIGHTING_INTELLIGENCE_ENGINE.md)           | Upstream — Visual Comfort Report, lighting energy     |
| [Acoustics Intelligence Engine](ACOUSTICS_INTELLIGENCE_ENGINE.md)         | Upstream — acoustic comfort, WELL Sound evidence      |
| [Site Intelligence Engine](SITE_INTELLIGENCE_ENGINE.md)                   | Upstream — Climate Profile parcela                    |
| [Environmental Intelligence Engine](ENVIRONMENTAL_INTELLIGENCE_ENGINE.md) | Upstream — Climate Strategy, environmental foundation |
| [Certification Intelligence Engine](CERTIFICATION_INTELLIGENCE_ENGINE.md) | Downstream consumer — performance metrics for credits |
| [Spatial Intelligence Engine](SPATIAL_INTELLIGENCE_ENGINE.md)             | Upstream — Comfort Profile                            |
| [Regulatory Intelligence Engine](REGULATORY_INTELLIGENCE_ENGINE.md)       | Parallel — legal minimums                             |
| [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md)               | Downstream — decisions                                |
| [Engineering Intelligence Engine](ENGINEERING_INTELLIGENCE_ENGINE.md)     | Downstream — material exec                            |
| [Orchestration Intelligence Engine](ORCHESTRATION_INTELLIGENCE_ENGINE.md) | ENG-13 registry                                       |
| [Behavioral Intelligence Engine](BEHAVIORAL_INTELLIGENCE_ENGINE.md)       | Occupancy — operational energy                        |
| [Cost Intelligence Engine](COST_INTELLIGENCE_ENGINE.md)                   | Parallel — LCC, carbon-cost trade-off                 |
| [AI Stack Index](AI_STACK_INDEX.md)                                       | Stack position                                        |

## Reasoning Pipeline

```
Briefing targets + Site/Spatial + Regulatory
    → Sustainability Profile + Environmental Analysis
    → Carbon / Energy / Water / Material / Comfort Reports
    → Certification Session + Optimization Session
    → Sustainability Report → Design · Engineering Intelligence
```
