# Capability Map — PE AI Studio

## Metadados do Documento

| Campo                         | Valor                                                    |
| ----------------------------- | -------------------------------------------------------- |
| **Versão**                    | 1.0                                                      |
| **Status**                    | Ativo                                                    |
| **Tipo**                      | Mapa de capacidades de negócio (Business Capability Map) |
| **Arquitetura de referência** | v1.0                                                     |
| **Owner**                     | Enterprise Architecture                                  |
| **Última revisão**            | 2026-07-23                                               |
| **Audiência**                 | C-level, product, arquitectura, engenharia, investidores |

**Referências:** [Product Vision](PRODUCT_VISION.md) · [Domain Model](DOMAIN_MODEL.md) · [Roadmap 2.0](ROADMAP_2_0.md) · [Constitution](00_Constitution.md) · [Software Architecture Bible](Software_Architecture_Bible.md)

**Escopo:** Capacidades de **negócio** — não componentes técnicos, frameworks ou módulos de código.

---

## 1. Propósito

Este documento define o **Capability Map completo** da plataforma PE AI Studio: o que o negócio **faz** (capacidades), quem no domínio **realiza** (bounded contexts e agregados), como **comunica** (eventos), e **quando** entrega valor (roadmap).

---

## 2. Legenda

### Criticidade

| Nível       | Significado                                          |
| ----------- | ---------------------------------------------------- |
| **Crítica** | Sem esta capacidade, a proposta de valor colapsa     |
| **Alta**    | Diferenciação ou operação piloto inviável sem ela    |
| **Média**   | Valor incremental; workarounds temporários possíveis |
| **Baixa**   | Nice-to-have; fase madura                            |

### Prioridade (implementação)

| Nível  | Significado                              |
| ------ | ---------------------------------------- |
| **P0** | Já entregue ou bloqueante imediato       |
| **P1** | Próximo horizonte de release (v1.2–v1.3) |
| **P2** | Horizonte médio (v1.4–v1.5)              |
| **P3** | Produção / maturidade (v2.0+)            |

### Estado de maturidade

| Símbolo | Significado                    |
| ------- | ------------------------------ |
| ✅      | Operacional (release entregue) |
| 🟡      | Parcialmente disponível        |
| ⬜      | Planificado — não implementado |

---

## 3. Visão geral — três níveis

```
PE AI Studio
├── NÍVEL 1 — CORE CAPABILITIES (6)
│   ├── C1  Inteligência de Projeto
│   ├── C2  Gestão de Conhecimento Arquitetónico
│   ├── C3  Intenção, Raciocínio e Linguagem de Design
│   ├── C4  Avaliação e Qualidade de Design
│   ├── C5  Execução Espacial e Entrega Visual
│   └── C6  Inteligência e Aprendizagem do Escritório
│
├── NÍVEL 2 — BUSINESS CAPABILITIES (18)
│   ├── C1.1 … C1.4   (sob C1)
│   ├── C2.1 … C2.3   (sob C2)
│   ├── C3.1 … C3.3   (sob C3)
│   ├── C4.1 … C4.2   (sob C4)
│   ├── C5.1 … C5.3   (sob C5)
│   └── C6.1 … C6.3   (sob C6)
│
└── NÍVEL 3 — SUPPORTING CAPABILITIES (6)
    ├── S1  Identidade, Acesso e Segurança
    ├── S2  Rastreabilidade, Autoria e Conformidade
    ├── S3  Orquestração de Workflow e Pipeline
    ├── S4  Integração e Mensageria entre Capacidades
    ├── S5  Persistência e Continuidade de Dados
    └── S6  Observabilidade e Operações de Plataforma
```

---

# NÍVEL 1 — CORE CAPABILITIES

Capacidades estratégicas que definem **porque** a plataforma existe. Cada uma agrupa capacidades de negócio (Nível 2) e depende de capacidades de suporte (Nível 3).

---

## C1 — Inteligência de Projeto

| Atributo               | Valor                                                                                                                                                                                                                             |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Manter a **fonte única de verdade** por projecto arquitectónico — identidade, cliente, documentos, decisões, restrições, tarefas, reuniões e estado de workflow                                                                   |
| **Bounded contexts**   | `atlas/project_brain` (primário); referencia `platform/human_actors`, `platform/workflow`, `atlas/knowledge_model`, `atlas/intent_engine`, `platform/knowledge_repository`, `platform/genome/*`, `atlas/design_language`, `nexus` |
| **Agregados**          | **`ProjectBrain`** (canónico); referências a agregados externos via VOs                                                                                                                                                           |
| **Eventos publicados** | `ProjectBrainCreated`, `DocumentRegistered`, `DecisionRecorded`, `ConstraintAdded`, `TaskCreated`, `MeetingRecorded`, `WorkflowAdvanced`, `GeometryReferenceRegistered`, `ProjectStageBlocked`, `ProjectCompleted`*               |
| **Eventos consumidos** | `KnowledgeItemAdded`, `IntentDeclared`, `DesignLanguageApplied`, `CritiquePublished`, `GenomePrincipleLearned` (via actualização de refs)                                                                                         |
| **Criticidade**        | **Crítica**                                                                                                                                                                                                                       |
| **Prioridade**         | **P0** (núcleo entregue v1.0–v1.1)                                                                                                                                                                                                |
| **Dependências**       | S5 Persistência; S2 Autoria; S3 Workflow                                                                                                                                                                                          |
| **Roadmap**            | v1.0.0 foundation ✅ · v1.1.0 persistence ✅ · facetas ref v1.4+ · `ProjectCompleted` v1.2+                                                                                                                                       |

