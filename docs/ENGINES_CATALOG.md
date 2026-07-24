# Catálogo de Engines — PE AI Studio

## Metadados do Documento

| Campo                         | Valor                                                             |
| ----------------------------- | ----------------------------------------------------------------- |
| **Versão**                    | 1.0                                                               |
| **Status**                    | Ativo                                                             |
| **Tipo**                      | Referência enterprise — motores cognitivos, execução e plataforma |
| **Arquitetura de referência** | v1.0 (congelada)                                                  |
| **Owner**                     | Enterprise Architecture                                           |
| **Última revisão**            | 2026-07-23                                                        |
| **Audiência**                 | C-level, product, arquitectura, engenharia, SRE, parceiros IA     |

**Referências:** [Software Architecture Bible](Software_Architecture_Bible.md) · [Domain Model](DOMAIN_MODEL.md) · [BC Integration Matrix](BC_INTEGRATION_MATRIX.md) · [Capability Map](CAPABILITY_MAP.md) · [Roadmap 2.0](ROADMAP_2_0.md)

**Taxonomia oficial (Bible Ch. 7):**

| Classe                                   | Engines                                                                 |
| ---------------------------------------- | ----------------------------------------------------------------------- |
| **Cognitivas**                           | ATLAS (meta), Design Critic                                             |
| **Execução**                             | ORION, NEXUS, LUMEN                                                     |
| **Cognitivas ATLAS (sub-engines / BCs)** | Knowledge Model, Intent Engine, Design Language*, Reasoning & Planning* |
| **Plataforma**                           | Workflow Engine, Genome Engine, Human Collaboration Engine              |
| **Fronteira técnica**                    | AI Gateway                                                              |

_\* Design Language e Reasoning documentados dentro de ATLAS; Intent e Knowledge Model também como fichas autónomas conforme pedido._

---

## 1. Pipeline global de engines

```mermaid
flowchart TB
    subgraph cognitive [Motores Cognitivos]
        ATLAS[ATLAS<br/>Reasoning & Knowledge]
        DC[Design Critic<br/>Evaluation]
    end

    subgraph atlas_bc [BCs ATLAS]
        PB[Project Brain]
        KM[Knowledge Model]
        IE[Intent Engine]
        DL[Design Language]
        RP[Reasoning & Planning]
    end

    subgraph platform [Plataforma]
        WF[Workflow Engine]
        HCE[Human Collaboration Engine]
        GE[Genome Engine ×7]
    end

    subgraph execution [Motores Execução]
        OR[ORION]
        NX[NEXUS]
        LM[LUMEN]
    end

    GW[AI Gateway]

    ATLAS --> PB & KM & IE & DL & RP
    HCE --> ATLAS & DC & GE
    WF --> ATLAS & OR & NX & LM
    KM & IE & DC & DL -.-> GW

    ATLAS -->|"plan approved"| OR
    OR --> NX --> LM
    DC -.->|"reads"| ATLAS
    GE -->|"principles ref"| PB

    classDef exec fill:#744210,color:#fff
    classDef cog fill:#1a365d,color:#fff
    classDef plat fill:#2d3748,color:#fff
    classDef tech fill:#553c9a,color:#fff
    class ATLAS,DC cog
    class OR,NX,LM exec
    class WF,HCE,GE plat
    class GW tech
```

**Sequência obrigatória (Constitution + Workflow):**

```
ATLAS (Knowledge → Planning) → Design Critic (paralelo, advisory)
ATLAS → ORION → NEXUS → LUMEN
Genome / Human Collaboration — transversal a todo o ciclo
```

---

## 2. Índice de engines

