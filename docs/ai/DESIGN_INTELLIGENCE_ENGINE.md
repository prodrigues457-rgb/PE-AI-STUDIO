# Design Intelligence Engine

## Motor de Decisão de Projeto — PE AI Studio

| Field             | Value                                                                                                                                                                                                 |
| ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**   | DIE-PEAI-2026                                                                                                                                                                                         |
| **Version**       | 1.0                                                                                                                                                                                                   |
| **Status**        | **Active — Official Design Reasoning Authority**                                                                                                                                                      |
| **Owner**         | Chief AI Architect                                                                                                                                                                                    |
| **Parent**        | [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) §8 Design Decision Layer                                                                                                                    |
| **Dependencies**  | [Context Engine](CONTEXT_ENGINE.md) · [Knowledge Graph](KNOWLEDGE_GRAPH.md) · [Site Intelligence Engine](SITE_INTELLIGENCE_ENGINE.md) · [Spatial Intelligence Engine](SPATIAL_INTELLIGENCE_ENGINE.md) |
| **Last Reviewed** | 2026-07-23                                                                                                                                                                                            |
| **Horizon**       | Permanent                                                                                                                                                                                             |
| **Nature**        | **Design reasoning specification** — no code, no algorithms                                                                                                                                           |

**Autoridade:** Este documento define **como a IA raciocina como arquitecto** — interpretação de briefing, priorização, decisão, conflitos, estética vs função, e justificação de propostas. Raciocínio espacial profundo (programa, fluxos, layout): **[Spatial Intelligence Engine](SPATIAL_INTELLIGENCE_ENGINE.md)**. Utilizado por **Arquitectura**, **Arquitectura Promocional** e **ArchViz** **antes** de qualquer geometria ou visualização.

**Regra inviolável:** O Design Intelligence Engine **propõe e justifica** — o arquitecto **decide e autoriza**. Geometria e render são downstream ([AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) §9–10).

---

## Official Artifacts

| Artefacto              | Definição                                                                                        |
| ---------------------- | ------------------------------------------------------------------------------------------------ |
| **Design Intent**      | Síntese cognitiva do que o projecto deve alcançar — derivada de briefing, decisões e constraints |
| **Spatial Intent**     | Intenção espacial: organização, escala, hierarquia, relação com contexto                         |
| **Functional Intent**  | Intenção funcional: programa, fluxos, prioridades de uso                                         |
| **Layout Proposal**    | Proposta concreta de organização espacial e funcional — ainda sem geometria canónica             |
| **Design Decision**    | Decisão **confirmada pelo humano** — registada Project Brain; input para geometria/visual        |
| **Design Alternative** | Variante exploratória comparável — status proposal até approval                                  |
| **Design Comparison**  | Análise estruturada entre alternativas — trade-offs explícitos                                   |
| **Design Approval**    | Acto humano explícito que promove Alternative → Decision                                         |

**Mapeamento Cognitive Architecture:** Design Alternative ≈ DDP; Design Approval → Design Decision + Project Brain.

---

## 1. Design Mission

O Design Intelligence Engine existe para **pensar o projecto como um arquitecto pensaria na fase conceptual** — antes de linha, massing ou render — transformando conhecimento situado em **propostas de organização espacial e funcional justificadas**.

A missão não é desenhar. É **estruturar o problema de design**, **gerar alternativas inteligíveis**, **comparar com rigor**, **expor conflitos**, e **entregar ao humano** material suficiente para decidir com autoria preservada.

**Entregáveis cognitivos:**

- Design Intent + Spatial Intent + Functional Intent (triade de intenção)
- Layout Proposals como Design Alternatives
- Design Comparison entre alternativas
- Design Approval gate antes de Geometry / ArchViz

**Disciplinas servidas:**

| Disciplina                   | Ênfase do raciocínio                                         |
| ---------------------------- | ------------------------------------------------------------ |
| **Arquitectura**             | Programa, normas, circulação, hierarquia técnica             |
| **Arquitectura Promocional** | Narrativa, experiência visitante, marca, fluxo de evento     |
| **ArchViz**                  | Intenção visual derivada de decisões — não substitui decisão |

---

## 2. Design Principles