_\* Eventos planeados em itálico conceptual no mapa — ver Domain Model._

**Capacidades filhas:** C1.1, C1.2, C1.3, C1.4

---

## C2 — Gestão de Conhecimento Arquitetónico

| Atributo               | Valor                                                                                                                                       |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Transformar documentação de projecto (briefings, manuais, brandbooks) em **conhecimento estruturado**, consultável e rastreável até à fonte |
| **Bounded contexts**   | `atlas/knowledge_model` (primário); `atlas/project_brain` (consumidor); `ai_gateway` (fronteira técnica — não BC de negócio)                |
| **Agregados**          | **`KnowledgeScope`** (VO/agregado scope); entidades **`KnowledgeItem`**; VO **`KnowledgeRelation`**                                         |
| **Eventos publicados** | `KnowledgeItemAdded`, `KnowledgeRelationAdded`, `DocumentIngested`*                                                                         |
| **Eventos consumidos** | `DocumentRegistered`                                                                                                                        |
| **Criticidade**        | **Crítica** (Constitution: knowledge before geometry)                                                                                       |
| **Prioridade**         | **P2** (v1.4 AI Orchestration)                                                                                                              |
| **Dependências**       | C1.1 Registo documental; S4 Mensageria; S2 Confiança em extracções IA                                                                       |
| **Roadmap**            | v1.4 ingestão + enrichment · pós-v2.0 graph/vector em escala                                                                                |

---

## C3 — Intenção, Raciocínio e Linguagem de Design

| Atributo               | Valor                                                                                                                       |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Traduzir objectivos humanos em **metas arquitectónicas** e **linguagem de design** aplicável, antes de decisões geométricas |
| **Bounded contexts**   | `atlas/intent_engine`, `atlas/design_language`, `atlas/reasoning`                                                           |
| **Agregados**          | **`Intent`**, **`ArchitecturalGoal`**; **`DesignLanguageProfile`**, VO **`LanguageInterpretation`**                         |
| **Eventos publicados** | `IntentDeclared`, `ArchitecturalGoalDerived`, `DesignLanguageApplied`                                                       |
| **Eventos consumidos** | `ProjectBrainCreated`, `KnowledgeItemAdded`, `DecisionRecorded`                                                             |
| **Criticidade**        | **Alta**                                                                                                                    |
| **Prioridade**         | **P2** (pós-autenticação v1.3)                                                                                              |
| **Dependências**       | C2 Conhecimento; C1 Inteligência de projecto; S2 Autoria humana                                                             |
| **Roadmap**            | v1.4+ orquestração IA · v2.0 reasoning planning maduro                                                                      |

---

## C4 — Avaliação e Qualidade de Design

| Atributo               | Valor                                                                                                                       |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Avaliar propostas de design contra restrições, linguagem e princípios — de forma **consultiva**, preservando decisão humana |
| **Bounded contexts**   | `design_critic` (primário); consome contexto de `atlas/project_brain`                                                       |
| **Agregados**          | **`Critique`**; entidade **`EvaluationFinding`**                                                                            |
| **Eventos publicados** | `CritiquePublished`                                                                                                         |
| **Eventos consumidos** | `ConstraintAdded`, `DesignLanguageApplied`, `WorkflowAdvanced`                                                              |
| **Criticidade**        | **Alta** (diferenciação ATLAS pipeline)                                                                                     |
| **Prioridade**         | **P2–P3**                                                                                                                   |
| **Dependências**       | C1.3 Restrições; C3 Linguagem de design; S4 Mensageria                                                                      |
| **Roadmap**            | pós-v1.4 · piloto v1.5+                                                                                                     |

---

## C5 — Execução Espacial e Entrega Visual

| Atributo               | Valor                                                                                                                                             |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Executar estratégias paramétricas, produzir geometria via engines externas e entregar visualizações — **subordinado** ao conhecimento do projecto |
| **Bounded contexts**   | `orion`, `nexus`, `lumen`; referência em `atlas/project_brain`                                                                                    |
| **Agregados**          | **`ParametricDefinition`**, **`OptimizationRun`**; VO **`GeometryReference`**; **`RenderJob`**, **`PresentationPackage`**                         |
| **Eventos publicados** | `ParametricExecutionCompleted`, `GeometryReferenceRegistered`, `VisualizationCompleted`, `PresentationGenerated`                                  |
| **Eventos consumidos** | `WorkflowAdvanced`, `ArchitecturalGoalDerived`, `DecisionRecorded`                                                                                |
| **Criticidade**        | **Alta** (Constitution: engines subordinados)                                                                                                     |
| **Prioridade**         | **P3** (v2.0 execution path)                                                                                                                      |
| **Dependências**       | C1 Pipeline workflow; C3 Metas; S3 Gates de workflow                                                                                              |
| **Roadmap**            | v2.0 adapters Rhino/GH · LUMEN pós-NEXUS                                                                                                          |

---

## C6 — Inteligência e Aprendizagem do Escritório

