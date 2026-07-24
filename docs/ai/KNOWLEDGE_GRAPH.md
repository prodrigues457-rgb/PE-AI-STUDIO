# Knowledge Graph

## Arquitetura Conceptual de Conhecimento — PE AI Studio

| Field                | Value                                                                                                                                                                                               |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**      | KG-PEAI-2026                                                                                                                                                                                        |
| **Version**          | 1.0                                                                                                                                                                                                 |
| **Status**           | **Active — Official Knowledge Memory Architecture**                                                                                                                                                 |
| **Owner**            | Chief AI Architect                                                                                                                                                                                  |
| **Parent**           | [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) · [Context Engine](CONTEXT_ENGINE.md)                                                                                                     |
| **Domain alignment** | [Knowledge Model BC](../DOMAIN_MODEL.md) · [ADR-0005](../adr/0005-knowledge-model-domain-abstraction.md) · [ADR-0006](../adr/0006-knowledge-graph-vector-infrastructure.md) (runtime boundary only) |
| **Last Reviewed**    | 2026-07-23                                                                                                                                                                                          |
| **Horizon**          | Permanent — memória conceptual do produto                                                                                                                                                           |
| **Nature**           | **Conceptual specification** — no database, no technology, no code                                                                                                                                  |

**Autoridade:** Este documento define **o que a IA sabe**, **como sabe**, e **como o conhecimento vive** no PE AI Studio. Representa a **memória permanente conceptual** utilizada por todos os motores inteligentes. **Arquitectura semântica:** **[Knowledge Graph Architecture](../architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md)** — autoridade máxima USG, grafos especializados, ontologias. Implementação física (graph store, vectors) é infraestrutura — não altera esta semântica.

**Separação inviolável:**

| Camada                         | O que guarda                                                          |
| ------------------------------ | --------------------------------------------------------------------- |
| **Project Brain**              | Decisões humanas confirmadas, aggregate state, eventos de projecto    |
| **Context Engine (PCM)**       | Contexto situado activo para inferência                               |
| **Knowledge Graph (este doc)** | Rede de conhecimento estruturado, relacionado, versionado e auditável |

---

## Official Artifacts

| Artefacto                | Definição                                                                |
| ------------------------ | ------------------------------------------------------------------------ |
| **Knowledge Node**       | Entidade tipada no grafo — unidade atómica de conhecimento identificável |
| **Knowledge Edge**       | Relação tipada e direccional entre dois Knowledge Nodes                  |
| **Knowledge Claim**      | Proposição assertiva derivada de evidência — candidata ou confirmada     |
| **Knowledge Source**     | Origem humana ou documental de evidência (brief, norma, conversa…)       |
| **Knowledge Evidence**   | Ligação traceável Source → Claim → Node (cadeia probatória)              |
| **Knowledge Confidence** | Grau de fiabilidade agregado sobre Claim ou Node                         |
| **Knowledge Revision**   | Registo de alteração — supersede, refine, retract                        |
| **Knowledge Snapshot**   | Cópia imutável do subgrafo relevante num instante (`KS-{project}-{n}`)   |

**Fluxo conceptual:** Context Engine SCU → Knowledge Extraction → **Knowledge Claim** → validação → **Knowledge Node + Edges** no grafo.

---

## 1. Knowledge Mission

A missão do Knowledge Graph é ser a **memória estruturada e permanente** do PE AI Studio — o repositório conceptual onde factos, restrições, preferências, referências e relações de um projecto (e do escritório) persistem **além de uma conversa ou snapshot de contexto**.

A IA **sabe** aquilo que está representado como Nodes confirmados ou Claims com evidência suficiente. A IA **não sabe** aquilo que está ausente, retracted, ou abaixo do limiar de confiança para o acto solicitado.

**Objectivos:**

