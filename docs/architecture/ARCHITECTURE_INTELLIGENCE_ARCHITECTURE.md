# Architecture Intelligence Architecture

## INT-01 — Autoridade Máxima sobre Conhecimento Arquitectónico

| Field                        | Value                                                                                                                                                                                 |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**              | INT01-PEAI-2026                                                                                                                                                                       |
| **Version**                  | 1.0                                                                                                                                                                                   |
| **Status**                   | **Active — Maximum Architecture Intelligence Authority**                                                                                                                              |
| **Owner**                    | Chief Architecture Intelligence Officer · Chief AI Architect                                                                                                                          |
| **Co-owners**                | Chief Product Architect · Domain Intelligence Lead · Chief Cognitive Architect                                                                                                        |
| **Issued under**             | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #132                                                                                                            |
| **Implements**               | **POST-IT 05** — Architecture Knowledge Domain                                                                                                                                        |
| **Parent authority**         | [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md) · [Constitution](../00_Constitution.md)                                                                                           |
| **Representation alignment** | [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md) KGA · [Memory Architecture](MEMORY_ARCHITECTURE.md) MA                                                                |
| **Specialization alignment** | [Domain Intelligence Architecture](../ai/DOMAIN_INTELLIGENCE_ARCHITECTURE.md) DIA                                                                                                     |
| **Comprehension alignment**  | [Briefing Intelligence Architecture](BRIEFING_INTELLIGENCE_ARCHITECTURE.md) DOC01                                                                                                     |
| **Decision alignment**       | [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md) DEC01 · [Architectural Intent Language Architecture](ARCHITECTURAL_INTENT_LANGUAGE_ARCHITECTURE.md) DEC08 |
| **Regulatory alignment**     | [Regulatory Intelligence Architecture](REGULATORY_INTELLIGENCE_ARCHITECTURE.md) INT05 · [Regulatory Intelligence Engine](../ai/REGULATORY_INTELLIGENCE_ENGINE.md) RIE                 |
| **Implementation alignment** | [Knowledge Engine Implementation Architecture](../implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP04                                                               |
| **Last Reviewed**            | 2026-07-23                                                                                                                                                                            |
| **Horizon**                  | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                                               |
| **Nature**                   | **Architecture intelligence** — ontology · taxonomy · concepts · criteria — not execution · not runtime                                                                               |

**Autoridade:** Este documento estabelece **oficialmente** a Architecture Intelligence do PE AI Studio.

Possui **autoridade máxima sobre todo o conhecimento arquitectónico** utilizado pela plataforma — tipologias · processos · critérios · vocabulário · validação.

**Implementa directamente o POST-IT 05** — definindo o domínio completo de conhecimento de Arquitetura que alimenta DOC · DEC · RA · KGA · motores especializados e agentes AUT.

**Nenhum subsistema representará, validará ou aplicará conhecimento arquitectónico fora da ontologia e taxonomia definidas neste documento.**

---

## Distinção inviolável

| Documento                                                                       | Pergunta                                      | Escopo                                    |
| ------------------------------------------------------------------------------- | --------------------------------------------- | ----------------------------------------- |
| **Architecture Intelligence (este doc)**                                        | _O que é conhecimento arquitectónico válido?_ | Ontologia · taxonomia · critérios — INT01 |
| [Domain Intelligence Architecture](../ai/DOMAIN_INTELLIGENCE_ARCHITECTURE.md)   | _Como empacotar especialização por domínio?_  | Domain Packages · DOM-* — DIA             |
| [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md)                 | _Como representar conhecimento em grafo?_     | USG · claims · relations — KGA            |
| [Briefing Intelligence Architecture](BRIEFING_INTELLIGENCE_ARCHITECTURE.md)     | _Como compreender briefings?_                 | BIR · inferência — DOC01                  |
| [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md)     | _Como decidir?_                               | MCDA · commitment — DEC01                 |
| [Regulatory Intelligence Architecture](REGULATORY_INTELLIGENCE_ARCHITECTURE.md) | _O que é conhecimento normativo válido?_      | Catalog · criteria — INT05                |
| [Regulatory Intelligence Engine](../ai/REGULATORY_INTELLIGENCE_ENGINE.md)       | _Como aplicar normas?_                        | Reasoning · packages — RIE                |
| [Rhino Intelligence Engine](../ai/RHINO_INTELLIGENCE_ENGINE.md)                 | _Como operar Rhino?_                          | Platform ops — RIE                        |
| LLM training data / ad-hoc prompts                                              | _Conhecimento implícito?_                     | **Forbidden** — INT01R1                   |

**Regra de fronteira:** INT01 **define** o que é conhecimento arquitectónico válido. KGA **representa**. DIA **empacota** especialização. DOC01 **compreende** usando INT01. DEC01 **decide** usando critérios INT01. AUT **executa** — nunca inventa conhecimento domínio.

---

## Princípio Fundamental

Arquitectura não é geometria. É **conhecimento disciplinado** — tipologias, fluxos, normas, materiais, processos, custos, montagem, compatibilização.

O PE AI Studio deve operar com a **mesma profundidade de conhecimento** que um estúdio sénior — em residencial, hospitalar, promocional, BIM, executivo e orçamentação — com vocabulário controlado, critérios explícitos e validação rastreável.

> _"Architecture Intelligence transforma décadas de prática arquitectónica em conhecimento formal, verificável e reutilizável — a fundação de toda cognição do PE AI Studio."_

---

## Princípio Arquitetural Oficial

> _"Todo motor cognitivo, toda decisão e toda execução autônoma devem ancorar-se no conhecimento arquitectónico definido por INT-01 — nunca em suposições de modelo ou dados de treino."_

---

## 1. Objectives

| #      | Objective                                       | Success criterion                                  |
| ------ | ----------------------------------------------- | -------------------------------------------------- |
| **O1** | Definir ontologia arquitectónica completa       | INT_ONT_* registry · 100% typologies covered       |
| **O2** | Taxonomia unificada tipologia + processo        | INT_TAX_* · cross-ref DOM-* · BT-*                 |
| **O3** | Vocabulário controlado multilíngue (PT primary) | INT_VOC_* · zero termos não registados em produção |
| **O4** | Critérios de validação por domínio              | INT_VAL_* · gates integrados DEC · DOC             |
| **O5** | Boas práticas documentadas e versionadas        | INT_BP_* · proveniência                            |
| **O6** | Relações semânticas entre conceitos             | INT_REL_* · KGA alignment                          |
| **O7** | Cobertura obrigatória POST-IT 05                | 22 domínios §3 · checklist 100%                    |
| **O8** | Compatibilidade DOC · DEC · AUT · KGA · DIA     | INT01R46–R50                                       |

---

## 2. Scope

| In scope                                          | Out of scope                        |
| ------------------------------------------------- | ----------------------------------- |
| Ontologia · taxonomia · conceitos arquitectónicos | Execução CAD/BIM (AUT01)            |
| Boas práticas · critérios · relações              | Parsing NL (IMP05)                  |
| Vocabulário · validação semântica                 | Engine runtime (RIE · GHIE)         |
| Tipologias · processos de entrega                 | Código de plataforma                |
| POST-IT 05 implementation                         | Normativa legal completa (RIE owns) |
| Knowledge seed para KGA · DOC01                   | Geometria kernel                    |

**Baseline (Sprint 2):** Especificação normativa only — no `packages/architecture-intelligence/` · integração documentada · **173 tests** existentes não cobrem INT01 ainda.

---

## 3. Domínios Obrigatórios — POST-IT 05

### 3.1 Typology domains (Tipologia)

| ID          | Domínio                  | INT ref        | DIA ref | Briefing ref |
| ----------- | ------------------------ | -------------- | ------- | ------------ |
| **INT-T01** | Arquitetura Residencial  | `INT_DOM_RES`  | DOM-01  | BT-18        |
| **INT-T02** | Arquitetura Comercial    | `INT_DOM_COM`  | DOM-04  | BT-15        |
| **INT-T03** | Corporativa              | `INT_DOM_CORP` | DOM-03  | BT-16        |
| **INT-T04** | Industrial               | `INT_DOM_IND`  | DOM-08  | BT-17        |
| **INT-T05** | Hospitalar               | `INT_DOM_HLT`  | DOM-06  | BT-14        |
| **INT-T06** | Escolar                  | `INT_DOM_EDU`  | DOM-07  | BT-*         |
| **INT-T07** | Cultural                 | `INT_DOM_CUL`  | DOM-10  | BT-*         |
| **INT-T08** | Esportiva                | `INT_DOM_SPT`  | DOM-12  | BT-*         |
| **INT-T09** | Hotelaria                | `INT_DOM_HOS`  | DOM-05  | BT-13        |
| **INT-T10** | Interiores               | `INT_DOM_INT`  | DOM-14  | BT-12        |
| **INT-T11** | Cenografia               | `INT_DOM_SCN`  | DOM-11  | BT-03        |
| **INT-T12** | Arquitetura Promocional  | `INT_DOM_PRM`  | DOM-09  | BT-02        |
| **INT-T13** | Masterplans              | `INT_DOM_MST`  | DOM-17  | BT-08        |
| **INT-T14** | Urbanismo                | `INT_DOM_URB`  | DOM-17  | BT-06        |
| **INT-T15** | Paisagismo               | `INT_DOM_LND`  | DOM-16  | BT-07        |
| **INT-T16** | Incorporação Imobiliária | `INT_DOM_DEV`  | Cross   | BT-09        |

### 3.2 Process domains (Processo de entrega)

| ID          | Domínio           | INT ref         | Description                                |
| ----------- | ----------------- | --------------- | ------------------------------------------ |
| **INT-P01** | BIM               | `INT_PROC_BIM`  | Modelagem · LOD · IFC · coordenação modelo |
| **INT-P02** | Projeto Executivo | `INT_PROC_EXE`  | Detalhamento · especificações · pranchas   |
| **INT-P03** | Fabricação        | `INT_PROC_FAB`  | Shop drawings · CNC · prefabricação        |
| **INT-P04** | Montagem          | `INT_PROC_MNT`  | Site install · sequência · tolerâncias     |
| **INT-P05** | Compatibilização  | `INT_PROC_CLD`  | Clash · interferências · resolução         |
| **INT-P06** | Orçamentação      | `INT_PROC_COST` | Quantitativos · composições · VGV · CAPEX  |

**INT01R2:** Todos os domínios §3 **must** possuir ontologia · critérios · vocabulário registados.

**INT01R3:** Novo domínio **requires** Human Review L5 + INT01 amendment.

---

## 4. Ontologia (`INT_ONT_*`)

### 4.1 Root classes

```
ArchitectureKnowledge (root)
├── TypologyDomain          # INT-T01–T16
├── ProcessDomain           # INT-P01–P06
├── Concept                 # Abstract architectural concept
├── Entity                  # Physical / logical entity
├── Criterion               # Evaluation criterion
├── BestPractice            # Documented practice
├── VocabularyTerm          # Controlled term
├── Relation                # Semantic relation
└── ValidationRule          # Domain validation
```

### 4.2 Core entity types

| Class           | Description            | Examples                                 |
| --------------- | ---------------------- | ---------------------------------------- |
| **Building**    | Edificação             | torre · pavilion · mall                  |
| **Space**       | Espaço funcional       | lobby · suite · OR · classroom           |
| **Element**     | Componente construtivo | slab · facade · stair · MEP zone         |
| **System**      | Sistema integrado      | HVAC · fire · structural · electrical    |
| **Material**    | Material class         | concrete · glass · GRC · wood            |
| **Program**     | Programa funcional     | room schedule · area matrix              |
| **Deliverable** | Entregável             | drawing set · model · BOQ                |
| **Phase**       | Fase de projecto       | concept · schematic · DD · CD · as-built |
| **Stakeholder** | Actor                  | client · user · authority · contractor   |

### 4.3 Ontology namespaces

| Namespace       | URI pattern             | Owner |
| --------------- | ----------------------- | ----- |
| `int:typology`  | `int:typology/{domain}` | INT01 |
| `int:process`   | `int:process/{domain}`  | INT01 |
| `int:concept`   | `int:concept/{id}`      | INT01 |
| `int:criterion` | `int:criterion/{id}`    | INT01 |
| `int:vocab`     | `int:vocab/{term}`      | INT01 |

**INT01R4:** Ontology classes **must** map to KGA node types — no orphan INT classes.

**INT01R5:** Ontology changes **versioned** — semver per namespace.

---

## 5. Taxonomia (`INT_TAX_*`)

### 5.1 Three-axis taxonomy

| Axis         | Question                | Levels                                                                      |
| ------------ | ----------------------- | --------------------------------------------------------------------------- |
| **Typology** | _Que tipo de projecto?_ | INT-T01–T16                                                                 |
| **Phase**    | _Em que fase?_          | briefing · concept · schematic · DD · CD · tender · construction · as-built |
| **Process**  | _Que processo activo?_  | INT-P01–P06                                                                 |

### 5.2 Classification example

```
Project: Torre Residencial Alpha
├── typology: INT-T01 (Residencial) + INT-T16 (Incorporação)
├── phase: schematic
├── process: [INT-P01 BIM, INT-P06 Orçamentação]
└── secondary: INT-T14 (Urbanismo — site context)
```

### 5.3 Cross-reference matrix

| INT Tax | DOM (DIA) | BT (DOC01) | AIL typology |
| ------- | --------- | ---------- | ------------ |
| INT-T01 | DOM-01    | BT-18      | BT-01        |
| INT-T05 | DOM-06    | BT-14      | BT-14        |
| INT-T12 | DOM-09    | BT-02      | BT-02        |
| INT-P01 | —         | —          | process:bim  |

**INT01R6:** Every project **must** declare typology axis — min one INT-T*.

**INT01R7:** Phase classification **mandatory** before DEC01 strategic decisions.

---

## 6. Conceitos (`INT_CON_*`)

### 6.1 Universal concepts (all domains)

| ID           | Concept          | Definition                                  |
| ------------ | ---------------- | ------------------------------------------- |
| **INT-C001** | Programa         | Conjunto de requisitos funcionais e áreas   |
| **INT-C002** | Fluxo            | Movimento de pessoas · materiais · serviços |
| **INT-C003** | Escala           | Relação humano · edifício · urbano          |
| **INT-C004** | Envelope         | Limite térmico · estanque · acústico        |
| **INT-C005** | Estrutura        | Sistema resistente · loads · spans          |
| **INT-C006** | Sustentabilidade | ESG · energia · carbono · água              |
| **INT-C007** | Acessibilidade   | Universal design · NBR 9050                 |
| **INT-C008** | Incêndio         | Compartimentação · rotas · sistemas         |
| **INT-C009** | Acústica         | Isolamento · reverberação · ruído           |
| **INT-C010** | Iluminação       | Natural · artificial · conforto visual      |

### 6.2 Domain-specific concept samples

| Domain               | Key concepts                                                |
| -------------------- | ----------------------------------------------------------- |
| **Residencial**      | tipologia unit · vaga · área privativa · área comum · lazer |
| **Hospitalar**       | fluxo limpo/sujo · UTI · centro cirúrgico · salas limpas    |
| **Hotelaria**        | chaves · back-of-house · front-of-house · housekeeping      |
| **Promocional**      | montagem · desmontagem · prazo · impacto · brand moment     |
| **Cenografia**       | palco · cena · rigging · público · efémero                  |
| **BIM**              | LOD · LOI · BEP · CDE · clash · federated model             |
| **Orçamentação**     | composição · BDI · quantitativo · VGV · margem              |
| **Compatibilização** | clash · interferência · tolerance · responsibility matrix   |

**INT01R8:** Concepts **must** have definition · domain scope · related criteria.

**INT01R9:** Concept collision across domains → explicit relation — not merge silently.

---

## 7. Boas Práticas (`INT_BP_*`)

### 7.1 Structure

```yaml
best_practice:
    id: INT-BP-RES-001
    domain: INT-T01
    title: 'Unidades residenciais — ventilação cruzada'
    statement: 'Preferir unidades com ventilação cruzada quando orientação permite'
    rationale: 'Conforto térmico · redução HVAC · mercado premium'
    phase: [schematic, DD]
    evidence_level: industry_standard
    source_ref: INT-BP-REGISTRY
    confidence: 0.85
```

### 7.2 Practice categories

| Category       | Description                       |
| -------------- | --------------------------------- |
| **Design**     | Composição · forma · proporção    |
| **Technical**  | Detalhe · sistema · performance   |
| **Process**    | Workflow · entrega · coordenação  |
| **Commercial** | Viabilidade · VGV · mix           |
| **Safety**     | Segurança · incêndio · estrutural |

**INT01R10:** Best practices **must** cite evidence level — fact · standard · industry · hypothesis.

**INT01R11:** Hypothesis-level practices **labeled** — never presented as fact — DOC01R5 aligned.

---

## 8. Critérios (`INT_CR_*`)

### 8.1 Criterion structure

| Field          | Description                           |
| -------------- | ------------------------------------- |
| `criterion_id` | INT-CR-{domain}-{nnn}                 |
| `domain`       | INT-T* or INT-P*                      |
| `name`         | Human label                           |
| `metric`       | area · ratio · count · boolean · cost |
| `threshold`    | Target or range                       |
| `operator`     | gte · lte · eq · range                |
| `severity`     | critical · major · minor · advisory   |
| `phase`        | Applicable phases                     |

### 8.2 Sample criteria by domain

| Domain           | Criterion        | Example                       |
| ---------------- | ---------------- | ----------------------------- |
| Residencial      | Área mínima unit | studio ≥ 28 m² (policy ref)   |
| Hospitalar       | Largura corredor | ≥ 2.20 m clean corridor       |
| Escolar          | Área sala        | m²/aluno per typology         |
| Hotelaria        | Ratio chaves/BOH | operational benchmark         |
| BIM              | LOD compliance   | model LOD ≥ phase requirement |
| Orçamentação     | Budget variance  | ≤ 5% at DD                    |
| Compatibilização | Clash severity   | zero critical at CD           |

**INT01R12:** Criteria feed DEC01 CR-* and AIL Criterion entities — single source.

**INT01R13:** Critical criteria violation → validation fail · Human Review.

---

## 9. Relações (`INT_REL_*`)

### 9.1 Relation types

| Type               | Source → Target       | Example                              |
| ------------------ | --------------------- | ------------------------------------ |
| **contains**       | Building → Space      | torre contains lobby                 |
| **adjacent**       | Space ↔ Space         | office adjacent corridor             |
| **serves**         | System → Space        | HVAC serves floor-3                  |
| **requires**       | Process → Deliverable | BIM requires federated model         |
| **constrains**     | Criterion → Concept   | fire constrains egress               |
| **applies_to**     | BestPractice → Domain | BP applies INT-T01                   |
| **conflicts_with** | Concept ↔ Concept     | open plan conflicts acoustic privacy |
| **derived_from**   | Concept → Concept     | BOQ derived from model               |
| **supersedes**     | Practice → Practice   | version chain                        |

### 9.2 Cross-domain relations

| Relation                             | Domains           | Rule                   |
| ------------------------------------ | ----------------- | ---------------------- |
| Promotional **mounts_on** Commercial | INT-T12 → INT-T02 | Temporary on permanent |
| Interior **part_of** Hospitality     | INT-T10 → INT-T09 | FF&E scope             |
| Landscape **surrounds** Urban        | INT-T15 → INT-T14 | Site integration       |
| BIM **supports** Executivo           | INT-P01 → INT-P02 | Model feeds drawings   |

**INT01R14:** Relations **must** register in KGA as typed edges.

**INT01R15:** Circular concept relations **forbidden** without acyclic proof.

---

## 10. Vocabulário (`INT_VOC_*`)

### 10.1 Vocabulary structure

```yaml
term:
    id: INT-VOC-00142
    term_pt: 'pavimento tipo'
    term_en: 'typical floor'
    domain: [INT-T01, INT-T03]
    definition: 'Pavimento repetido em edificação vertical'
    synonyms: ['tipo', 'standard floor']
    deprecated: false
    ail_mapping: 'level.typical'
```

### 10.2 Mandatory vocabulary domains

| Register               | Min terms (baseline) |
| ---------------------- | -------------------- |
| Universal              | 200                  |
| Per typology INT-T*    | 50                   |
| Per process INT-P*     | 30                   |
| Cross-domain relations | 40                   |

### 10.3 Language policy

| Priority  | Language                                   |
| --------- | ------------------------------------------ |
| Primary   | Portuguese (PT-BR)                         |
| Secondary | English (EN) — international projects      |
| Forbidden | Undocumented slang in production artifacts |

**INT01R16:** Production vocabulary **must** use registered terms — INT01R17.

**INT01R17:** Unregistered term in DOC01/DEC03 output → validation warning · register or reject.

**INT01R18:** AIL vocabulary **extends** INT_VOC — DEC08R6 aligned.

---

## 11. Validação (`INT_VAL_*`)

### 11.1 Validation pipeline

```
Knowledge claim / BIR / AIL / Decision
    ↓
Domain classifier (INT-T* · INT-P*)
    ↓
Vocabulary validator (INT_VOC)
    ↓
Concept validator (INT_CON scope)
    ↓
Criteria validator (INT_CR)
    ↓
Relation validator (INT_REL consistency)
    ↓
Validation Report
```

### 11.2 Validation levels

| Level             | Scope                          | Consumer      |
| ----------------- | ------------------------------ | ------------- |
| **L1 Syntactic**  | Schema · required fields       | IMP04         |
| **L2 Vocabulary** | Term registration              | DOC01 · DEC03 |
| **L3 Semantic**   | Concept · relation consistency | KGA           |
| **L4 Criteria**   | Threshold compliance           | DEC01         |
| **L5 Domain**     | Full domain rules              | Human Review  |

### 11.3 Validation report

```yaml
validation_report:
    document_ref: BIR-2026-0042
    domains: [INT-T01, INT-P01]
    status: passed_with_warnings
    vocabulary: { errors: 0, warnings: 2 }
    criteria: { critical_fail: 0, major_fail: 1 }
    gates: [HumanReview-L4]
```

**INT01R19:** Critical criteria fail **blocks** DEC01 auto-commit.

**INT01R20:** Validation reports **retained** permanently — audit.

---

## 12. Architecture Intelligence Graph

### 12.1 Graph schema (`INT_*`)

```
TypologyDomain
    ↓ applies_to
Concept ←→ Relation → Concept
    ↓ measured_by
Criterion
    ↓ guided_by
BestPractice
    ↓ uses_term
VocabularyTerm
    ↓ validated_by
ValidationRule
```

### 12.2 Integration with USG (KGA)

| INT type       | KGA node type  |
| -------------- | -------------- |
| Concept        | `KG_CONCEPT`   |
| Criterion      | `KG_CRITERION` |
| BestPractice   | `KG_CLAIM`     |
| VocabularyTerm | `KG_TERM`      |
| Relation       | `KG_EDGE`      |

**INT01R21:** INT graph **syncs** to KGA — INT is authoritative source for architectural semantics.

---

## 13. Domain Knowledge Packages

Each INT domain publishes a **Knowledge Package**:

```
INTPackage/{domain}/
├── ontology.yaml
├── concepts.yaml
├── criteria.yaml
├── best_practices.yaml
├── vocabulary.yaml
├── relations.yaml
├── validation_rules.yaml
└── manifest.yaml
```

**INT01R22:** Domain packages **versioned** — `{domain}@{semver}`.

**INT01R23:** DIA Domain Packages **consume** INT packages — DIA wraps behavior · INT owns semantics.

---

## 14. Diagramas Mermaid

### 14.1 INT in cognitive stack

```mermaid
flowchart TB
    subgraph INT["INT-01 Architecture Intelligence"]
        ONT[Ontology]
        TAX[Taxonomy]
        VOC[Vocabulary]
        CR[Criteria]
        BP[Best Practices]
    end
    subgraph Consumers["Consumers"]
        DOC01[DOC01 Briefing]
        KGA[KGA Graph]
        DEC01[DEC01 Decision]
        DEC03[DEC03 AIL]
        DIA[DIA Domains]
        AUT[AUT Agents]
    end

    ONT --> KGA
    TAX --> DOC01
    VOC --> DEC03
    CR --> DEC01
    BP --> DOC01
    INT --> DIA
    KGA --> AUT
```

### 14.2 Typology + Process axes

```mermaid
flowchart LR
    subgraph Typology["Typology INT-T*"]
        T1[Residencial]
        T5[Hospitalar]
        T12[Promocional]
    end
    subgraph Process["Process INT-P*"]
        P1[BIM]
        P2[Executivo]
        P6[Orçamentação]
    end
    P[Project] --> Typology
    P --> Process
    T1 --> P1
    T5 --> P2
    T12 --> P6
```

### 14.3 Validation flow

```mermaid
sequenceDiagram
    participant DOC as DOC01
    participant INT as INT Validator
    participant KGA as Knowledge Graph
    participant DEC as DEC01

    DOC->>INT: BIR + domain tags
    INT->>INT: Vocabulary check
    INT->>INT: Criteria check
    INT->>KGA: Publish validated claims
    INT->>DEC: Criteria bundle
    DEC->>DEC: MCDA with INT criteria
```

### 14.4 POST-IT 05 coverage map

```mermaid
mindmap
  root((INT-01 POST-IT 05))
    Tipologias
      Residencial
      Comercial
      Corporativa
      Industrial
      Hospitalar
      Escolar
      Cultural
      Esportiva
      Hotelaria
      Interiores
      Cenografia
      Promocional
      Masterplans
      Urbanismo
      Paisagismo
      Incorporação
    Processos
      BIM
      Executivo
      Fabricação
      Montagem
      Compatibilização
      Orçamentação
```

---

## 15. Rules — INT01R1–INT01R50

| Rule         | Statement                                                                 |
| ------------ | ------------------------------------------------------------------------- |
| **INT01R1**  | Ad-hoc architectural knowledge **forbidden** — INT01 ontology only.       |
| **INT01R2**  | All §3 domains **must** have registered ontology · criteria · vocabulary. |
| **INT01R3**  | New domain **requires** Human Review L5 + INT01 amendment.                |
| **INT01R4**  | Ontology classes **must** map to KGA node types.                          |
| **INT01R5**  | Ontology changes **versioned** — semver per namespace.                    |
| **INT01R6**  | Every project **must** declare typology axis — min one INT-T*.            |
| **INT01R7**  | Phase classification **mandatory** before DEC01 strategic decisions.      |
| **INT01R8**  | Concepts **must** have definition · domain · related criteria.            |
| **INT01R9**  | Concept collision → explicit relation — no silent merge.                  |
| **INT01R10** | Best practices **must** cite evidence level.                              |
| **INT01R11** | Hypothesis practices **labeled** — DOC01R5 aligned.                       |
| **INT01R12** | Criteria feed DEC01 and AIL — single source of truth.                     |
| **INT01R13** | Critical criteria violation → fail · Human Review.                        |
| **INT01R14** | Relations **must** register in KGA as typed edges.                        |
| **INT01R15** | Circular concept relations **forbidden** without acyclic proof.           |
| **INT01R16** | Production vocabulary **must** use registered terms.                      |
| **INT01R17** | Unregistered term → warning · register or reject.                         |
| **INT01R18** | AIL vocabulary **extends** INT_VOC — DEC08 aligned.                       |
| **INT01R19** | Critical criteria fail **blocks** DEC01 auto-commit.                      |
| **INT01R20** | Validation reports **retained** permanently.                              |
| **INT01R21** | INT graph **syncs** to KGA — INT authoritative for arch semantics.        |
| **INT01R22** | Domain packages **versioned** — semver.                                   |
| **INT01R23** | DIA packages **consume** INT — DIA wraps · INT owns semantics.            |
| **INT01R24** | POST-IT 05 coverage **mandatory** — §3 complete.                          |
| **INT01R25** | Promotional · Cenografia **first-class** — not subtypes of Civil.         |
| **INT01R26** | BIM process **orthogonal** to typology — INT-P01 cross-cuts.              |
| **INT01R27** | Orçamentação criteria **must** align commercial decisions DEC DT-07.      |
| **INT01R28** | Hospitalar criteria **must** reference INT05 for normative — not replace. |
| **INT01R29** | Incorporação **must** link INT-T16 + INT-P06 + INT-T01/T02.               |
| **INT01R30** | Masterplan **must** activate INT-T13 + INT-T14 + INT-T15 minimum.         |
| **INT01R31** | Fabricação **must** declare tolerance class — INT-P03.                    |
| **INT01R32** | Montagem **must** declare sequence constraints — INT-P04.                 |
| **INT01R33** | Compatibilização **must** use clash severity taxonomy — INT-P05.          |
| **INT01R34** | Projeto Executivo **must** declare deliverable register — INT-P02.        |
| **INT01R35** | Interiores **may** overlay any typology — explicit secondary tag.         |
| **INT01R36** | Esportiva **must** declare capacity · egress criteria — INT-T08.          |
| **INT01R37** | Cultural **must** declare conservation level when retrofit.               |
| **INT01R38** | Escolar **must** declare age group · m²/student criteria.                 |
| **INT01R39** | Industrial **must** declare process hazard class — INT-T04.               |
| **INT01R40** | LLM **never** invents criteria — retrieve from INT_CR only.               |
| **INT01R41** | Engine-specific knowledge **must** reference INT concept id.              |
| **INT01R42** | Cross-domain project **must** declare primary + secondary INT-T*.         |
| **INT01R43** | Deprecated concepts **must** map successor — migration table.             |
| **INT01R44** | INT01 **does not override** Constitution · RIE legal norms.               |
| **INT01R45** | Human architect **may** override advisory criteria — logged.              |
| **INT01R46** | INT01 **fully compatible** with KGA · MA · CA-01→CA-06.                   |
| **INT01R47** | INT01 **fully compatible** with DOC01 · DEC01 · DEC03.                    |
| **INT01R48** | INT01 **fully compatible** with DIA · IMP04.                              |
| **INT01R49** | INT01 **fully compatible** with AUT01–AUT15 · AIL operations.             |
| **INT01R50** | INT01 **does not alter** public contracts — conforme DEV30R12.            |

**Status:** Frozen — architectural knowledge schema changes require EDR + INT01 amendment.

---

## 16. Compatibility Declaration

| Scope             | Reference                        | Relationship                     |
| ----------------- | -------------------------------- | -------------------------------- |
| **POST-IT 05**    | Architecture Knowledge Domain    | Direct implementation            |
| **KGA**           | Knowledge Graph Architecture     | Semantic representation          |
| **DIA**           | Domain Intelligence Architecture | Specialization packaging         |
| **DOC01**         | Briefing Intelligence            | Comprehension consumer           |
| **DEC01 · DEC03** | Decision · AIL                   | Criteria · vocabulary source     |
| **RIE**           | Regulatory Intelligence          | Normative overlay — not replaced |
| **IMP04**         | Knowledge Engine                 | Runtime graph materialization    |
| **CA-01 → CA-06** | Cognitive stack                  | Knowledge foundation layer       |
| **AUT01–05**      | Execution                        | Domain-aware execution           |
| **AR01**          | Architecture Release 1.0         | Extends intelligence authority   |
| **DEV30R12**      | Baseline compatibility           | Public API stability             |

**Compatível com POST-IT 05 · KGA · DIA · DOC01 · DEC01 · DEC03 · RIE · IMP04 · CA-01→CA-06 · AUT01→AUT15 · AR01 · DEV30R12.**

---

## 17. Integration Index

| Document                                                                                                          | Integration                                    |
| ----------------------------------------------------------------------------------------------------------------- | ---------------------------------------------- |
| [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                                                               | Parent — knowledge foundation                  |
| [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md)                                                   | USG representation — KGA                       |
| [Memory Architecture](MEMORY_ARCHITECTURE.md)                                                                     | Retrieval · snapshots — MA                     |
| [Domain Intelligence Architecture](../ai/DOMAIN_INTELLIGENCE_ARCHITECTURE.md)                                     | Domain packages — DIA                          |
| [Briefing Intelligence Architecture](BRIEFING_INTELLIGENCE_ARCHITECTURE.md)                                       | BIR domain binding — DOC01                     |
| [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md)                                       | Criteria source — DEC01                        |
| [Architectural Intent Language Architecture](ARCHITECTURAL_INTENT_LANGUAGE_ARCHITECTURE.md)                       | Vocabulary · concepts — DEC08                  |
| [Reasoning Architecture](REASONING_ARCHITECTURE.md)                                                               | Evidence · hypotheses — RA                     |
| [Regulatory Intelligence Engine](../ai/REGULATORY_INTELLIGENCE_ENGINE.md)                                         | Normative reasoning — RIE                      |
| [Terrain Intelligence Architecture](TERRAIN_INTELLIGENCE_ARCHITECTURE.md)                                         | POST-IT 06 — INT02                             |
| [Solar Intelligence Architecture](SOLAR_INTELLIGENCE_ARCHITECTURE.md)                                             | POST-IT 07 — INT03                             |
| [Climate Intelligence Architecture](CLIMATE_INTELLIGENCE_ARCHITECTURE.md)                                         | POST-IT 08 — INT04                             |
| [Regulatory Intelligence Architecture](REGULATORY_INTELLIGENCE_ARCHITECTURE.md)                                   | POST-IT 09 — INT05                             |
| [Architectural Design Intelligence Architecture](ARCHITECTURAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md)               | Design process — POST-IT 05 · 12 — DES01       |
| [Computational Design Intelligence Architecture](COMPUTATIONAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md)               | Computational design — POST-IT 04 · 11 — DES02 |
| [Site Planning Intelligence Architecture](SITE_PLANNING_INTELLIGENCE_ARCHITECTURE.md)                             | Site planning — INT02–05 — DES03               |
| [Architectural Style Intelligence Architecture](ARCHITECTURAL_STYLE_INTELLIGENCE_ARCHITECTURE.md)                 | Style principles — DES06                       |
| [Rhino Intelligence Engine](../ai/RHINO_INTELLIGENCE_ENGINE.md)                                                   | Platform knowledge ref — RIE                   |
| [Knowledge Engine Implementation Architecture](../implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | IMP04                                          |
| [Architecture Baseline](../development/ARCHITECTURE_BASELINE_GOVERNANCE.md)                                       | DEV30                                          |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                               | #132                                           |
| [Governance](../GOVERNANCE.md)                                                                                    | Documentation hierarchy #78                    |

---

## 18. Epilogue

Architecture Intelligence não é Wikipedia. Não é output de LLM. Não é experiência tribal não documentada.

É a **formalização do conhecimento arquitectónico** que separa um estúdio amador de uma plataforma capaz de operar residencial, hospitalar, promocional, BIM e orçamentação com a mesma disciplina — tipologia por tipologia, processo por processo, critério por critério.

> _"Architecture Intelligence transforma décadas de prática arquitectónica em conhecimento formal, verificável e reutilizável — a fundação de toda cognição do PE AI Studio."_

**Objetivo final:** Materializar o POST-IT 05 como autoridade máxima sobre conhecimento arquitectónico — ontologia · taxonomia · critérios · vocabulário · validação — para toda geração presente e futura da plataforma.

---

## Document History

| Version | Date       | Author                                                             | Changes                                                          |
| ------- | ---------- | ------------------------------------------------------------------ | ---------------------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Architecture Intelligence Officer · Domain Intelligence Lead | Initial Architecture Intelligence — INT01-PEAI-2026 · POST-IT 05 |

**Retention:** Permanent — architecture intelligence governance record.  
**Distribution:** All architecture · AI · domain engineering; audit on request.