| Atributo               | Valor                                                                                                                   |
| ---------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Capturar **memória firma**, DNA de design (Genome) e aprendizagem cross-project — compounding knowledge                 |
| **Bounded contexts**   | `platform/studio_brain`, `platform/knowledge_repository`, `platform/genome/*` (×7)                                      |
| **Agregados**          | **`StudioBrain`**; **`RepositoryEntry`**, **`LessonLearned`**, **`FailureRecord`**; **`GenomePrinciple`** (×7 domínios) |
| **Eventos publicados** | `StudioBrainCreated`, `GenomePrincipleLearned`, `ProjectCompletedInStudio`*                                             |
| **Eventos consumidos** | `ProjectCompleted`, `DecisionRecorded`, `CritiquePublished`                                                             |
| **Criticidade**        | **Alta** (moat de longo prazo)                                                                                          |
| **Prioridade**         | **P3**                                                                                                                  |
| **Dependências**       | C1 ciclo de vida projecto; C4 críticas; S5 persistência firma                                                           |
| **Roadmap**            | v2.0 Studio Brain piloto · Genome pós-v2.0                                                                              |

---

# NÍVEL 2 — BUSINESS CAPABILITIES

Capacidades de negócio operacionais — o que utilizadores e processos **executam** no dia-a-dia.

---

## C1 — Inteligência de Projeto (filhas)

### C1.1 — Registo e Ciclo de Vida de Projeto

| Campo                  | Detalhe                                                                                     |
| ---------------------- | ------------------------------------------------------------------------------------------- |
| **Objetivo**           | Criar, activar, arquivar e completar projectos com identidade, cliente e contexto de evento |
| **Bounded contexts**   | `atlas/project_brain`                                                                       |
| **Agregados**          | `ProjectBrain`                                                                              |
| **Eventos publicados** | `ProjectBrainCreated`, `ProjectArchived`_, `ProjectCompleted`_                              |
| **Eventos consumidos** | —                                                                                           |
| **Criticidade**        | Crítica                                                                                     |
| **Prioridade**         | P0 ✅                                                                                       |
| **Dependências**       | S5                                                                                          |
| **Roadmap**            | v1.0 ✅ · archive/complete v1.2                                                             |

### C1.2 — Registo Documental

| Campo                  | Detalhe                                                                      |
| ---------------------- | ---------------------------------------------------------------------------- |
| **Objetivo**           | Registar metadados de documentos de projecto e acompanhar estado de ingestão |
| **Bounded contexts**   | `atlas/project_brain`                                                        |
| **Agregados**          | `ProjectBrain` → entidade `Document`                                         |
| **Eventos publicados** | `DocumentRegistered`                                                         |
| **Eventos consumidos** | `DocumentIngested`* (actualização status)                                    |
| **Criticidade**        | Crítica                                                                      |
| **Prioridade**         | P0 ✅ metadata · P2 conteúdo/IA                                              |
| **Dependências**       | C1.1                                                                         |
| **Roadmap**            | v1.0 ✅ · ingestão v1.4                                                      |

### C1.3 — Governo de Decisões e Restrições

| Campo                  | Detalhe                                                                                             |
| ---------------------- | --------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Registar decisões humanas imutáveis e restrições vinculantes derivadas de documentos e deliberações |
| **Bounded contexts**   | `atlas/project_brain`; `platform/human_actors`                                                      |
| **Agregados**          | `ProjectBrain` → `Decision`, `Constraint`                                                           |
| **Eventos publicados** | `DecisionRecorded`, `ConstraintAdded`                                                               |
| **Eventos consumidos** | —                                                                                                   |
| **Criticidade**        | Crítica                                                                                             |
| **Prioridade**         | P0 ✅                                                                                               |
| **Dependências**       | S2 Autoria                                                                                          |
| **Roadmap**            | v1.0 ✅                                                                                             |

### C1.4 — Coordenação de Tarefas e Reuniões

| Campo                  | Detalhe                                                                     |
| ---------------------- | --------------------------------------------------------------------------- |
| **Objetivo**           | Derivar acções e registar reuniões com participantes, sumários e follow-ups |
| **Bounded contexts**   | `atlas/project_brain`                                                       |
| **Agregados**          | `ProjectBrain` → `Task`, `Meeting`                                          |
| **Eventos publicados** | `TaskCreated`, `MeetingRecorded`                                            |
| **Eventos consumidos** | `DecisionRecorded` (origem de tarefas)                                      |
| **Criticidade**        | Alta                                                                        |
| **Prioridade**         | P0 ✅                                                                       |
| **Dependências**       | C1.3                                                                        |
| **Roadmap**            | v1.0 ✅ · REST exposure parcial v2.0                                        |

---

## C2 — Gestão de Conhecimento (filhas)

### C2.1 — Ingestão e Indexação de Conhecimento

| Campo                  | Detalhe                                                                           |
| ---------------------- | --------------------------------------------------------------------------------- |
| **Objetivo**           | Extrair unidades de conhecimento de documentos com confiança e referência à fonte |
| **Bounded contexts**   | `atlas/knowledge_model`, `atlas/project_brain`                                    |
| **Agregados**          | `KnowledgeItem`, `KnowledgeScope`                                                 |
| **Eventos publicados** | `KnowledgeItemAdded`, `DocumentIngested`*                                         |
| **Eventos consumidos** | `DocumentRegistered`                                                              |
| **Criticidade**        | Crítica                                                                           |
| **Prioridade**         | P2                                                                                |
| **Dependências**       | C1.2, S4, AI orchestration                                                        |
| **Roadmap**            | v1.4                                                                              |