| #   | Engine                                                       | Pacote                       | Tipo                  | Estado          |
| --- | ------------------------------------------------------------ | ---------------------------- | --------------------- | --------------- |
| 1   | [ATLAS](#3-atlas)                                            | `src/atlas/`                 | Cognitiva (meta)      | 🟡 Parcial      |
| 2   | [Knowledge Model](#4-knowledge-model)                        | `src/atlas/knowledge_model/` | Cognitiva (ATLAS)     | ⬜ Scaffold     |
| 3   | [Intent Engine](#5-intent-engine)                            | `src/atlas/intent_engine/`   | Cognitiva (ATLAS)     | ⬜ Scaffold     |
| 4   | [ORION](#6-orion)                                            | `src/orion/`                 | Execução paramétrica  | ⬜ Scaffold     |
| 5   | [NEXUS](#7-nexus)                                            | `src/nexus/`                 | Execução geométrica   | ⬜ Scaffold     |
| 6   | [LUMEN](#8-lumen)                                            | `src/lumen/`                 | Visualização          | ⬜ Scaffold     |
| 7   | [Design Critic](#9-design-critic)                            | `src/design_critic/`         | Cognitiva (avaliação) | ⬜ Scaffold     |
| 8   | [Workflow Engine](#10-workflow-engine)                       | `src/platform/workflow/`     | Plataforma            | 🟡 Inline no PB |
| 9   | [Genome Engine](#11-genome-engine)                           | `src/platform/genome/*`      | Plataforma            | ⬜ Scaffold     |
| 10  | [Human Collaboration Engine](#12-human-collaboration-engine) | `src/platform/human_actors/` | Plataforma            | 🟡 Parcial      |
| 11  | [AI Gateway](#13-ai-gateway)                                 | `src/ai_gateway/`            | Fronteira técnica     | ⬜ Scaffold     |

---

# 3. ATLAS

## Ficha da engine

| Campo                 | Valor                                                                                                                                                                      |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Nome**              | ATLAS — Reasoning & Knowledge Engine                                                                                                                                       |
| **Missão**            | Compreender projectos arquitectónicos antes de qualquer forma — orquestrar conhecimento, intenção, raciocínio e registo canónico no **Project Brain**                      |
| **Objetivos**         | G1 Document understanding · G2 Decision support · G3 Knowledge Model management · G4 Pipeline cognitivo upstream de execução · G5 Zero geometria canónica                  |
| **Responsabilidades** | Project Brain (hub) · Knowledge Model · Intent Engine · Design Language · Reasoning & Planning · Ingestão documental · Extração de restrições · Suporte a decisões humanas |
| **Entradas**          | Briefings, manuais, brandbooks · Objectivos humanos · Decisões e restrições · Eventos de outros BCs · Queries via ports                                                    |
| **Saídas**            | `ProjectBrain` persistido · Eventos de domínio (19 tipos) · Refs para KM/IE/DL · Planos para ORION · DTOs de leitura                                                       |
| **Bounded contexts**  | `project_brain`, `knowledge_model`, `intent_engine`, `design_language`, `reasoning`                                                                                        |

### Ports (domínio)

| Port                        | BC              | Responsabilidade                         |
| --------------------------- | --------------- | ---------------------------------------- |
| `ProjectBrainRepository`    | Project Brain   | Persistência agregado ✅                 |
| `KnowledgeStore`            | Knowledge Model | CRUD items/relations                     |
| `KnowledgeQuery`            | Knowledge Model | Queries estruturais/semânticas           |
| `KnowledgeIndexer`          | Knowledge Model | Indexação async                          |
| `IntentRepository`          | Intent Engine   | Persistência intents                     |
| `IntentDecomposer`          | Intent Engine   | Decomposição → goals (impl → AI Gateway) |
| `DesignLanguageRepository`  | Design Language | Catálogo linguagens                      |
| `DesignLanguageInterpreter` | Design Language | Interpretação contextual                 |
| (TBD)                       | Reasoning       | Contexto de plano                        |

### Adapters (infraestrutura)

| Adapter                          | Engine/BC       | Estado |
| -------------------------------- | --------------- | ------ |
| `InMemoryProjectBrainRepository` | Project Brain   | ✅     |
| `SQLiteProjectBrainRepository`   | Project Brain   | ✅     |
| `PostgresProjectBrainRepository` | Project Brain   | ✅     |
| `OpenAIKnowledgeIndexer`         | Knowledge Model | ⬜     |
| `OpenAIIntentDecomposer`         | Intent Engine   | ⬜     |
| Graph/Vector store adapters      | Knowledge Model | ⬜     |

### Eventos

| Publicados (Project Brain)                                                                                                                                                                     | Consumidos                                                                                                                           |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| `ProjectBrainCreated`, `DocumentRegistered`, `DecisionRecorded`, `ConstraintAdded`, `TaskCreated`, `MeetingRecorded`, `WorkflowAdvanced`, `ProjectStageBlocked`, `GeometryReferenceRegistered` | `KnowledgeItemAdded`, `IntentDeclared`, `ArchitecturalGoalDerived`, `DesignLanguageApplied`, `DocumentIngested`, `CritiquePublished` |

### Dependências

| Upstream                        | Downstream                     |
| ------------------------------- | ------------------------------ |
| Human Collaboration (autoria)   | ORION, Design Critic, Workflow |
| AI Gateway (via ports KM/IE/DL) | Event Bus, Persistência        |
| Document storage (infra)        | Studio Brain (eventos)         |

### Estado

| Camada    | Project Brain   | Outros BCs ATLAS |
| --------- | --------------- | ---------------- |
| Domínio   | ✅ Sprint 1.4–2 | ⬜ Scaffold      |
| Aplicação | ✅              | ⬜               |
| Infra     | ✅ SQLite/PG    | ⬜               |
| API       | ✅ REST parcial | ⬜               |

### Roadmap

| Release      | Entrega                                |
| ------------ | -------------------------------------- |
| v1.0–v1.1 ✅ | Project Brain completo + persistência  |
| v1.2         | Event bus + handlers cross-BC          |
| v1.4         | Knowledge Model + Intent + ingestão IA |
| v2.0         | Reasoning maduro + REST completo       |

### Escalabilidade

| Dimensão         | Estratégia                                             |
| ---------------- | ------------------------------------------------------ |
| **Leitura**      | Read replicas PostgreSQL; cache de snapshots PB        |
| **Escrita**      | Sharding por `ProjectId`; agregado único por projecto  |
| **Conhecimento** | Graph/vector stores horizontalmente escaláveis (infra) |
| **IA**           | Async via fila; batching no AI Gateway                 |

### Critérios de qualidade

| Critério                    | Target                                    |
| --------------------------- | ----------------------------------------- |
| Cobertura domínio PB        | ≥ 95%                                     |
| Invariantes                 | 100% testados (decisões imutáveis, gates) |
| Latência UC read            | p95 < 200ms (sem IA)                      |
| Rastreabilidade             | 100% decisões com `ActorId`               |
| Zero import cross-BC domain | import-linter CI                          |

### Modelos utilizados

| Uso                   | Modelo (via AI Gateway)  | Notas                          |
| --------------------- | ------------------------ | ------------------------------ |
| Extração conhecimento | `gpt-4o` / `gpt-4o-mini` | Structured output + confidence |
| Decomposição intent   | `gpt-4o`                 | Human confirmation obrigatória |
| Embeddings            | `text-embedding-3-large` | Indexação semântica KM         |

### Custos

| Componente      | Perfil                   | Controlo                           |
| --------------- | ------------------------ | ---------------------------------- |
| Persistência PB | Baixo–médio (PostgreSQL) | Pool sizing                        |
| IA (KM/IE)      | **Alto** variável        | Rate limit + budget cap AI Gateway |
| Compute         | Médio                    | Stateless app replicas             |

### Fallback

| Cenário            | Fallback                                      |
| ------------------ | --------------------------------------------- |
| IA indisponível    | Marcar doc `REQUIRES_REVIEW`; operação manual |
| KM indexação falha | Retry 3× → DLQ; doc permanece `PARSING`       |
| Postgres down      | Fail fast; sem write degradado silencioso     |

### Cache

| Artefacto               | TTL  | Invalidação           |
| ----------------------- | ---- | --------------------- |
| `ProjectBrainSnapshot`  | 60s  | Evento PB no projecto |
| Knowledge query hot     | 5min | `KnowledgeItemAdded`  |
| Design language catalog | 24h  | Deploy/version bump   |

### Observabilidade

| Sinal                | Instrumentação                        |
| -------------------- | ------------------------------------- |
| UC latency           | OpenTelemetry spans por use case      |
| Domain events        | `EventCollector` → bus metrics (v1.2) |
| Invariant violations | Log estruturado + contador            |
| IA confidence        | Histograma por tipo extração          |

### Diagrama

```mermaid
flowchart LR
    subgraph ATLAS
        PB[Project Brain ✅]
        KM[Knowledge Model]
        IE[Intent Engine]
        DL[Design Language]
        RP[Reasoning]
    end

    DOC[Documents] --> PB
    PB -->|DocumentRegistered| KM
    KM -->|KnowledgeItemAdded| PB
    IE -->|IntentDeclared| PB
    DL -->|DesignLanguageApplied| PB
    RP -->|plans| ORION[ORION]
    GW[AI Gateway] -.-> KM & IE & DL
```

---

# 4. Knowledge Model

## Ficha da engine

| Campo                 | Valor                                                                                                                                                 |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Nome**              | Knowledge Model                                                                                                                                       |
| **Missão**            | Abstracção de domínio **vendor-independent** para conhecimento estruturado de projecto — relações, confiança e rastreabilidade à fonte                |
| **Objetivos**         | G1 Abstracção sem graph DB no domínio · G2 Relações tipadas · G3 Queries semânticas · G4 Traceability · G5 Confidence scoring · G6 Adapters swappable |
| **Responsabilidades** | `KnowledgeItem`, `KnowledgeRelation`, `KnowledgeScope` · Ingestão pós-`DocumentRegistered` · Indexação · Queries para IE/DC/RP                        |
| **Entradas**          | `DocumentRegistered` · Conteúdo parseado (infra) · Confirmações humanas                                                                               |
| **Saídas**            | `KnowledgeItemAdded`, `KnowledgeRelationAdded`, `DocumentIngested` · Respostas `KnowledgeQuery`                                                       |

### Ports

| Port               | Responsabilidade                  |
| ------------------ | --------------------------------- |
| `KnowledgeStore`   | CRUD items e relações             |
| `KnowledgeQuery`   | Structural + semantic queries     |
| `KnowledgeIndexer` | Async indexing (embeddings/graph) |

### Adapters

| Adapter                      | Backend        | Estado |
| ---------------------------- | -------------- | ------ |
| `InMemoryKnowledgeStore`     | Dict/sets      | ⬜     |
| `Neo4jKnowledgeGraphAdapter` | Graph (infra)  | ⬜     |
| `PgVectorKnowledgeAdapter`   | Vector (infra) | ⬜     |
| `OpenAIKnowledgeIndexer`     | AI Gateway     | ⬜     |

### Eventos

| Publica                                                            | Consome              |
| ------------------------------------------------------------------ | -------------------- |
| `KnowledgeItemAdded`, `KnowledgeRelationAdded`, `DocumentIngested` | `DocumentRegistered` |

### Dependências

Project Brain (trigger) · AI Gateway (extração) · Workflow (stage Knowledge/Understanding) · Persistência dedicada KM

### Estado

⬜ Scaffold — PRD-002 activo; zero implementação domínio

### Roadmap

v1.4 (domain + ingestão) · v2.0 (graph/vector produção)

### Escalabilidade

Particionamento por `ProjectId`; indexação async; read replicas para queries; vector shard por escritório

### Critérios de qualidade

| Critério                    | Target                     |
| --------------------------- | -------------------------- |
| Confidence em extracções IA | Obrigatório 0.0–1.0        |
| SourceReference             | 100% items                 |
| RequiresReview threshold    | Configurável; default 0.75 |
| Query p95                   | < 500ms (semantic, cached) |

### Modelos utilizados

`gpt-4o` extraction · `text-embedding-3-large` · optional reranker

### Custos

**Alto** (embeddings + LLM por documento); amortizar com batch ingestão off-peak

### Fallback

Extração falha → item manual + `REQUIRES_REVIEW`; graph down → fallback vector-only query

### Cache

Embedding cache por chunk hash; query result cache 5min por scope

### Observabilidade

Items/relations count · extraction confidence histogram · ingest lag · index backlog depth

### Diagrama

```mermaid
flowchart TB
    DR[DocumentRegistered] --> KM[Knowledge Model]
    KM --> KS[KnowledgeStore]
    KM --> KQ[KnowledgeQuery]
    KM --> KI[KnowledgeIndexer]
    KI --> GW[AI Gateway]
    KI --> VEC[(Vector Store)]
    KS --> GRAPH[(Graph Store)]
    KM -->|KnowledgeItemAdded| PB[Project Brain]
```

---

# 5. Intent Engine

## Ficha da engine

| Campo                 | Valor                                                                                                                                                                                      |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Nome**              | Intent Engine                                                                                                                                                                              |
| **Missão**            | Transformar **objectivos humanos** em **metas arquitectónicas** categorizadas e acionáveis                                                                                                 |
| **Objetivos**         | G1 Capturar Intent humano · G2 Decompor em ArchitecturalGoals · G3 Alimentar Reasoning/ORION · G4 Preservar autoria · G5 Confirmação humana em goals IA · G6 Independência de KM/geometria |
| **Responsabilidades** | Entidades `Intent`, `ArchitecturalGoal` · Decomposição · Link `IntentCollectionRef` no PB                                                                                                  |
| **Entradas**          | Texto objectivo humano · Contexto PB (refs) · Design Language interpretations · Knowledge query results                                                                                    |
| **Saídas**            | `IntentDeclared`, `ArchitecturalGoalDerived` · Goals persistidos                                                                                                                           |

### Ports

| Port               | Responsabilidade            |
| ------------------ | --------------------------- |
| `IntentRepository` | Persistência                |
| `IntentDecomposer` | Objectivo → goals (AI impl) |

### Adapters

| Adapter                  | Estado       |
| ------------------------ | ------------ |
| `SQLiteIntentRepository` | ⬜           |
| `OpenAIIntentDecomposer` | ⬜           |
| `ProjectBrainContextACL` | ⬜ read-only |

### Eventos

| Publica                                      | Consome                                                  |
| -------------------------------------------- | -------------------------------------------------------- |
| `IntentDeclared`, `ArchitecturalGoalDerived` | `DesignLanguageApplied`, `KnowledgeItemAdded` (contexto) |

### Dependências

Human Collaboration · Project Brain · Design Language · Knowledge Model · AI Gateway · Reasoning (downstream)

### Estado

⬜ Scaffold — PRD-004

### Roadmap

v1.4 (declare + decompose) · v1.5 (confirmação batch goals)

### Escalabilidade

Stateless decomposição; fila async para batch; storage por projecto

### Critérios de qualidade

| Critério              | Target                                |
| --------------------- | ------------------------------------- |
| Intent author         | 100% Human Actor                      |
| AI-derived goals      | 100% pending confirmation until human |
| Categories coverage   | 6 categorias PRD                      |
| Decompose latency p95 | < 15s (IA)                            |

### Modelos utilizados

`gpt-4o` structured decomposition · prompt versionado em `ai_gateway/prompts/intent/`

### Custos

Médio por intent (~1–3k tokens); cap diário por projecto

### Fallback

Decomposição falha → intent guardado sem goals; UI manual decomposition

### Cache

Cache decomposição por hash(objective + context_version) TTL 1h

### Observabilidade

Intents/goals count · confirmation rate · decompose errors · token usage

### Diagrama

```mermaid
flowchart LR
    HA[Human Actor] -->|declares| IE[Intent Engine]
    DL[Design Language] -.->|context| IE
    KM[Knowledge Model] -.->|query| IE
    IE --> GW[AI Gateway]
    IE -->|IntentDeclared| PB[Project Brain]
    IE -->|ArchitecturalGoalDerived| RP[Reasoning]
```

---

# 6. ORION

## Ficha da engine

| Campo                 | Valor                                                                                                                                                                             |
| --------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Nome**              | ORION — Parametric Engine                                                                                                                                                         |
| **Missão**            | Executar **raciocínio paramétrico**, algoritmos e optimização — traduzir metas aprovadas em estratégias executáveis para NEXUS                                                    |
| **Objetivos**         | G1 Grasshopper/parametric execution · G2 Optimisation runs · G3 Respeitar workflow gates · G4 Nunca possuir conhecimento de projecto · G5 Outputs como refs, não geometria domain |
| **Responsabilidades** | `ParametricDefinition`, `OptimizationRun` · Execução e validação paramétrica                                                                                                      |
| **Entradas**          | `ArchitecturalGoalDerived` · Planos Reasoning · Parâmetros humanos · Workflow stage ≥ Parametric Strategy                                                                         |
| **Saídas**            | `ParametricExecutionCompleted` · Output refs para NEXUS                                                                                                                           |

### Ports

| Port                      | Operações                                                                       |
| ------------------------- | ------------------------------------------------------------------------------- |
| `ParametricExecutionPort` | `execute_definition`, `optimize`, `validate`, `get_outputs`, `list_definitions` |

### Adapters

| Adapter                 | Engine externo    | Estado |
| ----------------------- | ----------------- | ------ |
| `GrasshopperAdapter`    | Rhino/Grasshopper | ⬜     |
| `StubParametricAdapter` | Test double       | ⬜     |

### Eventos

| Publica                        | Consome                                        |
| ------------------------------ | ---------------------------------------------- |
| `ParametricExecutionCompleted` | `WorkflowAdvanced`, `ArchitecturalGoalDerived` |

### Dependências

Workflow (gate) · ATLAS/Reasoning · NEXUS (downstream) · **Nunca** Project Brain domain import

### Estado

⬜ Scaffold — PRD-008 (parametric side)

### Roadmap

v2.0 (Grasshopper adapter piloto) · v2.x (optimisation library)

### Escalabilidade

Workers dedicados GH/Rhino; fila por projecto; timeout por run; horizontal workers stateless

### Critérios de qualidade

| Critério                 | Target                             |
| ------------------------ | ---------------------------------- |
| Gate enforcement         | 100% blocked if stage < Parametric |
| Run success rate         | > 95% (excl. input errors)         |
| Optimisation convergence | Configurable max iterations        |
| Output                   | Sempre refs — zero mesh no domain  |

### Modelos utilizados

Nenhum LLM core; optional AI assist via ATLAS upstream only

### Custos

**Alto** compute (Rhino/GH licences + VMs); prefer spot instances + queue

### Fallback

GH unavailable → queue + notify; stub adapter em dev/test

### Cache

Cache resultados por (definition_id, params_hash) TTL 24h

### Observabilidade

Run duration · success/fail · GH worker health · queue depth

### Diagrama

```mermaid
flowchart LR
    RP[Reasoning / Goals] --> OR[ORION]
    WF[Workflow Gate] --> OR
    OR --> PEP[ParametricExecutionPort]
    PEP --> GH[Grasshopper Adapter]
    OR -->|ParametricExecutionCompleted| NX[NEXUS]
```

---

# 7. NEXUS

## Ficha da engine

| Campo                 | Valor                                                                                                                                                                          |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Nome**              | NEXUS — Geometry Execution Engine                                                                                                                                              |
| **Missão**            | Criar e manipular geometria via **adapters plugáveis**, registando apenas **GeometryReferences** no Project Brain                                                              |
| **Objetivos**         | G1 Multi-engine (Rhino first) · G2 Layers/blocks/materials/annotations · G3 Metadata-only domain · G4 Event-driven registration · G5 Adapter registry · G6 Zero SDK no domínio |
| **Responsabilidades** | `GeometryExecutionPort` · Adapter registry · Emissão `GeometryReferenceRegistered` (ownership alvo)                                                                            |
| **Entradas**          | `ParametricExecutionCompleted` · Especificações aprovadas · Workflow stage ≥ Geometry                                                                                          |
| **Saídas**            | Artefactos engine-native · `GeometryReferenceRegistered` · Metadata para LUMEN/DC                                                                                              |

### Ports

| Port                    | Operações (PRD-008)                                                                      |
| ----------------------- | ---------------------------------------------------------------------------------------- |
| `GeometryExecutionPort` | create/modify geometry, layers, blocks, materials, annotations, export, metadata, delete |

### Adapters

| Adapter                      | Estado |
| ---------------------------- | ------ |
| `RhinoAdapter` (RhinoCommon) | ⬜     |
| `RevitAdapter` (stub)        | ⬜     |
| `BlenderAdapter` (stub)      | ⬜     |

### Eventos

| Publica                       | Consome                                            |
| ----------------------------- | -------------------------------------------------- |
| `GeometryReferenceRegistered` | `ParametricExecutionCompleted`, `WorkflowAdvanced` |

### Dependências

ORION · Workflow · Project Brain (ref only) · LUMEN · Design Critic (metadata read)

### Estado

⬜ Scaffold — 🟡 `GeometryReference` VO temporariamente no PB (dívida D-03)

### Roadmap

v2.0 Rhino adapter · v2.x Revit/Blender · reconciliar ownership evento

### Escalabilidade

Adapter workers isolados (Rhino in-process/cloud); artefactos em object storage; metadata leve no domain

### Critérios de qualidade

| Critério               | Target                                    |
| ---------------------- | ----------------------------------------- |
| Domain purity          | Zero Rhino imports em domain/application  |
| Reference completeness | engine, artifact_ref, version, created_by |
| Gate                   | 100% block geometry before Knowledge      |
| Adapter isolation      | Crash adapter ≠ crash API                 |

### Modelos utilizados

Nenhum — execução determinística CAD

### Custos

**Alto** (Rhino licences, GPU optional, storage artefactos)

### Fallback

Adapter fail → retry alternate engine if configured; manual upload ref path

### Cache

Metadata cache por `GeometryId` 10min; artefactos em CDN/storage

### Observabilidade

Adapter latency · artifact size · engine version · registration events

### Diagrama

```mermaid
flowchart TB
    OR[ORION] --> NX[NEXUS]
    NX --> REG[Adapter Registry]
    REG --> RA[Rhino]
    REG --> RV[Revit stub]
    NX -->|GeometryReferenceRegistered| PB[Project Brain]
    NX --> LM[LUMEN]
    NX -.->|metadata| DC[Design Critic]
```

---

# 8. LUMEN

## Ficha da engine

| Campo                 | Valor                                                                                                                                                |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Nome**              | LUMEN — Visualization Engine                                                                                                                         |
| **Missão**            | Produzir **renders**, imagens e **pacotes de apresentação** — último estágio do pipeline obrigatório                                                 |
| **Objetivos**         | G1 Rendering · G2 Storytelling/presentation packages · G3 Subordinado a geometria · G4 Nunca possuir knowledge canónico · G5 Entregáveis rastreáveis |
| **Responsabilidades** | `RenderJob`, `PresentationPackage` · Orquestração de render · Export presentation                                                                    |
| **Entradas**          | `GeometryReferenceRegistered` · Workflow stage ≥ Presentation · Brand profile refs · Camera/style specs                                              |
| **Saídas**            | `VisualizationCompleted`, `PresentationGenerated` · Ficheiros render (storage) · Refs no PB                                                          |

### Ports

| Port                        | Responsabilidade             |
| --------------------------- | ---------------------------- |
| `RenderExecutionPort`*      | Dispatch render jobs         |
| `PresentationComposerPort`* | Montagem pacote apresentação |

_\* Planeados — nomenclatura C4._

### Adapters

| Adapter                      | Backend         | Estado |
| ---------------------------- | --------------- | ------ |
| `RhinoRenderAdapter`         | Rhino render    | ⬜     |
| `BlenderCyclesAdapter`       | Blender         | ⬜     |
| `UnrealAdapter`              | Unreal (future) | ⬜     |
| `LocalFilePresentationStore` | FS/S3           | ⬜     |

### Eventos

| Publica                                           | Consome                                           |
| ------------------------------------------------- | ------------------------------------------------- |
| `VisualizationCompleted`, `PresentationGenerated` | `GeometryReferenceRegistered`, `WorkflowAdvanced` |

### Dependências

NEXUS · Workflow · Project Brain (refs) · Object storage

### Estado

⬜ Scaffold

### Roadmap

v2.0 piloto render · v2.x presentation templates por tipo projecto

### Escalabilidade

Render farm async; priority queue; separate GPU pool; CDN para outputs

### Critérios de qualidade

| Critério                  | Target                     |
| ------------------------- | -------------------------- |
| SLA render preview        | p95 < 5min (config)        |
| Presentation completeness | All required views present |
| No geometry in domain     | 100% refs + storage URLs   |
| Workflow                  | Block if no geometry refs  |

### Modelos utilizados

Optional: AI upscaling/denoise via AI Gateway (infra only, v2.x)

### Custos

**Alto** GPU; tiered quality (draft vs final)

### Fallback

GPU queue full → downgrade quality preset; async notification on complete

### Cache

Render cache por (geometry_ref, camera_hash, preset) TTL 7d

### Observabilidade

Render queue depth · GPU utilisation · job success rate · output size

### Diagrama

```mermaid
flowchart LR
    NX[NEXUS] -->|GeometryRef| LM[LUMEN]
    LM --> RQ[Render Queue]
    RQ --> GPU[Render Workers]
    LM -->|VisualizationCompleted| PB[Project Brain]
    LM -->|PresentationGenerated| DEL[Delivery / Notify]
```

---

# 9. Design Critic

## Ficha da engine

| Campo                 | Valor                                                                                                                                                          |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Nome**              | Design Critic — Evaluation Engine                                                                                                                              |
| **Missão**            | Avaliar propostas contra qualidade, conformidade e coerência — **advisory only**, integridade separada de ATLAS                                                |
| **Objetivos**         | G1 Dimensões de qualidade · G2 Critiques com evidence · G3 Compliance manuals/regs · G4 Histórico rastreável · G5 Zero mutação PB · G6 Autoridade humana final |
| **Responsabilidades** | `Critique`, `EvaluationFinding` · Scoring multi-dimensional · Dimension registry por tipo projecto                                                             |
| **Entradas**          | Trigger humano · `ConstraintAdded`, `WorkflowAdvanced` · Read ACL: PB, KR, NEXUS metadata                                                                      |
| **Saídas**            | `CritiquePublished` · Scores 0–100 · Recommendations (non-binding)                                                                                             |

### Ports

| Port                       | Responsabilidade         |
| -------------------------- | ------------------------ |
| `CritiqueRepository`       | Persistência críticas    |
| `CritiqueEvaluator`        | Avaliação (→ AI Gateway) |
| `ProjectContextQueryPort`* | Read PB via ACL          |
| `GeometryMetadataPort`*    | Metadata NEXUS           |

### Adapters

| Adapter                                       | Estado |
| --------------------------------------------- | ------ |
| `SQLiteCritiqueRepository`                    | ⬜     |
| `OpenAICritiqueEvaluator`                     | ⬜     |
| `ProjectBrainReadACL`                         | ⬜     |
| `DimensionRegistry` (exhibition, hospitality) | ⬜     |

### Eventos

| Publica             | Consome                                                        |
| ------------------- | -------------------------------------------------------------- |
| `CritiquePublished` | `ConstraintAdded`, `DesignLanguageApplied`, `WorkflowAdvanced` |

### Dependências

Project Brain (read) · Knowledge Repository · NEXUS (optional metadata) · AI Gateway · Human Collaboration (trigger)

### Estado

⬜ Scaffold — PRD-006

### Roadmap

v1.5 piloto · v2.0 dimensões configuráveis · integração workflow review gates

### Escalabilidade

Stateless evaluation workers; async critique jobs; horizontal por projecto

### Critérios de qualidade

| Critério              | Target                                       |
| --------------------- | -------------------------------------------- |
| Separation from ATLAS | Zero domain import atlas                     |
| Read-only PB          | 100% via ACL                                 |
| Severity calibration  | Info/Warning/Critical consistent             |
| Evidence              | Every Critical finding has source ref        |
| Human trigger         | 100% evaluations human-initiated or approved |

### Modelos utilizados

`gpt-4o` scoring + evidence extraction · optional vision model for render critique (v2.x)

### Custos

Médio–alto (multi-dimension × tokens); cache por target hash

### Fallback

AI evaluator down → rule-based dimensions only (manual compliance checklist)

### Cache

Critique cache invalidado on new `ConstraintAdded` for same target

### Observabilidade

Critiques/run · dimension scores distribution · evaluator latency · human override rate

### Diagrama

```mermaid
flowchart TB
    HA[Human Trigger] --> DC[Design Critic]
    PB[Project Brain] -.->|read ACL| DC
    KR[Knowledge Repository] -.->|read ACL| DC
    NX[NEXUS] -.->|metadata ACL| DC
    DC --> GW[AI Gateway]
    DC --> CR[Critique Repository]
    DC -->|CritiquePublished| PB
```

---

# 10. Workflow Engine

## Ficha da engine

| Campo                 | Valor                                                                                                                                                                              |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Nome**              | Workflow Engine (Workflow Orchestration)                                                                                                                                           |
| **Missão**            | Enforce o **pipeline obrigatório** KNOWLEDGE → … → PRESENTATION — software embodiment da Constitution regra 1                                                                      |
| **Objetivos**         | G1 Nove estágios · G2 Knowledge before geometry · G3 Decisão humana antes parametric/geometry · G4 Eventos auditáveis · G5 Políticas por escritório · G6 Status claro para engines |
| **Responsabilidades** | `WorkflowGatekeeper` · Validação transições · Políticas Studio Brain · Emissão block/advance                                                                                       |
| **Entradas**          | Pedido advance stage · Estado PB (`WorkflowState`) · Políticas SB · Facets pré-requisitos                                                                                          |
| **Saídas**            | `WorkflowAdvanced` / `ProjectStageBlocked` / `ProjectCompleted`* · Razão explícita de block                                                                                        |

### Ports

| Port                    | Responsabilidade                     |
| ----------------------- | ------------------------------------ |
| `WorkflowPolicyPort`    | Ler políticas office (Studio Brain)  |
| `ProjectBrainGatePort`* | Validar facets sem importar agregado |

### Adapters

| Adapter                    | Estado                                |
| -------------------------- | ------------------------------------- |
| `InlineWorkflowGatekeeper` | 🟡 Lógica no `ProjectBrain` aggregate |
| `PlatformWorkflowService`  | ⬜ Target extraction                  |
| `StudioBrainPolicyAdapter` | ⬜                                    |

### Eventos

| Publica                                                             | Consome                                                                                     |
| ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| `ProjectStageAdvanced`_, `ProjectStageBlocked`, `ProjectCompleted`_ | `DocumentRegistered`, `DecisionRecorded`, `GeometryReferenceRegistered`, `WorkflowAdvanced` |

### Dependências

Project Brain · Studio Brain · Todas engines (read stage) · Human Collaboration (approval decisions)

### Estado

🟡 **Parcial** — `WorkflowState` + gates inline no PB; BC `platform/workflow` scaffold

### Roadmap

v1.2 extract gatekeeper · v2.0 BC workflow dedicado + políticas SB

### Escalabilidade

Stateless gate service; estado no PB; policy cache por `StudioId`

### Critérios de qualidade

| Critério               | Target                                         |
| ---------------------- | ---------------------------------------------- |
| Gate bypass            | 0% em produção                                 |
| Block reason           | 100% eventos com mensagem                      |
| Forward only           | 1 stage por vez (except rollback com Decision) |
| Constitution alignment | Automated architecture tests                   |

### Modelos utilizados

Nenhum — regras determinísticas

### Custos

Negligível (CPU rules)

### Fallback

Policy service down → default global policy (strictest)

### Cache

Workflow policies TTL 15min por studio

### Observabilidade

Blocks by reason · stage duration histogram · bypass attempts (security alert)

### Diagrama

```mermaid
stateDiagram-v2
    [*] --> Knowledge
    Knowledge --> Understanding: doc parsed
    Understanding --> Planning: constraints exist
    Planning --> Architecture: intent + goals
    Architecture --> ParametricStrategy: human Decision
    ParametricStrategy --> Geometry: strategy approved
    Geometry --> Documentation: geometry refs
    Documentation --> Presentation: docs complete
    Presentation --> [*]

    note right of Knowledge
        WorkflowGatekeeper validates each transition
        Violation → ProjectStageBlocked
    end note
```

---

# 11. Genome Engine

## Ficha da engine

| Campo                 | Valor                                                                                                                                                                                  |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Nome**              | Genome Engine — Architectural Genome (×7 domínios)                                                                                                                                     |
| **Missão**            | Capturar o **DNA de design do escritório** como princípios aprendidos — nunca cópia de projectos ou geometria                                                                          |
| **Objetivos**         | G1 Sete domínios independentes · G2 Princípios textuais com rationale · G3 Aprendizagem pós-projecto · G4 Aprovação humana · G5 Refs em Project Brain · G6 Separado de Design Language |
| **Responsabilidades** | `GenomePrinciple` por domínio · Extração candidatos · Review pipeline · Indexação Studio Brain                                                                                         |
| **Entradas**          | `ProjectCompleted` · Decisions/constraints/outcomes · `CritiquePublished` · Aprovação humano                                                                                           |
| **Saídas**            | `GenomePrincipleLearned` · Princípios queryable · `GenomeReference` no PB                                                                                                              |

### Domínios (7 BCs)

| Domínio      | Pacote                | Aprende                        |
| ------------ | --------------------- | ------------------------------ |
| Spatial      | `genome/spatial`      | Proporção, hierarquia espacial |
| Material     | `genome/material`     | Materialidade, acabamentos     |
| Lighting     | `genome/lighting`     | Filosofia luz, mood            |
| Composition  | `genome/composition`  | Ritmo, eixo, balance           |
| Experience   | `genome/experience`   | Jornada visitante              |
| Construction | `genome/construction` | Detalhe construtivo            |
| Brand        | `genome/brand`        | Marca no espaço                |

### Ports

| Port                   | Responsabilidade                           |
| ---------------------- | ------------------------------------------ |
| `GenomeRepositoryPort` | CRUD princípios por domínio                |
| `GenomeLearningPort`   | Extração candidatos (pode usar AI Gateway) |
| `GenomeQueryPort`      | Princípios aplicáveis a projecto           |

### Adapters

| Adapter                          | Estado |
| -------------------------------- | ------ |
| Per-domain SQLite/Postgres repos | ⬜     |
| `OpenAIGenomeExtractor`          | ⬜     |
| `StudioBrainIndexAdapter`        | ⬜     |

### Eventos

| Publica                  | Consome                                                     |
| ------------------------ | ----------------------------------------------------------- |
| `GenomePrincipleLearned` | `ProjectCompleted`, `CritiquePublished`, `DecisionRecorded` |

### Dependências

Studio Brain (owner) · Human Collaboration (approval) · Project Brain (refs only) · AI Gateway (optional extract)

### Estado

⬜ Scaffold ×7 — Bible Ch. 15

### Roadmap

v2.0 piloto Spatial+Material · v2.x domínios restantes · learning pipeline

### Escalabilidade

7 BCs deploy independente; sharding por domínio+studio; async learning jobs

### Critérios de qualidade

| Critério                   | Target                           |
| -------------------------- | -------------------------------- |
| No geometry in principles  | 100%                             |
| Human approval             | 100% before Studio Brain         |
| No project copy            | Automated lint on principle text |
| Design Language separation | Zero merge com DL BC             |

### Modelos utilizados

`gpt-4o` principle extraction (suggestion only) · human review mandatory

### Custos

Baixo–médio (batch pós-projecto, não realtime)

### Fallback

Extraction fail → manual principle entry UI

### Cache

Applicable principles cache por (project_type, studio_id) TTL 1h

### Observabilidade

Principles learned/domain · approval latency · rejection rate · usage in projects

### Diagrama

```mermaid
flowchart LR
    PC[ProjectCompleted] --> GE[Genome Engine ×7]
    GE --> EX[Extract Candidates]
    EX --> GW[AI Gateway]
    EX --> REV[Human Review]
    REV --> SB[Studio Brain]
    SB -->|GenomePrincipleLearned| IDX[Index]
    IDX -.->|GenomeReference| PB[Project Brain]
```

---

# 12. Human Collaboration Engine

## Ficha da engine

| Campo                 | Valor                                                                                                                                                                  |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Nome**              | Human Collaboration Engine _(Human Actors & Authorship)_                                                                                                               |
| **Missão**            | Modelar **pessoas** como entidades de domínio first-class e **garantir autoria humana** em todas as acções de accountability                                           |
| **Objetivos**         | G1 HumanActor entity · G2 Roles project/office · G3 AuthorshipGuard · G4 Rastreabilidade participantes · G5 Separar identidade auth vs autoria · G6 Zero IA como autor |
| **Responsabilidades** | `HumanActor` · `AuthorshipAttribution` · Roster firma/projecto · Validação em Decision/Intent/Genome/Meeting/Geometry                                                  |
| **Entradas**          | Registo actores · Operações de escrita (Decision, Intent, …) · `ActorId` em commands                                                                                   |
| **Saídas**            | Actores persistidos · `AuthorshipAttribution` validada · Rejeição `ai:*` como autor                                                                                    |

### Ports

| Port                   | Responsabilidade            |
| ---------------------- | --------------------------- |
| `HumanActorRepository` | CRUD actores                |
| `HumanActorQueryPort`  | Lookup por ID/email         |
| `AuthorshipGuardPort`* | Validação cross-BC (target) |

_\* Hoje `AuthorshipGuard` como domain service no PB — migrar._

### Adapters

| Adapter                        | Estado        |
| ------------------------------ | ------------- |
| `InMemoryHumanActorRepository` | ⬜            |
| `PostgresHumanActorRepository` | ⬜            |
| `AuthorshipGuard` (PB)         | 🟡 Temporário |

### Eventos

| Publica     | Consome |
| ----------- | ------- |
| (audit TBD) | —       |

### Dependências

Authentication (v1.3) separado · Project Brain · Studio Brain · Todas engines de escrita

### Estado

🟡 `ActorId` no shared kernel ✅ · `AuthorshipGuard` no PB 🟡 · BC scaffold ⬜

### Roadmap

v1.3 auth + actor linking · v1.4 HumanActor entity · migrate AuthorshipGuard

### Escalabilidade

Read-heavy; cache roster; write baixo volume

### Critérios de qualidade

| Critério             | Target                   |
| -------------------- | ------------------------ |
| AI as author         | 0% acceptance            |
| AssistedByAI flag    | Present when applicable  |
| ActorId validity     | 100% on write operations |
| Meeting participants | All HumanActor refs      |

### Modelos utilizados

Nenhum — regras determinísticas

### Custos

Negligível

### Fallback

Actor lookup fail → reject write (fail closed)

### Cache

Actor roster cache TTL 5min por studio/project

### Observabilidade

Authorship rejections · actor registration rate · role distribution

### Diagrama

```mermaid
flowchart TB
    subgraph HCE [Human Collaboration Engine]
        HA[HumanActor]
        AG[AuthorshipGuard]
    end

    HA --> PB[Project Brain writes]
    HA --> IE[Intent Engine]
    HA --> GE[Genome approval]
    AG -->|rejects ai:*| PB & IE & GE
    AUTH[Authentication v1.3] -.->|maps session| HA
```

---

# 13. AI Gateway

## Ficha da engine

| Campo                 | Valor                                                                                                                       |
| --------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| **Nome**              | AI Gateway                                                                                                                  |
| **Missão**            | **Isolar** todas as interacções LLM/embedding do domínio — IA como ferramenta swappable, nunca fundação do negócio          |
| **Objetivos**         | G1 LLM + embeddings · G2 Prompts versionados · G3 Rate limit · G4 Cost tracking · G5 Model routing · G6 Zero domain imports |
| **Responsabilidades** | Clients infra · Prompt templates · Sanitização I/O · Métricas custo · Provider abstraction                                  |
| **Entradas**          | Requests de infra adapters (KM, IE, DC, DL, Genome) · Prompt params · Document chunks                                       |
| **Saídas**            | Completions estruturadas · Embeddings · Usage metadata · Errors tipados                                                     |

### Ports (infraestrutura — não domínio)

| Port              | Responsabilidade               |
| ----------------- | ------------------------------ |
| `LLMClient`       | Completion + structured output |
| `EmbeddingClient` | Vector generation              |
| `PromptTemplate`  | Render versioned prompts       |
| `ModelRouter`     | Select model per task          |
| `RateLimiter`     | Token/request caps             |
| `CostTracker`     | Per-project/office accounting  |

### Adapters

| Adapter                       | Provider              | Estado |
| ----------------------------- | --------------------- | ------ |
| `OpenAILLMClient`             | OpenAI                | ⬜     |
| `OpenAIEmbeddingClient`       | OpenAI                | ⬜     |
| `FilePromptRepository`        | `ai_gateway/prompts/` | ⬜     |
| (future) `AnthropicLLMClient` | Anthropic             | ⬜     |

### Eventos

N/A — não é BC; emite métricas/logs apenas

### Dependências

Consumido por infra de: Knowledge Model, Intent Engine, Design Language, Design Critic, Genome · Secret management · Network egress

### Estado

⬜ Scaffold — ADR-0014 Accepted · import-linter proíbe domain → ai_gateway ✅

### Roadmap

v1.4 (OpenAI + prompts + rate limit) · v1.5 (cost dashboard) · v2.x multi-provider

### Escalabilidade

Centralizado horizontal; connection pooling; async batch embeddings; regional endpoints

### Critérios de qualidade

| Critério                 | Target                   |
| ------------------------ | ------------------------ |
| Domain import ai_gateway | 0 (CI enforced)          |
| Prompt versioning        | 100% templates in files  |
| PII sanitization         | Input filter before send |
| Output validation        | JSON schema validation   |
| Cost alert               | Threshold per studio/day |

### Modelos utilizados

| Task            | Default model            | Fallback                 |
| --------------- | ------------------------ | ------------------------ |
| Extraction      | `gpt-4o`                 | `gpt-4o-mini`            |
| Decomposition   | `gpt-4o`                 | `gpt-4o-mini`            |
| Critique        | `gpt-4o`                 | rule-based               |
| Embeddings      | `text-embedding-3-large` | `text-embedding-3-small` |
| Vision (future) | `gpt-4o`                 | —                        |

### Custos

**Centro de custo IA** — tracking obrigatório; budget caps; chargeback por `StudioId`/`ProjectId`

### Fallback

Provider down → queue + retry; secondary provider (future); degrade to manual workflow

### Cache

Embedding cache global by content hash; completion cache disabled by default (correctness)

### Observabilidade

Tokens in/out · cost USD · latency · error rate by model · rate limit hits · prompt version used

### Diagrama

```mermaid
flowchart TB
    subgraph consumers [Infrastructure Adapters]
        KMI[KM Indexer]
        IDE[Intent Decomposer]
        DCE[Critique Evaluator]
        DLI[DL Interpreter]
        GEX[Genome Extractor]
    end

    subgraph GW [AI Gateway]
        MR[Model Router]
        RL[Rate Limiter]
        PT[Prompt Templates]
        LLM[LLM Client]
        EMB[Embedding Client]
        CT[Cost Tracker]
    end

    KMI & IDE & DCE & DLI & GEX --> MR
    MR --> RL --> LLM & EMB
    PT --> LLM
    LLM & EMB --> CT
    LLM --> OPENAI[(OpenAI API)]
```

---

## 14. Matriz comparativa de engines

| Engine              | Tipo       | Estado | Async default | Usa IA   | Criticidade | Release alvo |
| ------------------- | ---------- | ------ | ------------- | -------- | ----------- | ------------ |
| ATLAS               | Cognitiva  | 🟡     | Parcial       | Sim      | Crítica     | v1.0 ✅ PB   |
| Knowledge Model     | Cognitiva  | ⬜     | Sim           | Sim      | Crítica     | v1.4         |
| Intent Engine       | Cognitiva  | ⬜     | Sim           | Sim      | Alta        | v1.4         |
| Design Critic       | Cognitiva  | ⬜     | Sim           | Sim      | Alta        | v1.5         |
| ORION               | Execução   | ⬜     | Sim           | Não      | Alta        | v2.0         |
| NEXUS               | Execução   | ⬜     | Sim           | Não      | Alta        | v2.0         |
| LUMEN               | Execução   | ⬜     | Sim           | Opcional | Média       | v2.0         |
| Workflow            | Plataforma | 🟡     | Sync gates    | Não      | Crítica     | v1.2         |
| Genome              | Plataforma | ⬜     | Sim           | Opcional | Alta        | v2.0+        |
| Human Collaboration | Plataforma | 🟡     | Sync          | Não      | Crítica     | v1.3         |
| AI Gateway          | Técnica    | ⬜     | Sim           | N/A      | Alta        | v1.4         |

---

## 15. Diagrama de dependências entre engines

```mermaid
flowchart TB
    HCE[Human Collaboration]
    WF[Workflow Engine]
    ATLAS[ATLAS]
    KM[Knowledge Model]
    IE[Intent Engine]
    DC[Design Critic]
    GE[Genome Engine]
    GW[AI Gateway]

    OR[ORION]
    NX[NEXUS]
    LM[LUMEN]

    HCE --> ATLAS & DC & GE & WF
    WF --> ATLAS & OR & NX & LM

    ATLAS --> KM & IE
    KM & IE & DC --> GW
    GE --> GW

    ATLAS -->|"goals/plan"| OR
    OR --> NX --> LM

    DC -.->|read| ATLAS
    GE -.->|refs| ATLAS
    LM -.->|events| ATLAS

    classDef cog fill:#1a365d,color:#fff
    classDef exec fill:#744210,color:#fff
    classDef plat fill:#2d3748,color:#fff
    classDef tech fill:#553c9a,color:#fff

    class ATLAS,KM,IE,DC cog
    class OR,NX,LM exec
    class WF,GE,HCE plat
    class GW tech
```

---

## 16. Governança

| Acção                     | Responsável                     |
| ------------------------- | ------------------------------- |
| Nova engine ou BC         | ADR + actualizar este catálogo  |
| Novo adapter execution    | PRD-008 + testes isolados SDK   |
| Novo modelo IA            | AI Gateway config + cost review |
| Alteração workflow stages | ADR-0016 amendment              |
| Prompt change             | Version bump + eval suite       |

---

## 17. Referências

| Documento                                            | Conteúdo               |
| ---------------------------------------------------- | ---------------------- |
| [PRD-002](04_PRD/PRD_002_Knowledge_Model.md)         | Knowledge Model        |
| [PRD-004](04_PRD/PRD_004_Intent_Engine.md)           | Intent Engine          |
| [PRD-006](04_PRD/PRD_006_Design_Critic.md)           | Design Critic          |
| [PRD-007](04_PRD/PRD_007_Workflow.md)                | Workflow               |
| [PRD-008](04_PRD/PRD_008_Execution_Adapter.md)       | ORION/NEXUS adapters   |
| [BC_INTEGRATION_MATRIX.md](BC_INTEGRATION_MATRIX.md) | Integrações detalhadas |
| [ADR-0014](../adr/0014-ai-gateway-isolation.md)      | AI Gateway             |

---

## Histórico do Documento

| Versão | Data       | Alterações                                                          |
| ------ | ---------- | ------------------------------------------------------------------- |
| 1.0    | 2026-07-23 | Catálogo enterprise completo — 11 engines — Enterprise Architecture |
