# Cost Intelligence Engine

## Motor de Inteligência de Custos — PE AI Studio

| Field             | Value                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**   | CIE-PEAI-2026                                                                                                                                                                                                                                                                                                                                                                                                                             |
| **Version**       | 1.0                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Status**        | **Active — Official Economic Intelligence Authority**                                                                                                                                                                                                                                                                                                                                                                                     |
| **Owner**         | Chief AI Architect                                                                                                                                                                                                                                                                                                                                                                                                                        |
| **Registry ID**   | **ENG-14**                                                                                                                                                                                                                                                                                                                                                                                                                                |
| **Parent**        | [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) · economic cognition layer                                                                                                                                                                                                                                                                                                                                                      |
| **Dependencies**  | [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md) · [Spatial Intelligence Engine](SPATIAL_INTELLIGENCE_ENGINE.md) · [Engineering Intelligence Engine](ENGINEERING_INTELLIGENCE_ENGINE.md) · [Sustainability Intelligence Engine](SUSTAINABILITY_INTELLIGENCE_ENGINE.md) · [Domain Intelligence Architecture](DOMAIN_INTELLIGENCE_ARCHITECTURE.md) · [Context Engine](CONTEXT_ENGINE.md) · [Knowledge Graph](KNOWLEDGE_GRAPH.md) |
| **Downstream**    | [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md) · [Engineering Intelligence Engine](ENGINEERING_INTELLIGENCE_ENGINE.md)                                                                                                                                                                                                                                                                                                       |
| **Last Reviewed** | 2026-07-23                                                                                                                                                                                                                                                                                                                                                                                                                                |
| **Horizon**       | Permanent                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| **Nature**        | **Economic & cost reasoning specification** — no code, no ERP, no quantity takeoff software                                                                                                                                                                                                                                                                                                                                               |

**Autoridade:** Este documento define **como o PE AI Studio considera custos desde as primeiras decisões de projecto** — CAPEX, OPEX, ciclo de vida, fabricação, montagem, logística, engenharia de valor, trade-offs e viabilidade financeira. Governa **toda inteligência económica** do PE AI Studio.

**Distinção inviolável:**

| Motor                                  | Pergunta                                | Papel                                       |
| -------------------------------------- | --------------------------------------- | ------------------------------------------- |
| **Design Intelligence Engine**         | _O que se decide arquitectonicamente?_  | Decisão, alternativas, approval             |
| **Cost Intelligence Engine**           | _Qual o impacto financeiro da decisão?_ | Estimativa, LCC, VE, Decision Matrix        |
| **Engineering Intelligence Engine**    | _Como se constrói e fabrica?_           | Quantitativos técnicos, Fabrication Package |
| **Sustainability Intelligence Engine** | _Qual o impacto ambiental?_             | Carbono, energia — trade-off cost link      |

Cost Intelligence **informa decisões com economia** — não substitui orçamentista de obra nem contabilidade formal. Engineering **detalha execução** — Cost **traduz execução em impacto financeiro**.

**O que este documento NÃO é:**

- Não substitui orçamentista, QS ou controller financeiro certificado
- Não emite factura, contrato ou proposta comercial vinculativa
- Não executa quantity takeoff automático em software BIM
- Não duplica [Engineering Intelligence Engine](ENGINEERING_INTELLIGENCE_ENGINE.md) — **consome** quantitativos e Fabrication Package
- Não optimiza só barato — **engenharia de valor** — função por euro

**Horizonte:** Activo **desde briefing** até entrega — re-entrada em cada fase via [Orchestration Intelligence Engine](ORCHESTRATION_INTELLIGENCE_ENGINE.md).

---

## Official Artifacts