### C2.2 — Relacionamento e Consulta de Conhecimento

| Campo                  | Detalhe                                                                              |
| ---------------------- | ------------------------------------------------------------------------------------ |
| **Objetivo**           | Modelar relações entre factos e permitir queries estruturais/semânticas por projecto |
| **Bounded contexts**   | `atlas/knowledge_model`                                                              |
| **Agregados**          | `KnowledgeItem`, VO `KnowledgeRelation`, `KnowledgeScope`                            |
| **Eventos publicados** | `KnowledgeRelationAdded`                                                             |
| **Eventos consumidos** | `KnowledgeItemAdded`                                                                 |
| **Criticidade**        | Alta                                                                                 |
| **Prioridade**         | P2                                                                                   |
| **Dependências**       | C2.1                                                                                 |
| **Roadmap**            | v1.4 · escala v2.0+                                                                  |

### C2.3 — Revisão Humana de Conhecimento Incerto

| Campo                  | Detalhe                                                                             |
| ---------------------- | ----------------------------------------------------------------------------------- |
| **Objetivo**           | Impedir promoção a canónico de conhecimento de baixa confiança sem aprovação humana |
| **Bounded contexts**   | `atlas/knowledge_model`, `atlas/project_brain`                                      |
| **Agregados**          | `Document` (status `REQUIRES_REVIEW`), `KnowledgeItem`                              |
| **Eventos publicados** | —                                                                                   |
| **Eventos consumidos** | extracções IA (via application)                                                     |
| **Criticidade**        | Alta                                                                                |
| **Prioridade**         | P2                                                                                  |
| **Dependências**       | C2.1, S2                                                                            |
| **Roadmap**            | v1.4                                                                                |

---

## C3 — Intenção e Design (filhas)

### C3.1 — Declaração e Decomposição de Intenção

| Campo                  | Detalhe                                                                        |
| ---------------------- | ------------------------------------------------------------------------------ |
| **Objetivo**           | Capturar objectivos do cliente e decompor em metas arquitectónicas mensuráveis |
| **Bounded contexts**   | `atlas/intent_engine`, `atlas/project_brain`                                   |
| **Agregados**          | `Intent`, `ArchitecturalGoal`                                                  |
| **Eventos publicados** | `IntentDeclared`, `ArchitecturalGoalDerived`                                   |
| **Eventos consumidos** | `ProjectBrainCreated`, `KnowledgeItemAdded`                                    |
| **Criticidade**        | Alta                                                                           |
| **Prioridade**         | P2                                                                             |
| **Dependências**       | C2, C1                                                                         |
| **Roadmap**            | v1.4+                                                                          |

### C3.2 — Aplicação de Linguagem de Design

| Campo                  | Detalhe                                                                                |
| ---------------------- | -------------------------------------------------------------------------------------- |
| **Objetivo**           | Aplicar perfil de linguagem de design ao projecto e emitir interpretações por dimensão |
| **Bounded contexts**   | `atlas/design_language`, `atlas/project_brain`                                         |
| **Agregados**          | `DesignLanguageProfile`, `LanguageInterpretation`                                      |
| **Eventos publicados** | `DesignLanguageApplied`                                                                |
| **Eventos consumidos** | `IntentDeclared`, `ArchitecturalGoalDerived`                                           |
| **Criticidade**        | Média–Alta                                                                             |
| **Prioridade**         | P2                                                                                     |
| **Dependências**       | C3.1                                                                                   |
| **Roadmap**            | v1.4+                                                                                  |

### C3.3 — Raciocínio e Planeamento Arquitetónico

| Campo                  | Detalhe                                                                       |
| ---------------------- | ----------------------------------------------------------------------------- |
| **Objetivo**           | Sintetizar conhecimento, metas e restrições em planos de acção arquitectónica |
| **Bounded contexts**   | `atlas/reasoning`, `atlas/project_brain`                                      |
| **Agregados**          | (TBD — consume via ports)                                                     |
| **Eventos publicados** | (TBD)                                                                         |
| **Eventos consumidos** | `ConstraintAdded`, `ArchitecturalGoalDerived`, `KnowledgeRelationAdded`       |
| **Criticidade**        | Média                                                                         |
| **Prioridade**         | P3                                                                            |
| **Dependências**       | C3.1, C3.2, C1.3                                                              |
| **Roadmap**            | v2.0+                                                                         |

---

## C4 — Avaliação de Design (filhas)

### C4.1 — Crítica Formal de Propostas

| Campo                  | Detalhe                                                                      |
| ---------------------- | ---------------------------------------------------------------------------- |
| **Objetivo**           | Produzir críticas estruturadas contra restrições e linguagem — advisory only |
| **Bounded contexts**   | `design_critic`                                                              |
| **Agregados**          | `Critique`, `EvaluationFinding`                                              |
| **Eventos publicados** | `CritiquePublished`                                                          |
| **Eventos consumidos** | `ConstraintAdded`, `DesignLanguageApplied`                                   |
| **Criticidade**        | Alta                                                                         |
| **Prioridade**         | P2–P3                                                                        |
| **Dependências**       | C1.3, C3.2, S4                                                               |
| **Roadmap**            | pós-v1.4                                                                     |

