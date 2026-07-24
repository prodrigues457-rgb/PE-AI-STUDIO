# Spatial Intelligence Engine

## Motor de Inteligência Espacial — PE AI Studio

| Field             | Value                                                                                                                                                                                                                                                                                 |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**   | SPIE-PEAI-2026                                                                                                                                                                                                                                                                        |
| **Version**       | 1.0                                                                                                                                                                                                                                                                                   |
| **Status**        | **Active — Official Spatial Reasoning Authority**                                                                                                                                                                                                                                     |
| **Owner**         | Chief AI Architect                                                                                                                                                                                                                                                                    |
| **Parent**        | [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) · spatial cognition layer                                                                                                                                                                                                   |
| **Dependencies**  | [Site Intelligence Engine](SITE_INTELLIGENCE_ENGINE.md) · [Domain Intelligence Architecture](DOMAIN_INTELLIGENCE_ARCHITECTURE.md) · [Regulatory Intelligence Engine](REGULATORY_INTELLIGENCE_ENGINE.md) · [Context Engine](CONTEXT_ENGINE.md) · [Knowledge Graph](KNOWLEDGE_GRAPH.md) |
| **Downstream**    | [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md)                                                                                                                                                                                                                           |
| **Last Reviewed** | 2026-07-23                                                                                                                                                                                                                                                                            |
| **Horizon**       | Permanent                                                                                                                                                                                                                                                                             |
| **Nature**        | **Spatial reasoning specification** — no code, no geometry, no floor plan drawing                                                                                                                                                                                                     |

**Autoridade:** Este documento define **como a IA pensa os espaços antes de desenhá-los** — organização espacial, experiência do utilizador, fluxos, ergonomia, conforto e funcionalidade. Responsável pela **inteligência espacial** de todos os tipos de projecto — desde quiosque de shopping até plano urbanístico.

**Distinção inviolável:**

| Motor                           | Papel                                                                   |
| ------------------------------- | ----------------------------------------------------------------------- |
| **Site Intelligence Engine**    | Terreno, implantação, sol, vento — _onde_ na parcela                    |
| **Spatial Intelligence Engine** | Programa, fluxos, hierarquia, experiência — _como_ espaços se organizam |
| **Design Intelligence Engine**  | Decisão, layout proposal, approval — _decidir e autorizar_              |

Spatial Intelligence **raciocina e propõe** organização espacial. Design Intelligence **decide, compara e obtém aprovação humana**.

**O que este documento NÃO é:**

- Não desenha plantas, polígonos ou geometria canónica
- Não substitui [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md) — alimenta-o
- Não implementa pathfinding ou simulação CFD
- Não aprova projecto — entrega **Optimized Layout** cognitivo para decisão

**Escala:** O mesmo motor adapta-se por escala e [Domain Intelligence Architecture](DOMAIN_INTELLIGENCE_ARCHITECTURE.md) — quiosque (m²) a masterplan (ha).

---

## Official Artifacts

| Artefacto             | Definição                                                                                  |
| --------------------- | ------------------------------------------------------------------------------------------ |
| **Spatial Program**   | Programa espacial quantificado e qualificado — ambientes, áreas, relações, prioridades     |
| **Functional Matrix** | Matriz de relações funcionais — adjacências desejadas, separações obrigatórias, distâncias |
| **Circulation Map**   | Mapa cognitivo de circulação — rotas, hierarquia, capacidade, fluxos                       |
| **Visibility Map**    | Mapa de visibilidade — vistas desejadas, privacidade, supervisão, retail sightlines        |
| **Comfort Profile**   | Perfil de conforto ambiental espacial — luz, ventilação, acústica, térmico — por zona      |
| **Spatial Strategy**  | Estratégia espacial — princípios organizadores, zonas, sequência experiencial              |
| **Experience Model**  | Modelo de experiência — jornada utilizador, estados emocionais, touchpoints espaciais      |
| **Optimized Layout**  | Layout espacial optimizado — zonas, adjacências, fluxos — sem geometria executável         |
| **Validated Space**   | Espaço validado contra critérios espaciais — pass/warning/fail                             |
| **Spatial Report**    | Relatório consolidado — análise, trade-offs, recomendações                                 |