1. Organizar conhecimento heterogéneo num modelo único de entidades e relações
2. Permitir raciocínio estrutural (travessia de grafo) e descoberta semântica (similaridade conceptual — comportamento, não tecnologia)
3. Nascer conhecimento novo de forma controlada — sempre com proveniência
4. Evoluir conhecimento sem apagar histórico — revisions, não mutação silenciosa
5. Reutilizar conhecimento autorizado entre projectos via biblioteca corporativa
6. Auditar qualquer Node ou Claim até fonte original

**O Knowledge Graph não decide design.** Fornece **verdade conhecimental** sobre a qual decisões humanas e motores cognitivos operam.

---

## 2. Knowledge Principles

| #        | Princípio                           | Significado                                                              |
| -------- | ----------------------------------- | ------------------------------------------------------------------------ |
| **KP1**  | **Knowledge is explicit**           | Só existe no grafo o que foi representado — não conhecimento implícito   |
| **KP2**  | **Structure and semantics coexist** | Relações tipadas (edges) complementam significado (labels, claims)       |
| **KP3**  | **Provenance is mandatory**         | Node ou Claim sem Evidence é inválido para actos de alta consequência    |
| **KP4**  | **Confirmation elevates**           | Claim confirmada → Node ou property canónica; inferência permanece Claim |
| **KP5**  | **Revision, not erasure**           | Conhecimento incorrecto é superseded ou retracted — histórico preservado |
| **KP6**  | **Project scope default**           | Nodes de projecto isolados — reutilização cross-project explícita        |
| **KP7**  | **Office knowledge is governed**    | Biblioteca corporativa — humano governa o que é reutilizável             |
| **KP8**  | **Norms are first-class**           | Normas como Nodes com autoridade elevada                                 |
| **KP9**  | **Geometry is reference**           | Rhino/GH são Nodes de referência — não geometria canónica de domínio     |
| **KP10** | **Audit by traversal**              | Qualquer Node alcança Source via Evidence chain                          |

---

## 3. Knowledge Domains

Conhecimento organiza-se em **domínios** — namespaces conceptuais que agrupam entidades e regras de relação.

| Domain                         | Escopo                                             | Exemplos de Nodes                         |
| ------------------------------ | -------------------------------------------------- | ----------------------------------------- |
| **D1 — Organization**          | Cliente, marca, fornecedor, biblioteca corporativa | Cliente, Marca, Fornecedor                |
| **D2 — Project**               | Identidade e artefactos de projecto                | Projeto, Briefing, Manual                 |
| **D3 — Program & Space**       | Programa arquitectónico e espacial                 | Programa, Espaço, Setor, Pavilhão         |
| **D4 — Event & Experience**    | Arquitectura promocional, eventos                  | Evento, Guia de evento (via Manual/Event) |
| **D5 — Design & Composition**  | Composição, layout, circulação                     | Layout, Circulação, Componente            |
| **D6 — Material & Product**    | Materialidade e catálogo                           | Material, Produto                         |
| **D7 — Regulation**            | Normas e restrições                                | Norma, Restrição                          |
| **D8 — Media & Reference**     | Representações visuais e modelos                   | Imagem, Vídeo, Render, Brandbook          |
| **D9 — Parametric & Geometry** | Referências executáveis                            | Modelo Rhino, Grasshopper Definition      |

Domínios **interligam-se** via edges cross-domain (ex.: `Projeto —has_briefing→ Briefing`, `Espaço —located_in→ Pavilhão`).

---

## 4. Core Entities

Entidades nucleares do Knowledge Graph. Cada entidade mapeia a um **tipo de Knowledge Node** (`node_type`).

### D1 — Organization

| Entity         | Descrição conceptual                     | Papel no grafo                                          |
| -------------- | ---------------------------------------- | ------------------------------------------------------- |
| **Cliente**    | Mandante do projecto ou evento           | Ancora contractual e identidade de negócio              |
| **Marca**      | Identidade de marca do cliente ou evento | Constraints estéticos e de comunicação                  |
| **Fornecedor** | Entidade que fornece produto ou serviço  | Ligação a Material/Produto; restrições de especificação |

### D2 — Project