### C4.2 — Histórico e Evolução de Críticas

| Campo                  | Detalhe                                                                     |
| ---------------------- | --------------------------------------------------------------------------- |
| **Objetivo**           | Consultar críticas anteriores por projecto/fase para aprendizagem iterativa |
| **Bounded contexts**   | `design_critic`, `atlas/project_brain` (ref)                                |
| **Agregados**          | `Critique`                                                                  |
| **Eventos publicados** | —                                                                           |
| **Eventos consumidos** | `CritiquePublished`                                                         |
| **Criticidade**        | Média                                                                       |
| **Prioridade**         | P3                                                                          |
| **Dependências**       | C4.1                                                                        |
| **Roadmap**            | v2.0+                                                                       |

---

## C5 — Execução e Entrega (filhas)

### C5.1 — Estratégia Paramétrica e Optimização

| Campo                  | Detalhe                                                                         |
| ---------------------- | ------------------------------------------------------------------------------- |
| **Objetivo**           | Executar definições paramétricas e runs de optimização (Grasshopper/algoritmos) |
| **Bounded contexts**   | `orion`                                                                         |
| **Agregados**          | `ParametricDefinition`, `OptimizationRun`                                       |
| **Eventos publicados** | `ParametricExecutionCompleted`                                                  |
| **Eventos consumidos** | `ArchitecturalGoalDerived`, `WorkflowAdvanced`                                  |
| **Criticidade**        | Alta                                                                            |
| **Prioridade**         | P3                                                                              |
| **Dependências**       | C3, S3 (gate PLANNING→EXECUTION)                                                |
| **Roadmap**            | v2.0                                                                            |

### C5.2 — Execução Geométrica Multi-Engine

| Campo                  | Detalhe                                                                                  |
| ---------------------- | ---------------------------------------------------------------------------------------- |
| **Objetivo**           | Materializar geometria via adapters (Rhino, Revit, …) e registar referências no projecto |
| **Bounded contexts**   | `nexus`, `atlas/project_brain`                                                           |
| **Agregados**          | VO `GeometryReference`; execução via ports                                               |
| **Eventos publicados** | `GeometryReferenceRegistered`                                                            |
| **Eventos consumidos** | `ParametricExecutionCompleted`, `WorkflowAdvanced`                                       |
| **Criticidade**        | Alta                                                                                     |
| **Prioridade**         | P3                                                                                       |
| **Dependências**       | C5.1, C1 (refs only)                                                                     |
| **Roadmap**            | v2.0                                                                                     |

### C5.3 — Visualização e Apresentação

| Campo                  | Detalhe                                                      |
| ---------------------- | ------------------------------------------------------------ |
| **Objetivo**           | Produzir renders e pacotes de apresentação para stakeholders |
| **Bounded contexts**   | `lumen`                                                      |
| **Agregados**          | `RenderJob`, `PresentationPackage`                           |
| **Eventos publicados** | `VisualizationCompleted`, `PresentationGenerated`            |
| **Eventos consumidos** | `GeometryReferenceRegistered`, `WorkflowAdvanced`            |
| **Criticidade**        | Média                                                        |
| **Prioridade**         | P3                                                           |
| **Dependências**       | C5.2, S3 (gate EXECUTION→PRESENTATION)                       |
| **Roadmap**            | v2.0                                                         |

---

## C6 — Inteligência de Escritório (filhas)

### C6.1 — Gestão de Identidade e Portfólio de Escritório

| Campo                  | Detalhe                                                                      |
| ---------------------- | ---------------------------------------------------------------------------- |
| **Objetivo**           | Representar o escritório, projectos activos/arquivo e políticas office-level |
| **Bounded contexts**   | `platform/studio_brain`                                                      |
| **Agregados**          | `StudioBrain`                                                                |
| **Eventos publicados** | `StudioBrainCreated`, `ProjectLinkedToStudio`*                               |
| **Eventos consumidos** | `ProjectBrainCreated`, `ProjectCompleted`                                    |
| **Criticidade**        | Alta                                                                         |
| **Prioridade**         | P3                                                                           |
| **Dependências**       | C1.1                                                                         |
| **Roadmap**            | v2.0                                                                         |

### C6.2 — Memória Organizacional (Knowledge Repository)

| Campo                  | Detalhe                                                                                         |
| ---------------------- | ----------------------------------------------------------------------------------------------- |
| **Objetivo**           | Persistir lições, falhas, melhores práticas e catálogos firma (materiais, fornecedores, marcas) |
| **Bounded contexts**   | `platform/knowledge_repository`, `platform/knowledge_repository/office_memory`                  |
| **Agregados**          | `RepositoryEntry`, `LessonLearned`, `FailureRecord`                                             |
| **Eventos publicados** | (versioning events TBD)                                                                         |
| **Eventos consumidos** | `ProjectCompleted`, `DecisionRecorded`                                                          |
| **Criticidade**        | Alta                                                                                            |
| **Prioridade**         | P3                                                                                              |
| **Dependências**       | C6.1, C1                                                                                        |
| **Roadmap**            | v2.0+                                                                                           |

### C6.3 — Genome — DNA de Design do Escritório

