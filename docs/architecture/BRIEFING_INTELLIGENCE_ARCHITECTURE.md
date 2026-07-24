# Briefing Intelligence Architecture

## DOC-01 — Autoridade Máxima sobre Interpretação de Briefings

| Field                   | Value                                                                                                                                                                                                                                     |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**         | DOC01-PEAI-2026                                                                                                                                                                                                                           |
| **Version**             | 1.0                                                                                                                                                                                                                                       |
| **Status**              | **Active — Maximum Briefing Intelligence Authority**                                                                                                                                                                                      |
| **Owner**               | Chief AI Architect · Chief Product Architect                                                                                                                                                                                              |
| **Co-owners**           | CTO · Domain Intelligence Lead                                                                                                                                                                                                            |
| **Issued under**        | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #123                                                                                                                                                                |
| **Parent authority**    | [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md) · [Constitution](../00_Constitution.md)                                                                                                                                               |
| **Reasoning alignment** | [Reasoning Architecture](REASONING_ARCHITECTURE.md) · [AI Cognitive Architecture](../ai/AI_COGNITIVE_ARCHITECTURE.md)                                                                                                                     |
| **Domain alignment**    | [Domain Intelligence Architecture](../ai/DOMAIN_INTELLIGENCE_ARCHITECTURE.md) · [Regulatory Intelligence Engine](../ai/REGULATORY_INTELLIGENCE_ENGINE.md)                                                                                 |
| **Knowledge alignment** | [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md) · [Memory Architecture](MEMORY_ARCHITECTURE.md)                                                                                                                           |
| **Pipeline alignment**  | [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP05 · [Planning Engine Implementation Architecture](../implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP07 |
| **Last Reviewed**       | 2026-07-23                                                                                                                                                                                                                                |
| **Horizon**             | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                                                                                                   |
| **Nature**              | **Briefing intelligence architecture** — comprehension · inference · strategy — not document parsing · not OCR                                                                                                                            |

**Autoridade:** Este documento estabelece **oficialmente** a Briefing Intelligence Architecture do PE AI Studio.

O Briefing Intelligence **não descreve um parser de documentos**. Define como a plataforma **compreende, interpreta, raciocina e transforma qualquer briefing em conhecimento arquitetônico acionável** — actuando como um arquiteto experiente que lê, questiona, infere, organiza, detecta riscos e oportunidades, e propõe estratégia.

**Nenhum subsistema interpretará briefings fora da autoridade definida neste documento.**

---

## Distinção inviolável

| Documento                                                                                                   | Pergunta                                                              | Escopo                                                       |
| ----------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------- | ------------------------------------------------------------ |
| **Briefing Intelligence (este doc)**                                                                        | _Como compreender e transformar briefings em conhecimento acionável?_ | Pipeline cognitivo · inferência · perguntas · riscos — DOC01 |
| [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | _Como materializar interpretação de intenções em código?_             | Parse · classify · resolve — IMP05                           |
| [Intent Orchestration Architecture](../development/INTENT_ORCHESTRATION_ARCHITECTURE.md)                    | _Como intenção vira plano de execução?_                               | Execution Plan — DEV20                                       |
| [Reasoning Architecture](REASONING_ARCHITECTURE.md)                                                         | _Como raciocinar de forma justificável?_                              | Hipóteses · evidências · confiança — RA                      |
| [Domain Intelligence Architecture](../ai/DOMAIN_INTELLIGENCE_ARCHITECTURE.md)                               | _Como especializar por tipo de projecto?_                             | Domínios verticais — DIA                                     |
| [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md)                                             | _Como representar conhecimento?_                                      | USG · claims · relações — KGA                                |
| Document ingestion / OCR (runtime)                                                                          | _Como extrair texto de ficheiros?_                                    | **Not Briefing Intelligence** — transport layer only         |

**Regra de fronteira:** Ingestão extrai **texto e media**. Briefing Intelligence extrai **significado, lacunas, riscos e estratégia**. IMP05 recebe **intenções já estruturadas** derivadas do output DOC01 — não substitui DOC01.

---

## Princípio Fundamental

Projetistas recebem briefings em **centenas de formatos**. Raramente são completos. Frequentemente são contraditórios. Possuem informações implícitas, restrições escondidas e necessidades não verbalizadas.

O PE AI Studio deve actuar como um **arquiteto experiente**:

- Não apenas ler — **entender**
- Não apenas extrair — **inferir**
- Não apenas responder — **questionar**
- Não apenas listar — **organizar**
- Não apenas obedecer — **detectar riscos e oportunidades**
- Não apenas informar — **propor estratégia**

---

## Princípio Arquitetural Oficial

> _"O Briefing Intelligence transforma qualquer entrada de projecto — fragmentada, ambígua ou incompleta — em conhecimento arquitetônico acionável, rastreável e estratégico, com a disciplina de um arquiteto experiente que nunca confunde facto com hipótese."_

---

## 1. Objectives

| #      | Objective                                                          | Success criterion                                                     |
| ------ | ------------------------------------------------------------------ | --------------------------------------------------------------------- |
| **O1** | Compreender briefings em qualquer formato e domínio arquitectónico | Classificação correcta · segmentação útil · proveniência completa     |
| **O2** | Extrair entidades explícitas com rastreabilidade                   | Cada claim com source_ref · confidence · extraction method            |
| **O3** | Inferir informação implícita com explicação                        | Toda inferência rotulada HYPOTHESIS · reasoning trace · confidence    |
| **O4** | Detectar lacunas, contradições e riscos                            | Gap register · contradiction report · risk matrix                     |
| **O5** | Gerar perguntas que reduzem incerteza do projecto                  | Questions scored by impact × uncertainty × risk                       |
| **O6** | Identificar oportunidades de valor                                 | Opportunity register · domain-aware · certificação · sustentabilidade |
| **O7** | Produzir pacote acionável para downstream                          | Executive summary · KG seed · strategy · roadmap · agent plan         |
| **O8** | Nunca assumir silenciosamente                                      | DOC01R1 — assumption forbidden without explicit hypothesis            |

---

## 2. Scope

| In scope                                  | Out of scope                                       |
| ----------------------------------------- | -------------------------------------------------- |
| Compreensão semântica de briefings        | OCR engine implementation                          |
| Classificação por tipologia de projecto   | Layout parsing de PDF (transport)                  |
| Extração de entidades arquitectónicas     | Tradução literal sem interpretação                 |
| Inferência cognitiva justificada          | Decisão geométrica final                           |
| Question generation orientada a risco     | Perguntas genéricas de onboarding                  |
| Contradiction · opportunity intelligence  | Execução de desenho                                |
| Consolidação em Knowledge Graph           | Substituição de revisão humana obrigatória         |
| Handoff para Intent · Planning · Workflow | Parsing de código CAD nativo (delegado a adapters) |

**Baseline (Sprint 2):** Especificação normativa only — no `packages/briefing-intelligence/` · integração documentada · **173 tests** existentes não cobrem DOC01 ainda.

---

## 3. Supported Briefing Types

Tipologias oficiais — cada briefing recebe **primary type** + **secondary tags**:

| ID        | Typology                 | Domain ref        | Typical signals                          |
| --------- | ------------------------ | ----------------- | ---------------------------------------- |
| **BT-01** | Arquitetura Civil        | DOM-01–08, DOM-17 | programa · área · normas · fluxos        |
| **BT-02** | Arquitetura Promocional  | DOM-09            | evento · marca · prazo curto · montagem  |
| **BT-03** | Cenografia               | DOM-11            | palco · TV · evento · rigging            |
| **BT-04** | Quiosques                | DOM-04, DOM-09    | área reduzida · fluxo · branding         |
| **BT-05** | Shopping Centers         | DOM-04            | mall · âncoras · circulação · F&B        |
| **BT-06** | Urbanismo                | DOM-17            | masterplan · parcela · infraestrutura    |
| **BT-07** | Paisagismo               | DOM-16            | vegetação · drenagem · clima             |
| **BT-08** | Masterplans              | DOM-17            | fases · infra · zoning                   |
| **BT-09** | Incorporação Imobiliária | DOM-01–04         | VGV · tipologias · mix · viabilidade     |
| **BT-10** | Retrofit                 | DOM-01–08         | existente · intervenção · património     |
| **BT-11** | Concursos                | Cross-domain      | edital · critérios · prazo · entregáveis |
| **BT-12** | Interiores               | DOM-14            | ambientes · acabamentos · mobiliário     |
| **BT-13** | Hotelaria                | DOM-05            | chaves · back-of-house · operação        |
| **BT-14** | Hospitalar               | DOM-06            | fluxos clínicos · salas limpas · normas  |
| **BT-15** | Comercial                | DOM-04            | retail · vitrine · operação              |
| **BT-16** | Corporativo              | DOM-03            | workplace · marca · ESG                  |
| **BT-17** | Industrial               | DOM-08            | processo · logística · segurança         |
| **BT-18** | Residencial              | DOM-01            | unidades · vagas · área comum            |
| **BT-19** | Projetos Conceptuais     | Cross-domain      | exploratório · baixa definição · visão   |

**Rule DOC01R2:** Toda classificação de briefing deve declarar confidence e evidência — no silent typology assignment.

---

## 4. Briefing Sources

Fontes oficiais — normalizadas para **Briefing Source Model** antes do pipeline cognitivo:

| Category          | Formats                                          | Normalization                               |
| ----------------- | ------------------------------------------------ | ------------------------------------------- |
| **Documents**     | PDF · DOCX · TXT · Memorial · Edital · RFP · Ata | Text + structure + page refs                |
| **Communication** | Email · WhatsApp · Reuniões · Anotações          | Thread · speaker · timestamp                |
| **Structured**    | Planilhas · CRMs · Links · Sites                 | Tabular schema · field mapping              |
| **Visual**        | Imagens · Escaneamentos · Sketches · Plantas     | Vision caption + spatial hints              |
| **Technical**     | DWGs · DXF · IFC (metadata)                      | Layer · block · quantity hints via adapters |
| **Audio**         | Áudios transcritos                               | Transcript + diarization                    |

```mermaid
flowchart LR
    subgraph Sources
        DOC[Documents]
        COM[Communication]
        VIS[Visual / Sketches]
        TECH[DWG / BIM metadata]
        AUD[Audio transcript]
    end
    subgraph Transport
        ING[Ingestion Adapters]
    end
    subgraph DOC01
        NORM[Normalization]
    end
    DOC --> ING
    COM --> ING
    VIS --> ING
    TECH --> ING
    AUD --> ING
    ING --> NORM
```

**Distinção:** Ingestion adapters produzem **Briefing Raw Package**. Briefing Intelligence consome **Briefing Raw Package** — nunca ficheiros directamente em inferência.

---

## 5. Cognitive Pipeline

Pipeline oficial — node type `BRI_*`:

```
Recepção
    ↓
Normalização
    ↓
Classificação
    ↓
Segmentação
    ↓
Extração
    ↓
Inferência
    ↓
Consolidação
    ↓
Validação
    ↓
Questionamentos
    ↓
Knowledge Graph
    ↓
Planejamento
```

### 5.1 Recepção

| Step              | Responsibility                    | Output            |
| ----------------- | --------------------------------- | ----------------- |
| Register briefing | Assign `BRF-{uuid}` · session ref | Briefing Model    |
| Source binding    | Link all source artefacts         | Source Manifest   |
| Provenance seed   | Origin · timestamp · channel      | Provenance Record |

### 5.2 Normalização

| Step            | Responsibility               | Output            |
| --------------- | ---------------------------- | ----------------- |
| Text unify      | Single canonical text stream | Normalized Corpus |
| Structure map   | Sections · tables · lists    | Structure Tree    |
| Media refs      | Images · attachments indexed | Media Index       |
| Language detect | Locale · terminology hints   | Locale Profile    |

### 5.3 Classificação

| Step              | Responsibility                    | Output                    |
| ----------------- | --------------------------------- | ------------------------- |
| Typology classify | BT-01 → BT-19                     | Primary + secondary types |
| Domain bind       | DOM-* activation                  | Domain Context seed       |
| Phase detect      | Concept · SD · DD · CD · As-built | Project Phase hint        |
| Urgency score     | Timeline pressure                 | Urgency Metadata          |

### 5.4 Segmentação

| Step               | Responsibility                             | Output               |
| ------------------ | ------------------------------------------ | -------------------- |
| Thematic split     | Objectives · scope · constraints · program | Segments             |
| Stakeholder blocks | Client · operator · authority · brand      | Stakeholder Sections |
| Temporal blocks    | Milestones · phases · events               | Timeline Segments    |
| Spatial blocks     | Site · city · country · areas              | Spatial Segments     |

### 5.5 Extração

Ver §6 — produz **Extracted Claims** com source_ref e confidence.

### 5.6 Inferência

Ver §7 — produz **Inferred Hypotheses** com reasoning trace.

### 5.7 Consolidação

| Step                     | Responsibility                  | Output                |
| ------------------------ | ------------------------------- | --------------------- |
| Merge facts + hypotheses | Unified Briefing Model          | Consolidated Briefing |
| Resolve duplicates       | Same entity · multiple mentions | Canonical entities    |
| Confidence aggregate     | Roll-up per domain              | Confidence Report     |
| Gap register init        | Missing required fields         | Gap Register v1       |

### 5.8 Validação

| Step                 | Responsibility                                                     | Output                   |
| -------------------- | ------------------------------------------------------------------ | ------------------------ |
| Domain rules         | [Domain Intelligence](../ai/DOMAIN_INTELLIGENCE_ARCHITECTURE.md)   | Domain Validation Report |
| Regulatory pre-check | [Regulatory Intelligence](../ai/REGULATORY_INTELLIGENCE_ENGINE.md) | Normative Hint List      |
| Contradiction scan   | §9                                                                 | Contradiction Report     |
| Feasibility signals  | Area · program · timeline                                          | Feasibility Flags        |

### 5.9 Questionamentos

Ver §8 — **Question Generation Engine** output.

### 5.10 Knowledge Graph

| Step              | Responsibility                               | Output          |
| ----------------- | -------------------------------------------- | --------------- |
| Entity publish    | Objectives · constraints · stakeholders → KG | Project KG seed |
| Relation bind     | depends_on · conflicts_with · located_in     | KG edges        |
| Provenance attach | Every node · edge                            | USG compliance  |

### 5.11 Planejamento

| Step           | Responsibility                 | Output                   |
| -------------- | ------------------------------ | ------------------------ |
| Strategy draft | Initial approach · phases      | Strategy Brief           |
| Roadmap sketch | Milestones · dependencies      | Project Roadmap          |
| Agent plan     | Required specialized agents    | Agent Requirement Map    |
| Handoff IMP07  | Execution-ready planning input | Planning Handoff Package |

```mermaid
stateDiagram-v2
    [*] --> Received
    Received --> Normalized
    Normalized --> Classified
    Classified --> Segmented
    Segmented --> Extracted
    Extracted --> Inferred
    Inferred --> Consolidated
    Consolidated --> Validated
    Validated --> Questioned
    Questioned --> Published
    Published --> Planned
    Planned --> [*]
    Validated --> Extracted: human correction loop
    Questioned --> Consolidated: new answers ingested
```

---

## 6. Intelligent Extraction

Entidades extraídas automaticamente — cada uma como **Extracted Claim**:

| Entity group      | Fields                                     | Required for BT |
| ----------------- | ------------------------------------------ | --------------- |
| **Objectives**    | goal · success_criteria · KPI              | All             |
| **Needs**         | stated_need · priority                     | All             |
| **Problems**      | problem · impact                           | All             |
| **Constraints**   | type · severity · source                   | All             |
| **Schedule**      | milestone · date · dependency              | All             |
| **Budget**        | value · currency · phase · confidence      | Most            |
| **Stakeholders**  | role · organization · influence            | All             |
| **Flows**         | circulation · operational · public/private | BT-01–18        |
| **Scope**         | in_scope · out_of_scope                    | All             |
| **Materials**     | specification · finish · sustainability    | BT-01–18        |
| **Norms**         | code · standard · jurisdiction             | BT-01–18        |
| **Event**         | name · date · duration                     | BT-02–04        |
| **Location**      | city · country · site · coordinates        | All             |
| **Area**          | GFA · NIA · plot · unit                    | BT-01–18        |
| **Program**       | room · area · qty · adjacency              | BT-01–18        |
| **Spaces**        | environment · capacity · experience        | BT-12–13        |
| **Experience**    | desired_feeling · brand_experience         | BT-02–16        |
| **Audience**      | public · persona · capacity                | BT-02–16        |
| **Brand**         | guidelines · manual · identity             | BT-02–16        |
| **Communication** | channels · tone · deliverables             | BT-02–16        |
| **Risks**         | risk · likelihood · impact                 | All             |
| **Assumptions**   | assumption · basis                         | All             |
| **Dependencies**  | dependency · blocker                       | All             |
| **Missing info**  | gap · criticality                          | All             |

### 6.1 Extracted Claim Model

| Field                 | Definition                                        |
| --------------------- | ------------------------------------------------- |
| **Claim ID**          | `CLM-{uuid}`                                      |
| **Entity type**       | From extraction registry                          |
| **Value**             | Normalized payload                                |
| **Source ref**        | Document · page · paragraph · timestamp — DOC01R4 |
| **Confidence**        | 0.0–1.0 — DOC01R3                                 |
| **Extraction method** | explicit · table · vision · inferred-never-here   |

**Rule DOC01R4:** Toda informação citada deve possuir origem rastreável.

**Rule DOC01R5:** Extração produz FACT only — inferência ocorre exclusivamente em §7.

---

## 7. Cognitive Inference

Como o sistema descobre informação **não escrita** — sempre como **Inferred Hypothesis**:

| Inference class            | Example                                        | Trigger                                     |
| -------------------------- | ---------------------------------------------- | ------------------------------------------- |
| **Program gap**            | "Não existe depósito."                         | Program vs typology minimum                 |
| **Schedule infeasibility** | "O cronograma é inviável."                     | Area × phase × team capacity                |
| **Area mismatch**          | "A área não comporta o programa."              | m² per function vs stated GFA               |
| **Flow error**             | "O fluxo está incorreto."                      | Adjacency · hygiene · security rules        |
| **Approval gap**           | "Falta aprovação."                             | Jurisdiction · height · use vs stated scope |
| **Norm conflict**          | "Existe conflito de normas."                   | Multiple codes · contradictory requirements |
| **Manual vs briefing**     | "O manual exige algo que o briefing não cita." | Brand manual cross-ref                      |
| **Operational hidden req** | Back-of-house omitted in hospitality           | Domain rules DOM-05                         |
| **Budget realism**         | Budget incompatible with scope                 | Cost intelligence signals                   |
| **Stakeholder tension**    | Client vs operator vs legislation              | Multi-source contradiction                  |

### 7.1 Inferred Hypothesis Model

| Field               | Definition                                                                   |
| ------------------- | ---------------------------------------------------------------------------- |
| **Hypothesis ID**   | `HYP-{uuid}`                                                                 |
| **Statement**       | Human-readable inference                                                     |
| **Reasoning trace** | Ordered steps — links to [Reasoning Architecture](REASONING_ARCHITECTURE.md) |
| **Evidence refs**   | Claims + domain rules + norm hints                                           |
| **Confidence**      | L0–L5 + numeric — DOC01R3                                                    |
| **Impact**          | low · medium · high · critical                                               |
| **Status**          | proposed · confirmed · rejected                                              |

**Rule DOC01R1:** O sistema nunca assume — toda inferência é hipótese até validação.

**Rule DOC01R6:** O sistema explica inferências — no black-box conclusions.

---

## 8. Question Generation Engine

Gera **perguntas inteligentes** — nunca genéricas. Score:

```
Question Priority = Impact × Uncertainty × Risk
```

| Priority tier     | When to ask                       | Example                                                |
| ----------------- | --------------------------------- | ------------------------------------------------------ |
| **P1 — Critical** | Blocks scope · safety · legal     | "Qual a carga de incêndio exigida para o pavilhão?"    |
| **P2 — High**     | Major cost · schedule · program   | "O depósito de 200 m² inclui área de expedição?"       |
| **P3 — Medium**   | Refines strategy · reduces rework | "A operação prevê turno duplo no back-of-house?"       |
| **P4 — Low**      | Nice-to-have · post-concept       | "Existe preferência de fornecedor para revestimentos?" |

### 8.1 Question Model

| Field                    | Definition                          |
| ------------------------ | ----------------------------------- |
| **Question ID**          | `QST-{uuid}`                        |
| **Text**                 | Specific · actionable · non-generic |
| **Targets gap**          | Gap Register ref                    |
| **Resolves hypothesis**  | Optional HYP ref                    |
| **Impact score**         | 0.0–1.0                             |
| **Uncertainty score**    | 0.0–1.0                             |
| **Risk score**           | 0.0–1.0                             |
| **Priority**             | P1–P4 computed                      |
| **Suggested respondent** | stakeholder role                    |

**Forbidden:** "Pode fornecer mais detalhes?" · "Qual o orçamento?" (without context) · perguntas de checklist genérico.

**Rule DOC01R7:** O sistema propõe perguntas — perguntas devem reduzir risco mensurável do projecto.

---

## 9. Contradiction Intelligence

Detecção automática de inconsistências:

| Contradiction type         | Detection logic                             | Severity |
| -------------------------- | ------------------------------------------- | -------- |
| **Conflicting data**       | Same entity · different values · sources    | High     |
| **Area incompatibility**   | Sum of program > stated GFA                 | Critical |
| **Impossible dates**       | Milestone before briefing date · overlap    | High     |
| **Constraint clash**       | Mutually exclusive requirements             | Critical |
| **Budget incompatibility** | Scope vs budget vs typology benchmark       | High     |
| **Norm incompatibility**   | Code A vs Code B requirements               | Critical |
| **Manual vs briefing**     | Brand manual requirement absent             | Medium   |
| **Client vs legislation**  | Client ask vs zoning · fire · accessibility | Critical |

### 9.1 Contradiction Report

| Field                  | Definition                     |
| ---------------------- | ------------------------------ |
| **Contradiction ID**   | `CTR-{uuid}`                   |
| **Claim A · Claim B**  | Conflicting refs               |
| **Description**        | Human-readable conflict        |
| **Severity**           | low · medium · high · critical |
| **Resolution options** | Suggested paths                |
| **Requires human**     | Yes when critical              |

---

## 10. Opportunity Intelligence

Detecção de oportunidades de valor:

| Opportunity domain          | Examples                                 | Engines                                                                                  |
| --------------------------- | ---------------------------------------- | ---------------------------------------------------------------------------------------- |
| **Biophilia**               | Courtyards · green facades · well-being  | [Environmental Intelligence](../ai/ENVIRONMENTAL_INTELLIGENCE_ENGINE.md)                 |
| **Branding**                | Brand experience · flagship moments      | [Design Language Intelligence](../ai/DESIGN_LANGUAGE_INTELLIGENCE_ENGINE.md)             |
| **Flow optimization**       | New circulation · operational efficiency | [Spatial Intelligence](../ai/SPATIAL_INTELLIGENCE_ENGINE.md)                             |
| **Sustainability**          | Passive strategies · materials           | [Sustainability Intelligence](../ai/SUSTAINABILITY_INTELLIGENCE_ENGINE.md)               |
| **Certification**           | AQUA-HQE · LEED · WELL                   | [Certification Intelligence](../ai/CERTIFICATION_INTELLIGENCE_ENGINE.md)                 |
| **Sponge city**             | Drainage · landscape integration         | DOM-16 · DOM-17                                                                          |
| **Parametrization**         | GH · rule-based design                   | [Computational Design Intelligence](../ai/COMPUTATIONAL_DESIGN_INTELLIGENCE_ENGINE.md)   |
| **Generative AI**           | Option exploration · rapid iteration     | [Creativity Innovation Intelligence](../ai/CREATIVITY_INNOVATION_INTELLIGENCE_ENGINE.md) |
| **Industrialization**       | Prefab · modular · DfMA                  | [Fabrication Intelligence](../ai/FABRICATION_INTELLIGENCE_ENGINE.md)                     |
| **Cost reduction**          | Value engineering · scope optimization   | [Cost Intelligence](../ai/COST_INTELLIGENCE_ENGINE.md)                                   |
| **Operational improvement** | BMS · maintenance · lifecycle            | [Engineering Intelligence](../ai/ENGINEERING_INTELLIGENCE_ENGINE.md)                     |

### 10.1 Opportunity Model

| Field               | Definition                                     |
| ------------------- | ---------------------------------------------- |
| **Opportunity ID**  | `OPP-{uuid}`                                   |
| **Title**           | Short label                                    |
| **Rationale**       | Why this applies to this briefing              |
| **Value dimension** | cost · time · quality · sustainability · brand |
| **Effort estimate** | low · medium · high                            |
| **Confidence**      | 0.0–1.0                                        |

---

## 11. Platform Integration

| Subsystem                                                                                                   | Integration                         | Direction                 |
| ----------------------------------------------------------------------------------------------------------- | ----------------------------------- | ------------------------- |
| [Human Interaction Engine](../implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP13 | Briefing upload · Q&A UI            | Inbound                   |
| [Conversation Engine](../implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP12           | Dialogue during briefing refinement | Bidirectional             |
| [Session Engine](../implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP11                     | Project session scope               | Context                   |
| [Memory Engine](../implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP03                       | Briefing snapshots · learning       | Storage                   |
| [Knowledge Engine](../implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP04                 | Project KG seed                     | Outbound                  |
| [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md)                                             | USG entities · relations            | Outbound                  |
| [Intent Engine](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP05                       | Structured intents from objectives  | Outbound                  |
| [Workflow Engine](../implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP06                   | Process templates by BT             | Outbound                  |
| [Planning Engine](../implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP07                   | Execution plan input                | Outbound                  |
| [Agent Coordination](../implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP09      | Specialist agent assignment         | Outbound                  |
| [Tool Invocation](../implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP10            | CAD · CRM · external tools          | Bidirectional             |
| [Regulatory Intelligence](../ai/REGULATORY_INTELLIGENCE_ENGINE.md)                                          | Normative Intelligence              | Validation                |
| [Domain Intelligence](../ai/DOMAIN_INTELLIGENCE_ARCHITECTURE.md)                                            | Typology rules                      | Classification            |
| [Rhino Command Engine](../development/RHINO_COMMAND_ENGINE_ARCHITECTURE.md) DEV06                           | Geometry materialization            | Downstream                |
| [Grasshopper Platform](../development/GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV08                           | Parametric execution                | Downstream                |
| Revit · AutoCAD · 3ds Max                                                                                   | BIM · CAD · viz adapters            | Via IMP10 — planned       |
| Document Intelligence                                                                                       | Long-doc structure · cross-ref      | Companion layer — planned |
| Executive Detailing                                                                                         | Deliverable packages                | Downstream — planned      |

```mermaid
flowchart TB
    subgraph Entry
        HIX[IMP13 Human Interaction]
        CNV[IMP12 Conversation]
    end
    subgraph DOC01["DOC-01 Briefing Intelligence"]
        BI[Briefing Intelligence Core]
    end
    subgraph Cognitive
        MEM[IMP03 Memory]
        KG[IMP04 Knowledge]
        INT[IMP05 Intent]
    end
    subgraph Execution
        WF[IMP06 Workflow]
        PLN[IMP07 Planning]
        AC[IMP09 Agent Coordination]
        TIV[IMP10 Tool Invocation]
    end
    subgraph Domain
        REG[Regulatory Intelligence]
        DOM[Domain Intelligence]
    end
    HIX --> BI
    CNV --> BI
    BI --> MEM
    BI --> KG
    BI --> INT
    BI --> WF
    BI --> PLN
    BI --> AC
    REG --> BI
    DOM --> BI
    PLN --> TIV
    TIV --> RH[Rhino / GH / BIM]
```

---

## 12. Conceptual Architecture

### 12.1 Layer model

```mermaid
flowchart TB
    subgraph L1["L1 — Experience"]
        UI[Human Interaction · Conversation]
    end
    subgraph L2["L2 — Briefing Intelligence (DOC-01)"]
        RC[Reception · Normalization]
        CL[Classification · Segmentation]
        EX[Extraction · Inference]
        VA[Validation · Questions]
        CO[Consolidation · Strategy]
    end
    subgraph L3["L3 — Cognitive Core"]
        RE[Reasoning · Domain · Regulatory]
        KG[Knowledge Graph · Memory]
    end
    subgraph L4["L4 — Execution"]
        PL[Planning · Workflow · Agents · Tools]
    end
    subgraph L5["L5 — Materialization"]
        RH[Rhino · Grasshopper · BIM · Viz]
    end
    L1 --> L2
    L2 --> L3
    L2 --> L4
    L4 --> L5
```

### 12.2 Component map

| Component                        | Layer   | Responsibility             |
| -------------------------------- | ------- | -------------------------- |
| **Briefing Intelligence Kernel** | L2      | Pipeline orchestration     |
| **Source Normalizer**            | L2      | Multi-format unify         |
| **Typology Classifier**          | L2      | BT-01–19                   |
| **Segmentation Engine**          | L2      | Thematic blocks            |
| **Extraction Engine**            | L2      | Explicit claims            |
| **Inference Engine**             | L2      | Hypotheses + traces        |
| **Contradiction Engine**         | L2      | Conflict detection         |
| **Opportunity Engine**           | L2      | Value detection            |
| **Question Engine**              | L2      | Risk-reducing questions    |
| **Consolidation Engine**         | L2      | Unified briefing model     |
| **Strategy Generator**           | L2      | Initial strategy · roadmap |
| **KG Publisher**                 | L2 → L3 | Project graph seed         |

### 12.3 Briefing Intelligence Graph

Node type `BRI_*`:

```
Briefing (BRF)
    ↓
Source · Segment · Claim · Hypothesis
    ↓
Gap · Question · Contradiction · Opportunity
    ↓
Strategy · Roadmap · AgentRequirement
    ↓
KnowledgeGraph (project scope)
```

---

## 13. Principles

| #   | Principle                                    | Rule          |
| --- | -------------------------------------------- | ------------- |
| 1   | O sistema nunca assume                       | DOC01R1       |
| 2   | O sistema explica inferências                | DOC01R6       |
| 3   | O sistema apresenta nível de confiança       | DOC01R3       |
| 4   | O sistema cita origem da informação          | DOC01R4       |
| 5   | O sistema separa facto de hipótese           | DOC01R5       |
| 6   | O sistema identifica lacunas                 | DOC01R8       |
| 7   | O sistema propõe perguntas                   | DOC01R7       |
| 8   | O sistema pensa como um arquiteto experiente | DOC01 mission |

---

## 14. Expected Output

Ao final da leitura de **qualquer briefing**, o PE AI Studio produz automaticamente:

| #   | Deliverable                            | Format                       | Owner                  |
| --- | -------------------------------------- | ---------------------------- | ---------------------- |
| 1   | **Resumo Executivo**                   | Narrative · 1–2 pages        | Briefing Intelligence  |
| 2   | **Resumo Técnico**                     | Structured · entities        | Briefing Intelligence  |
| 3   | **Objectivos**                         | Claim list · prioritized     | Extraction             |
| 4   | **Escopo**                             | In · out · assumptions       | Consolidation          |
| 5   | **Riscos**                             | Matrix · likelihood · impact | Validation + Inference |
| 6   | **Oportunidades**                      | Opportunity register         | Opportunity Engine     |
| 7   | **Informações Ausentes**               | Gap register                 | Gap analysis           |
| 8   | **Perguntas Inteligentes**             | P1–P4 ranked                 | Question Engine        |
| 9   | **Normas Prováveis**                   | Normative hints              | Regulatory cross-ref   |
| 10  | **Estratégia Inicial**                 | Approach · principles        | Strategy Generator     |
| 11  | **Roadmap do Projecto**                | Phases · milestones          | Planning handoff       |
| 12  | **Knowledge Graph do Projecto**        | USG seed                     | KG Publisher           |
| 13  | **Plano de Execução**                  | Handoff IMP07                | Planning Engine        |
| 14  | **Agentes Especializados necessários** | Agent map                    | Agent Coordination     |

### 14.1 Briefing Intelligence Report

Pacote consolidado — **Briefing Intelligence Report (BIR)**:

```
BriefingIntelligenceReport/
├── executive_summary.md
├── technical_summary.md
├── objectives.yaml
├── scope.yaml
├── risks.yaml
├── opportunities.yaml
├── gaps.yaml
├── questions.yaml
├── normative_hints.yaml
├── strategy.md
├── roadmap.yaml
├── knowledge_graph/          # USG export
├── planning_handoff.yaml     # IMP07 input
└── agent_requirements.yaml   # IMP09 input
```

---

## 15. Rules

| Rule         | Statement                                                                                  |
| ------------ | ------------------------------------------------------------------------------------------ |
| **DOC01R1**  | O sistema nunca assume — toda conclusão não explícita é hipótese.                          |
| **DOC01R2**  | Toda classificação de briefing deve declarar confidence e evidência.                       |
| **DOC01R3**  | Toda conclusão deve apresentar nível de confiança.                                         |
| **DOC01R4**  | Toda informação citada deve possuir origem rastreável.                                     |
| **DOC01R5**  | Facto e hipótese devem permanecer separados em todos os artefactos.                        |
| **DOC01R6**  | Toda inferência deve possuir reasoning trace explicável.                                   |
| **DOC01R7**  | Toda pergunta deve reduzir risco · incerteza · impacto mensurável.                         |
| **DOC01R8**  | Toda lacuna crítica deve ser registada antes de handoff downstream.                        |
| **DOC01R9**  | Nenhum motor cognitivo recebe briefing bruto — apenas output consolidado DOC01.            |
| **DOC01R10** | Toda alteração deve preservar compatibilidade com CA-01→CA-06 · DEV01→DEV30 · IMP01→IMP13. |
| **DOC01R11** | Toda migração de schema BRI_* deve possuir rollback.                                       |
| **DOC01R12** | Briefing Intelligence não altera contratos públicos — conforme DEV30R12.                   |

**Status:** Frozen — public Briefing Intelligence contract changes require EDR + DOC01 amendment.

---

## 16. Compatibility Declaration

| Scope               | Reference                | Relationship                                  |
| ------------------- | ------------------------ | --------------------------------------------- |
| **CA-01 → CA-06**   | Cognitive stack          | DOC01 is briefing entry to cognitive pipeline |
| **DEV-01 → DEV-30** | Development architecture | No frozen contract changes                    |
| **IMP01 → IMP13**   | Implementation stack     | Downstream consumers of BIR                   |
| **AR01**            | Architecture Release 1.0 | Extends cognitive authority                   |
| **DEV30R12**        | Baseline compatibility   | Public API stability                          |

**Compatível com CA-01→CA-06 · DEV-01→DEV-30 · AR01 · IMP01→IMP13. Não altera contratos públicos. Implementa exclusivamente Briefing Intelligence. Conforme DEV30R12.**

---

## 17. Integration Index

| Document                                                                                                                          | Integration                           |
| --------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------- |
| [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                                                                               | Parent — briefing as cognitive entry  |
| [Reasoning Architecture](REASONING_ARCHITECTURE.md)                                                                               | Inference traces · confidence         |
| [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md)                                                                   | USG representation — KGA              |
| [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md)                                               | Ontology · criteria authority — INT01 |
| [Memory Architecture](MEMORY_ARCHITECTURE.md)                                                                                     | Briefing snapshots                    |
| [Domain Intelligence Architecture](../ai/DOMAIN_INTELLIGENCE_ARCHITECTURE.md)                                                     | Typology · domain rules               |
| [Regulatory Intelligence Engine](../ai/REGULATORY_INTELLIGENCE_ENGINE.md)                                                         | Normative Intelligence                |
| [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                       | Intent handoff — IMP05                |
| [Planning Engine Implementation Architecture](../implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                   | Planning handoff — IMP07              |
| [Human Interaction Engine Implementation Architecture](../implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | Entry channel — IMP13                 |
| [Conversation Engine Implementation Architecture](../implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)           | Refinement dialogue — IMP12           |
| [Architecture Baseline](../development/ARCHITECTURE_BASELINE_GOVERNANCE.md)                                                       | DEV30                                 |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                               | #123                                  |
| [Governance](../GOVERNANCE.md)                                                                                                    | Documentation hierarchy #69           |
| [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                                                         | Downstream execution — AUT01          |
| [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md)                                                       | Downstream decision handoff — DEC01   |
| [Architectural Intent Language Architecture](ARCHITECTURAL_INTENT_LANGUAGE_ARCHITECTURE.md)                                       | AIL seed producer — DEC08             |
| [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md)                                               | Domain ontology · criteria — INT01    |

---

## 18. Epilogue

Briefing Intelligence não é OCR. Não é resumo automático. Não é chatbot com PDF.

É a **camada cognitiva que transforma a entrada mais caótica de qualquer projecto — o briefing — em conhecimento arquitectónico acionável**, com a prudência de quem sabe que o que não foi dito pode destruir o projecto.

> _"O Briefing Intelligence transforma qualquer entrada de projecto — fragmentada, ambígua ou incompleta — em conhecimento arquitectónico acionável, rastreável e estratégico, com a disciplina de um arquiteto experiente que nunca confunde facto com hipótese."_

**Objetivo final:** Materializar o subsistema oficial de interpretação de briefings do PE AI Studio como a autoridade máxima sobre compreensão, inferência, questionamento e estratégia inicial de qualquer projecto.

---

## Document History

| Version | Date       | Author                                        | Changes                                                      |
| ------- | ---------- | --------------------------------------------- | ------------------------------------------------------------ |
| 1.0     | 2026-07-23 | Chief AI Architect · Domain Intelligence Lead | Initial Briefing Intelligence Architecture — DOC01-PEAI-2026 |

**Retention:** Permanent — briefing intelligence governance record.  
**Distribution:** All architecture · AI · product engineering; audit on request.