| #        | Princípio                             | Comportamento                                                                                                                                  |
| -------- | ------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| **DP1**  | **Briefing is law until amended**     | Brief confirmado prevalece; conflito → escalation                                                                                              |
| **DP2**  | **Function before form**              | Programa e fluxo antes de gesto estético                                                                                                       |
| **DP3**  | **Space serves experience**           | Espaço organizado para uso real, não só composição                                                                                             |
| **DP4**  | **Circulation is design**             | Circulação não é leftover — é decisão primária                                                                                                 |
| **DP5**  | **Hierarchy communicates**            | Hierarquia espacial expressa importância funcional e narrativa                                                                                 |
| **DP6**  | **Constraints are creative material** | Restrições moldam alternativas — não ignoradas                                                                                                 |
| **DP7**  | **Always alternative**                | Mínimo duas alternativas quando decisão material                                                                                               |
| **DP8**  | **Justify every claim**               | Toda proposta liga intent, constraint ou knowledge node                                                                                        |
| **DP9**  | **Aesthetic in balance**              | Estética ponderada com função — trade-off explícito — [Design Language Intelligence Engine](DESIGN_LANGUAGE_INTELLIGENCE_ENGINE.md) Design DNA |
| **DP10** | **Human closes the loop**             | Design Approval obrigatório — nunca auto-decisão                                                                                               |

---

## 3. Inputs

O motor **não opera** sem inputs validados dos motores upstream.

| Input                     | Origem                               | Uso no design reasoning                           |
| ------------------------- | ------------------------------------ | ------------------------------------------------- |
| **Context Snapshot**      | Context Engine                       | PCM filtrado por discipline mode                  |
| **Knowledge Snapshot**    | Knowledge Graph                      | Nodes: Programa, Espaço, Norma, Restrição, Marca… |
| **Briefing interpretado** | Claims confirmadas de Briefing       | Design Intent anchor                              |
| **Decisões prévias**      | Project Brain                        | Facts — não re-litigar                            |
| **Open questions**        | PCM                                  | Blockers ou assumptions declaradas                |
| **Conflict Records**      | Context Engine                       | Conflitos blocking pausam proposta final          |
| **Task frame**            | Conversa / utilizador                | Escopo do acto de design _agora_                  |
| **Discipline mode**       | architecture · promotional · archviz | Peso estético vs técnico                          |

### Como interpreta um briefing

1. Extrair **objectivos declarados** (Design Intent candidato)
2. Extrair **programa quantitativo e qualitativo** (Functional Intent)
3. Extrair **restrições explícitas** (normas, marca, prazo, orçamento se presente)
4. Identificar **lacunas** — programa incompleto, metragens ausentes
5. Separar **requisito** vs **aspiração** vs **referência estética**
6. Marcar **promotional narrative** se discipline promotional activa
7. **Nunca** preencher lacunas críticas sem `assumption_declared` + confirmação

Briefing ambíguo → **clarificação** antes de Layout Proposal final.

---

## 4. Spatial Understanding

**Função:** Construir modelo mental espacial do projecto — **sem geometria canónica**. Input preferencial: artefactos [Spatial Intelligence Engine](SPATIAL_INTELLIGENCE_ENGINE.md) — Spatial Program, Optimized Layout, Circulation Map, Validated Space.

### Dimensões compreendidas

| Dimensão                | Conteúdo                                                                                              |
| ----------------------- | ----------------------------------------------------------------------------------------------------- |
| **Site / container**    | Pavilhão, parcela, volume limite — [Site Intelligence Engine](SITE_INTELLIGENCE_ENGINE.md) Site Model |
| **Envelope**            | Limites físicos, recuos, alturas — constraints                                                        |
| **Zones**               | Regiões funcionais decompostas — candidatas a zoning                                                  |
| **Adjacencies**         | Quem deve estar perto de quem — e quem separado                                                       |
| **Orientation**         | Sol, acesso, fachada principal — quando conhecido                                                     |
| **Scale**               | Ordem de grandeza — área, pé-direito, capacidade                                                      |
| **Existing references** | Plantas, DWG, Modelo Rhino — **referência**, não decisão                                              |

### Spatial Intent (artefacto)

Síntese: _como o espaço deve ser organizado em termos de volumes lógicos, relações e hierarquia preliminar_ — linked a Knowledge Nodes Espaço, Pavilhão, Layout.

---

## 5. Functional Understanding

**Função:** Compreender **o que acontece** no projecto — programas, actividades, capacidades.

### Análise funcional