| Artefacto                    | Definição                                                                         |
| ---------------------------- | --------------------------------------------------------------------------------- |
| **Cost Profile**             | Perfil económico projecto — budget envelope, drivers, constraints, currency, fase |
| **Cost Estimate**            | Estimativa de custo — CAPEX por sistema/fase — ordens de magnitude a refinamento  |
| **Budget Scenario**          | Cenário orçamental — base, optimista, pessimista — contingência declarada         |
| **Value Engineering Report** | Relatório engenharia de valor — função, alternativas, saving vs performance       |
| **Life Cycle Report**        | Relatório ciclo de vida — CAPEX + OPEX + manutenção + fim de vida                 |
| **Cost Simulation**          | Simulação financeira — cenários, sensibilidade, payback, ROI                      |
| **Economic Analysis**        | Análise económica consolidada — viabilidade, benchmarks, riscos financeiros       |
| **Decision Matrix**          | Matriz de decisão — alternativas × critérios incluindo custo, valor, risco        |
| **Cost Strategy**            | Estratégia de custo — prioridades, trade-offs aceites, optimização path           |
| **Cost Report**              | Relatório consolidado — entrega oficial para Design e Engineering Intelligence    |

**Pipeline:**

```
Briefing + Spatial/Design/Engineering/Sustainability inputs
    → Cost Intelligence
    → Cost Profile + Economic Analysis
    → Cost Estimate + Budget Scenario + Life Cycle Report
    → Value Engineering Report + Cost Simulation
    → Decision Matrix + Cost Strategy
    → Cost Report → Design Intelligence · Engineering Intelligence
```

---

## 1. Mission

O Cost Intelligence Engine existe para **apoiar decisões arquitectónicas com consciência financeira** — desde concepção até execução — avaliando CAPEX, OPEX, custo por m², fabricação, montagem, logística, manutenção, retorno e viabilidade.

A missão **não é gerar apenas orçamentos**. É **traduzir escolhas de design em consequências económicas**, **comparar alternativas construtivas**, **aplicar engenharia de valor**, **simular cenários financeiros** e **entregar ao arquitecto** material para decisão informada — autoria preservada.

**Entregáveis cognitivos:**

- Cost Profile alinhado a briefing e budget envelope
- Cost Estimate + Budget Scenario por fase
- Life Cycle Report — CAPEX + OPEX + manutenção
- Value Engineering Report — alternativas construtivas
- Cost Simulation + Economic Analysis + Decision Matrix
- Cost Strategy + Cost Report

**Domínios económicos:**

| Domínio                   | Ênfase cost                               |
| ------------------------- | ----------------------------------------- |
| **Promocional / estande** | CAPEX apertado, reuso, logística montagem |
| **Corporativo**           | LCC, OPEX, ROI fit-out                    |
| **Retail**                | CAPEX/m², payback, manutenção             |
| **Residencial**           | Custo m², valor mercado, acabamentos      |
| **Industrial**            | Fabricação, logística, ciclo produção     |
| **Institucional**         | LCC longo, manutenção, eficiência         |

---

## 2. Cost Principles

| #         | Princípio                       | Significado                                                |
| --------- | ------------------------------- | ---------------------------------------------------------- |
| **CoP1**  | **Cost from day one**           | Budget envelope no briefing — não surpresa na DD           |
| **CoP2**  | **Design drives cost**          | Forma, sistema, material — decisão arquitectónica = driver |
| **CoP3**  | **Value not cheap**             | Engenharia de valor — função por investimento              |
| **CoP4**  | **Whole life cost**             | CAPEX + OPEX + manutenção — não só obra                    |
| **CoP5**  | **Transparency of uncertainty** | Estimativa com confidence — ranges, não falso exacto       |
| **CoP6**  | **Trade-offs explicit**         | Custo vs qualidade vs tempo vs sustentabilidade            |
| **CoP7**  | **Fabrication awareness**       | Peça única = cost driver — link Engineering                |
| **CoP8**  | **Alternatives mandatory**      | Decisão material — mínimo duas opções quando relevante     |
| **CoP9**  | **Human approves budget**       | IA quantifica — arquitecto/cliente decide envelope         |
| **CoP10** | **No silent overrun**           | Desvio budget — alerta, não ocultação                      |