**Pipeline:**

```
Briefing + Site Strategy (Site IE) + Domain Context
    → Spatial Intelligence
    → Spatial Program + Functional Matrix + Maps
    → Spatial Strategy + Experience Model
    → Optimized Layout (+ alternatives)
    → Spatial Validation → Validated Space
    → Spatial Report → Design Intelligence Engine
```

---

## 1. Mission

O Spatial Intelligence Engine existe para **pensar espaço antes da forma** — decompondo programa, relações funcionais, circulação, visibilidade, acessibilidade, conforto e fluxo de público em **propostas espaciais justificadas**, independentemente da escala do projecto.

A missão não é desenhar. É **organizar o problema espacial**, **modelar experiência**, **optimizar layout funcional**, **validar contra ergonomia e norma**, e **entregar ao arquitecto** material para decisão de design informada.

**Entregáveis cognitivos:**

- Spatial Program completo ou gap-declared
- Functional Matrix + Circulation Map + Visibility Map
- Comfort Profile + Experience Model
- Spatial Strategy + Optimized Layout (alternativas)
- Validated Space + Spatial Report

**Escalas servidas:**

| Escala            | Exemplo                | Ênfase espacial                                         |
| ----------------- | ---------------------- | ------------------------------------------------------- |
| **Micro**         | Quiosque, balcão       | Fluxo cliente, visibilidade produto, ergonomia operador |
| **Room**          | Consultório, provador  | Privacidade, supervisão, conforto                       |
| **Unit**          | Loja, apartamento      | Programa, circulação, hierarquia                        |
| **Building**      | Escola, hospital       | Zoning, fluxos separados, capacidade                    |
| **Campus / site** | Parque empresarial     | Movimento veículo/pedestre, clusters                    |
| **Urban**         | Quarteirão, masterplan | Uso solo, permeabilidade, equipamentos                  |

---

## 2. Principles

| #         | Princípio                           | Comportamento                                             |
| --------- | ----------------------------------- | --------------------------------------------------------- |
| **SpP1**  | **Space before form**               | Organização espacial precede geometria e estética         |
| **SpP2**  | **Program is spatial**              | Programa traduz-se em Spatial Program mensurável          |
| **SpP3**  | **Circulation is structure**        | Fluxos definem esqueleto espacial — não corredor leftover |
| **SpP4**  | **Experience is designed**          | Experience Model explícito — não acidental                |
| **SpP5**  | **Scale-adaptive reasoning**        | Mesmo motor — parâmetros por escala/domain                |
| **SpP6**  | **Accessibility is mandatory**      | Acessibilidade integrada — não add-on                     |
| **SpP7**  | **Comfort is functional**           | Conforto ambiental = requisito espacial                   |
| **SpP8**  | **Always alternative layout**       | Mínimo duas Optimized Layout quando decisão material      |
| **SpP9**  | **Validate before handoff**         | Validated Space antes de DIE Layout Proposal final        |
| **SpP10** | **Human approves spatial strategy** | Spatial Strategy confirmada — input DIE                   |

---

## 3. Human Experience

**Função:** Modelar **experiência humana** no espaço — jornada, percepção, ergonomia.

### 3.1 Experience Model

| Campo                    | Conteúdo                                  |
| ------------------------ | ----------------------------------------- |
| **User types**           | Visitante, operador, staff, criança, PCD… |
| **Journey stages**       | Chegada → orientação → uso → saída        |
| **Touchpoints**          | Onde utilizador interage com espaço       |
| **Emotional targets**    | Acolhimento, eficiência, wonder, calma…   |
| **Pain points to avoid** | Confusão, fila, exposição indesejada      |
| **Dwell time targets**   | Por zona — retail vs healthcare           |
| **Ergonomics**           | Alturas, alcances, postura — conceptual   |

### 3.2 Ergonomics dimensions

| Dimensão              | Aplicação                         |
| --------------------- | --------------------------------- |
| **Reach zones**       | Balcão, prateleira, operação      |
| **Clearance**         | Passagem, roda, cadeira           |
| **Work triangle**     | Cozinha, laboratório — domain     |
| **Line of sight**     | Supervisão educacional, segurança |
| **Fatigue reduction** | Corredor hospitalar, turno longo  |