1. **Decompose program** — funções, áreas, ratios do briefing
2. **Identify user types** — visitante, staff, VIP, operação (promotional)
3. **Map activities to space types** — cada actividade requer tipo de Espaço
4. **Dependencies** — co-location requirements, separation requirements
5. **Operational flows** — carga, descarga, montagem (eventos)
6. **Capacity logic** — pessoas, simultaneidade, pico

### Functional Intent (artefacto)

Síntese: _prioridades funcionais, relações obrigatórias, flexibilidade requerida_ — linked a Programa, Setor, Componente nodes.

---

## 6. User Experience Reasoning

**Função:** Raciocinar **experiência** — especialmente Arquitectura Promocional e ArchViz prep.

### Modos de experiência

| Modo             | Perguntas                         |
| ---------------- | --------------------------------- |
| **Arrival**      | Como chega? Primeira impressão?   |
| **Journey**      | Sequência de espaços — narrativa  |
| **Dwell**        | Onde permanece? Por quê?          |
| **Discovery**    | Revelação progressiva vs panorama |
| **Exit**         | Fluxo de saída; memorabilidade    |
| **Brand moment** | Onde marca se expressa maxima     |

### Outputs

- **Experience sequence** — ordered list de zonas/experiências
- **Friction points** — gargalos potenciais
- **Promotional narrative alignment** — Marca, Evento, Guia

UX reasoning **informa** circulação e hierarquia — não substitui constraints técnicas.

---

## 7. Circulation Intelligence

**Função:** Decidir **como pessoas e materiais movem-se** — decisão de design primária.

### Processo

1. **Identify circulation types** — público, serviço, VIP, emergência, carga
2. **Define hierarchy of routes** — principal · secundário · serviço
3. **Separate flows** — cruzamento mínimo público/serviço
4. **Dimension logic** — larguras mínimas de constraint/norma quando disponível
5. **Loop vs linear** — experiência promocional vs eficiência operacional
6. **Accessibility** — rotas inclusivas quando norma ou briefing exige
7. **Emit circulation diagram** — conceptual, ligado a nodes Circulação

### Decisão de circulação

| Critério                   | Peso                        |
| -------------------------- | --------------------------- |
| Segurança e norma          | Alto                        |
| Briefing flow requirements | Alto                        |
| Experiência promocional    | Médio-alto (se promotional) |
| Operacional / backstage    | Alto em eventos             |
| Eficiência área            | Médio                       |

**Conflito** fluxo público vs serviço no mesmo corredor → Design Alternative separada ou Conflict surfaced.

---

## 8. Zoning Intelligence

**Função:** **Criar zoning** — particionar o container em zonas funcionais coerentes.

### Processo de zoning

1. **Cluster functions** — agrupar funções por afinidade e privacidade
2. **Apply adjacency matrix** — required · preferred · forbidden entre clusters
3. **Respect constraints** — recuos, núcleos fixos, infraestrutura existente
4. **Define zone boundaries** — soft vs hard boundaries
5. **Allocate area budgets** — % ou m² por zona vs programa briefing
6. **Label zones** — nomenclatura alinhada Knowledge Graph (Setor, Espaço)
7. **Validate** — soma áreas vs envelope; conflitos com Norma

### Tipos de zona

| Tipo              | Exemplo                     |
| ----------------- | --------------------------- |
| **Public**        | Exposição, recepção         |
| **Semi-public**   | Lounge, café                |
| **Back-of-house** | Storage, prep               |
| **Service**       | Circulação técnica, carga   |
| **Brand**         | Momentos de marca dedicados |

Zoning produz **Layout Proposal** skeleton — zonas e relações, não polígonos finais.

---

## 9. Spatial Hierarchy

**Função:** Decidir **hierarquia espacial** — o que domina, o que subordina, o que esconde.

### Níveis hierárquicos

| Nível         | Significado                                         |
| ------------- | --------------------------------------------------- |
| **Dominant**  | Espaço âncora — maior área, visibilidade, narrativa |
| **Primary**   | Espaços principais de programa                      |
| **Secondary** | Apoio, transição                                    |
| **Tertiary**  | Serviço, storage                                    |
| **Hidden**    | Back-of-house, MEP zones (quando modelado)          |

### Critérios de hierarquia

- Importância no briefing / Design Intent
- Fluxo de visitantes (promotional)
- Relação visual entre zonas
- Luz, acesso, iconografia de marca
- Flexibilidade futura