| Entity       | Descrição                                    | Papel                                                       |
| ------------ | -------------------------------------------- | ----------------------------------------------------------- |
| **Projeto**  | Unidade de trabalho arquitectónico           | Root scope — quase todos os Nodes project-scoped ligam aqui |
| **Briefing** | Documento de intenção e requisitos           | Source primária de Claims de requisito                      |
| **Manual**   | Documento operativo ou técnico (incl. guias) | Procedures, especificações, guias de evento                 |

### D3 — Program & Space

| Entity       | Descrição                                      | Papel                                      |
| ------------ | ---------------------------------------------- | ------------------------------------------ |
| **Programa** | Conjunto de funções e áreas requeridas         | Organiza Espaços e métricas                |
| **Espaço**   | Unidade espacial nomeada (sala, zona, área)    | Hub de relações layout/circulação/material |
| **Setor**    | Agrupamento lógico de espaços ou funções       | Estrutura programática                     |
| **Pavilhão** | Edifício ou volume principal em feiras/eventos | Container espacial top-level               |

### D4 — Event & Experience

| Entity     | Descrição                        | Papel                                               |
| ---------- | -------------------------------- | --------------------------------------------------- |
| **Evento** | Ocasião promocional ou exposição | Contexto Promocional; liga Cliente, Marca, Pavilhão |

### D5 — Design & Composition

| Entity         | Descrição                        | Papel                              |
| -------------- | -------------------------------- | ---------------------------------- |
| **Layout**     | Disposição espacial de elementos | Relaciona Espaços, Componentes     |
| **Circulação** | Fluxos de movimento              | Edges typed entre Espaços          |
| **Componente** | Elemento de design componível    | Stand, balcão, elemento expositivo |

### D6 — Material & Product

| Entity       | Descrição                       | Papel                                   |
| ------------ | ------------------------------- | --------------------------------------- |
| **Material** | Substância ou acabamento        | Properties; liga Fornecedor, Norma      |
| **Produto**  | Item especificado ou catalogado | Instancia Material; restrições de marca |

### D7 — Regulation

| Entity        | Descrição                    | Papel                                         |
| ------------- | ---------------------------- | --------------------------------------------- |
| **Norma**     | Regulamentação ou standard   | Autoridade elevada — constraint source        |
| **Restrição** | Limite derivado ou declarado | Edge ou Node linking Norma/Brand/Brief → alvo |

### D8 — Media & Reference

| Entity        | Descrição                           | Papel                               |
| ------------- | ----------------------------------- | ----------------------------------- |
| **Brandbook** | Manual de identidade visual/verbal  | Source de constraints Marca         |
| **Imagem**    | Fotografia ou ilustração referência | Evidence visual; mood               |
| **Vídeo**     | Conteúdo audiovisual referência     | Narrativa, experiência              |
| **Render**    | Imagem sintética de projecto        | Estado visual; não fact dimensional |

### D9 — Parametric & Geometry

| Entity                     | Descrição                | Papel                                |
| -------------------------- | ------------------------ | ------------------------------------ |
| **Modelo Rhino**           | Referência geométrica 3D | **Reference only** — Constitution §4 |
| **Grasshopper Definition** | Definição paramétrica    | Referência de lógica generativa      |

### Entity identity rules

- Todo Node project-scoped possui ligação `belongs_to → Projeto`
- Nodes corporativos (Norma, Marca template) podem ser `office_scope`
- Mesmo objecto físico ≠ mesmo Node — identidade é **conceptual + scope**, não só geometria

---

## 5. Entity Relationships

Relações expressas como **Knowledge Edges** — tipadas, direccionais, com cardinalidade declarada.

### Edge taxonomy (core)