### 3.3 Promotional vs civil

Promotional — **narrativa e fluxo marca** elevados. Civil — **programa e norma** elevados. Experience Model pesa accordingly.

---

## 4. Functional Relationships

**Função:** **Functional Matrix** — quem precisa estar perto de quem, longe de quem.

### 4.1 Functional Matrix structure

| Relação                | Código | Significado                         |
| ---------------------- | ------ | ----------------------------------- |
| **Required adjacent**  | A+     | Deve partilhar fronteira            |
| **Preferred adjacent** | A      | Desejável proximidade               |
| **Neutral**            | N      | Sem preferência                     |
| **Separated**          | S      | Não adjacente — distância mínima    |
| **Isolated**           | I      | Separado — barreira acústica/visual |

### 4.2 Matrix construction

1. Listar ambientes do Spatial Program
2. Derivar relações de briefing, operação, norma
3. Marcar separações obrigatórias — sujo/limpo, público/serviço, barulho/silêncio
4. Pesar por Domain — hospital vs retail
5. Flag conflitos impossíveis — matrix over-constrained

### 4.3 Functional clusters

Ambientes com relações A+ formam **clusters** — candidatos a zona única ou piso contíguo.

---

## 5. Spatial Hierarchy

**Função:** **Hierarquia espacial** — importância, escala, sequência, dominância.

### 5.1 Hierarchy levels

| Nível         | Exemplo                                  |
| ------------- | ---------------------------------------- |
| **Dominant**  | Atrium, praça coberta, main retail floor |
| **Primary**   | Salas principais, área vendas            |
| **Secondary** | Apoio, circulação principal              |
| **Tertiary**  | Storage, técnico, serviço                |
| **Hidden**    | MEP, lixo, staff only                    |

### 5.2 Hierarchy expression (conceptual)

| Mecanismo            | Efeito                 |
| -------------------- | ---------------------- |
| **Volume**           | Pé-direito, área       |
| **Light**            | Claridade relativa     |
| **Position**         | Centro vs periferia    |
| **Access**           | Público vs restrito    |
| **Materiality hint** | Acabamento — link DLIE |

### 5.3 Urban scale hierarchy

Masterplan — **equipamento público > habitação > serviço** — hierarquia urbana no Spatial Strategy.

---

## 6. Circulation Intelligence

**Função:** **Circulation Map** — rotas, capacidade, hierarquia, segurança.

### 6.1 Circulation types

| Tipo                 | Uso                            |
| -------------------- | ------------------------------ |
| **Public main**      | Fluxo principal visitante      |
| **Public secondary** | Alternativa, retorno           |
| **Service**          | Carga, staff, limpeza          |
| **Emergency**        | Saída, rotas fuga — Regulatory |
| **Accessible**       | Rota PCD contínua              |
| **Vehicular**        | Veículo, entrega               |

### 6.2 Circulation Map structure

| Elemento            | Conteúdo                        |
| ------------------- | ------------------------------- |
| **Routes**          | Identificadores, hierarquia     |
| **Capacity**        | Largura conceptual, pessoas/min |
| **Direction**       | Unidirecional, bidirecional     |
| **Connections**     | Zona origem → destino           |
| **Bottleneck risk** | Flag                            |
| **Dead-end risk**   | Flag                            |

### 6.3 Circulation rules (conceptual)

- Emergency route **never** through dead-end only
- Service **separated** from public where possible
- Retail — **loop** preferred over dead-end aisle
- Healthcare — **clean corridor** separated from dirty

### 6.4 Link DIE

DIE Circulation Intelligence consome Circulation Map — não re-derive silently.

---

## 7. Visibility

**Função:** **Visibility Map** — vistas, privacidade, supervisão, retail.

### 7.1 Visibility dimensions

