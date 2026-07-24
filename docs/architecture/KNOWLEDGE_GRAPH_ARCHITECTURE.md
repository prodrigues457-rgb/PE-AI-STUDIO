# Knowledge Graph Architecture

## Arquitetura Semântica de Conhecimento — PE AI Studio

| Field                   | Value                                                                                                                         |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**         | KGA-PEAI-2026                                                                                                                 |
| **Version**             | 1.0                                                                                                                           |
| **Status**              | **Active — Maximum Knowledge Representation Authority**                                                                       |
| **Owner**               | Chief AI Architect                                                                                                            |
| **Co-owners**           | CTO · Chief Software Architect                                                                                                |
| **Issued under**        | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                           |
| **Parent authority**    | [Constitution](../00_Constitution.md) · [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                                   |
| **Engine companion**    | [Knowledge Graph](../ai/KNOWLEDGE_GRAPH.md) — ENG-01 operational specification                                                |
| **Memory companion**    | [Cognitive Architecture §8](COGNITIVE_ARCHITECTURE.md) — Memory Model                                                         |
| **Reasoning companion** | [Cognitive Architecture §9](COGNITIVE_ARCHITECTURE.md) · [AI Cognitive Architecture](../ai/AI_COGNITIVE_ARCHITECTURE.md)      |
| **Memory companion**    | [Memory Architecture](../architecture/MEMORY_ARCHITECTURE.md) — _como a memória cognitiva opera_                              |
| **Reasoning companion** | [Reasoning Architecture](../architecture/REASONING_ARCHITECTURE.md) — _decisões justificáveis, L0–L5_                         |
| **Runtime boundary**    | [ADR-0006](../adr/0006-knowledge-graph-vector-infrastructure.md) · [AI Platform Architecture](../AI_PLATFORM_ARCHITECTURE.md) |
| **Last Reviewed**       | 2026-07-23                                                                                                                    |
| **Horizon**             | Permanent — evolves via versioned amendment only                                                                              |
| **Nature**              | **Semantic knowledge architecture** — not database, not graph store technology                                                |

**Autoridade:** Este documento é a **autoridade máxima sobre como o conhecimento é organizado, relacionado, compartilhado e evolui** no PE AI Studio. Define **representação semântica**, **grafos especializados unificados**, **ontologias**, **proveniência** e **confiança** — fundamento de toda representação de conhecimento na plataforma.

**Distinção inviolável:**

| Documento                                                                                                         | Pergunta                                                          | Escopo                                                                      |
| ----------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------- | --------------------------------------------------------------------------- |
| **Knowledge Graph Architecture (este doc)**                                                                       | _Como representar conhecimento como sistema semântico unificado?_ | Modelo semântico, grafos especializados, ontologias, Unified Semantic Graph |
| [Knowledge Graph](../ai/KNOWLEDGE_GRAPH.md) ENG-01                                                                | _Como o motor de memória opera?_                                  | D1–D9 domains, KGR rules, Claims, Snapshots                                 |
| [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                                                               | _Como motores colaboram usando memória?_                          | Memory tiers, Cognitive Graph, workflow                                     |
| [Context Engine](../ai/CONTEXT_ENGINE.md) ENG-00                                                                  | _O que é relevante agora?_                                        | PCM — working memory                                                        |
| [Project Brain](../DOMAIN_MODEL.md)                                                                               | _O que foi decidido?_                                             | Aggregate, immutable decisions                                              |
| [Knowledge Engine Implementation Architecture](../implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | _Como materializar conhecimento em código?_                       | Graph · query · inference — IMP04                                           |
| [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)       | _Como materializar interpretação de intenções?_                   | Parse · classify · resolve — IMP05                                          |
| [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md)                               | _O que é conhecimento arquitectónico válido?_                     | Ontology · criteria — INT01                                                 |

---

## Princípio Fundamental

O Knowledge Graph **não é** um repositório de informações.  
**É a memória semântica do PE AI Studio.**

Todo conhecimento produzido pelos motores deve ser representado como **entidades**, **relações**, **eventos** e **evidências**.

O Knowledge Graph é a **única fonte oficial de verdade compartilhada** entre todos os motores cognitivos.

**Nenhum motor mantém uma versão própria da realidade.**  
**Todo conhecimento pertence ao Knowledge Graph.**

---

## Princípio Arquitetural Oficial

> _"O Knowledge Graph não armazena informações. Ele representa o conhecimento vivo que conecta toda a inteligência do PE AI Studio."_

---

## Official Artifacts

| Artefacto                               | Definição                                                              |
| --------------------------------------- | ---------------------------------------------------------------------- |
| **Knowledge Entity**                    | Entidade semântica tipada — identidade única, namespace, atributos     |
| **Knowledge Relation**                  | Relação tipada e direccional entre entidades — cardinalidade declarada |
| **Knowledge Snapshot**                  | Cópia imutável subgrafo — `KS-{project}-{n}`                           |
| **Knowledge Version**                   | Versão entidade/relação — revision chain                               |
| **Ontology Registry**                   | Registo ontologias — tipos, herança, constraints                       |
| **Schema Registry**                     | Registo schemas — namespaces, node types, edge types                   |
| **Evidence Chain**                      | Cadeia probatória — Source → Claim → Entity                            |
| **Trust Report**                        | Relatório confiança — agregação por entidade/subgrafo                  |
| **Knowledge Audit**                     | Auditoria — traversal completo até fonte                               |
| **Knowledge Graph Architecture Report** | Relatório consolidado — saúde semântica do projecto                    |

---

## Official Unified Semantic Graph

O **Unified Semantic Graph (USG)** conecta toda representação de conhecimento — **modelo único** para todos os grafos especializados:

```
Entities
    ↓
Relations
    ↓
Events
    ↓
Artifacts
    ↓
Evidence
    ↓
Reasoning
    ↓
Decisions
    ↓
Memory
    ↓
Visualization
    ↓
Future Learning
```

**Regra:** todos os grafos especializados **implementam** USG — nunca modelos paralelos incompatíveis.

**Stack semântico oficial (por entidade):**

```
Entidades
    ↓
Atributos
    ↓
Relacionamentos
    ↓
Eventos
    ↓
Estados
    ↓
Versionamento
    ↓
Proveniência
    ↓
Evidências
    ↓
Confiança
    ↓
Histórico
```

---

## Official Knowledge Types

Tipos de conhecimento **first-class** no USG — mapeáveis a `node_type` / `entity_class`:

| Tipo              | Descrição               | Namespace típico    | Exemplo                           |
| ----------------- | ----------------------- | ------------------- | --------------------------------- |
| **Conceitos**     | Abstracções, categorias | `core:Concept`      | Bioclimática, Minimalismo         |
| **Entidades**     | Objectos identificáveis | `core:*`            | Espaço, Material, Cliente         |
| **Propriedades**  | Atributos tipados       | `attr:*`            | roughness, area_m2                |
| **Relações**      | Edges semânticos        | `rel:*`             | located_in, specifies             |
| **Eventos**       | Ocorrências temporais   | `evt:*`             | DecisionApproved, RenderCompleted |
| **Artefatos**     | Outputs de motores      | `art:*`             | Material Profile, Behavior Report |
| **Decisões**      | Decisões registadas     | `dec:*`             | DesignApproval-042                |
| **Evidências**    | Prova probatória        | `evd:*`             | Evidence chain link               |
| **Restrições**    | Constraints activos     | `core:Constraint`   | Altura máxima 12m                 |
| **Objectivos**    | Goals de projecto       | `core:Objective`    | Net zero 2030                     |
| **Intenções**     | Intent activo           | `cog:Intent`        | Redesign lobby                    |
| **Contexto**      | Context bindings        | `ctx:*`             | PCM snapshot ref                  |
| **Usuários**      | Actores humanos         | `core:Actor`        | Arquitecto responsável            |
| **Organizações**  | Clientes, fornecedores  | `core:Organization` | Incorporadora X                   |
| **Projetos**      | Unidade de trabalho     | `core:Project`      | Projeto ABC                       |
| **Componentes**   | Componentes design/MEP  | `core:Component`    | Fachada ventilada                 |
| **Geometrias**    | Referências geométricas | `geo:*`             | Rhino model ref — ADR-0018        |
| **Materiais**     | Materialidade           | `core:Material`     | CLT painel                        |
| **Ambientes**     | Condições ambientais    | `core:Environment`  | Clima Csb                         |
| **Simulações**    | Resultados/intent sim   | `sim:*`             | Daylight scenario S3              |
| **Documentos**    | Docs sourced            | `core:Document`     | Briefing v2                       |
| **Renderizações** | Outputs visuais         | `vis:Render`        | Hero-T3-001                       |

---

## Official Specialized Graph Categories

Todos partilham **Unified Semantic Graph** — diferem por **namespace**, **schema extension** e **owner motor**:

| Grafo                        | Prefix        | Owner                                               | Função                                 |
| ---------------------------- | ------------- | --------------------------------------------------- | -------------------------------------- |
| **Core Knowledge Graph**     | `core:`       | ENG-01 [KG](../ai/KNOWLEDGE_GRAPH.md)               | Memória semântica base — D1–D9         |
| **Cognitive Graph**          | `cog:`        | [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md) | Ciclo cognitivo Intent→Memory          |
| **Idea Graph**               | `idea:`       | CIIE ENG-25                                         | Conceitos, inovação, exploração        |
| **Story Graph**              | `story:`      | COMIE ENG-26                                        | Narrativa, mensagens, audiências       |
| **Visual Knowledge Graph**   | `vis:`        | AVIE ENG-60                                         | Câmera, luz, render, emoção            |
| **Asset Knowledge Graph**    | `twin:asset:` | DTIE ENG-24                                         | Activo digital T0–T4                   |
| **Operational Memory Graph** | `twin:op:`    | DTIE ENG-24                                         | POE, performance, eventos operacionais |
| **Planning Graph**           | `plan:`       | Orchestration + CA                                  | Tarefas, dependências, gates           |
| **Decision Graph**           | `dec:`        | Orchestration + Project Brain                       | Decision Chain, approvals              |
| **Validation Graph**         | `val:`        | Orchestration + Regulatory                          | Checks, conflicts, compliance          |

**Regra de unificação:** edge cross-graph **permitido** — e.g. `story:Message —illustrates→ vis:Render` — mesmos tipos USG subjacentes.

---

## 1. Mission

A missão da Knowledge Graph Architecture é definir **oficialmente** como o PE AI Studio **representa conhecimento como sistema cognitivo** — não como base de dados, mas como **memória semântica viva** que conecta todos os motores, suporta raciocínio, audita decisões e evolui sem perder histórico.

**Objectivos:**

1. Modelo semântico único (USG) para toda a plataforma
2. Grafos especializados sobre modelo comum — não silos
3. Identidade única, proveniência obrigatória, versionamento append-only
4. Rastreabilidade total — Evidence Chain até fonte humana/documental
5. Confiança declarada — nunca certeza falsa
6. Resolução explícita de conflitos — nunca merge silencioso
7. Integração total com motores — write via governed paths only

---

## 2. Vision

**Visão:** Qualquer stakeholder — arquitecto, auditor, investidor, motor IA — pode **traçar** qualquer facto do projecto desde a renderização até ao briefing original, atravessando decisões, simulações e evidências — num único grafo semântico coerente.

| Dimensão               | Estado alvo                                                 |
| ---------------------- | ----------------------------------------------------------- |
| **Unificação**         | Um USG — dez grafos especializados — zero modelos paralelos |
| **Auditabilidade**     | Knowledge Audit em minutos — Evidence Chain completa        |
| **Evolução**           | Conhecimento vivo — supersede, não delete                   |
| **Confiança**          | Trust Report por deliverable                                |
| **Interoperabilidade** | Rhino/GH = geometry refs no grafo — não truth               |
| **Operação**           | Twin Operational Memory — forever append                    |

---

## 3. Knowledge Principles

### 3.1 Core principles (KgP1–12)

| ID        | Princípio                                                                          |
| --------- | ---------------------------------------------------------------------------------- |
| **KgP1**  | **Semantic memory, not information store** — conhecimento representado, não dumped |
| **KgP2**  | **Single shared truth** — nenhum motor com realidade privada                       |
| **KgP3**  | **Unique identity** — toda entidade ID único global                                |
| **KgP4**  | **Provenance mandatory** — writes com actor + source                               |
| **KgP5**  | **Version everything** — mutação = nova versão                                     |
| **KgP6**  | **Evidence for decisions** — decisão sem evidência inválida                        |
| **KgP7**  | **Traceable inference** — Claim → Reasoning → Source                               |
| **KgP8**  | **Unified model** — grafos especializados estendem USG                             |
| **KgP9**  | **Conflict explicit** — contradicts edge — nunca silent                            |
| **KgP10** | **Revision not erasure** — histórico preservado                                    |
| **KgP11** | **Geometry is reference** — ADR-0018 · KGR5                                        |
| **KgP12** | **Future learning governed** — project-scoped — não global auto                    |

### 3.2 Regras Obrigatórias (Invioláveis)

| ID        | Regra                                                             |
| --------- | ----------------------------------------------------------------- |
| **KgAR1** | **Nenhum conhecimento duplicado** — merge ou supersede            |
| **KgAR2** | **Toda entidade possui identidade única**                         |
| **KgAR3** | **Toda decisão possui evidência**                                 |
| **KgAR4** | **Toda inferência rastreável**                                    |
| **KgAR5** | **Toda actualização versionada**                                  |
| **KgAR6** | **Nenhum motor modifica conhecimento sem proveniência registada** |

### 3.3 Alignment with ENG-01

[Knowledge Graph](../ai/KNOWLEDGE_GRAPH.md) KP1–KP10 e KGR1–KGR10 **implementam** estes princípios ao nível operacional.

---

## 4. Semantic Model

**Função:** Modelo semântico unificado — ontologia, taxonomia, schema.

### 4.1 Ontologies

| Ontology              | Scope                   | Registry ID    |
| --------------------- | ----------------------- | -------------- |
| **Core Architecture** | Entidades base projecto | `ONT-CORE-001` |
| **Regulatory**        | Normas, compliance      | `ONT-REG-001`  |
| **Material Science**  | Materiais, propriedades | `ONT-MAT-001`  |
| **Spatial Program**   | Programa, zonas, fluxos | `ONT-SPA-001`  |
| **Environmental**     | Clima, ecologia         | `ONT-ENV-001`  |
| **Digital Twin**      | Asset, lifecycle T0–T4  | `ONT-TWIN-001` |
| **Communication**     | Narrative, audience     | `ONT-COM-001`  |
| **Visual**            | Camera, render, mood    | `ONT-VIS-001`  |

Ontology Registry — artefacto oficial — amendment versionado.

### 4.2 Taxonomies

Hierarquias dentro de ontologias:

```
core:Material
    ├── core:Material.Wood
    │       ├── core:Material.Wood.CL T
    │       └── core:Material.Wood.Glulam
    └── core:Material.Concrete
```

Taxonomia **não** substitui instância projecto — classifica.

### 4.3 Schemas

Schema Registry define por namespace:

| Element        | Schema fields                          |
| -------------- | -------------------------------------- |
| **node_type**  | Required attributes, cardinality       |
| **edge_type**  | Source types, target types, properties |
| **event_type** | Payload schema, timestamp rules        |
| **state_enum** | Valid transitions                      |

### 4.4 Namespaces

| Prefix        | Graph        | Example ID                          |
| ------------- | ------------ | ----------------------------------- |
| `core:`       | Core KG      | `core:Project/{uuid}`               |
| `cog:`        | Cognitive    | `cog:Intent/{uuid}`                 |
| `idea:`       | Idea         | `idea:Concept/{uuid}`               |
| `story:`      | Story        | `story:Message/{uuid}`              |
| `vis:`        | Visual       | `vis:Camera/{uuid}`                 |
| `twin:asset:` | Asset KG     | `twin:asset:{uuid}`                 |
| `twin:op:`    | Operational  | `twin:op:Event/{uuid}`              |
| `plan:`       | Planning     | `plan:Task/{uuid}`                  |
| `dec:`        | Decision     | `dec:Approval/{uuid}`               |
| `val:`        | Validation   | `val:Check/{uuid}`                  |
| `geo:`        | Geometry ref | `geo:RhinoModel/{uuid}`             |
| `art:`        | Artifact     | `art:ENG-18/MaterialProfile/{uuid}` |

### 4.5 Unique identifiers

Format: `{namespace}{type}/{uuid-v4}` — global uniqueness — KgAR2.

Alternate: `{namespace}{type}/{project-slug}-{sequential}` for human-readable exports — maps to canonical UUID.

### 4.6 Inheritance

| Mechanism                | Use                                                                            |
| ------------------------ | ------------------------------------------------------------------------------ |
| **type inheritance**     | `core:Material.Wood` isa `core:Material`                                       |
| **property inheritance** | Attributes inherited — override explicit                                       |
| **schema extension**     | Specialized graphs extend core types — e.g. `vis:Camera` extends `core:Entity` |

### 4.7 Composition

| Pattern         | Example                                            |
| --------------- | -------------------------------------------------- |
| **part-of**     | `core:Building —part_of→ core:Project`             |
| **composed-of** | `core:Floor —composed_of→ core:Space[]`            |
| **aggregates**  | `art:SimulationReport —aggregates→ sim:Scenario[]` |

---

## 5. Graph Architecture

**Função:** Arquitectura de grafos — Core + especializados sobre USG.

### 5.1 Architecture diagram

```
                    ┌─────────────────────────┐
                    │  Unified Semantic Graph  │
                    │  (USG — this document)   │
                    └───────────┬─────────────┘
                                │
        ┌───────────────────────┼───────────────────────┐
        │                       │                       │
   ┌────▼────┐  ┌────────┐  ┌───▼───┐  ┌────────┐  ┌───▼────┐
   │  Core   │  │  Cog   │  │ Idea  │  │ Story  │  │  Vis   │
   │   KG    │  │ Graph  │  │ Graph │  │ Graph  │  │  KG    │
   └────┬────┘  └────────┘  └───────┘  └────────┘  └────────┘
        │
   ┌────▼────┐  ┌────────┐  ┌───────┐  ┌────────┐
   │  Twin   │  │  Op    │  │ Plan  │  │  Dec   │  ┌────────┐
   │  Asset  │  │ Memory │  │ Graph │  │ Graph  │  │  Val   │
   └─────────┘  └────────┘  └───────┘  └────────┘  └────────┘
```

### 5.2 Core Knowledge Graph (D1–D9)

Detailed domain model: [Knowledge Graph §3–4](../ai/KNOWLEDGE_GRAPH.md).

| Domain                   | Scope                      |
| ------------------------ | -------------------------- |
| D1 Organization          | Cliente, marca, fornecedor |
| D2 Project               | Projeto, briefing, manual  |
| D3 Program & Space       | Programa, espaço, setor    |
| D4 Event & Experience    | Evento, experiência        |
| D5 Design & Composition  | Layout, circulação         |
| D6 Material & Product    | Material, produto          |
| D7 Regulation            | Norma, restrição           |
| D8 Media & Reference     | Imagem, render ref         |
| D9 Parametric & Geometry | Rhino, GH refs             |

### 5.3 Specialized graph summaries

| Graph           | Key nodes                               | Key edges                   |
| --------------- | --------------------------------------- | --------------------------- |
| **Cognitive**   | Intent, Context, Reasoning, Memory      | triggers, produces, updates |
| **Idea**        | Concept, Analogy, Exploration           | diverges_from, converges_to |
| **Story**       | Objective, Message, Narrative, Document | narrates, targets_audience  |
| **Visual**      | Camera, Light, Render, Emotion          | frames, illustrates         |
| **Asset**       | Asset, System, Component T0–T4          | contains, installed_at      |
| **Operational** | POE, SensorEvent, Performance           | observed_at, deviates_from  |
| **Planning**    | Task, Gate, Dependency                  | depends_on, blocked_by      |
| **Decision**    | Proposal, Approval, Option              | evidence_from, supersedes   |
| **Validation**  | Check, Conflict, Compliance             | validates, contradicts      |

Schema authority per owner doc — **storage** unified in ENG-01.

### 5.4 Cross-graph linking (mandatory patterns)

| Edge           | Meaning                        |
| -------------- | ------------------------------ |
| `derived_from` | Provenance                     |
| `supports`     | Evidence positive              |
| `contradicts`  | Conflict — blocks promotion    |
| `supersedes`   | Version replacement            |
| `illustrates`  | Visual/narrative link          |
| `references`   | Geometry/media — non-canonical |
| `belongs_to`   | Project scope                  |
| `produced_by`  | Engine artifact — ENG-XX       |

---

## 6. Entity Model

**Função:** Knowledge Entity — unidade atómica USG.

### 6.1 Entity structure

| Field             | Required      | Descrição                                                  |
| ----------------- | ------------- | ---------------------------------------------------------- |
| **id**            | Yes           | Unique — KgAR2                                             |
| **namespace**     | Yes           | Graph membership                                           |
| **entity_class**  | Yes           | Ontology type                                              |
| **labels**        | Yes           | Human-readable                                             |
| **attributes**    | Per schema    | Typed properties                                           |
| **state**         | Yes           | provisional · canonical · superseded · inactive · archived |
| **version**       | Yes           | Monotonic — KgAR5                                          |
| **project_scope** | Usually       | `belongs_to` Project                                       |
| **created_at**    | Yes           | Timestamp                                                  |
| **created_by**    | Yes           | Actor — human or ENG-XX                                    |
| **confidence**    | When inferred | 0–1 or band                                                |

### 6.2 Entity lifecycle states

```
[created] → provisional → (confirm) → canonical
                ↓                        ↓
            inactive ← (retract)    superseded ← (revise)
                ↓                        ↓
            archived ← (project close)
```

### 6.3 Entity classes by knowledge type

Mapping knowledge types (§ Official Knowledge Types) → `entity_class` in Ontology Registry — single registry — no ad-hoc types (KGR domain purity).

### 6.4 Duplicate prevention (KgAR1)

| Scenario                 | Action                                                                       |
| ------------------------ | ---------------------------------------------------------------------------- |
| Same concept, two IDs    | Merge revision — retain both IDs — `supersedes` + alias                      |
| Same source, re-ingested | Idempotent ingest — version bump                                             |
| Cross-graph duplicate    | Unified identity — e.g. `core:Material/X` = source for `vis:MaterialMapping` |

---

## 7. Relationship Model

**Função:** Knowledge Relation — edges tipados USG.

### 7.1 Relation structure

| Field          | Required                                     |
| -------------- | -------------------------------------------- |
| **id**         | Yes                                          |
| **edge_type**  | Yes — registry                               |
| **source_id**  | Yes                                          |
| **target_id**  | Yes                                          |
| **properties** | Optional — weight, confidence, valid_from/to |
| **version**    | Yes                                          |
| **provenance** | Yes — KgAR6                                  |

### 7.2 Core edge types (registry sample)

| edge_type       | Direction                 | Semantics            |
| --------------- | ------------------------- | -------------------- |
| `belongs_to`    | entity → project          | Scope                |
| `has_attribute` | entity → property         | Value node or inline |
| `located_in`    | space → space/building    | Spatial              |
| `specifies`     | spec → material/component | Engineering          |
| `requires`      | design → constraint       | Regulatory           |
| `supports`      | evidence → claim          | Probative            |
| `contradicts`   | claim ↔ claim             | Conflict             |
| `supersedes`    | new → old                 | Version              |
| `derived_from`  | inference → source        | Provenance           |
| `references`    | any → geo/media           | Non-canonical        |
| `produced_by`   | artifact → engine session | Collaboration        |
| `triggers`      | event → action            | Causal               |

### 7.3 Cardinality

Declared in Schema Registry — e.g. `core:Project —has_one→ core:Briefing(active)`.

Violations → Validation Graph `val:Check` failure.

### 7.4 Inference edges

Inferred relations = `provisional` + confidence — **never** canonical without Evidence Chain — KgAR4.

---

## 8. Knowledge Lifecycle

**Função:** Nascer, evoluir, conflitar, arquivar conhecimento.

### 8.1 Lifecycle phases

```
[Ingest] → Source registered
    → [Extract] → Claims created (Context Engine / engines)
    → [Validate] → Evidence Chain built
    → [Promote] → Entity canonical (human if required)
    → [Use] → Reasoning, engines, deliverables
    → [Revise] → New version supersedes
    → [Conflict] → contradicts → resolution gate
    → [Archive] → Project closed — read-only
```

### 8.2 Event model

Events = first-class — `evt:*` nodes:

| Event               | Trigger            |
| ------------------- | ------------------ |
| `KnowledgeIngested` | Source added       |
| `ClaimCreated`      | Extraction         |
| `EntityPromoted`    | Confirmation       |
| `EntitySuperseded`  | Revision           |
| `ConflictDetected`  | contradicts edge   |
| `ConflictResolved`  | Human decision     |
| `SnapshotIssued`    | Knowledge Snapshot |
| `AuditCompleted`    | Knowledge Audit    |

Events link via `triggered_by` / `resulted_in` — full audit trail.

### 8.3 Knowledge evolution rules

| Rule     | Descrição                                                    |
| -------- | ------------------------------------------------------------ |
| **EvR1** | New knowledge — append                                       |
| **EvR2** | Wrong knowledge — supersede + retract — never delete         |
| **EvR3** | Stale artifact — mark Stale — Orchestration OrP8             |
| **EvR4** | Twin operational — append-only Operational Memory            |
| **EvR5** | Cross-project reuse — explicit `authorized_precedent` — KGR6 |

### 8.4 Consistency

| Level            | Check                          |
| ---------------- | ------------------------------ |
| **Schema**       | Types, cardinality             |
| **Semantic**     | Ontology constraints           |
| **Cross-engine** | MIE vs LTIE vs SPIE alignment  |
| **Temporal**     | valid_from/to — no anachronism |
| **Scope**        | belongs_to project             |

Validation Graph records all checks.

---

## 9. Provenance Model

**Função:** Origem de todo conhecimento — KgAR6.

### 9.1 Provenance chain

```
Source (document, human, sensor, engine)
    → Extraction act (actor, timestamp, method)
    → Claim (provisional)
    → Evidence (supports link)
    → Entity (when promoted)
    → Engine artifact (derived)
```

### 9.2 Source types

| Source                   | Trust baseline                 |
| ------------------------ | ------------------------------ |
| Human-confirmed decision | Highest                        |
| Regulatory document      | High — never inferred — KGR4   |
| Briefing / contract      | High                           |
| Engine Report            | Medium — with ENG-XX ID        |
| Simulation output        | Medium — tier declared         |
| Inference                | Low — confidence required      |
| AI-generated             | Low — disclosure mandatory     |
| Conversational           | Provisional until corroborated |

### 9.3 Engine write contract

Motors **never** direct-write canonical entities. Path:

```
Engine proposes Claim + Evidence
    → Orchestration / Context Engine validates path
    → Provenance recorded (ENG-XX, session, artifact ID)
    → Promotion per KGR rules
```

### 9.4 Evidence Chain artifact

| Link                | Content                   |
| ------------------- | ------------------------- |
| Source → Extraction | Method, page, snippet ref |
| Extraction → Claim  | Confidence                |
| Claim → Entity      | Promotion record          |
| Entity → Decision   | Justification — KgAR3     |

Knowledge Audit = full Evidence Chain traversal — KgP audit goal.

---

## 10. Versioning

**Função:** Toda actualização versionada — KgAR5.

### 10.1 Version model

| Element       | Version strategy                                        |
| ------------- | ------------------------------------------------------- |
| **Entity**    | Monotonic `version` + `supersedes` edge                 |
| **Relation**  | Version on change — old retained                        |
| **Attribute** | Property history via revision nodes or inline changelog |
| **Snapshot**  | Immutable — KGR10                                       |
| **Schema**    | Registry semver — amendment docs                        |

### 10.2 Knowledge Version artifact

```
KnowledgeVersion {
  entity_id, version_n, previous_version,
  changed_fields[], actor, timestamp,
  reason, supersedes_id
}
```

### 10.3 Snapshot vs Version

|                | Snapshot             | Version                |
| -------------- | -------------------- | ---------------------- |
| **Purpose**    | Point-in-time export | Entity evolution       |
| **Mutability** | Immutable            | Chain                  |
| **Scope**      | Subgraph             | Single entity/relation |
| **ID**         | KS-{project}-{n}     | entity version field   |

---

## 11. Trust Model

**Função:** Confiança agregada — honest uncertainty.

### 11.1 Confidence levels

| Band            | Range           | Use                     |
| --------------- | --------------- | ----------------------- |
| **Certain**     | Human confirmed | Decisions, approvals    |
| **High**        | ≥0.85           | Sourced norm, brief     |
| **Medium**      | 0.6–0.84        | Engine synthesis        |
| **Low**         | 0.4–0.59        | Inference, AI           |
| **Speculative** | <0.4            | Exploration only — CIIE |

### 11.2 Trust aggregation

Entity confidence = f(source trust, corroboration count, recency, conflict status).

**contradicts** edge → confidence capped until resolved.

### 11.3 Trust Report artifact

Per deliverable or subgraph:

- Entities by confidence band
- Open conflicts
- Missing evidence (KGR1 violations)
- Stale markers
- Recommendations — not auto-actions

### 11.4 Decision evidence (KgAR3)

Decision node **requires** ≥1 `evidence_from` edge to Claim or canonical Entity — Validation Graph enforces.

---

## 12. Reasoning Support

**Função:** Como o grafo suporta raciocínio — não executa, **estrutura**.

### 12.1 Graph traversal patterns

| Pattern             | Use                                                |
| ------------------- | -------------------------------------------------- |
| **Neighborhood**    | Related entities — spatial, material               |
| **Path**            | Decision Chain — Cognitive Graph                   |
| **Subgraph export** | Knowledge Snapshot for engine                      |
| **Conflict scan**   | contradicts edges                                  |
| **Provenance walk** | Audit — source                                     |
| **Similarity**      | Concept discovery — Idea Graph — behavior not tech |

### 12.2 Reasoning Trace linkage

[Reasoning Trace](COGNITIVE_ARCHITECTURE.md) nodes link USG:

```
cog:Reasoning —used→ core:Entity[]
cog:Reasoning —produced→ core:Claim[]
cog:Reasoning —confidence→ attr:Confidence
```

Detailed reasoning process: [AI Cognitive Architecture §6–8](../ai/AI_COGNITIVE_ARCHITECTURE.md).

### 12.3 Inference rules (declarative)

| Rule type                  | Example                                                             |
| -------------------------- | ------------------------------------------------------------------- |
| **Transitive**             | A located_in B, B located_in C → infer A located_in C — provisional |
| **Constraint propagation** | Norma → Restrição → Space                                           |
| **Composition**            | Material spec → Component                                           |
| **Simulation binding**     | Scenario → Space zone                                               |

Inferred edges marked `inferred=true` — KgAR4 — promotion requires evidence.

### 12.4 Priority for retrieval

Aligned [Cognitive Architecture §6.6](COGNITIVE_ARCHITECTURE.md):

1. Human decisions
2. Regulatory
3. Orchestration Decision Package facts
4. Engine Reports
5. Inferred claims

---

## 13. Runtime Interaction

**Função:** Boundary arquitectura semântica ↔ implementação.

### 13.1 Layer separation

| Layer              | Document                                                         | Role                    |
| ------------------ | ---------------------------------------------------------------- | ----------------------- |
| **Semantic**       | **This document (KGA)**                                          | USG, schemas, graphs    |
| **Engine**         | [Knowledge Graph](../ai/KNOWLEDGE_GRAPH.md) ENG-01               | Operations, KGR         |
| **Domain**         | [DOMAIN_MODEL](../DOMAIN_MODEL.md)                               | Project Brain aggregate |
| **Infrastructure** | [ADR-0006](../adr/0006-knowledge-graph-vector-infrastructure.md) | Graph store, vectors    |

**Storage substituível — semântica inviolável.**

### 13.2 Runtime operations (conceptual)

| Operation         | Actor                   | Provenance          |
| ----------------- | ----------------------- | ------------------- |
| **query**         | Any engine              | Read-only           |
| **propose_claim** | Engine                  | ENG-XX session      |
| **promote**       | Human / governed auto   | Actor recorded      |
| **supersede**     | Human / engine revision | Version chain       |
| **snapshot**      | Orchestration           | Immutable           |
| **audit**         | Governance              | Read-only traversal |

### 13.3 Context Engine interaction

PCM **references** KG — não duplicate. SCU extraction → Claims → KG ingest path.

### 13.4 Project Brain interaction

| Store             | Content                                      |
| ----------------- | -------------------------------------------- |
| **Project Brain** | Decision aggregate, events, human authorship |
| **KG**            | Semantic knowledge network                   |
| **Link**          | `dec:Approval —references→ core:Entity[]`    |

Decisions live Project Brain — **knowledge about** decisions lives KG — complementary.

### 13.5 Vector / semantic search

ADR-0006 infra may add similarity search — **retrieval aid** — never overrides graph truth. Vector hit **must** resolve to Knowledge Entity ID.

---

## 14. Workflow

**Função:** Workflow oficial de conhecimento na plataforma.

### 14.1 Standard ingest workflow

```
[1] Source registered (core:Document, briefing, norm)
[2] Context Engine SCU / Engine extraction
[3] Claims created (provisional)
[4] Evidence Chain built
[5] Validation Graph checks (schema, conflict)
[6] Human confirmation (if required — KGR2)
[7] Entity promoted (canonical)
[8] Relations linked (cross-graph if needed)
[9] Knowledge Snapshot (at gates)
[10] Trust Report (optional)
```

### 14.2 Engine production workflow

```
Engine Session active
    → Engine produces Artifact (art:*)
    → Artifact —derived_from→ core entities
    → Claims for new knowledge
    → Orchestration validates
    → KG ingest
    → Memory Update (Cognitive Architecture)
```

### 14.3 Conflict resolution workflow

```
contradicts detected
    → val:Conflict node
    → Downstream Blocked (Orchestration)
    → Human resolution
    → dec:Resolution
    → supersede or retract
    → Validation pass
    → Unblock
```

### 14.4 Audit workflow

```
Knowledge Audit request
    → Select subgraph scope
    → Traverse Evidence Chains
    → Trust Report
    → Knowledge Graph Architecture Report
```

---

## 15. Rules

### Regras de Arquitectura (KgAR1–6 + operacionais)

| ID         | Regra                                |
| ---------- | ------------------------------------ |
| **KgAR1**  | Nenhum conhecimento duplicado        |
| **KgAR2**  | Identidade única por entidade        |
| **KgAR3**  | Decisão com evidência                |
| **KgAR4**  | Inferência rastreável                |
| **KgAR5**  | Actualização versionada              |
| **KgAR6**  | Write com proveniência               |
| **KgAR7**  | USG model — all specialized graphs   |
| **KgAR8**  | Schema Registry — no ad-hoc types    |
| **KgAR9**  | Cross-graph edges — typed only       |
| **KgAR10** | Snapshot immutable                   |
| **KgAR11** | Geometry reference only — KGR5       |
| **KgAR12** | Engine proposes — governed promote   |
| **KgAR13** | Conflict blocks promotion            |
| **KgAR14** | Audit traversable — KgP10 equivalent |

ENG-01 KGR1–KGR10 **operationalize** these rules.

---

## 16. Constraints

| Constraint                   | Descrição                 |
| ---------------------------- | ------------------------- |
| **No private engine truth**  | KgP2, CaR1                |
| **No duplicate entities**    | KgAR1                     |
| **No orphan canonical**      | KGR1 — evidence required  |
| **No silent write**          | KgAR6                     |
| **No geometry domain truth** | ADR-0018, KGR5            |
| **No norm inference**        | KGR4                      |
| **No delete**                | supersede/retract only    |
| **Constitution**             | Knowledge before geometry |
| **Technology agnostic**      | Graph DB substituível     |

---

## 17. Anti-Patterns

| Anti-pattern                  | Porquê errado        | Correctivo            |
| ----------------------------- | -------------------- | --------------------- |
| **Engine shadow DB**          | Realidade privada    | USG single truth      |
| **Duplicate entities**        | KgAR1 violation      | Merge revision        |
| **Decision without evidence** | KgAR3                | Evidence Chain        |
| **Silent merge**              | Conflict hidden      | contradicts edge      |
| **Chat as only source**       | No provenance        | Multi-source Evidence |
| **Flat JSON dump**            | No relations         | Graph structure       |
| **Ad-hoc node types**         | Schema chaos         | Schema Registry       |
| **Parallel graph models**     | Incompatible         | USG unification       |
| **Delete on wrong**           | Audit loss           | supersede             |
| **Vector as truth**           | Unresolved embedding | Entity ID resolution  |
| **Render as dimension**       | KGR9                 | Media reference       |
| **Cross-project bleed**       | KGR6                 | authorized_precedent  |

---

## 18. Future Evolution

| Horizon                                      | Capability                      |
| -------------------------------------------- | ------------------------------- |
| **BIM element ontology**                     | ONT-BIM-001 extension           |
| **Sensor stream ingest**                     | twin:op real-time               |
| **Temporal graph**                           | valid_from/to native            |
| **Federated office graphs**                  | Multi-tenant office_scope       |
| **SHACL-style validation**                   | Schema enforcement runtime      |
| **Knowledge Graph Architecture Report auto** | Health metrics dashboard        |
| **Cross-language labels**                    | Normalization — semantics fixed |

**Frozen:** USG model, KgAR1–14, ten specialized graph categories, entity stack, single shared truth principle, provenance mandatory.

---

## 19. Integration

**Função:** Integração **obrigatória** com motores e arquitecturas.

### 19.1 Architecture integrations

| Documento                                                                                                         | Integração                                 |
| ----------------------------------------------------------------------------------------------------------------- | ------------------------------------------ |
| [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                                                               | Cognitive Graph, Memory Model, workflow    |
| [AI Cognitive Architecture](../ai/AI_COGNITIVE_ARCHITECTURE.md)                                                   | Knowledge Extraction, Reasoning            |
| [Memory Architecture](../architecture/MEMORY_ARCHITECTURE.md)                                                     | Semantic Memory — consolidation from CA-03 |
| [Knowledge Graph](../ai/KNOWLEDGE_GRAPH.md) ENG-01                                                                | Operational engine — D1–D9                 |
| [Context Engine](../ai/CONTEXT_ENGINE.md) ENG-00                                                                  | SCU → Claims ingest                        |
| [Orchestration Intelligence Engine](../ai/ORCHESTRATION_INTELLIGENCE_ENGINE.md)                                   | Snapshots, conflict, sessions              |
| [PE AI Studio Operating System](PE_AI_STUDIO_OPERATING_SYSTEM.md)                                                 | Knowledge Manager, Knowledge Evolution     |
| [DOMAIN_MODEL](../DOMAIN_MODEL.md)                                                                                | Project Brain complement                   |
| [AI Platform Architecture](../AI_PLATFORM_ARCHITECTURE.md)                                                        | Runtime boundary                           |
| [Knowledge Engine Implementation Architecture](../implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | `packages/knowledge/` — IMP04              |
| [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)       | Context knowledge consumer — IMP05         |
| [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md)                               | Semantic authority — INT01                 |
| [Memory Engine Implementation Architecture](../implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)       | Memory input — IMP03                       |

### 19.2 Specialized graph owners

| Graph                            | Owner document                                                   |
| -------------------------------- | ---------------------------------------------------------------- |
| Cognitive Graph                  | [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)              |
| Idea Graph                       | [CIIE](../ai/CREATIVITY_INNOVATION_INTELLIGENCE_ENGINE.md)       |
| Story Graph                      | [COMIE](../ai/COMMUNICATION_INTELLIGENCE_ENGINE.md)              |
| Visual Knowledge Graph           | [AVIE](../ai/ARCHVIZ_INTELLIGENCE_ENGINE.md)                     |
| Asset KG + Operational Memory    | [DTIE](../ai/DIGITAL_TWIN_INTELLIGENCE_ENGINE.md)                |
| Planning / Decision / Validation | [Orchestration](../ai/ORCHESTRATION_INTELLIGENCE_ENGINE.md) + CA |

### 19.3 All cognitive engines

Every ENG-XX motor **reads** KG, **proposes** via governed path — [AI Stack Index](../ai/AI_STACK_INDEX.md). No exceptions — CaR1.

### 19.4 Operational interface

| Interface       | KG representation                                                              |
| --------------- | ------------------------------------------------------------------------------ |
| **Rhino**       | `geo:RhinoModel` — references only — [RIE](../ai/RHINO_INTELLIGENCE_ENGINE.md) |
| **Grasshopper** | `geo:GHDefinition` — D9 — [GHIE](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md)     |

### 19.5 Ownership matrix

| Topic                                   | Owner                                                                                          |
| --------------------------------------- | ---------------------------------------------------------------------------------------------- |
| **Unified Semantic Graph architecture** | **KGA (this doc)**                                                                             |
| **Core KG operations**                  | ENG-01 Knowledge Graph doc                                                                     |
| **Cognitive Graph schema**              | Cognitive Architecture                                                                         |
| **Specialized graph schemas**           | Respective ENG owners                                                                          |
| **Reasoning Graph schema**              | **RA** ([Reasoning Architecture](../architecture/REASONING_ARCHITECTURE.md))                   |
| **Agent Collaboration Graph schema**    | **MAOA** ([Multi-Agent Orchestration Architecture](MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md)) |
| **Operating Graph schema**              | **PAOS** ([PE AI Studio Operating System](PE_AI_STUDIO_OPERATING_SYSTEM.md))                   |
| **Memory Graph schema**                 | **MA** ([Memory Architecture](MEMORY_ARCHITECTURE.md))                                         |
| **Ontology Registry / Schema Registry** | **KGA**                                                                                        |
| **Graph storage infra**                 | ADR-0006 — not semantics                                                                       |
| **Decision aggregate**                  | Project Brain                                                                                  |

---

## 20. Epílogo

O Knowledge Graph do PE AI Studio não nasceu para indexar ficheiros. Nasceu para **dar forma semântica à inteligência arquitectónica** — para que cada motor, cada decisão, cada render e cada operação de um edifício vivo **partilhem a mesma memória**, com honestidade sobre origem, limites e conflitos.

Quando um arquitecto pergunta _"porque tomámos esta decisão?"_, o sistema **reconstrói** — Intent, Evidence, Reasoning, Approval — através do Unified Semantic Graph. Quando um investidor pergunta _"qual a evidência?"_, o Trust Report **responde** sem exagerar confiança. Quando o Digital Twin regista POE, a Operational Memory **enriquece** o projecto para sempre.

Implementações mudam. Stores mudam. **Esta arquitectura semântica** — entidades com identidade, relações com significado, eventos com história, evidências com origem — é a memória permanente que conecta toda a inteligência do PE AI Studio.

> _"O Knowledge Graph não armazena informações. Ele representa o conhecimento vivo que conecta toda a inteligência do PE AI Studio."_

---

## Document History

| Version | Date       | Author             | Changes                                              |
| ------- | ---------- | ------------------ | ---------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Knowledge Graph Architecture — KGA-PEAI-2026 |

## Related Documents

| Document                                                                                                   | Relationship                                   |
| ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------- |
| [Reasoning Architecture](REASONING_ARCHITECTURE.md)                                                        | Evidence evaluation, Hypothesis Graph          |
| [Memory Architecture](MEMORY_ARCHITECTURE.md)                                                              | Memory lifecycle — encode, consolidate, forget |
| [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                                                        | System parent — Memory Model                   |
| [Knowledge Graph](../ai/KNOWLEDGE_GRAPH.md)                                                                | ENG-01 operational companion                   |
| [Context Engine](../ai/CONTEXT_ENGINE.md)                                                                  | Ingest upstream                                |
| [Orchestration Intelligence Engine](../ai/ORCHESTRATION_INTELLIGENCE_ENGINE.md)                            | Session, snapshots, conflicts                  |
| [PE AI Studio Operating System](PE_AI_STUDIO_OPERATING_SYSTEM.md)                                          | Knowledge Evolution path — OPG Graph           |
| [Rhino Context Synchronization Architecture](../development/RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) | Entity Graph alignment — DEV07                 |
| [Grasshopper Platform Architecture](../development/GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                   | Definition graph alignment — DEV08             |
| [Grasshopper Definition Model](../development/GRASSHOPPER_DEFINITION_MODEL.md)                             | GDM entity alignment — DEV09                   |
| [Parametric Semantic Graph Architecture](../development/PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)         | PSG → KG mapping — DEV10                       |
| [ADR-0005](../adr/0005-knowledge-model-domain-abstraction.md)                                              | Domain ports                                   |
| [ADR-0006](../adr/0006-knowledge-graph-vector-infrastructure.md)                                           | Infra boundary                                 |
| [Architecture Index](README.md)                                                                            | Navigation                                     |
| [Memory Architecture](MEMORY_ARCHITECTURE.md)                                                              | Cognitive memory — encode, consolidate, forget |

## Conceptual Stack

```
Sources → Context Engine → Claims + Evidence
    → Unified Semantic Graph (Core + Specialized)
    → Versioning + Provenance + Trust
    → Reasoning / Engines / Deliverables
    → Memory Update → Future Learning (governed)
```