| Edge type              | From → To                               | Significado                |
| ---------------------- | --------------------------------------- | -------------------------- |
| `belongs_to`           | * → Projeto                             | Scope de projecto          |
| `owned_by`             | Projeto → Cliente                       | Mandato                    |
| `expresses_brand`      | Projeto · Evento → Marca                | Identidade aplicada        |
| `has_briefing`         | Projeto → Briefing                      | Documento ancora           |
| `defines_program`      | Briefing · Manual → Programa            | Origem programática        |
| `contains_space`       | Programa · Pavilhão → Espaço            | Decomposição               |
| `groups`               | Setor → Espaço                          | Agrupamento                |
| `adjacent_to`          | Espaço → Espaço                         | Topologia                  |
| `has_layout`           | Espaço → Layout                         | Composição                 |
| `has_circulation`      | Layout · Espaço → Circulação            | Fluxo                      |
| `composed_of`          | Layout → Componente                     | Agregação                  |
| `uses_material`        | Componente · Espaço → Material          | Materialidade              |
| `specifies_product`    | Material · Componente → Produto         | Especificação              |
| `supplied_by`          | Produto · Material → Fornecedor         | Cadeia de fornecimento     |
| `constrained_by`       | * → Restrição                           | Limite aplicável           |
| `derived_from_norm`    | Restrição → Norma                       | Base regulatória           |
| `references`           | * → Imagem · Render · Modelo Rhino · GH | Referência — não ownership |
| `supports`             | Knowledge Claim → Node                  | Evidência propositiva      |
| `contradicts`          | Claim · Node → Claim · Node             | Conflito explícito         |
| `supersedes`           | Node · Claim → Node · Claim             | Revisão                    |
| `derived_from`         | Claim → Source                          | Proveniência               |
| `authorized_precedent` | Projeto → Projeto                       | Reutilização explícita     |

### Cardinality

Edges declaram `min..max` quando relevante (ex.: `Programa —contains_space→ Espaço [1..*]`).

### Multi-edges

Múltiplas relações distintas entre mesmos tipos são permitidas (ex.: `Espaço —adjacent_to→ Espaço` e `Espaço —has_circulation→ Circulação`).

---

## 6. Knowledge Claims

**Knowledge Claim** — proposição sobre o mundo do projecto, **antes ou independentemente** de promoção a Node.

### Anatomy

| Campo            | Descrição                                                   |
| ---------------- | ----------------------------------------------------------- |
| `claim_id`       | Identificador                                               |
| `statement`      | Proposição normalizada                                      |
| `subject_entity` | Entidade referenciada (tipo ou id)                          |
| `predicate`      | Relação ou atributo assertado                               |
| `object`         | Valor ou entidade alvo                                      |
| `modality`       | fact · constraint · preference · hypothesis                 |
| `status`         | candidate · corroborated · confirmed · rejected · retracted |
| `evidence_ids[]` | Knowledge Evidence ligada                                   |

### Birth of knowledge (Claims)

1. **Extraction** — Context Engine SCU → candidato Claim
2. **Corroboration** — múltiplas Sources convergem → `corroborated`
3. **Confirmation** — humano confirma → `confirmed` → promove Node ou actualiza property
4. **Rejection** — humano rejeita → `rejected` — permanece auditável
5. **Inference** — raciocínio gera `hypothesis` — nunca auto-promovida a fact

### Promotion rule

`confirmed` Claim sobre entidade existente → **actualiza** Node properties ou cria Edge.  
`confirmed` Claim sobre entidade nova → **cria** Knowledge Node + Edges.

---

## 7. Knowledge Confidence

**Knowledge Confidence** — artefacto agregado; nunca confundido com verdade absoluta.

### Dimensions

| Dimensão               | Pergunta                                |
| ---------------------- | --------------------------------------- |
| **Source authority**   | Fonte normativa, contractual, conversa? |
| **Corroboration**      | Quantas Sources independentes?          |
| **Extraction quality** | SCU/Claim bem formado?                  |
| **Recency**            | Documento actual?                       |
| **Conflict exposure**  | Contradicts edges abertos?              |
| **Human confirmation** | Confirmado?                             |

### Aggregate

- Score **0.0 – 1.0** por Claim e por Node
- Thresholds por acto cognitivo (explorar · propor · registar · executar)
- Node com confidence abaixo de limiar → marcado `provisional` — motores devem declarar

---

## 8. Knowledge Provenance

**Knowledge Source** — origem registada:

