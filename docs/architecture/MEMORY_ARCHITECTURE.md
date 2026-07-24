# Memory Architecture

## Arquitetura Cognitiva de Memória — PE AI Studio

| Field                           | Value                                                                                                                    |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| **Document ID**                 | MA-PEAI-2026                                                                                                             |
| **Version**                     | 1.0                                                                                                                      |
| **Status**                      | **Active — Maximum Memory Architecture Authority**                                                                       |
| **Owner**                       | Chief AI Architect                                                                                                       |
| **Co-owners**                   | CTO · Chief Software Architect                                                                                           |
| **Issued under**                | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                      |
| **Parent authority**            | [Constitution](../00_Constitution.md) · [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                              |
| **Semantic companion**          | [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md) — representação semântica                                |
| **Working memory companion**    | [Context Engine](../ai/CONTEXT_ENGINE.md) ENG-00 — PCM                                                                   |
| **Persistent memory companion** | [Knowledge Graph](../ai/KNOWLEDGE_GRAPH.md) ENG-01 — semantic store operations                                           |
| **Reasoning companion**         | [Cognitive Architecture §9](COGNITIVE_ARCHITECTURE.md) · [AI Cognitive Architecture](../ai/AI_COGNITIVE_ARCHITECTURE.md) |
| **Last Reviewed**               | 2026-07-23                                                                                                               |
| **Horizon**                     | Permanent — evolves via versioned amendment only                                                                         |
| **Nature**                      | **Cognitive memory architecture** — not cache, not database, not storage technology                                      |

**Autoridade:** Este documento é a **autoridade máxima sobre como o PE AI Studio adquire, mantém, esquece, consolida, recupera e evolui conhecimento** ao longo do tempo. Define **tipos de memória**, **ciclo cognitivo**, **políticas de retenção** e **Memory Graph** — fundamento para aprendizagem incremental e decisões futuras.

**Distinção inviolável:**

| Documento                                                                                                         | Pergunta                                        | Escopo                                             |
| ----------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- | -------------------------------------------------- |
| **Memory Architecture (este doc)**                                                                                | _Como a memória cognitiva opera no tempo?_      | Tipos, ciclo, consolidação, esquecimento, retenção |
| [Project Memory Architecture](PROJECT_MEMORY_ARCHITECTURE.md)                                                     | _Como organizar memória do projecto?_           | Hierarchy · graph · engines — MEM01                |
| [Knowledge Memory Engine Architecture](KNOWLEDGE_MEMORY_ENGINE_ARCHITECTURE.md)                                   | _Como persistir conhecimento de domínio?_       | INT refs · versioning — MEM02                      |
| [Client Memory Engine Architecture](CLIENT_MEMORY_ENGINE_ARCHITECTURE.md)                                         | _Como organizar informação do cliente?_         | Profile · brand · feedback — MEM03                 |
| [Design History Engine Architecture](DESIGN_HISTORY_ENGINE_ARCHITECTURE.md)                                       | _Como registrar evolução do design?_            | Versions · rollback · timeline — MEM04             |
| [Semantic Search Engine Architecture](SEMANTIC_SEARCH_ENGINE_ARCHITECTURE.md)                                     | _Como buscar na memória?_                       | Hybrid · ranking — MEM05                           |
| [Version Graph Engine Architecture](VERSION_GRAPH_ENGINE_ARCHITECTURE.md)                                         | _Como representar evolução como grafo?_         | Branches · merge — MEM06                           |
| [Embedding Engine Architecture](EMBEDDING_ENGINE_ARCHITECTURE.md)                                                 | _Como vetorizar conhecimento?_                  | Chunk · vectorize — MEM07                          |
| [Retrieval Engine Architecture](RETRIEVAL_ENGINE_ARCHITECTURE.md)                                                 | _Como recuperar informação?_                    | Policies · context assembly — MEM08                |
| [Memory Optimization Engine Architecture](MEMORY_OPTIMIZATION_ENGINE_ARCHITECTURE.md)                             | _Como otimizar crescimento da memória?_         | GC · archive · retention — MEM09                   |
| [Long-Term Memory Architecture](LONG_TERM_MEMORY_ARCHITECTURE.md)                                                 | _Como formalizar memória permanente?_           | Institutional · patterns — MEM10                   |
| [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md)                                                   | _Como representar conhecimento semanticamente?_ | USG, entidades, proveniência                       |
| [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                                                               | _Como motores colaboram usando memória?_        | Memory tiers summary, workflow                     |
| [Context Engine](../ai/CONTEXT_ENGINE.md)                                                                         | _O que é relevante agora?_                      | Working Context — PCM                              |
| [Knowledge Graph](../ai/KNOWLEDGE_GRAPH.md) ENG-01                                                                | _Como persistir memória semântica?_             | Claims, nodes, KGR                                 |
| [Memory Engine Implementation Architecture](../implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)       | _Como materializar a memória em código?_        | Store · index · providers — IMP03                  |
| [Knowledge Engine Implementation Architecture](../implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | _Como materializar conhecimento em código?_     | Graph · query · inference — IMP04                  |
| [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)       | _Como materializar interpretação de intenções?_ | Parse · classify · resolve — IMP05                 |

---

## Princípio Fundamental

A inteligência depende da **memória**.  
Sem memória não existe **aprendizagem**.  
Sem aprendizagem não existe **evolução**.

Toda memória do PE AI Studio existe para apoiar **melhores decisões futuras**.

O sistema distingue claramente **memória operacional**, **memória episódica**, **memória semântica** e **memória procedimental**.  
Cada tipo possui **responsabilidades próprias**.

---

## Princípio Arquitetural Oficial

> _"A memória do PE AI Studio não existe para recordar o passado. Ela existe para melhorar continuamente a qualidade das decisões futuras."_

---

## Official Artifacts

| Artefacto                      | Definição                                                                          |
| ------------------------------ | ---------------------------------------------------------------------------------- |
| **Memory Snapshot**            | Cópia imutável estado memória — PCM + KG slice + session refs — `MS-{project}-{n}` |
| **Working Context**            | Contexto activo curto prazo — PCM via Context Engine                               |
| **Memory Session**             | Sessão memória — Cognitive Session + Engine Session scope                          |
| **Memory Trace**               | Rastreio episódico — percepção → encoding → outcome                                |
| **Memory Index**               | Índice recuperação — pointers sem duplicar conhecimento                            |
| **Memory Version**             | Versão memória — revision monotónica — append-only                                 |
| **Learning Record**            | Registo aprendizagem incremental — rastreável, governado                           |
| **Knowledge Promotion**        | Acto consolidação — episódico/provisional → semântico canónico                     |
| **Memory Audit**               | Auditoria — proveniência, retenção, lifecycle compliance                           |
| **Memory Architecture Report** | Relatório consolidado — saúde memória projecto/plataforma                          |

---

## Official Memory Cycle

Ciclo cognitivo completo da memória:

```
Perception
    ↓
Encoding
    ↓
Validation
    ↓
Classification
    ↓
Knowledge Graph
    ↓
Storage
    ↓
Retrieval
    ↓
Reasoning
    ↓
Reuse
    ↓
Learning
    ↓
Evolution
```

**Nota:** "Storage" aqui = **persistência semântica governada** — não tecnologia. Implementação substituível; ciclo cognitivo inviolável.

---

## Official Memory Graph

O **Memory Graph** conecta experiência a recuperação futura — [Knowledge Graph](../ai/KNOWLEDGE_GRAPH.md) — node type `MEM_*`:

```
Perceptions
    ↓
Experiences
    ↓
Sessions
    ↓
Knowledge
    ↓
Projects
    ↓
Organizations
    ↓
Reasoning
    ↓
Decisions
    ↓
Learning
    ↓
Future Retrieval
```

**Regra:** todo Learning Record **liga** MEM_* → Knowledge Entity — rastreabilidade completa.

**Relação USG:** Memory Graph = **camada temporal e episódica** sobre Unified Semantic Graph — não modelo paralelo.

---

## 1. Mission

A missão da Memory Architecture é definir **oficialmente** como o PE AI Studio **transforma experiências em conhecimento reutilizável** e como esse conhecimento **evolui** ao longo do ciclo de vida da plataforma — projecto, organização, operação do activo.

Não descrevemos cache nem armazenamento. Descrevemos **arquitectura cognitiva de memória** — quando lembrar, quando esquecer, quando consolidar, quando promover.

**Objectivos:**

1. Tipos de memória com responsabilidades claras — zero overlap confuso
2. Ciclo Perception → Evolution rastreável
3. Proveniência e contexto obrigatórios — toda memória situada
4. Esquecimento como mecanismo cognitivo oficial — não bug
5. Aprendizagem incremental governada — project-scoped default
6. Políticas de retenção explícitas — Session a Global
7. Recuperação optimizada para decisão — não recall bruto

---

## 2. Vision

**Visão:** O PE AI Studio **lembra o que importa**, **esquece o que obsoleto**, **consolida o que validado** — e cada decisão futura beneficia de memória mais precisa que a anterior, sem inflacionar ruído.

| Dimensão           | Estado alvo                               |
| ------------------ | ----------------------------------------- |
| **Clareza**        | Tipo de memória sempre identificável      |
| **Auditabilidade** | Memory Audit — perception to promotion    |
| **Evolução**       | Learning Records — incremental trace      |
| **Operação**       | Twin Operational Memory — forever         |
| **Reutilização**   | Organizational Memory — governed transfer |
| **Privacidade**    | User private vs shared — explicit         |

---

## 3. Memory Principles

### 3.1 Core principles (MeP1–12)

| ID        | Princípio                                                             |
| --------- | --------------------------------------------------------------------- |
| **MeP1**  | **Memory serves future decisions** — não arquivo morto                |
| **MeP2**  | **Typed memory** — cada tipo, responsabilidade única                  |
| **MeP3**  | **Provenance mandatory** — nenhuma memória sem origem                 |
| **MeP4**  | **Context mandatory** — nenhuma memória órfã situacional              |
| **MeP5**  | **Lifecycle explicit** — nascer, usar, consolidar, arquivar, esquecer |
| **MeP6**  | **Version everything** — mutação = nova versão                        |
| **MeP7**  | **Forgetting is cognitive** — decay, invalidate, archive — official   |
| **MeP8**  | **Consolidation is gated** — promotion requires validation            |
| **MeP9**  | **Incremental learning** — traceable Learning Records                 |
| **MeP10** | **Shared vs private explicit** — project, org, user boundaries        |
| **MeP11** | **No engine private reality** — alinhado KgP2                         |
| **MeP12** | **Operational memory immortal** — twin append-only — DTIE             |

### 3.2 Regras Obrigatórias (Invioláveis)

| ID       | Regra                                          |
| -------- | ---------------------------------------------- |
| **MeR1** | **Nenhuma memória sem proveniência**           |
| **MeR2** | **Nenhuma memória sem contexto**               |
| **MeR3** | **Toda memória possui ciclo de vida**          |
| **MeR4** | **Toda memória versionável**                   |
| **MeR5** | **Toda memória possui critérios de retenção**  |
| **MeR6** | **Esquecimento é mecanismo cognitivo oficial** |
| **MeR7** | **Aprendizado incremental e rastreável**       |

### 3.3 Short-term vs long-term (official)

| Horizonte       | Tipos                                  | Duration           | Purpose             |
| --------------- | -------------------------------------- | ------------------ | ------------------- |
| **Short-term**  | Working, Session                       | Task / session     | Active reasoning    |
| **Medium-term** | Episodic, Spatial, Visual (WIP)        | Project phase      | Recent experience   |
| **Long-term**   | Semantic, Project, Procedural          | Project lifecycle+ | Canonical knowledge |
| **Permanent**   | Operational, Organizational (governed) | Asset / office     | Evolution, reuse    |

---

## 4. Memory Model

**Função:** Modelo integrado — como tipos de memória se relacionam.

### 4.1 Architecture layers

```
┌─────────────────────────────────────────────────────────┐
│  Working Memory (PCM)          — seconds to hours       │
│  Session Memory                — session scope          │
├─────────────────────────────────────────────────────────┤
│  Episodic · Spatial · Visual   — project medium-term    │
├─────────────────────────────────────────────────────────┤
│  Semantic Memory (Core KG)     — project long-term      │
│  Project Memory (Brain + KG)   — decisions + facts      │
│  Procedural Memory (GH/Rhino)  — how-to execute         │
├─────────────────────────────────────────────────────────┤
│  Operational Memory (Twin)     — permanent append       │
│  Organizational Memory         — cross-project governed │
└─────────────────────────────────────────────────────────┘
```

### 4.2 Memory vs knowledge vs context

| Construct           | Role                            | Authority         |
| ------------------- | ------------------------------- | ----------------- |
| **Working Context** | Active situational focus        | Context Engine    |
| **Memory**          | Cognitive persistence over time | **This document** |
| **Knowledge**       | Semantic truth representation   | KGA + ENG-01      |
| **Decision**        | Human-approved mandate          | Project Brain     |

Context **references** memory — não duplicate canonical facts.

### 4.3 Shared vs private memory

| Scope                | Visibility                | Examples                                     |
| -------------------- | ------------------------- | -------------------------------------------- |
| **Private (User)**   | User session draft        | Personal notes — not promoted without action |
| **Shared (Project)** | All project engines       | KG project scope, PCM                        |
| **Shared (Session)** | Active Cognitive Session  | Memory Session state                         |
| **Organizational**   | Office library — governed | Material library, templates                  |
| **Global**           | Platform — CTO governed   | Ontology Registry — not project facts        |

### 4.4 Persistent vs temporary context

|                    | Persistent                     | Temporary        |
| ------------------ | ------------------------------ | ---------------- |
| **Context**        | PCM versions — CV-*            | SCU under review |
| **Memory**         | Semantic, Project, Operational | Working, Session |
| **Promotion path** | Temp → validate → persistent   |

---

## 5. Memory Types

**Função:** Definição oficial dos dez tipos de memória.

### 5.1 Working Memory

| Field             | Value                                           |
| ----------------- | ----------------------------------------------- |
| **Nature**        | Memória operacional curto prazo — active focus  |
| **Store**         | PCM — [Context Engine](../ai/CONTEXT_ENGINE.md) |
| **Duration**      | Task / turn / inference window                  |
| **Content**       | Active SCUs, scope, intent, engine focus        |
| **Retrieval**     | Immediate — single PCM authority                |
| **Consolidation** | Valid SCUs → Claims → KG                        |

Working Memory **não persiste** como verdade — **propõe** para consolidação.

### 5.2 Session Memory

| Field             | Value                                              |
| ----------------- | -------------------------------------------------- |
| **Nature**        | Memória de sessão cognitiva activa                 |
| **Store**         | Memory Session — Orchestration Cognitive Session   |
| **Duration**      | Engine Session lifetime                            |
| **Content**       | Active engines, artifacts in flight, gates pending |
| **Retrieval**     | Session-scoped index                               |
| **Consolidation** | Session close → Memory Snapshot + reports          |

### 5.3 Episodic Memory

| Field             | Value                                                |
| ----------------- | ---------------------------------------------------- |
| **Nature**        | Memória de experiências — o que aconteceu, quando    |
| **Store**         | MEM_* nodes + events — KG                            |
| **Duration**      | Project — archive on close                           |
| **Content**       | Design reviews, simulations run, approvals, failures |
| **Retrieval**     | Timeline, Memory Trace                               |
| **Consolidation** | Patterns → Learning Records → Semantic               |

Episodic = **experiência** — não automaticamente **facto**.

### 5.4 Semantic Memory

| Field             | Value                                                         |
| ----------------- | ------------------------------------------------------------- |
| **Nature**        | Memória de significado — facts, relations, concepts           |
| **Store**         | Core Knowledge Graph — [KGA](KNOWLEDGE_GRAPH_ARCHITECTURE.md) |
| **Duration**      | Project + organizational reuse                                |
| **Content**       | Entities, claims canonical, ontologies                        |
| **Retrieval**     | Graph traversal, Memory Index                                 |
| **Consolidation** | Knowledge Promotion from episodic/provisional                 |

### 5.5 Procedural Memory

| Field             | Value                                                                         |
| ----------------- | ----------------------------------------------------------------------------- |
| **Nature**        | Memória de procedimentos — como executar                                      |
| **Store**         | GH definitions, workflows, PIF libraries — `geo:GHDefinition`, `art:Workflow` |
| **Duration**      | Project + office library                                                      |
| **Content**       | Parametric logic, bake procedures, export pipelines                           |
| **Retrieval**     | By task type, engine activation                                               |
| **Consolidation** | Validated procedures → Organizational Memory                                  |

Rhino/GH = **interface procedimental** — [GHIE](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md) · [RIE](../ai/RHINO_INTELLIGENCE_ENGINE.md).

### 5.6 Operational Memory

| Field             | Value                                                                        |
| ----------------- | ---------------------------------------------------------------------------- |
| **Nature**        | Memória operacional pós-ocupação                                             |
| **Store**         | Operational Memory Graph — [DTIE](../ai/DIGITAL_TWIN_INTELLIGENCE_ENGINE.md) |
| **Duration**      | **Forever** — append-only                                                    |
| **Content**       | POE, sensor events, maintenance, performance drift                           |
| **Retrieval**     | Twin dashboards, retrofit loops                                              |
| **Consolidation** | Operational patterns → Design feedback                                       |

### 5.7 Spatial Memory

| Field             | Value                                        |
| ----------------- | -------------------------------------------- |
| **Nature**        | Memória espacial — layout, zones, flows      |
| **Store**         | D3 Program & Space + SPIE artifacts — KG     |
| **Duration**      | Project lifecycle                            |
| **Content**       | Optimized layout, comfort zones, circulation |
| **Retrieval**     | Zone query, spatial reasoning                |
| **Consolidation** | Approved layout → Semantic canonical         |

Owner motor: [SPIE](../ai/SPATIAL_INTELLIGENCE_ENGINE.md) ENG-11.

### 5.8 Visual Memory

| Field             | Value                                                                 |
| ----------------- | --------------------------------------------------------------------- |
| **Nature**        | Memória visual — frames, narratives, visual decisions                 |
| **Store**         | Visual Knowledge Graph — [AVIE](../ai/ARCHVIZ_INTELLIGENCE_ENGINE.md) |
| **Duration**      | Project + deliverable archive                                         |
| **Content**       | Camera strategies, renders, visual narratives                         |
| **Retrieval**     | By narrative, tier, question                                          |
| **Consolidation** | Approved visuals → Story + Semantic links                             |

### 5.9 Project Memory

| Field             | Value                                               |
| ----------------- | --------------------------------------------------- |
| **Nature**        | Memória integral do projecto                        |
| **Store**         | Project Brain + project-scoped KG                   |
| **Duration**      | Project open → archived read-only                   |
| **Content**       | Decisions, facts, artifacts, snapshots              |
| **Retrieval**     | Project scope default all engines                   |
| **Consolidation** | Project close → archive + extract to Org (governed) |

### 5.10 Organizational Memory

| Field             | Value                                                |
| ----------------- | ---------------------------------------------------- |
| **Nature**        | Memória corporativa reutilizável                     |
| **Store**         | office_scope KG nodes — KGR8                         |
| **Duration**      | Permanent — governed amendment                       |
| **Content**       | Material libraries, templates, precedents, standards |
| **Retrieval**     | Cross-project with `authorized_precedent`            |
| **Consolidation** | Human governance — not auto-promote from project     |

---

## 6. Encoding Model

**Função:** Como percepções tornam-se memória codificada.

### 6.1 Perception sources

| Source         | Encoding path           |
| -------------- | ----------------------- |
| User dialogue  | RCU → SCU               |
| Documents      | RCU → SCU → Claims      |
| Rhino/GH model | Geometry reference node |
| Engine Report  | art:* artifact          |
| Simulation     | sim:* scenario          |
| Twin sensor    | twin:op:Event           |
| Visual render  | vis:Render              |

### 6.2 Encoding stages

```
Perception (raw)
    → Registration (RCU — provenance stamp)
    → Parsing (SCU / structured extract)
    → Classification (memory type assignment)
    → Validation (schema, conflict check)
    → Memory Trace start
```

### 6.3 Classification rules

| Signal               | Default type |
| -------------------- | ------------ |
| Active task focus    | Working      |
| Session state        | Session      |
| Event with timestamp | Episodic     |
| Confirmed fact       | Semantic     |
| GH/Rhino workflow    | Procedural   |
| POE / operational    | Operational  |
| Layout / zone        | Spatial      |
| Render / camera      | Visual       |

Misclassification corrected at Validation — not silent.

### 6.4 Encoding constraints

- No encoding without actor (human or ENG-XX) — MeR1
- No encoding without project/session binding — MeR2
- WIP flag for unvalidated encoding — not canonical

---

## 7. Retrieval Model

**Função:** Como memória é recuperada para raciocínio e decisão.

### 7.1 Retrieval triggers — when to remember

| Trigger                       | Retrieval scope                       |
| ----------------------------- | ------------------------------------- |
| **New intent**                | Working + Semantic slice              |
| **Engine activation**         | Domain-scoped KG + artifacts          |
| **Decision gate**             | Decision Chain + Evidence             |
| **Similar task**              | Episodic + Organizational (precedent) |
| **Twin operation**            | Operational Memory                    |
| **Communication deliverable** | Story + Visual + Semantic             |
| **Conflict check**            | contradicts neighborhood              |

### 7.2 Retrieval mechanisms

| Mechanism             | Use                                 |
| --------------------- | ----------------------------------- |
| **Context pull**      | PCM loads relevant SCUs             |
| **Graph traversal**   | Semantic — typed edges              |
| **Memory Index**      | Fast pointer — no duplicate content |
| **Snapshot restore**  | Point-in-time audit/replay          |
| **Episodic timeline** | Recent experience ordering          |
| **Precedent search**  | Organizational — governed           |

### 7.3 Indexing (official)

Memory Index = **metadata layer** — entity IDs, types, recency, confidence, retention class — **not** second copy of knowledge.

Index updated on: encode, promote, supersede, archive, forget.

### 7.4 Retrieval priority

1. Working Context (current focus)
2. Human-confirmed Project Memory
3. Semantic Memory — canonical
4. Episodic — recent relevant
5. Organizational — if authorized
6. Operational — if twin phase

Aligned [Cognitive Architecture §6.6](COGNITIVE_ARCHITECTURE.md) knowledge prioritization.

### 7.5 Reuse

Reuse = retrieval + reasoning — memory **serves** new decision — tracked in Learning Record when outcome differs from source context.

---

## 8. Consolidation

**Função:** Quando e como memória temporária torna-se conhecimento persistente.

### 8.1 Consolidation paths

| From              | To                        | Gate                            |
| ----------------- | ------------------------- | ------------------------------- |
| Working (SCU)     | Semantic (Claim → Entity) | Validation + human if required  |
| Episodic          | Semantic                  | Pattern significance + evidence |
| Session artifacts | Project Memory            | Session close + gates passed    |
| Project           | Organizational            | Human governance + KGR6         |
| Operational       | Design (retrofit)         | DTIE feedback loop              |
| Procedural        | Organizational            | Validated + reusable            |

### 8.2 Knowledge Promotion artifact

```
KnowledgePromotion {
  source_memory_ids[], target_entity_id,
  promotion_type, actor, timestamp,
  evidence_chain_id, validation_ref
}
```

Official artefact — links Memory Graph → USG.

### 8.3 When to consolidate

| Condition                 | Action                                          |
| ------------------------- | ----------------------------------------------- |
| Human approval received   | Promote decision + related facts                |
| Validation pass           | Promote validated claims                        |
| Session milestone         | Memory Snapshot + consolidate session artifacts |
| Repeated episodic pattern | Propose semantic abstraction — human confirm    |
| Project phase gate        | Consolidate phase deliverables                  |

### 8.4 When NOT to consolidate

- Low confidence inference alone
- Unresolved contradicts
- Private user draft without explicit share
- Chat-only without corroboration

---

## 9. Forgetting Model

**Função:** Esquecimento cognitivo oficial — MeR6.

### 9.1 Forgetting is NOT deletion

Forgetting = **reduce retrieval priority**, **archive**, **invalidate**, or **decay confidence** — histórico preservado quando audit-required.

### 9.2 Forgetting mechanisms

| Mechanism         | Effect                         | When                         |
| ----------------- | ------------------------------ | ---------------------------- |
| **Decay**         | Confidence reduces over time   | Unreferenced provisional     |
| **Invalidate**    | Mark stale — OrP8              | Upstream decision changed    |
| **Supersede**     | New version replaces active    | Revision                     |
| **Retract**       | inactive state                 | Wrong knowledge              |
| **Archive**       | Read-only — low index priority | Project closed               |
| **Session flush** | Working cleared                | Session end — after snapshot |
| **Forget (soft)** | Remove from default retrieval  | Explicit policy expiry       |

### 9.3 When to forget (official policy)

| Situation                        | Action                                 |
| -------------------------------- | -------------------------------------- |
| Session ended                    | Flush Working — retain Snapshot        |
| Provisional unconfirmed + aged   | Decay → archive or retract             |
| Superseded by decision           | Supersede — keep audit                 |
| Wrong fact confirmed             | Retract                                |
| Retention policy expired         | Archive or soft forget per class       |
| User requests removal (governed) | Retract with audit — not silent delete |

### 9.4 When NEVER to forget

- Human immutable decisions — ADR-0017
- Operational Memory events — append-only
- Evidence chains for canonical entities
- Organizational Memory without governance review

---

## 10. Learning Model

**Função:** Aprendizagem incremental rastreável — MeR7.

### 10.1 Learning types

| Type               | Description                        |
| ------------------ | ---------------------------------- |
| **Within-project** | Default — enrich project KG        |
| **Cross-phase**    | Design → construction lessons      |
| **Operational**    | Twin POE → retrofit knowledge      |
| **Cross-project**  | Organizational — explicit transfer |
| **Domain pattern** | Domain IE refinement — governed    |

### 10.2 Learning Record artifact

```
LearningRecord {
  id, trigger_event, source_memory_ids[],
  inference_or_adjustment, confidence,
  actor (human/ENG-XX), outcome_ref,
  promoted_to_semantic (bool)
}
```

### 10.3 Incremental learning rules

| Rule     | Descrição                                            |
| -------- | ---------------------------------------------------- |
| **LrR1** | Learning produces Learning Record — always           |
| **LrR2** | No global rule change without CTO governance         |
| **LrR3** | Cross-project learning = Organizational path         |
| **LrR4** | Failed prediction → episodic + learning — not hidden |
| **LrR5** | Operational learning feeds DTIE → Design loop        |

### 10.4 Knowledge transfer (official)

Transfer = **authorized export** of semantic subset — not copy-paste.

```
Project A semantic slice
    → human governance review
    → authorized_precedent edge
    → Project B retrieval allowed
```

Domain-scoped transfer: Domain IE weights — [Domain Intelligence Architecture](../ai/DOMAIN_INTELLIGENCE_ARCHITECTURE.md).

### 10.5 Evolution

Memory Evolution = Learning Records accumulate → optional Ontology Registry amendment → platform versioned — never silent drift.

---

## 11. Memory Governance

**Função:** Políticas de retenção e governo.

### 11.1 Retention policy classes

| Class            | Scope                                        | Default retention                 | Owner                    |
| ---------------- | -------------------------------------------- | --------------------------------- | ------------------------ |
| **Session**      | Working, Session                             | Session end + snapshot            | Orchestration            |
| **Project**      | Episodic, Semantic, Spatial, Visual, Project | Project lifecycle + archive       | Project lead             |
| **Organization** | Organizational Memory                        | Permanent — amendment governed    | Office governance        |
| **User**         | Private drafts                               | 30 days or session — configurable | User                     |
| **Domain**       | Domain overlay patterns                      | Platform amendment                | Chief AI Architect       |
| **Global**       | Ontology, Schema Registry                    | Permanent                         | CTO + Chief AI Architect |

### 11.2 Retention metadata (mandatory — MeR5)

Every memory object:

```
retention_class, created_at, expires_at (optional),
archive_at, legal_hold (optional), project_id
```

### 11.3 Governance decisions

| Decision                  | Authority                         |
| ------------------------- | --------------------------------- |
| Promote to Organizational | Human governance board            |
| Cross-project precedent   | Human + `authorized_precedent`    |
| Global ontology change    | CTO amendment                     |
| Operational retention     | DTIE — never delete               |
| User data removal         | Governed retract — audit retained |

### 11.4 Memory Audit

Checks: provenance complete, retention compliant, no orphan Working promoted, Learning Records linked, forget actions justified.

---

## 12. Runtime Interaction

**Função:** Boundary memória cognitiva ↔ implementação — **not storage spec**.

### 12.1 Component mapping

| Cognitive         | Runtime component                         |
| ----------------- | ----------------------------------------- |
| Working Memory    | Context Engine PCM                        |
| Semantic Memory   | Knowledge Graph ENG-01                    |
| Project decisions | Project Brain aggregate                   |
| Session state     | Orchestration Engine Session              |
| Operational       | DTIE persistence                          |
| Index             | Memory Index — logical — impl in platform |

### 12.2 Read/write paths

| Operation          | Path                                 |
| ------------------ | ------------------------------------ |
| **Read working**   | Context Engine — engines request PCM |
| **Propose memory** | Engine → Claim/Episode → Validation  |
| **Promote**        | Knowledge Promotion → KG             |
| **Snapshot**       | Orchestration gate → Memory Snapshot |
| **Forget**         | Governance policy → state transition |

### 12.3 Platform boundary

[AI Platform Architecture](../AI_PLATFORM_ARCHITECTURE.md) implements persistence — **this document defines cognitive semantics** of what is stored and why.

ADR-0006 graph/vector infra = retrieval aid — subordinate to Memory Graph truth.

---

## 13. Computational Workflow

**Função:** Workflow computacional — Rhino/GH no ciclo memória.

### 13.1 Rhino memory path

```
Rhino model change (perception)
    → RIE registers geo:RhinoModel reference
    → Episodic event (model evolved vN)
    → Spatial/Procedural links updated
    → NOT automatic semantic promotion
    → Human validation gate → consolidate
```

### 13.2 Grasshopper memory path

```
GH definition change
    → GHIE registers geo:GHDefinition
    → Procedural Memory update (versioned)
    → Bake event → episodic + geometry ref
    → Procedural consolidation if validated template
```

### 13.3 Engine artifact memory path

```
ENG-XX produces Report
    → art:* node + episodic
    → Claims extracted → Validation
    → Semantic promotion path
    → Memory Index update
```

---

## 14. Workflow

**Função:** Workflow oficial de memória.

### 14.1 Standard memory lifecycle

```
[1] Perception registered
[2] Encoding + classification
[3] Validation
[4] Working or Episodic hold
[5] Reasoning / reuse
[6] Consolidation decision
[7] Knowledge Promotion (if applicable)
[8] Learning Record (if adjustment)
[9] Memory Snapshot (at gates)
[10] Forget/Archive per retention
[11] Memory Architecture Report (milestone)
```

### 14.2 Session workflow

```
Session open → Working + Session Memory init
    → Engines read/write governed paths
    → Session close → Snapshot
    → Working flush
    → Session artifacts consolidate
```

### 14.3 Project close workflow

```
All gates complete
    → Project Memory archive
    → Episodic timeline sealed
    → Organizational extract proposals (human)
    → Retention timers start (User class)
    → Twin Operational continues independent
```

---

## 15. Rules

### Regras de Memória (MeR1–7 + operacionais)

| ID        | Regra                                         |
| --------- | --------------------------------------------- |
| **MeR1**  | Proveniência obrigatória                      |
| **MeR2**  | Contexto obrigatório                          |
| **MeR3**  | Ciclo de vida explícito                       |
| **MeR4**  | Versionável                                   |
| **MeR5**  | Critérios retenção                            |
| **MeR6**  | Esquecimento oficial                          |
| **MeR7**  | Aprendizado incremental rastreável            |
| **MeR8**  | Working ≠ canonical truth                     |
| **MeR9**  | Promotion requires Validation                 |
| **MeR10** | Snapshot immutable once issued                |
| **MeR11** | No cross-project without authorized_precedent |
| **MeR12** | Operational append-only                       |
| **MeR13** | Memory Index — no content duplicate           |
| **MeR14** | Forget action — audit log                     |

---

## 16. Constraints

| Constraint                          | Descrição                           |
| ----------------------------------- | ----------------------------------- |
| **Not cache**                       | This doc — cognitive semantics only |
| **Not storage tech**                | Platform implements                 |
| **No memory without provenance**    | MeR1                                |
| **No silent promotion**             | MeR9                                |
| **No silent forget of decisions**   | ADR-0017                            |
| **Constitution**                    | Knowledge before geometry           |
| **KgP2 alignment**                  | Single shared truth                 |
| **Project-scoped learning default** | LrR2                                |

---

## 17. Anti-Patterns

| Anti-pattern                    | Porquê errado           | Correctivo               |
| ------------------------------- | ----------------------- | ------------------------ |
| **Cache as memory**             | No provenance/lifecycle | Typed memory model       |
| **Chat history = truth**        | No validation           | Consolidation gate       |
| **Engine local state**          | Private reality         | Session + KG paths       |
| **Never forget**                | Noise accumulation      | Forgetting model         |
| **Hard delete audit data**      | Compliance loss         | Archive/retract          |
| **Promote everything**          | Semantic pollution      | Knowledge Promotion gate |
| **Duplicate in Index**          | KgAR1 violation         | Pointer only             |
| **Skip Learning Record**        | Untraceable evolution   | LrR1                     |
| **Cross-project silent import** | KGR6                    | authorized_precedent     |
| **Rhino model = program fact**  | ADR-0018                | Geometry reference       |

---

## 18. Future Evolution

| Horizon                     | Capability                         |
| --------------------------- | ---------------------------------- |
| **Memory health dashboard** | Decay rates, promotion funnel      |
| **Adaptive retrieval**      | Task-type index weights — governed |
| **Episodic summarization**  | Phase summaries — human approved   |
| **Federated org memory**    | Multi-office — governed            |
| **Memory Graph native UI**  | Timeline explorer                  |
| **Predictive prefetch**     | Orchestration — session start      |

**Frozen:** MeP1–12, MeR1–14, ten memory types, memory cycle, Memory Graph schema, forgetting as official mechanism, retention classes.

---

## 19. Integration

**Função:** Integrações **obrigatórias**.

### 19.1 Architecture integrations

| Documento                                                                                                         | Integração                                    |
| ----------------------------------------------------------------------------------------------------------------- | --------------------------------------------- |
| [Project Memory Architecture](PROJECT_MEMORY_ARCHITECTURE.md)                                                     | Project hierarchy · graph · snapshots — MEM01 |
| [Knowledge Memory Engine Architecture](KNOWLEDGE_MEMORY_ENGINE_ARCHITECTURE.md)                                   | Domain knowledge refs — MEM02                 |
| [Client Memory Engine Architecture](CLIENT_MEMORY_ENGINE_ARCHITECTURE.md)                                         | Client profile · decisions — MEM03            |
| [Design History Engine Architecture](DESIGN_HISTORY_ENGINE_ARCHITECTURE.md)                                       | Design evolution · rollback — MEM04           |
| [Semantic Search Engine Architecture](SEMANTIC_SEARCH_ENGINE_ARCHITECTURE.md)                                     | Hybrid search · ranking — MEM05               |
| [Version Graph Engine Architecture](VERSION_GRAPH_ENGINE_ARCHITECTURE.md)                                         | Commit · merge graph — MEM06                  |
| [Embedding Engine Architecture](EMBEDDING_ENGINE_ARCHITECTURE.md)                                                 | Vectorization pipeline — MEM07                |
| [Retrieval Engine Architecture](RETRIEVAL_ENGINE_ARCHITECTURE.md)                                                 | Retrieval policies · context — MEM08          |
| [Memory Optimization Engine Architecture](MEMORY_OPTIMIZATION_ENGINE_ARCHITECTURE.md)                             | Retention · GC · archive — MEM09              |
| [Long-Term Memory Architecture](LONG_TERM_MEMORY_ARCHITECTURE.md)                                                 | Institutional · cross-project — MEM10         |
| [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md)                                                   | Semantic Memory — USG                         |
| [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                                                               | Memory Model §8, workflow, Memory Update      |
| [Memory Engine Implementation Architecture](../implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)       | `packages/memory/` — IMP03                    |
| [Knowledge Engine Implementation Architecture](../implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | `packages/knowledge/` — IMP04                 |
| [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)       | Context memory consumer — IMP05               |
| [Reasoning Architecture](REASONING_ARCHITECTURE.md)                                                               | Retrieval for reasoning, Learning closure     |
| [AI Cognitive Architecture](../ai/AI_COGNITIVE_ARCHITECTURE.md)                                                   | Extraction pipeline                           |
| [Knowledge Graph](../ai/KNOWLEDGE_GRAPH.md) ENG-01                                                                | Persistent semantic operations                |
| [Context Engine](../ai/CONTEXT_ENGINE.md) ENG-00                                                                  | Working Memory — PCM                          |
| [Orchestration Intelligence Engine](../ai/ORCHESTRATION_INTELLIGENCE_ENGINE.md)                                   | Session, snapshots, stale                     |
| [Multi-Agent Orchestration Architecture](MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md)                               | Memory Update after consensus, shared context |
| [PE AI Studio Operating System](PE_AI_STUDIO_OPERATING_SYSTEM.md)                                                 | Memory Manager, session continuity            |
| [Digital Twin Intelligence Engine](../ai/DIGITAL_TWIN_INTELLIGENCE_ENGINE.md)                                     | Operational Memory                            |

### 19.2 All cognitive engines

Every ENG-XX **reads** governed memory, **writes** via encode → validate → promote path — [AI Stack Index](../ai/AI_STACK_INDEX.md).

### 19.3 Operational interface

| Interface       | Memory type                          |
| --------------- | ------------------------------------ |
| **Rhino**       | Procedural + geometry ref + episodic |
| **Grasshopper** | Procedural primary                   |

### 19.4 Ownership matrix

| Topic                               | Owner                  |
| ----------------------------------- | ---------------------- |
| **Memory architecture (cognitive)** | **MA (this doc)**      |
| **Unified Semantic Graph**          | KGA                    |
| **Working Context**                 | Context Engine         |
| **Semantic persistence**            | ENG-01 KG              |
| **Memory Graph schema**             | **MA** (stored KG)     |
| **Operational Memory schema**       | DTIE                   |
| **Cognitive Graph**                 | Cognitive Architecture |
| **Project decisions**               | Project Brain          |

---

## 20. Epílogo

A memória do PE AI Studio não é um disco rígido. É a **capacidade do sistema de aprender com a experiência** — de distinguir o urgente do permanente, o provisório do canónico, o privado do partilhado.

Cada projecto deixa **rasto episódico** e, quando validado, **conhecimento semântico**. Cada edifício em operação alimenta **memória operacional** que nunca morre. Cada escritório acumula, com governo, **memória organizacional** que acelera projectos futuros sem plagiar o passado.

Esquecer não é falha — é **mecanismo cognitivo** que protege a qualidade das decisões futuras. Consolidar não é automático — é **acto governado** que merece evidência. Aprender não é misterioso — é **Learning Record** rastreável.

> _"A memória do PE AI Studio não existe para recordar o passado. Ela existe para melhorar continuamente a qualidade das decisões futuras."_

---

## Document History

| Version | Date       | Author             | Changes                                    |
| ------- | ---------- | ------------------ | ------------------------------------------ |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Memory Architecture — MA-PEAI-2026 |

## Related Documents

| Document                                                                                                         | Relationship                                |
| ---------------------------------------------------------------------------------------------------------------- | ------------------------------------------- |
| [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                                                              | System parent — Memory Model                |
| [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md)                                                  | Semantic memory representation              |
| [Reasoning Architecture](REASONING_ARCHITECTURE.md)                                                              | Learning closure, retrieval for reasoning   |
| [Context Engine](../ai/CONTEXT_ENGINE.md)                                                                        | Working Memory                              |
| [Knowledge Graph](../ai/KNOWLEDGE_GRAPH.md)                                                                      | ENG-01 persistence                          |
| [Orchestration Intelligence Engine](../ai/ORCHESTRATION_INTELLIGENCE_ENGINE.md)                                  | Session, snapshots                          |
| [Multi-Agent Orchestration Architecture](MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md)                              | Memory Update in collaboration cycle        |
| [PE AI Studio Operating System](PE_AI_STUDIO_OPERATING_SYSTEM.md)                                                | Memory Manager, Learning state              |
| [Rhino Observer Architecture](../development/RHINO_OBSERVER_ARCHITECTURE.md)                                     | Episodic ingest source — CAD events DEV05   |
| [Rhino Context Synchronization Architecture](../development/RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)       | Structured context model — DEV07            |
| [Grasshopper Platform Architecture](../development/GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                         | Definition graph ingest — DEV08             |
| [Grasshopper Definition Model](../development/GRASSHOPPER_DEFINITION_MODEL.md)                                   | GDM episodic source — DEV09                 |
| [Parametric Semantic Graph Architecture](../development/PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)               | PSG semantic memory — DEV10                 |
| [Grasshopper Definition Lifecycle Architecture](../development/GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md) | Version history, lifecycle events — DEV11   |
| [Grasshopper Execution Model Architecture](../development/GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)           | Execution timeline — DEV12                  |
| [Rhino Command Engine Architecture](../development/RHINO_COMMAND_ENGINE_ARCHITECTURE.md)                         | Action trace source — execution audit DEV06 |
| [Architecture Index](README.md)                                                                                  | Navigation                                  |

## Memory Pipeline

```
Perception → Encoding → Validation → Classification → KG
    → Retrieval → Reasoning → Reuse → Learning → Evolution
    → Memory Graph — future decisions improved
```