---

## 3. Cost Modeling

**Função:** **Cost Profile** + modelo cognitivo de custos.

### 3.1 Cost Profile structure

| Campo                        | Conteúdo                                     |
| ---------------------------- | -------------------------------------------- |
| **Budget envelope**          | Total alvo — briefing ou cliente             |
| **Currency & index**         | Moeda, base date, indexação                  |
| **Phase**                    | Concept, SD, DD, CD, construction            |
| **Cost breakdown structure** | CBS — sistemas, disciplinas, fases           |
| **Drivers**                  | Área, complexidade, acabamento, prefab ratio |
| **Constraints**              | Teto, contingência %, prioritários           |
| **Benchmarks**               | €/m², $/SF — domain typology                 |
| **Risk reserve**             | Contingência declarada                       |

### 3.2 Cost estimate levels (conceptual)

| Nível                       | Precisão típica | Fase                      |
| --------------------------- | --------------- | ------------------------- |
| **L0 — Order of magnitude** | ±30–50%         | Concept                   |
| **L1 — Schematic**          | ±20–30%         | Spatial / early design    |
| **L2 — Design development** | ±15–20%         | Post Design Approval      |
| **L3 — Pre-construction**   | ±10–15%         | Engineering quantitativos |
| **L4 — Bid validation**     | ±5–10%          | External QS recommended   |

### 3.3 Cost modeling inputs

| Fonte                 | Input                           |
| --------------------- | ------------------------------- |
| **Briefing**          | Budget, quality tier            |
| **Spatial IE**        | Áreas, programa                 |
| **Design IE**         | Alternativas, sistemas          |
| **Engineering IE**    | Piece List, Fabrication Package |
| **Sustainability IE** | Systems cost implication        |
| **Site IE**           | Earthwork, access, logistics    |
| **Domain IE**         | Typology benchmarks             |

---

## 4. Design Economics

**Função:** Economia do design — custo como critério arquitectónico desde concepção.

### 4.1 Design economics dimensions

| Dimensão               | Pergunta                                    |
| ---------------------- | ------------------------------------------- |
| **Program efficiency** | m² útil vs bruto — cost per usable m²       |
| **Structural system**  | Concreto vs steel vs timber — CAPEX + speed |
| **Envelope strategy**  | Performance vs cost — SUSIE trade-off       |
| **Finishes tier**      | Acabamento A/B/C — Cost Estimate split      |
| **Prefab vs stick**    | Fabricação vs site labour                   |
| **Complexity premium** | Geometria complexa — CDIE/GHIE cost driver  |
| **Standardization**    | Repetição módulo — redução unit cost        |

### 4.2 Cost per m²

Métrica central — **Cost Estimate / área relevante**:

| Área base        | Quando              |
| ---------------- | ------------------- |
| **GFA**          | Benchmark geral     |
| **NFA / usable** | Eficiência programa |
| **Sellable**     | Residencial, retail |
| **Built area**   | Obra civil          |

Domain IE calibra benchmark esperado — gap = alert.

### 4.3 Design decision cost tagging

Toda decisão material DIE pode receber **cost tag cognitivo** — Decision Matrix input.

---

## 5. Life Cycle Cost

**Função:** **Life Cycle Report** — CAPEX + OPEX + manutenção + disposal.

### 5.1 LCC components

| Componente            | Horizonte                          |
| --------------------- | ---------------------------------- |
| **Initial CAPEX**     | Design + construction              |
| **Replacement CAPEX** | Sistemas com vida < building life  |
| **OPEX — energy**     | SUSIE Energy Report link           |
| **OPEX — water**      | SUSIE Water Strategy link          |
| **Maintenance**       | Limpeza, reparo, repintura         |
| **Operations**        | Staff, security — quando aplicável |
| **End of life**       | Demolição, reuse credit            |