| Source type | Exemplos                             |
| ----------- | ------------------------------------ |
| `document`  | Briefing, PDF, Brandbook, Norma      |
| `drawing`   | DWG, Planta                          |
| `model`     | Modelo Rhino, Grasshopper Definition |
| `media`     | Imagem, Vídeo, Render                |
| `dialogue`  | Turno conversa confirmado            |
| `decision`  | Decisão Project Brain                |
| `library`   | Biblioteca corporativa               |
| `precedent` | Projeto anterior autorizado          |

**Knowledge Evidence** — ligação:

```
Knowledge Source → (extracted_at, location, excerpt) → Knowledge Claim → Knowledge Node
```

Cadeia **obrigatória** para Claims `confirmed` e Nodes `canonical`.

---

## 9. Knowledge Versioning

Conhecimento evolui por **Knowledge Revision** — nunca overwrite silencioso.

| Revision type | Efeito                                                     |
| ------------- | ---------------------------------------------------------- |
| **create**    | Novo Node ou Claim                                         |
| **refine**    | Property mais precisa — Node anterior `superseded`         |
| **supersede** | Node/Claim substituído por revisão — link `supersedes`     |
| **retract**   | Conhecimento retirado — Node `inactive`; razão obrigatória |
| **merge**     | Dois Nodes reconhecidos como mesmo — merge auditado        |

### Knowledge Snapshot

- Subgrafo imutável: Nodes + Edges + Claims + Confidence at `revision_n`
- Referenciado por inferências e auditorias
- Align com Context Snapshot — contexto selecciona **vista**; Knowledge Snapshot é **memória estrutural**

**Project Brain decisions** referenciam `knowledge_snapshot_id` quando decisão depende de estado conhecimental.

---

## 10. Knowledge Validation

Validação antes de promoção Claim → Node ou acto de alta consequência.

| Check                         | Descrição                                    |
| ----------------------------- | -------------------------------------------- |
| **Provenance complete**       | Evidence chain fechada                       |
| **Type consistency**          | Entity types compatíveis com edge            |
| **No unresolved contradicts** | Claims/Nodes em conflito blocking resolvidos |
| **Scope valid**               | belongs_to Projeto correcto                  |
| **Normative citation**        | Norma referenciada com identificador         |
| **Geometry boundary**         | Rhino/GH — reference edges only              |
| **Confirmation gate**         | Claims confirmed para canonical Nodes        |
| **Office governance**         | library/precedent autorizado                 |

**Outcome:** `validated` · `validated_with_warnings` · `blocked`

---

## 11. Knowledge Evolution

### Como nasce novo conhecimento

1. Nova fonte → Context Engine → SCU
2. Extraction → Knowledge Claim (`candidate`)
3. Validation → corroboration ou conflict
4. Human confirmation (se required) → promotion
5. Knowledge Node + Edges criados
6. Knowledge Revision registada
7. Evento de domínio `KnowledgeItemAdded` / `KnowledgeRelationAdded` (Knowledge Model BC)

### Como evolui

| Trigger                | Evolução                         |
| ---------------------- | -------------------------------- |
| Novo documento         | Novas Claims; possível supersede |
| Decisão humana         | Claim confirmed; Node update     |
| Conflito resolvido     | retract ou supersede perdedor    |
| Fase projecto          | Enriquecimento programático      |
| Biblioteca actualizada | office_scope Nodes revised       |
| Precedent autorizado   | `authorized_precedent` edge      |

### Como é reutilizado

| Mecanismo                  | Regra                                                                                       |
| -------------------------- | ------------------------------------------------------------------------------------------- |
| **Same project traversal** | Raciocínio percorre grafo do Projeto                                                        |
| **Office library**         | Nodes `office_scope` — read-only unless governed update                                     |
| **Authorized precedent**   | Subgrafo exportado de Projeto A → referência em Projeto B — nunca merge automático          |
| **Semantic discovery**     | Comportamento: encontrar Nodes conceptualmente similares — complementa travessia estrutural |
| **Template programs**      | Programa tipo em biblioteca — instanciado por edge `instantiates`                           |