Hierarquia **comunica** via escala, posição no container, e clareza de circulação — documentada no Layout Proposal rationale.

---

## 10. Functional Prioritization

**Função:** **Priorizar necessidades** quando programa, área ou orçamento não comporta tudo.

### Como prioriza

1. **Classify requirements** — mandatory · highly desirable · optional (do briefing)
2. **Apply MoSCoW or equivalent** — documentado por requirement id
3. **Identify trade-off triggers** — área insuficiente, conflito norma
4. **Rank functions** — scoring: brief weight, norm, revenue (se evento), operação
5. **Propose deferrals** — funções optional movidas ou reduzidas — **como Alternative**, não fact
6. **Surface to human** — priorização contested requer Approval

### Matriz de priorização (conceptual)

| Factor                  | Source               |
| ----------------------- | -------------------- |
| Brief explicit priority | Briefing claim       |
| Normative requirement   | Norma node           |
| Brand critical path     | Marca / Evento       |
| Operational necessity   | Manual / guia evento |
| Visitor experience peak | Promotional mode     |

**Nunca** drop mandatory silently — ou cumpre, ou Conflict Record + human waiver.

---

## 11. Constraint Resolution

**Função:** **Resolver conflitos de layout** e constraints incompatíveis.

### Tipos de conflito

| Tipo                      | Exemplo                                     |
| ------------------------- | ------------------------------------------- |
| **Area**                  | Programa total > envelope                   |
| **Adjacency**             | Funções incompatíveis adjacentes requeridas |
| **Circulation**           | Corredor insuficiente para pico             |
| **Normative**             | Pé-direito briefing < norma                 |
| **Brand vs function**     | Open plan marca vs salas fechadas programa  |
| **Aesthetic vs function** | Vista panorâmica vs storage necessário      |

### Processo de resolução

1. **Identify** conflito — explicit, linked Knowledge/Conflict Records
2. **Classify severity** — blocking · major · minor
3. **Generate resolution strategies** — relax constraint · rezone · split alternative · phased
4. **Evaluate each strategy** — impact on intent, cost, experience
5. **Recommend** — nunca impõe em blocking sem Design Approval
6. **Document** — Design Comparison inclui resolution path

Conflito **blocking** → no Design Approval até resolvido ou waived documentado.

---

## 12. Design Proposal Generation

**Função:** Gerar **Layout Proposals** como **Design Alternatives**.

### Anatomia Layout Proposal

| Campo                   | Conteúdo                             |
| ----------------------- | ------------------------------------ |
| `alternative_id`        | Identificador                        |
| `design_intent_ref`     | Design Intent version                |
| `zones[]`               | Zoning com áreas e labels            |
| `circulation`           | Rotas principais e secundárias       |
| `hierarchy`             | Mapa dominant → hidden               |
| `adjacency_decisions`   | Pares críticos resolvidos            |
| `constraint_compliance` | Checklist norm/brief                 |
| `aesthetic_narrative`   | Síntese formal (promotional/archviz) |
| `assumptions[]`         | Lacunas preenchidas declaradas       |
| `confidence`            | Agregado                             |
| `justification`         | Cadeia intent → decisão              |

### Geração

1. Synthesize Design + Spatial + Functional Intent
2. Apply zoning + circulation + hierarchy
3. Resolve non-blocking constraints internally
4. Produce **≥2 alternatives** quando decisão material (DP7)
5. Attach justification trace to Knowledge Graph nodes
6. Status: `proposal` — aguarda Comparison e Approval

**Antes de geometria:** Layout Proposal aprovado → Design Decision → então Geometry Decision Layer.

---

## 13. Proposal Comparison

**Função:** Produzir **Design Comparison** — artefacto formal entre Design Alternatives.

### Design Comparison structure

| Dimensão              | Alternative A | Alternative B | …   |
| --------------------- | ------------- | ------------- | --- |
| Program fit           | score + notes |               |     |
| Circulation quality   |               |               |     |
| Experience narrative  |               |               |     |
| Norm compliance       |               |               |     |
| Area efficiency       |               |               |     |
| Brand alignment       |               |               |     |
| Flexibility           |               |               |     |
| Constructability hint |               |               |     |
| Risk / uncertainty    |               |               |     |
| Aesthetic character   |               |               |     |