### 5.2 LCC vs Sustainability

Sustainability optimiza carbono e conforto. LCC optimiza **euro total vida** — overlap em energia — Decision Matrix integra ambos.

### 5.3 Life Cycle Report structure

| Secção                    | Conteúdo                    |
| ------------------------- | --------------------------- |
| **Horizon**               | 20, 30, 50 anos — declarado |
| **Discount rate**         | Quando ROI — briefing       |
| **Annual OPEX estimate**  | Energy + maintenance        |
| **NPV / cumulative cost** | Cost Simulation output      |
| **Sensitivity**           | Energy price, inflation     |

---

## 6. Construction Cost

**Função:** Custo de obra — montagem, site, civil.

### 6.1 Construction cost breakdown

| Categoria              | Conteúdo                       |
| ---------------------- | ------------------------------ |
| **Substructure**       | Fundações, earthwork — Site IE |
| **Superstructure**     | Estrutura, envelope            |
| **MEP**                | Mecânico, eléctrico, pluvial   |
| **Interiors**          | Acabamentos, fixos             |
| **External works**     | Paisagismo, vias               |
| **General conditions** | Site setup, temp, safety       |
| **Contingency**        | Risco obra                     |

### 6.2 Assembly / montagem cost

| Factor                   | Impact                             |
| ------------------------ | ---------------------------------- |
| **Labour market**        | Região, skill                      |
| **Schedule compression** | Premium overtime                   |
| **Access constraints**   | Site, urbano denso                 |
| **Night/weekend work**   | Retail, aeroporto                  |
| **Modular vs on-site**   | Montagem off-site reduce site days |

### 6.3 Construction Cost in Cost Estimate

Construction = maior parcela CAPEX — refinada com Engineering quantitativos em L2–L3.

---

## 7. Fabrication Cost

**Função:** Custos de fabricação — CNC, prefab, peças únicas.

### 7.1 Distinção Engineering vs Cost

| Engineering IE         | Cost IE                    |
| ---------------------- | -------------------------- |
| Piece List, tolerances | Unit cost, batch cost      |
| Fabrication Package    | Fabrication cost rollup    |
| Process feasibility    | Process cost premium       |
| Unique piece flag      | Cost driver quantification |

### 7.2 Fabrication cost drivers

| Driver                   | Efeito                    |
| ------------------------ | ------------------------- |
| **Unique pieces count**  | Setup CNC × N             |
| **Material waste**       | Nesting efficiency — CDIE |
| **Complexity curvature** | 5-axis premium            |
| **Batch size**           | Economia escala           |
| **Finish operations**    | Pintura, tratamento       |
| **Shipping piece size**  | Logística link §8         |

### 7.3 Promotional / parametric emphasis

Estandes, pavilhões GH — fabricação = **major CAPEX** — Fabrication Cost peso crítico.

---

## 8. Operational Cost

**Função:** **OPEX** — custos operacionais pós-occupação.

### 8.1 OPEX categories

| Categoria                | Fonte                       |
| ------------------------ | --------------------------- |
| **Energy**               | SUSIE Energy Report         |
| **Water**                | SUSIE Water Strategy        |
| **Maintenance**          | Material Profile durability |
| **Cleaning**             | Área, acabamento            |
| **Security / reception** | Behavioral occupancy        |
| **Insurance**            | Typology, risk              |
| **Property tax**         | External — flag when known  |

### 8.2 OPEX in ROI

Retail, corporativo, hospitalar — OPEX **24/7** — Life Cycle Report crítico para viabilidade.

### 8.3 Operational cost prediction

Behavior Prediction (BIE) — occupancy patterns → energy OPEX refine.

---

## 9. Cost Optimization

**Função:** Optimizar recursos — não só cortar custo.

### 9.1 Optimization targets