| Campo                  | Detalhe                                                                                               |
| ---------------------- | ----------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Codificar princípios de design em 7 domínios (spatial, material, lighting, …) com aprendizagem humana |
| **Bounded contexts**   | `platform/genome/*` (×7)                                                                              |
| **Agregados**          | `GenomePrinciple` (por domínio)                                                                       |
| **Eventos publicados** | `GenomePrincipleLearned`                                                                              |
| **Eventos consumidos** | `ProjectCompleted`, `CritiquePublished`                                                               |
| **Criticidade**        | Média–Alta                                                                                            |
| **Prioridade**         | P3                                                                                                    |
| **Dependências**       | C6.1, C4, C6.2                                                                                        |
| **Roadmap**            | pós-v2.0                                                                                              |

---

# NÍVEL 3 — SUPPORTING CAPABILITIES

Capacidades **transversais** que habilitam as core/business capabilities — não são valor directo ao utilizador final, mas são condição necessária.

---

## S1 — Identidade, Acesso e Segurança

| Campo                  | Detalhe                                                             |
| ---------------------- | ------------------------------------------------------------------- |
| **Objetivo**           | Verificar identidade do caller e autorizar acesso a APIs e recursos |
| **Bounded contexts**   | Presentation/API (middleware); opcional `platform/human_actors`     |
| **Agregados**          | — (cross-cutting); `HumanActor` para roster                         |
| **Eventos publicados** | (audit events TBD)                                                  |
| **Eventos consumidos** | —                                                                   |
| **Criticidade**        | Alta (piloto multi-user)                                            |
| **Prioridade**         | P1 (v1.3.0)                                                         |
| **Dependências**       | S5                                                                  |
| **Roadmap**            | v1.3 Authentication                                                 |

**Habilita:** todas as capabilities expostas via API.

---

## S2 — Rastreabilidade, Autoria e Conformidade

| Campo                  | Detalhe                                                                              |
| ---------------------- | ------------------------------------------------------------------------------------ |
| **Objetivo**           | Garantir autoria humana, decisões imutáveis e trilha auditável (Constitution §3, §5) |
| **Bounded contexts**   | `atlas/project_brain` (`AuthorshipGuard`); `platform/human_actors`                   |
| **Agregados**          | `Decision` (immutable); VO `AuthorshipAttribution`                                   |
| **Eventos publicados** | `DecisionRecorded`                                                                   |
| **Eventos consumidos** | —                                                                                    |
| **Criticidade**        | **Crítica**                                                                          |
| **Prioridade**         | P0 ✅                                                                                |
| **Dependências**       | —                                                                                    |
| **Roadmap**            | v1.0 ✅ · audit trail messaging v1.2                                                 |

**Habilita:** C1.3, C2.3, C3, C5 (accountability).

---

## S3 — Orquestração de Workflow e Pipeline

| Campo                  | Detalhe                                                                   |
| ---------------------- | ------------------------------------------------------------------------- |
| **Objetivo**           | Enforce pipeline KNOWLEDGE → … → PRESENTATION com gates e pré-requisitos  |
| **Bounded contexts**   | `platform/workflow`; parcialmente `atlas/project_brain` (`WorkflowState`) |
| **Agregados**          | VO `WorkflowState`, `WorkflowStage` (hoje no PB)                          |
| **Eventos publicados** | `WorkflowAdvanced`, `ProjectStageBlocked`, `ProjectCompleted`*            |
| **Eventos consumidos** | `DocumentRegistered`, `DecisionRecorded`, `GeometryReferenceRegistered`   |
| **Criticidade**        | Crítica                                                                   |
| **Prioridade**         | P0 🟡 (inline no agregado)                                                |
| **Dependências**       | C1                                                                        |
| **Roadmap**            | extract `WorkflowGatekeeper` v1.2+ · platform/workflow v2.0               |

**Habilita:** C5, C4, Constitution pipeline.

---

## S4 — Integração e Mensageria entre Capacidades

| Campo                  | Detalhe                                                             |
| ---------------------- | ------------------------------------------------------------------- |
| **Objetivo**           | Desacoplar capacidades via publicação/consumo de eventos de domínio |
| **Bounded contexts**   | Infrastructure event bus (todos os BCs publicam/consomem)           |
| **Agregados**          | —                                                                   |
| **Eventos publicados** | (infra — transporta todos os domain events)                         |
| **Eventos consumidos** | (infra)                                                             |
| **Criticidade**        | Alta                                                                |
| **Prioridade**         | P1 (v1.2.0)                                                         |
| **Dependências**       | S5                                                                  |
| **Roadmap**            | v1.2 Messaging · broker v2.0                                        |

**Habilita:** C2–C6 integração; ADR-0013.

---

## S5 — Persistência e Continuidade de Dados

| Campo                  | Detalhe                                                                   |
| ---------------------- | ------------------------------------------------------------------------- |
| **Objetivo**           | Garantir que estado de negócio sobrevive a restart e escala para produção |
| **Bounded contexts**   | Infrastructure repositories (por BC); `atlas/project_brain` primeiro      |
| **Agregados**          | Todos — via repository ports                                              |
| **Eventos publicados** | —                                                                         |
| **Eventos consumidos** | —                                                                         |
| **Criticidade**        | **Crítica**                                                               |
| **Prioridade**         | P0 ✅ (Project Brain)                                                     |
| **Dependências**       | —                                                                         |
| **Roadmap**            | v1.1 ✅ PB · outros BCs conforme maturidade                               |