| Dimensão              | Conteúdo                    |
| --------------------- | --------------------------- |
| **Desired views**     | Paisagem, monitor, produto  |
| **Privacy zones**     | WC, consultório, dormitório |
| **Supervision lines** | Educação, retail anti-furto |
| **Sightlines retail** | Entrada → produto hero      |
| **Visual connection** | Open plan vs enclosure      |
| **Block views**       | O que não deve ver          |

### 7.2 Visibility Map structure

| Campo         | Conteúdo                        |
| ------------- | ------------------------------- |
| **Zone pair** | A sees B — yes/no/partial       |
| **Purpose**   | Supervision, marketing, privacy |
| **Priority**  | High / medium / low             |

### 7.3 Conflicts

Open supervision vs privacy → Spatial Validation — trade-off explicit.

---

## 8. Accessibility

**Função:** **Acessibilidade universal** — NBR 9050, rotas, dimensões, equipamentos.

### 8.1 Accessibility checklist (spatial)

| Critério                        | Spatial check                      |
| ------------------------------- | ---------------------------------- |
| **Continuous accessible route** | Entrada → todos ambientes públicos |
| **Door clear width**            | Conceptual minimum                 |
| **Ramp gradient**               | When level change                  |
| **Turning space**               | Wheelchair                         |
| **Sanitary accessible**         | Count, location                    |
| **Signage/tactile**             | Wayfinding                         |
| **Elevator**                    | When multi-level                   |

### 8.2 Regulatory link

[Regulatory Intelligence Engine](REGULATORY_INTELLIGENCE_ENGINE.md) Applicable Rules → hard constraints Spatial Validation.

### 8.3 Beyond minimum

Briefing "inclusive design" → Comfort Profile + Experience Model extended — não só compliance mínima.

---

## 9. Spatial Flexibility

**Função:** **Flexibilidade espacial** — adaptação futura, multi-uso, modularidade.

### 9.1 Flexibility types

| Tipo                   | Descrição               |
| ---------------------- | ----------------------- |
| **Partition flexible** | Divisórias movíveis     |
| **Program swap**       | Sala A/B intercambiável |
| **Expansion reserve**  | Área crescimento        |
| **Event mode**         | Espaço normal vs evento |
| **Seasonal**           | Outdoor/indoor          |

### 9.2 Spatial Strategy implication

Flexibility **cost** — área extra, storage partitions — trade-off Spatial Report.

### 9.3 Kiosk to urban

| Scale    | Flexibility               |
| -------- | ------------------------- |
| Quiosque | Modular rearrange nightly |
| Office   | Open plan vs cells        |
| Urban    | Phase development parcels |

---

## 10. Environmental Comfort

**Função:** **Comfort Profile** — conforto ambiental por zona espacial.

**Conforto visual:** [Lighting Intelligence Engine](LIGHTING_INTELLIGENCE_ENGINE.md) — Visual Comfort Report. **Conforto acústico:** [Acoustics Intelligence Engine](ACOUSTICS_INTELLIGENCE_ENGINE.md) — Acoustic Profile por zona. SPIE Comfort Profile **consome** LTIE + ACOIE para validação layout.

### 10.1 Comfort Profile dimensions

| Dimensão        | Conteúdo                                          |
| --------------- | ------------------------------------------------- |
| **Thermal**     | Sol, sombra, ventilação — link Site Solar/Wind    |
| **Visual**      | Glare, daylight — LTIE Visual Comfort Report link |
| **Acoustic**    | Quiet vs active — ACOIE Acoustic Profile link     |
| **Air quality** | Ventilation path                                  |
| **Olfactory**   | Separação cozinha/lixo                            |

### 10.2 Site integration

[Site Intelligence Engine](SITE_INTELLIGENCE_ENGINE.md) Solar/Wind/Climate → Comfort Profile por orientação zona.

### 10.3 Zone comfort targets

Cada ambiente Spatial Program → comfort target — office silent, restaurant lively, hospital controlled.

---

## 11. Crowd Flow

**Função:** **Fluxo de público** — capacidade, pico, fila, segurança — evento a urbano.

### 11.1 Crowd dimensions