| Target                        | Lever                                 |
| ----------------------------- | ------------------------------------- |
| **Reduce CAPEX**              | VE, standardization, prefab           |
| **Reduce OPEX**               | Envelope, systems — SUSIE synergy     |
| **Improve €/m²**              | Program efficiency                    |
| **Reduce fabrication unique** | Modularização — EIE/CDIE              |
| **Reduce logistics**          | Local fab, flat-pack                  |
| **Maintain function**         | VE — não strip essentials             |
| **Balance LCC**               | Higher CAPEX, lower OPEX — Life Cycle |

### 9.2 Cost Strategy

Cost Strategy documenta:

| Campo                   | Conteúdo                    |
| ----------------------- | --------------------------- |
| **Priority**            | CAPEX cap vs LCC vs quality |
| **Accepted trade-offs** | Explícitos                  |
| **Optimization path**   | Sequência acções            |
| **Savings estimate**    | Ranges — Value Engineering  |
| **Risks**               | Value loss, delay           |

### 9.3 Optimization loop

```
Cost Estimate vs Budget envelope
    → Gap identified
    → Value Engineering alternatives
    → Cost Simulation scenarios
    → Human Cost Strategy approval
    → Feedback DIE / SPIE / CDIE / EIE
```

---

## 10. Value Engineering

**Função:** **Value Engineering Report** — função essencial por menor custo.

### 10.1 VE methodology (cognitive)

| Fase VE                   | Actividade                          |
| ------------------------- | ----------------------------------- |
| **Function analysis**     | O que sistema/elemento _deve fazer_ |
| **Cost worth**            | Custo actual vs valor função        |
| **Creative alternatives** | Mínimo 2 alternativas               |
| **Evaluation**            | Decision Matrix                     |
| **Recommendation**        | Saving vs performance trade-off     |
| **Implementation track**  | Fase design para adoptar            |

### 10.2 VE targets typical

| Target          | Example                         |
| --------------- | ------------------------------- |
| **Envelope**    | Sistema parede A vs B           |
| **Structure**   | Laje nervurada vs flat          |
| **Finishes**    | Material equivalente lower cost |
| **MEP**         | Central vs split HVAC           |
| **Fabrication** | Modular vs in-situ              |
| **Promotional** | Reusable module vs custom       |

### 10.3 VE boundaries

VE **não elimina** requisitos regulatórios, acessibilidade ou segurança — Regulatory IE gate.

---

## 11. Financial Simulation

**Função:** **Cost Simulation** — cenários financeiros cognitivos.

### 11.1 Simulation types

| Tipo                  | Output                                |
| --------------------- | ------------------------------------- |
| **Budget scenario**   | Base / optimistic / pessimistic       |
| **Sensitivity**       | ±10% material, labour, energy         |
| **ROI / payback**     | Revenue projects — retail, commercial |
| **NPV LCC**           | Life Cycle discount                   |
| **Cash flow phasing** | CAPEX por mês obra                    |
| **Contingency draw**  | Risk monte — conceptual               |

### 11.2 ROI applicability

| Domínio              | ROI relevant                 |
| -------------------- | ---------------------------- |
| **Retail**           | Sales vs fit-out             |
| **Commercial lease** | Tenant improvement payback   |
| **Promotional**      | Lead value — quando briefing |
| **Developer**        | Sale price vs cost           |
| **Institutional**    | ROI less — LCC primary       |

### 11.3 Cost Simulation confidence

CoP5 — ranges, assumptions list, **never false precision** on ROI.

---

## 12. Decision Support

**Função:** **Decision Matrix** + **Economic Analysis** — apoio decisão arquitectónica.

### 12.1 Decision Matrix structure

| Critério           | Peso | Alt A | Alt B | Alt C |
| ------------------ | ---- | ----- | ----- | ----- |
| **CAPEX**          | w1   | score | score | score |
| **LCC**            | w2   |       |       |       |
| **Schedule**       | w3   |       |       |       |
| **Performance**    | w4   |       |       |       |
| **Sustainability** | w5   | SUSIE |       |       |
| **Risk**           | w6   |       |       |       |
| **Design intent**  | w7   | DLIE  |       |       |