Reutilização **nunca** copia decisões de projecto — só conhecimento declarado reutilizável.

---

## 12. Knowledge Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Candidate: claim_extracted
    Candidate --> Corroborated: multi_source
    Candidate --> Rejected: human_reject
    Corroborated --> Confirmed: human_confirm
    Corroborated --> Conflict: contradict_detected
    Conflict --> Corroborated: resolved
    Confirmed --> Canonical: node_promoted
    Canonical --> Superseded: revision
    Canonical --> Retracted: retract
    Superseded --> Canonical: new_revision
    Retracted --> [*]
    Rejected --> [*]
```

| Estado Node     | Significado                        |
| --------------- | ---------------------------------- |
| **provisional** | Claim corroborated; not confirmed  |
| **canonical**   | Confirmado — uso pleno             |
| **superseded**  | Substituído — retained for audit   |
| **inactive**    | Retracted — não usar em inferência |
| **archived**    | Projecto fechado — read-only       |

---

## 13. Knowledge Rules

| ID        | Regra                                                  |
| --------- | ------------------------------------------------------ |
| **KGR1**  | Todo canonical Node tem ≥1 Evidence chain              |
| **KGR2**  | Claim `confirmed` exige actor humano                   |
| **KGR3**  | contradicts edge impede promoção até resolução         |
| **KGR4**  | Norma nunca inferida — só explicit Source              |
| **KGR5**  | Rhino/GH — apenas `references` edges                   |
| **KGR6**  | Cross-project edge exige `authorized_precedent`        |
| **KGR7**  | supersede chain nunca quebrada — append-only revisions |
| **KGR8**  | office_scope Node não alterado por projecto            |
| **KGR9**  | Render/Imagem não estabelece dimensão canónica         |
| **KGR10** | Knowledge Snapshot imutável após emissão               |

---

## 14. Knowledge Constraints

| Constraint                 | Descrição                                                                     |
| -------------------------- | ----------------------------------------------------------------------------- |
| **Domain purity**          | Knowledge Model BC owns graph semantics — motores não inventam tipos ad hoc   |
| **Decision separation**    | Decisão de design vive Project Brain — grafo guarda conhecimento, não mandato |
| **Human authorship**       | Confirmação humana para elevação a canonical                                  |
| **Isolation**              | Projeto A grafo não importa Projeto B implicitamente                          |
| **Normative humility**     | Norma parcial → Claim provisional                                             |
| **No geometry truth**      | Modelo Rhino não é Node de decisão geométrica                                 |
| **Temporal honesty**       | Documento desactualizado → confidence decay                                   |
| **Conflict visibility**    | contradicts nunca auto-resolvido                                              |
| **Audit retention**        | retracted/superseded permanece                                                |
| **Constitution alignment** | Knowledge before geometry — programa antes de Modelo Rhino                    |

---

## 15. Anti-Patterns

| Anti-pattern              | Perigo                                 | Correção                   |
| ------------------------- | -------------------------------------- | -------------------------- |
| **Orphan nodes**          | Node sem belongs_to ou Evidence        | Validation blocked         |
| **Claim as fact**         | Hypothesis usada como constraint       | Status gate                |
| **Silent merge**          | Dois briefings contraditórios fundidos | contradicts edge           |
| **Geometry as knowledge** | Rhino volume como fact programático    | references only            |
| **Chat memory graph**     | Conversa única fonte                   | Multi-source corroboration |
| **Cross-project bleed**   | Nodes de outro projecto                | authorized_precedent       |
| **Norm invention**        | Norma não sourced                      | KGR4                       |
| **Erase on wrong**        | Delete Node incorrect                  | retract + supersede        |
| **Render dimension**      | Render define metragem                 | Render = media reference   |
| **Flat list**             | Items sem edges                        | Graph structure required   |
| **Duplicate entities**    | Dois Nodes mesmo conceito              | merge revision             |
| **Library override**      | Biblioteca silencia brief              | Conflict if clash          |

---

## 16. Future Evolution

| Direction                              | Governance                                |
| -------------------------------------- | ----------------------------------------- |
| New entity types (BIM element, sensor) | Extend §4 + ADR if domain boundary        |
| Temporal edges (valid_from / valid_to) | Revision model extension                  |
| Probabilistic edges                    | Confidence on edge — not certainty        |
| Federated office graphs                | Multi-tenant office_scope                 |
| Cross-language labels                  | Normalization layer — semantics unchanged |

**Frozen:** Knowledge Node/Edge/Claim/Evidence model; KGR1–10; separation Project Brain / Knowledge Graph.

---

## 17. Epílogo

_Chief AI Architect — PE AI Studio — 2026_

O Knowledge Graph é a **memória de longo prazo** do produto — o que permanece quando a conversa termina e o Context Snapshot arquiva.

Project Brain regista **o que foi decidido**. Context Engine monta **o que é relevante agora**. O Knowledge Graph guarda **o que é verdadeiro sobre o mundo do projecto** — com fontes, relações, revisões e sombras de dúvida honestamente marcadas.

Implementações de armazenamento são substituíveis. **Esta semântica** — Nodes tipados, Edges explícitos, Claims com proveniência, revisões imutáveis — é a memória permanente conceptual do PE AI Studio.

---

## Document History

| Version | Date       | Author             | Changes                              |
| ------- | ---------- | ------------------ | ------------------------------------ |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial knowledge graph architecture |

## Related Documents

| Document                                                                                            | Relationship                                                                  |
| --------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| [Memory Architecture](../architecture/MEMORY_ARCHITECTURE.md)                                       | Cognitive memory parent — lifecycle, retention                                |
| [Knowledge Graph Architecture](../architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md)                     | **Semantic architecture parent** — USG, specialized graphs, Ontology Registry |
| [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md)                                           | Knowledge Extraction Layer                                                    |
| [Context Engine](CONTEXT_ENGINE.md)                                                                 | SCU feeds Claims                                                              |
| [DOMAIN_MODEL](../DOMAIN_MODEL.md)                                                                  | Knowledge Model BC                                                            |
| [ADR-0005](../adr/0005-knowledge-model-domain-abstraction.md)                                       | Domain ports                                                                  |
| [Digital Twin Intelligence Engine](DIGITAL_TWIN_INTELLIGENCE_ENGINE.md)                             | Asset Knowledge Graph + Operational Memory schema authority                   |
| [Creativity & Innovation Intelligence Engine](CREATIVITY_INNOVATION_INTELLIGENCE_ENGINE.md)         | Idea Graph schema authority                                                   |
| [Communication Intelligence Engine](COMMUNICATION_INTELLIGENCE_ENGINE.md)                           | Story Graph schema authority                                                  |
| [ArchViz Intelligence Engine](ARCHVIZ_INTELLIGENCE_ENGINE.md)                                       | Visual Knowledge Graph schema authority                                       |
| [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md)                                 | Cognitive Graph schema authority                                              |
| [Memory Architecture](../architecture/MEMORY_ARCHITECTURE.md)                                       | Memory Graph schema authority                                                 |
| [Reasoning Architecture](../architecture/REASONING_ARCHITECTURE.md)                                 | Reasoning Graph schema authority                                              |
| [Multi-Agent Orchestration Architecture](../architecture/MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md) | Agent Collaboration Graph schema authority                                    |
| [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md)                   | Operating Graph schema authority                                              |
| [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md)                                     | Unified Semantic Graph · Ontology Registry · Schema Registry authority        |
| [ADR-0006](../adr/0006-knowledge-graph-vector-infrastructure.md)                                    | Infra boundary (not this doc)                                                 |

## Conceptual Stack

```
Sources → Context Engine (RCU/SCU/PCM)
       → Knowledge Extraction → Knowledge Claims
       → Validation → Knowledge Nodes + Edges
       → Knowledge Snapshot → Reasoning / Design motors
       ↔ Project Brain (decisions reference snapshot)
```