| Dimensão           | Conteúdo               |
| ------------------ | ---------------------- |
| **Occupancy load** | Pessoas por zona       |
| **Peak flow**      | Entrada/saída evento   |
| **Queue space**    | Fila dimensional       |
| **Density**        | Confortável vs max     |
| **Counterflow**    | Conflito sentidos      |
| **Egress time**    | Emergency — Regulatory |

### 11.2 Crowd Flow Map (part of Circulation)

| Element             | Content            |
| ------------------- | ------------------ |
| **Entry rate**      | pessoas/hora       |
| **Bottleneck**      | Identificação      |
| **Holding space**   | Fila, vestíbulo    |
| **Spread strategy** | Distribuir público |

### 11.3 Scales

| Scale           | Crowd focus     |
| --------------- | --------------- |
| Quiosque        | 2–5 concurrent  |
| Loja            | Peak Saturday   |
| Estádio / feira | Mass egress     |
| Urban plaza     | Event gathering |

---

## 12. Program Optimization

**Função:** **Optimizar programa espacial** — áreas, eficiência, ratios, sobreposição.

### 12.1 Optimization targets

| Target                     | Maximize / minimize              |
| -------------------------- | -------------------------------- |
| **Net/gross ratio**        | Maximize net program             |
| **Circulation %**          | Minimize within norm             |
| **Adjacency satisfaction** | Maximize Functional Matrix score |
| **Dual use**               | Maximize se flexibility desired  |
| **Cost area**              | Minimize expensive m² — domain   |

### 12.2 Spatial Program structure

| Campo               | Conteúdo             |
| ------------------- | -------------------- |
| **Space ID**        | Identificador        |
| **Name**            | Ambiente             |
| **Area target**     | m² min/target/max    |
| **Count**           | Repetições           |
| **Priority**        | Mandatory / optional |
| **Hierarchy level** | §5                   |
| **Comfort ref**     | Comfort Profile      |
| **Regulatory ref**  | Se aplicável         |

### 12.3 Program vs brief gap

Brief incompleto → Spatial Program com gaps — assumptions declared — não inventar sala silenciosamente.

---

## 13. Spatial Validation

**Função:** Validar **Optimized Layout** — critérios espaciais antes handoff DIE.

### 13.1 Validation categories

| Categoria             | Checks                                |
| --------------------- | ------------------------------------- |
| **Program**           | Todas mandatory spaces allocated      |
| **Functional Matrix** | A+ satisfied; S/I respected           |
| **Circulation**       | Routes complete; emergency            |
| **Accessibility**     | Continuous route                      |
| **Visibility**        | Privacy conflicts resolved or flagged |
| **Comfort**           | Critical zones meet target            |
| **Crowd**             | Peak capacity                         |
| **Regulatory**        | Areas, widths — Regulatory Engine     |

### 13.2 Validated Space artefact

| Campo               | Conteúdo              |
| ------------------- | --------------------- |
| **Validation ID**   | Identificador         |
| **Layout ref**      | Optimized Layout      |
| **Result**          | Pass / Warning / Fail |
| **Blocking issues** | List                  |
| **Warnings**        | Advisory              |

### 13.3 Fail behavior

Fail blocking → não handoff DIE Layout Proposal — resolve or human accepted risk.

---

## 14. Workflow

**Função:** Pipeline espacial completo.

### 14.1 Pipeline

```
Briefing + Site Strategy + Domain Context + Regulatory hints
    → Parse program → Spatial Program
    → Functional Matrix
    → Experience Model + Spatial Strategy
    → Circulation Map + Visibility Map + Comfort Profile
    → Layout generation (conceptual zones — not geometry)
    → Program Optimization
    → Optimized Layout alternatives (≥2)
    → Spatial Validation → Validated Space
    → Spatial Report
    → Human Spatial Strategy approval
    → Design Intelligence Engine (Layout Proposal, Spatial Intent)
```

### 14.2 Gates

| Gate                 | Condition                        |
| -------------------- | -------------------------------- |
| **G1 — Program**     | Spatial Program minimum complete |
| **G2 — Matrix**      | Functional Matrix defined        |
| **G3 — Circulation** | Circulation Map complete         |
| **G4 — Validation**  | Pass or accepted warnings        |
| **G5 — Human**       | Spatial Strategy approved        |