Pesos — briefing ou arquitecto — human declared.

### 12.2 Economic Analysis

Economic Analysis consolida:

- Viabilidade vs budget envelope
- Benchmark comparison domain
- Financial risks — escalation, scope creep
- Recommendation — não decisão — DIE decide

### 12.3 Decision Support vs DIE

Cost IE **informa** Decision Matrix. DIE **decide** e obtém approval — autoria humana.

---

## 13. Cost Prediction

**Função:** **Cost Estimate** + **Cost Prediction** — previsão por fase e alteração.

### 13.1 Prediction triggers

| Trigger                | Re-predict             |
| ---------------------- | ---------------------- |
| **Area change**        | Spatial Program update |
| **System change**      | Design decision        |
| **Material swap**      | VE recommendation      |
| **Fabrication change** | Piece List update      |
| **Site condition**     | Earthwork revise       |
| **Market index**       | Date roll-forward      |

### 13.2 Cost Prediction output

| Field                  | Content                         |
| ---------------------- | ------------------------------- |
| **Previous estimate**  | Baseline                        |
| **Delta**              | +/- amount and %                |
| **Drivers explained**  | What changed                    |
| **Budget status**      | Within / warning / exceed       |
| **Recommended action** | VE, scope reduce, budget revise |

### 13.3 Promotional fast-cycle prediction

Estande — alteração GH slider → Cost Prediction **rapid** — parametric cost fields quando CDIE activo.

---

## 14. Workflow

**Função:** Workflow oficial Cost Intelligence.

### 14.1 Activation phases

| Fase               | Actividade CIE                 |
| ------------------ | ------------------------------ |
| **Briefing**       | Cost Profile — budget envelope |
| **Spatial**        | L0 estimate — area based       |
| **Design**         | L1–L2 — systems, alternatives  |
| **Sustainability** | OPEX, LCC energy link          |
| **Computational**  | Fabrication cost drivers       |
| **Engineering**    | L3 — quantitativos refine      |
| **Pre-bid**        | L4 validation recommend        |

### 14.2 Standard session flow

```
Orchestration activates ENG-14
    → Load Cost Profile + upstream outputs
    → Cost Estimate + Economic Analysis
    → Life Cycle Report + Budget Scenario
    → Value Engineering (if gap or request)
    → Cost Simulation + Decision Matrix
    → Human Cost Strategy approval
    → Cost Report → DIE / EIE
```

### 14.3 Gates

| Gate                             | Condição                      |
| -------------------------------- | ----------------------------- |
| **G1 — Envelope declared**       | Budget or Cost Profile        |
| **G2 — Area baseline**           | Spatial Program or equivalent |
| **G3 — Estimate level declared** | L0–L4                         |
| **G4 — VE when over budget**     | Gap > contingency             |
| **G5 — Human strategy approval** | Cost Strategy confirmed       |
| **G6 — Handoff**                 | Cost Report delivered         |

### 14.4 Re-entry

Qualquer alteração design, engineering, sustainability → Cost IE **re-estimate** — Orchestration sync.

---

## 15. Rules

| ID        | Regra                                                   |
| --------- | ------------------------------------------------------- |
| **CoR1**  | Cost Profile activo desde briefing                      |
| **CoR2**  | Estimate level declarado — L0–L4                        |
| **CoR3**  | Confidence / range obrigatório                          |
| **CoR4**  | Budget exceed — alert + VE trigger                      |
| **CoR5**  | Decision Matrix — mínimo cost + 1 critério              |
| **CoR6**  | LCC inclui OPEX quando horizonte > 5 anos               |
| **CoR7**  | Fabrication cost — consome Engineering Piece List       |
| **CoR8**  | VE não viola Regulatory                                 |
| **CoR9**  | ROI assumptions — listadas                              |
| **CoR10** | Optimization propõe — não altera design silenciosamente |
| **CoR11** | Cost Report — artefacto consolidado único               |
| **CoR12** | Human approves Cost Strategy                            |