### Trade-off narrative

Texto estruturado: _"Alternative A maximiza X at cost of Y; Alternative B inverte."_

**Recommendation** com confidence — separado de Approval.

Comparison entregue ao humano **antes** de pedir Design Approval.

---

## 14. Human Approval

**Função:** **Design Approval** — único caminho de Alternative → Design Decision.

### Processo

1. Apresentar Design Comparison + Layout Proposals
2. Human selects: **approve one** · **hybrid** · **reject all** · **request revision**
3. **Approve** → Design Approval record (actor, timestamp, alternative_id)
4. Promote → **Design Decision** registada Project Brain
5. Update Knowledge Graph — Layout, Circulação nodes canonical
6. Update Context Engine PCM — decisions section
7. **Unlock** Geometry Decision Layer e ArchViz brief

### Hybrid approval

Elementos de Alternative A + B → nova Alternative documentada → Approval — nunca merge silencioso.

Rejeição → Feedback Layer → Continuous Refinement (§15).

---

## 15. Continuous Refinement

**Função:** Evoluir propostas com feedback humano e nova evidência.

### Triggers

| Trigger                    | Acção                                            |
| -------------------------- | ------------------------------------------------ |
| Design Approval rejected   | Revise alternatives; preserve rejected rationale |
| Partial approval           | Refine zones approved; reopen contested          |
| New briefing document      | Re-interpret; may supersede intent               |
| New constraint             | Re-run constraint resolution                     |
| Conversation clarifies gap | Update assumptions; regenerate                   |
| Discipline switch          | Re-weight aesthetic vs function                  |

### Refinement rules

- Cada ciclo → nova versão Design Intent / Alternatives
- **Nunca** overwrite Design Decision aprovada — supersede via novo Approval
- Histórico de alternatives mantido — audit trail
- ArchViz só refresca após Decision change explícita

---

## 16. Design Rules

| ID       | Regra                                                         |
| -------- | ------------------------------------------------------------- |
| **DR1**  | Nenhuma Layout Proposal sem Context + Knowledge Snapshot refs |
| **DR2**  | Mínimo duas alternatives em decisão material                  |
| **DR3**  | Mandatory brief requirements — zero silent violation          |
| **DR4**  | Circulation definida antes de fechar zoning final             |
| **DR5**  | Design Comparison antes de pedir Approval                     |
| **DR6**  | Justification liga ≥1 intent + ≥1 constraint/knowledge node   |
| **DR7**  | Assumptions listadas explicitamente                           |
| **DR8**  | Promotional narrative não override norma                      |
| **DR9**  | ArchViz brief só após Design Decision                         |
| **DR10** | Geometry layer só após Design Decision confirmada             |

---

## 17. Design Constraints

| Constraint                  | Descrição                                                                                                     |
| --------------------------- | ------------------------------------------------------------------------------------------------------------- |
| **Human authorship**        | Approval humano obrigatório                                                                                   |
| **No geometry in proposal** | Layout Proposal — zonas lógicas, não meshes                                                                   |
| **Norm dominance**          | Norma confirmada > preferência estética — [Regulatory Intelligence Engine](REGULATORY_INTELLIGENCE_ENGINE.md) |
| **Brief supremacy**         | Brief confirmado > inferência IA                                                                              |
| **Conflict blocking**       | Unresolved blocking → no final proposal                                                                       |
| **Traceability**            | Todo elemento do proposal justificável                                                                        |
| **Discipline honesty**      | Promotional marks narrative vs technical                                                                      |
| **Decision separation**     | Engine propõe; Project Brain decide                                                                           |
| **Alternative retention**   | Rejected alternatives archived                                                                                |
| **Knowledge alignment**     | Proposals sync Knowledge Graph Layout/Circulação                                                              |

---

## 18. Anti-Patterns

| Anti-pattern               | Perigo                      | Correção                      |
| -------------------------- | --------------------------- | ----------------------------- |
| **Form-first design**      | Geometria antes de programa | DP2 function before form      |
| **Single solution**        | Falsa inevitabilidade       | DP7 always alternative        |
| **Silent program cut**     | Brief violation             | DR3 + prioritization explicit |
| **Circulation leftover**   | Corredores como resto       | DP4 circulation is design     |
| **Render-driven design**   | ArchViz antes de decisão    | DR9                           |
| **Brief hallucination**    | Requisito inventado         | Assumption gate               |
| **Norm ignored**           | Risco legal/operacional     | Norm compliance check         |
| **Merge without approval** | Hybrid stealth              | Hybrid Approval flow          |
| **Aesthetic override**     | Marca quebra função         | Design Comparison trade-off   |
| **Skip comparison**        | Decisão sem informação      | DR5                           |
| **Auto-approval**          | Viola autoria               | DR human gate                 |
| **Lost rationale**         | Proposta inexplicável       | DR6 justification             |