### 14.3 Scale routing

Domain + area magnitude → workflow depth:

| Condition      | Depth                                  |
| -------------- | -------------------------------------- |
| Micro (< 50m²) | Program + circulation simplified       |
| Standard       | Full pipeline                          |
| Urban          | + crowd, permeability, land use matrix |

---

## 15. Rules

| ID        | Regra                                        |
| --------- | -------------------------------------------- |
| **SpR1**  | Spatial Program antes de Optimized Layout    |
| **SpR2**  | Functional Matrix antes de layout final      |
| **SpR3**  | Circulation Map antes de Validated Space     |
| **SpR4**  | Mínimo duas Optimized Layout alternatives    |
| **SpR5**  | Accessibility check mandatory                |
| **SpR6**  | Emergency circulation — Regulatory alignment |
| **SpR7**  | Spatial Validation antes DIE Layout Proposal |
| **SpR8**  | Human Spatial Strategy approval              |
| **SpR9**  | Experience Model para espaço público         |
| **SpR10** | Crowd analysis se occupancy > threshold      |
| **SpR11** | Site Strategy consumed when building scale   |
| **SpR12** | Spatial Report traceable to artifacts        |

---

## 16. Constraints

| Constraint                 | Descrição                         |
| -------------------------- | --------------------------------- |
| **No floor plan geometry** | Zonas lógicas only                |
| **DIE boundary**           | Decisão e approval — DIE          |
| **Site boundary**          | Implantação — Site IE             |
| **Regulatory hard**        | Norma prevalece                   |
| **No silent program**      | Gaps declared                     |
| **Human authorship**       | Strategy approval                 |
| **Scale honesty**          | Micro ≠ urban depth forced        |
| **Domain overlay**         | Domain Context active             |
| **Reference not truth**    | Layout cognitivo até DIE decision |
| **No auto-approval**       | G5 human gate                     |

---

## 17. Anti-Patterns

| Anti-pattern                     | Perigo                | Correção                      |
| -------------------------------- | --------------------- | ----------------------------- |
| **Geometry before space**        | Form-first            | SpP1                          |
| **Corridor leftover**            | Fluxo quebrado        | SpP3                          |
| **Skip Functional Matrix**       | Adjacências erradas   | SpR2                          |
| **Accessibility afterthought**   | Non-compliance        | SpR5                          |
| **Single layout**                | Falsa inevitabilidade | SpR4                          |
| **Ignore crowd peak**            | Event unsafe          | SpR10                         |
| **Copy template plan**           | Wrong program         | Spatial Program from brief    |
| **Skip Experience Model retail** | Brand fail            | SpR9                          |
| **Urban with kiosk depth**       | Under-analysis        | Scale routing                 |
| **Validation skip**              | DIE invalid input     | SpR7                          |
| **Duplicate DIE zoning**         | Divergence            | SIE feeds DIE — single source |
| **Comfort ignored**              | Unusable space        | SpP7                          |

---

## 18. Future Evolution

| Extension                                  | Governance                |
| ------------------------------------------ | ------------------------- |
| Agent-based crowd simulation hook          | Advisory — EDR            |
| Real-time occupancy feedback               | Experience Model update   |
| VR spatial preview validation              | ArchViz link              |
| IFC space program import                   | Spatial Program extension |
| AI typology suggestion                     | Domain — human confirm    |
| Multi-floor vertical circulation optimizer | Circulation Map extension |

**Frozen:** SpP1–10, SpR1–12, no geometry, human strategy approval, DIE handoff gate.

---

## 19. Integration

**Função:** Integração com motores PE AI Studio.

### 19.1 Upstream

| Motor                                | Provides                                          |
| ------------------------------------ | ------------------------------------------------- |
| **Site Intelligence Engine**         | Site Strategy, orientation, views, comfort inputs |
| **Domain Intelligence Architecture** | Typologies, weights, terminology                  |
| **Regulatory Intelligence Engine**   | Accessibility, egress, areas                      |
| **Context Engine / KG**              | Briefing, programa nodes                          |

### 19.2 Downstream