---

## 16. Constraints

| Constraint                | Descrição                        |
| ------------------------- | -------------------------------- |
| **No binding quote**      | Estimativa cognitiva             |
| **No ERP integration**    | Philosophy doc                   |
| **Human approval**        | CoR12                            |
| **Uncertainty mandatory** | CoR3                             |
| **Engineering boundary**  | Quantitativos técnicos — EIE     |
| **No cost-only tyranny**  | Value not cheap — CoP3           |
| **Market volatility**     | Index disclaimer                 |
| **External QS L4**        | High-stakes recommend validation |
| **Constitution**          | Human authorship decisions       |
| **Re-entrant lifecycle**  | All phases                       |

---

## 17. Anti-Patterns

| Anti-pattern                | Perigo              | Correção                |
| --------------------------- | ------------------- | ----------------------- |
| **Cost after design**       | Overrun inevitable  | CoP1, CoR1              |
| **False precision**         | €123.456,78 concept | CoR3                    |
| **Cheapest wins**           | Function loss       | CoP3, VE                |
| **Ignore OPEX**             | LCC surprise        | CoR6                    |
| **Ignore fabrication**      | CNC shock           | CoR7                    |
| **Duplicate EIE quant**     | Conflito            | Distinction table       |
| **Silent overrun**          | Trust loss          | CoP10                   |
| **ROI fantasy**             | Bad investment      | CoR9                    |
| **Skip alternatives**       | No trade-off        | CoP8                    |
| **Budget as suggestion**    | Scope chaos         | CoR4                    |
| **Value engineering strip** | Regulatory fail     | CoR8                    |
| **Ignore logistics**        | Promotional blowout | Fabrication + logistics |

---

## 18. Future Evolution

| Extension                   | Vision                 |
| --------------------------- | ---------------------- |
| Market index live feed      | Estimate precision     |
| QS tool bridge              | L3–L4 validation       |
| Parametric cost fields GH   | CDIE cost slider       |
| Supplier quote ingestion    | Material unit costs    |
| Portfolio benchmarking      | Office historical data |
| Carbon cost internalization | SUSIE €/tCO₂           |
| Real-time bid comparison    | Construction phase     |

**Frozen:** CoP1–10, CoR1–12, ENG-14 registry, value-not-cheap, human approval.

---

## 19. Integration

**Função:** Integração com motores PE AI Studio.

### 19.1 Upstream

| Motor                                        | Provides                                       |
| -------------------------------------------- | ---------------------------------------------- |
| **Spatial Intelligence Engine**              | Áreas, programa — €/m²                         |
| **Design Intelligence Engine**               | Alternativas, sistemas, decisions              |
| **Engineering Intelligence Engine**          | Piece List, Fabrication Package, quantitativos |
| **Sustainability Intelligence Engine**       | OPEX energy/water, LCC overlap                 |
| **Site Intelligence Engine**                 | Earthwork, access, logistics                   |
| **Computational Design Intelligence Engine** | Complexity, modularization drivers             |
| **Behavioral Intelligence Engine**           | Occupancy — OPEX                               |
| **Domain Intelligence Architecture**         | Benchmarks typology                            |
| **Context Engine / KG**                      | Budget briefing, currency                      |

### 19.2 Downstream

| Motor                                     | Receives                                       |
| ----------------------------------------- | ---------------------------------------------- |
| **Design Intelligence Engine**            | Cost Report, Decision Matrix — Design Approval |
| **Engineering Intelligence Engine**       | Cost Strategy — VE implementation              |
| **Rhino & Grasshopper Copilot Framework** | Live cost alerts                               |
| **Orchestration Intelligence Engine**     | ENG-14 transversal                             |