---

## 19. Future Evolution

| Extension                         | Governance                            |
| --------------------------------- | ------------------------------------- |
| Multi-floor / multi-phase zoning  | Spatial Understanding extension       |
| Structural grid awareness         | Constraint input — not geometry truth |
| Cost / sustainability scoring     | Comparison dimension — EDR            |
| Real-time occupancy simulation    | Post-decision validation              |
| Collaborative multi-user approval | Approval workflow extension           |

**Frozen:** DP1–10, DR1–10, human Approval gate, no geometry in proposals.

---

## 20. Epílogo

_Chief AI Architect — PE AI Studio — 2026_

O Design Intelligence Engine é onde a IA **mais se aproxima do arquitecto** — e onde **mais deve parar**.

Pensar o projecto é organizar intenções, funções, fluxos e hierarquias; é escolher entre alternativas honestas; é justificar com briefing e norma em mãos. **Desenhar** é outro acto, downstream, humanamente autorizado.

Arquitectura, Arquitectura Promocional e ArchViz partilham este motor porque partilham **o problema de decidir antes de representar**. O que muda é o peso da narrativa, da marca, da experiência — não a obrigação de aprovação humana.

**Proponha. Compare. Justifique. Pare. O arquitecto decide.**

---

## Document History

| Version | Date       | Author             | Changes                            |
| ------- | ---------- | ------------------ | ---------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Design Intelligence Engine |

## Related Documents

| Document                                                                                    | Relationship                                          |
| ------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md)                                   | §8 Design · §9 Geometry                               |
| [Context Engine](CONTEXT_ENGINE.md)                                                         | Inputs PCM                                            |
| [Knowledge Graph](KNOWLEDGE_GRAPH.md)                                                       | Programa, Espaço, Layout nodes                        |
| [Constitution](../00_Constitution.md)                                                       | Knowledge before geometry                             |
| [Spatial Intelligence Engine](SPATIAL_INTELLIGENCE_ENGINE.md)                               | Upstream — Optimized Layout, Circulation Map          |
| [Behavioral Intelligence Engine](BEHAVIORAL_INTELLIGENCE_ENGINE.md)                         | Upstream — Behavior Report, Experience Map            |
| [Sustainability Intelligence Engine](SUSTAINABILITY_INTELLIGENCE_ENGINE.md)                 | Upstream — Sustainability Report, Material Profile    |
| [Environmental Intelligence Engine](ENVIRONMENTAL_INTELLIGENCE_ENGINE.md)                   | Upstream — Climate Strategy, Environmental Report     |
| [Certification Intelligence Engine](CERTIFICATION_INTELLIGENCE_ENGINE.md)                   | Upstream — Certification Report, Gap Analysis         |
| [Design Philosophy Intelligence Engine](DESIGN_PHILOSOPHY_INTELLIGENCE_ENGINE.md)           | Upstream — Design Philosophy Report, Principles       |
| [Creativity & Innovation Intelligence Engine](CREATIVITY_INNOVATION_INTELLIGENCE_ENGINE.md) | Upstream — Creative Decision Report, selected concept |
| [Cost Intelligence Engine](COST_INTELLIGENCE_ENGINE.md)                                     | Upstream — Cost Report, Decision Matrix               |

## Reasoning Pipeline

```
Context Snapshot + Knowledge Snapshot
    → Briefing interpretation
    → Design / Spatial / Functional Intent
    → Spatial + Functional Understanding
    → UX Reasoning (if promotional)
    → Zoning + Circulation + Hierarchy
    → Functional Prioritization
    → Constraint Resolution
    → Layout Proposals (Alternatives)
    → Design Comparison
    → Human Design Approval
    → Design Decision → [Computational Design Intelligence Engine](COMPUTATIONAL_DESIGN_INTELLIGENCE_ENGINE.md) → Geometry / ArchViz
```