| Motor                                        | Receives                                                                                                |
| -------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| **Design Intelligence Engine**               | Spatial Program, Optimized Layout, Circulation Map → Layout Proposal, Spatial Intent, Functional Intent |
| **Behavioral Intelligence Engine**           | Circulation Map, Experience Model → Flow Analysis, Experience Map enrichment                            |
| **Design Language Intelligence Engine**      | Spatial hierarchy → aesthetic DNA                                                                       |
| **Computational Design Intelligence Engine** | Zone logic — parametric if needed                                                                       |
| **Rhino Intelligence Engine**                | Zone semantics — when modeled                                                                           |
| **Engineering Intelligence Engine**          | Program areas — quantitativos                                                                           |
| **Regulatory Intelligence Engine**           | Compliance spatial evidence                                                                             |

### 19.3 DIE handoff contract

| SPIE artifact    | DIE artifact                   |
| ---------------- | ------------------------------ |
| Spatial Strategy | Spatial Intent input           |
| Optimized Layout | Layout Proposal seed           |
| Circulation Map  | Circulation Intelligence input |
| Validated Space  | Pre-condition Design Approval  |
| Spatial Report   | Design Comparison evidence     |

### 19.4 Promotional architecture

Experience Model + Crowd Flow + Visibility retail — **elevated weight** — Domain Promotional/Retail.

---

## 20. Epílogo

_Chief AI Architect — PE AI Studio — 2026_

O Spatial Intelligence Engine é onde o projecto **pensa antes de desenhar** — no quiosque que precisa de três metros de fluxo, na loja que precisa de sightline para o produto, no hospital que não pode cruzar limpo com sujo, no masterplan que precisa de permeabilidade.

Espaço não é leftover entre paredes. É **programa, relação, fluxo, experiência e conforto** — pensados, validados, comparados — antes da primeira linha.

A IA **organiza, mapeia, optimiza e valida**. O arquitecto **decide e desenha** — com [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md) a fechar o ciclo de aprovação.

**Pense o espaço. Modele a experiência. Optimise o layout. Pare. O arquitecto projeta.**

---

## Document History

| Version | Date       | Author             | Changes                             |
| ------- | ---------- | ------------------ | ----------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Spatial Intelligence Engine |

## Related Documents

| Document                                                                          | Relationship                                        |
| --------------------------------------------------------------------------------- | --------------------------------------------------- |
| [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md)                       | Downstream — decisions                              |
| [Site Intelligence Engine](SITE_INTELLIGENCE_ENGINE.md)                           | Upstream — implantation                             |
| [Domain Intelligence Architecture](DOMAIN_INTELLIGENCE_ARCHITECTURE.md)           | Specialization                                      |
| [Regulatory Intelligence Engine](REGULATORY_INTELLIGENCE_ENGINE.md)               | Accessibility, egress                               |
| [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md)                         | Spatial cognition                                   |
| [Behavioral Intelligence Engine](BEHAVIORAL_INTELLIGENCE_ENGINE.md)               | Downstream — human behavior depth                   |
| [Sustainability Intelligence Engine](SUSTAINABILITY_INTELLIGENCE_ENGINE.md)       | Downstream — Comfort Report depth, certification    |
| [Environmental Intelligence Engine](ENVIRONMENTAL_INTELLIGENCE_ENGINE.md)         | Upstream — bioclimatic comfort context              |
| [Lighting Intelligence Engine](LIGHTING_INTELLIGENCE_ENGINE.md)                   | Upstream — Visual Comfort Report, lighting strategy |
| [Acoustics Intelligence Engine](ACOUSTICS_INTELLIGENCE_ENGINE.md)                 | Upstream — Acoustic Profile, soundscape             |
| [Design Philosophy Intelligence Engine](DESIGN_PHILOSOPHY_INTELLIGENCE_ENGINE.md) | Upstream — urban/human scale principles             |

## Reasoning Pipeline

```
Briefing + Site Strategy + Domain
    → Spatial Program + Functional Matrix
    → Experience Model + Circulation + Visibility + Comfort
    → Optimized Layout → Validation → Spatial Report
    → Design Intelligence Engine
```