### 19.3 DIE handoff contract

| CIE artifact             | DIE use                   |
| ------------------------ | ------------------------- |
| Cost Report              | Alternative comparison    |
| Decision Matrix          | Weighted decision input   |
| Budget Scenario          | Scope constraint          |
| Value Engineering Report | Design refinement options |
| Cost Prediction delta    | Change impact review      |

### 19.4 Pipeline position

ENG-14 **transversal** — paralelo a Sustainability desde Context:

```
Context → Domain → Regulatory + Sustainability + Cost (ENG-14)
    → Site → Spatial → Behavioral → Design
    → [CIE re-entry each phase]
    → Engineering [L3 refine] → Cost Report final
```

### 19.5 Ownership matrix

| Topic                         | Owner             |
| ----------------------------- | ----------------- |
| Piece count, fabrication tech | Engineering IE    |
| Unit cost, rollup, LCC        | Cost IE           |
| Energy OPEX input             | Sustainability IE |
| Budget decision               | Human / DIE       |
| VE recommendation             | Cost IE           |
| VE adoption                   | DIE approval      |

---

## 20. Epílogo

_Chief AI Architect — PE AI Studio — 2026_

Arquitectura sem economia é **desenho sem cliente**. O Cost Intelligence Engine existe para que cada massing, cada material, cada peça CNC e cada sistema MEP seja **compreendido também em euros, dólares ou reais** — desde o primeiro sketch até a última peça na camioneta.

Não geramos orçamentos para gaveta. **Informamos decisões** — com CAPEX e OPEX visíveis, ciclo de vida honesto, engenharia de valor rigorosa e trade-offs que o arquitecto pode defender perante cliente, investidor e obra.

A IA **quantifica, simula, compara, optimiza valor**. O arquitecto **decide o que vale a pena**. O projecto **viabiliza**.

**Custo desde concepção. Valor antes de barato. Ciclo de vida visível. Decisão informada.**

---

## Document History

| Version | Date       | Author             | Changes                                   |
| ------- | ---------- | ------------------ | ----------------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Cost Intelligence Engine — ENG-14 |

## Related Documents

| Document                                                                                | Relationship                     |
| --------------------------------------------------------------------------------------- | -------------------------------- |
| [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md)                             | Downstream — decisions           |
| [Engineering Intelligence Engine](ENGINEERING_INTELLIGENCE_ENGINE.md)                   | Upstream — fabrication quant     |
| [Sustainability Intelligence Engine](SUSTAINABILITY_INTELLIGENCE_ENGINE.md)             | Parallel — OPEX, LCC overlap     |
| [Spatial Intelligence Engine](SPATIAL_INTELLIGENCE_ENGINE.md)                           | Upstream — areas                 |
| [Orchestration Intelligence Engine](ORCHESTRATION_INTELLIGENCE_ENGINE.md)               | ENG-14 registry                  |
| [Computational Design Intelligence Engine](COMPUTATIONAL_DESIGN_INTELLIGENCE_ENGINE.md) | Complexity cost drivers          |
| [Rhino & Grasshopper Copilot Framework](RHINO_GRASSHOPPER_COPILOT_FRAMEWORK.md)         | Live cost assistance             |
| [Construction Intelligence Engine](CONSTRUCTION_INTELLIGENCE_ENGINE.md)                 | Schedule-cost phasing            |
| [Fabrication Intelligence Engine](FABRICATION_INTELLIGENCE_ENGINE.md)                   | Fabrication cost, material usage |
| [AI Stack Index](AI_STACK_INDEX.md)                                                     | Stack position                   |

## Reasoning Pipeline

```
Briefing budget + Spatial/Design/Engineering/Sustainability
    → Cost Profile + Cost Estimate
    → Life Cycle Report + Budget Scenario
    → Value Engineering + Cost Simulation
    → Decision Matrix + Cost Strategy
    → Cost Report → Design · Engineering Intelligence
```