**Habilita:** todas as capabilities stateful.

---

## S6 — Observabilidade e Operações de Plataforma

| Campo                  | Detalhe                                                     |
| ---------------------- | ----------------------------------------------------------- |
| **Objetivo**           | Logging estruturado, métricas, tracing e operação em escala |
| **Bounded contexts**   | `shared/infrastructure/logging`; OpenTelemetry (futuro)     |
| **Agregados**          | —                                                           |
| **Eventos publicados** | —                                                           |
| **Eventos consumidos** | todos (instrumentação)                                      |
| **Criticidade**        | Média (crítica em produção)                                 |
| **Prioridade**         | P2 (v1.5)                                                   |
| **Dependências**       | S4, cargas reais IA/auth                                    |
| **Roadmap**            | v1.5 Observability · blocking gates v2.0                    |

**Habilita:** operação produção v2.0.

---

## 4. Mapa hierárquico completo

```mermaid
flowchart TB
    subgraph L1 [Nível 1 — Core Capabilities]
        C1[C1 Inteligência de Projeto]
        C2[C2 Gestão de Conhecimento]
        C3[C3 Intenção e Design]
        C4[C4 Avaliação de Design]
        C5[C5 Execução e Entrega]
        C6[C6 Inteligência Escritório]
    end

    subgraph L2_C1 [C1 Business]
        C11[C1.1 Ciclo de Vida]
        C12[C1.2 Documentos]
        C13[C1.3 Decisões e Restrições]
        C14[C1.4 Tarefas e Reuniões]
    end

    subgraph L2_C2 [C2 Business]
        C21[C2.1 Ingestão]
        C22[C2.2 Relações e Consulta]
        C23[C2.3 Revisão Humana]
    end

    subgraph L2_C3 [C3 Business]
        C31[C3.1 Intenção]
        C32[C3.2 Linguagem Design]
        C33[C3.3 Raciocínio]
    end

    subgraph L2_C4 [C4 Business]
        C41[C4.1 Crítica Formal]
        C42[C4.2 Histórico Críticas]
    end

    subgraph L2_C5 [C5 Business]
        C51[C5.1 Paramétrico]
        C52[C5.2 Geometria]
        C53[C5.3 Visualização]
    end

    subgraph L2_C6 [C6 Business]
        C61[C6.1 Studio Identity]
        C62[C6.2 Knowledge Repository]
        C63[C6.3 Genome]
    end

    subgraph L3 [Nível 3 — Supporting]
        S1[S1 Identidade e Acesso]
        S2[S2 Autoria e Conformidade]
        S3[S3 Workflow Pipeline]
        S4[S4 Mensageria]
        S5[S5 Persistência]
        S6[S6 Observabilidade]
    end

    C1 --> C11 & C12 & C13 & C14
    C2 --> C21 & C22 & C23
    C3 --> C31 & C32 & C33
    C4 --> C41 & C42
    C5 --> C51 & C52 & C53
    C6 --> C61 & C62 & C63

    S5 -.-> C1 & C2 & C6
    S2 -.-> C13 & C23
    S3 -.-> C1 & C5
    S4 -.-> C2 & C3 & C4 & C6
    S1 -.-> L1
    S6 -.-> L1
```

---

## 5. Árvore textual completa

```
PE AI Studio — Capability Map v1.0
│
├─ [L1] C1 — Inteligência de Projeto                    [Crítica | P0 | ✅ parcial]
│   ├─ [L2] C1.1 Registo e Ciclo de Vida de Projeto     [Crítica | P0 | ✅]
│   ├─ [L2] C1.2 Registo Documental                     [Crítica | P0 | ✅ meta]
│   ├─ [L2] C1.3 Governo de Decisões e Restrições      [Crítica | P0 | ✅]
│   └─ [L2] C1.4 Coordenação de Tarefas e Reuniões      [Alta   | P0 | ✅]
│
├─ [L1] C2 — Gestão de Conhecimento Arquitetónico       [Crítica | P2 | ⬜]
│   ├─ [L2] C2.1 Ingestão e Indexação                   [Crítica | P2 | ⬜]
│   ├─ [L2] C2.2 Relacionamento e Consulta              [Alta   | P2 | ⬜]
│   └─ [L2] C2.3 Revisão Humana                         [Alta   | P2 | ⬜]
│
├─ [L1] C3 — Intenção, Raciocínio e Linguagem de Design [Alta   | P2 | ⬜]
│   ├─ [L2] C3.1 Declaração e Decomposição de Intenção  [Alta   | P2 | ⬜]
│   ├─ [L2] C3.2 Aplicação de Linguagem de Design       [Média  | P2 | ⬜]
│   └─ [L2] C3.3 Raciocínio e Planeamento               [Média  | P3 | ⬜]
│
├─ [L1] C4 — Avaliação e Qualidade de Design             [Alta   | P2 | ⬜]
│   ├─ [L2] C4.1 Crítica Formal de Propostas            [Alta   | P2 | ⬜]
│   └─ [L2] C4.2 Histórico de Críticas                  [Média  | P3 | ⬜]
│
├─ [L1] C5 — Execução Espacial e Entrega Visual         [Alta   | P3 | ⬜]
│   ├─ [L2] C5.1 Estratégia Paramétrica                 [Alta   | P3 | ⬜]
│   ├─ [L2] C5.2 Execução Geométrica Multi-Engine       [Alta   | P3 | ⬜]
│   └─ [L2] C5.3 Visualização e Apresentação            [Média  | P3 | ⬜]
│
├─ [L1] C6 — Inteligência e Aprendizagem do Escritório  [Alta   | P3 | ⬜]
│   ├─ [L2] C6.1 Identidade e Portfólio Escritório    [Alta   | P3 | ⬜]
│   ├─ [L2] C6.2 Memória Organizacional                 [Alta   | P3 | ⬜]
│   └─ [L2] C6.3 Genome — DNA de Design                 [Média  | P3 | ⬜]
│
└─ [L3] Supporting Capabilities (transversais)
    ├─ S1 Identidade, Acesso e Segurança                [Alta   | P1 | ⬜]
    ├─ S2 Rastreabilidade, Autoria e Conformidade       [Crítica | P0 | ✅]
    ├─ S3 Orquestração de Workflow e Pipeline           [Crítica | P0 | 🟡]
    ├─ S4 Integração e Mensageria                       [Alta   | P1 | ⬜]
    ├─ S5 Persistência e Continuidade                   [Crítica | P0 | ✅ PB]
    └─ S6 Observabilidade e Operações                   [Média  | P2 | ⬜]
```

---

## 6. Matriz capability × roadmap

| Capability              | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v2.0 |
| ----------------------- | ---- | ---- | ---- | ---- | ---- | ---- | ---- |
| C1 Inteligência Projeto | ✅   | ✅   | 🟡   | 🟡   | 🟡   | 🟡   | ✅   |
| C2 Conhecimento         | —    | —    | —    | —    | ✅   | 🟡   | ✅   |
| C3 Intenção/Design      | —    | —    | —    | —    | 🟡   | 🟡   | ✅   |
| C4 Avaliação            | —    | —    | —    | —    | 🟡   | 🟡   | ✅   |
| C5 Execução             | —    | —    | —    | —    | —    | —    | ✅   |
| C6 Escritório           | —    | —    | —    | —    | —    | —    | 🟡   |
| S1 Auth                 | —    | —    | —    | ✅   | ✅   | ✅   | ✅   |
| S2 Autoria              | ✅   | ✅   | ✅   | ✅   | ✅   | ✅   | ✅   |
| S3 Workflow             | 🟡   | 🟡   | 🟡   | 🟡   | 🟡   | 🟡   | ✅   |
| S4 Messaging            | —    | —    | ✅   | ✅   | ✅   | ✅   | ✅   |
| S5 Persistência         | 🟡   | ✅   | ✅   | ✅   | ✅   | ✅   | ✅   |
| S6 Observabilidade      | —    | —    | —    | —    | —    | ✅   | ✅   |

---

## 7. Matriz de dependências entre capabilities

| Capability  | Depende de      |
| ----------- | --------------- |
| C2.*        | C1.2, S4, S2    |
| C3.*        | C2._, C1._, S2  |
| C4.*        | C1.3, C3.2, S4  |
| C5.*        | C3.*, C1, S3    |
| C6.*        | C1, C4, S5      |
| S4          | S5              |
| S1          | S5              |
| Todas L1/L2 | S2, S5 (mínimo) |

**Sequência de negócio (valor):** C1 → C2 → C3 → C4 ∥ C5 → C6

**Sequência técnica (roadmap):** S5 → S4 → S1 → C2/C3 → C4 → C5 → C6 → S6

---

## 8. Alinhamento Constitution → Capabilities

| Princípio                      | Capabilities principais  |
| ------------------------------ | ------------------------ |
| Knowledge before geometry      | C2 antes de C5; S3 gates |
| Human authorship preserved     | S2, C1.3, C3.1           |
| Every decision traceable       | S2, C1.3                 |
| Rhino/GH are execution engines | C5 subordinado a C1/C2   |
| AI assists, never replaces     | C2.3, S2, C3.1           |

---

## 9. Governança do mapa

| Regra              | Acção                                           |
| ------------------ | ----------------------------------------------- |
| Nova capability L2 | Revisão product + EA; actualizar este documento |
| Nova capability L1 | Aprovação CTO; ADR se impacto arquitectural     |
| Evento novo        | Registar em [Domain Model](DOMAIN_MODEL.md) §20 |
| Release            | Actualizar matriz §6 e estados de maturidade    |

---

## 10. Referências

| Documento                                                    | Papel                         |
| ------------------------------------------------------------ | ----------------------------- |
| [DOMAIN_MODEL.md](DOMAIN_MODEL.md)                           | Agregados, BCs, eventos       |
| [PRODUCT_VISION.md](PRODUCT_VISION.md)                       | Visão de produto              |
| [ROADMAP_2_0.md](ROADMAP_2_0.md)                             | Fases de release              |
| [ROADMAP_EXECUTIVE_SUMMARY.md](ROADMAP_EXECUTIVE_SUMMARY.md) | Prioridade negócio vs técnica |

---

## Histórico do Documento

| Versão | Data       | Alterações                                                          |
| ------ | ---------- | ------------------------------------------------------------------- |
| 1.0    | 2026-07-23 | Capability Map enterprise completo — Principal Enterprise Architect |
