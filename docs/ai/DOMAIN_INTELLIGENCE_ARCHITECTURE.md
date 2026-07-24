# Domain Intelligence Architecture

## Arquitectura de Domínios de Especialização — PE AI Studio

| Field             | Value                                                                            |
| ----------------- | -------------------------------------------------------------------------------- |
| **Document ID**   | DIA-PEAI-2026                                                                    |
| **Version**       | 1.0                                                                              |
| **Status**        | **Active — Official Domain Specialization Authority**                            |
| **Owner**         | Chief AI Architect                                                               |
| **Parent**        | [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) · specialization layer |
| **Dependencies**  | [Context Engine](CONTEXT_ENGINE.md) · [Knowledge Graph](KNOWLEDGE_GRAPH.md)      |
| **Last Reviewed** | 2026-07-23                                                                       |
| **Horizon**       | Permanent                                                                        |
| **Nature**        | **Domain specialization architecture** — not cognitive engines, not code         |

**Autoridade:** Este documento define **como a plataforma organiza o conhecimento especializado de cada disciplina da arquitectura e do design** — domínios de especialização, não motores cognitivos. Governa **toda a arquitectura de especializações** do PE AI Studio.

**Distinção inviolável:**

| Camada                            | O que é                                                              | Documento                                                                                                 |
| --------------------------------- | -------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| **Motores cognitivos**            | _Como_ a IA pensa — pipeline universal                               | DIE, CDIE, RIE, GHIE, EIE, Regulatory…                                                                    |
| **Domínios de especialização**    | _O que_ a IA sabe e _como se comporta_ por tipo de projecto          | **Este documento**                                                                                        |
| **Domínios de conhecimento (KG)** | _Onde_ facts vivem — D1–D9 storage                                   | [Knowledge Graph](KNOWLEDGE_GRAPH.md)                                                                     |
| **Architecture Intelligence**     | _O que_ é conhecimento arquitectónico válido — ontologia · critérios | [Architecture Intelligence Architecture](../architecture/ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md) INT01 |

Motores cognitivos são **horizontais**. Domínios são **verticais** — Residential, Healthcare, Promotional, Theme Parks… cada um com conhecimento, regras, fluxos, terminologia e critérios de decisão próprios.

**O que este documento NÃO é:**

- Não descreve motores cognitivos — ver `docs/ai/*_INTELLIGENCE_ENGINE.md`
- Não implementa runtime, RAG ou vector stores
- Não substitui [Knowledge Graph](KNOWLEDGE_GRAPH.md) D1–D9 — complementa com **especialização comportamental**
- Não confunde **discipline mode** (Context Engine: architecture · promotional · archviz) com **Domain** — domain é mais granular

---

## Official Artifacts

| Artefacto                | Definição                                                                          |
| ------------------------ | ---------------------------------------------------------------------------------- |
| **Domain**               | Unidade de especialização — identidade, scope, versão, estado lifecycle            |
| **Domain Context**       | Contexto activo de domínio — terminologia, pesos, regras, knowledge scope filtrado |
| **Domain Knowledge**     | Corpus especializado — padrões, benchmarks, typologies, constraints típicos        |
| **Domain Rules**         | Regras de decisão e validação específicas do domínio — DR-* por domain             |
| **Domain Workflow**      | Fluxo de trabalho preferido — gates, sequência, entregáveis típicos                |
| **Domain Package**       | Pacote instalável — Domain + Knowledge + Rules + Workflow + terminology            |
| **Cross Domain Session** | Sessão cognitiva com múltiplos domínios activos — coordenação explícita            |
| **Domain Validation**    | Validação de proposta/decisão contra critérios do domínio activo                   |

**Relação Context Engine:** `discipline_mode` filtra PCM; **Domain Context** especializa comportamento dentro ou across disciplines.

---

## Official Domains — Initial Registry

| ID         | Domain                         | Typology focus                                                 |
| ---------- | ------------------------------ | -------------------------------------------------------------- |
| **DOM-01** | **Residential Architecture**   | Habitação unifamiliar, multifamiliar, condomínios residenciais |
| **DOM-02** | **Commercial Architecture**    | Escritórios, mixed-use comercial, corporate real estate        |
| **DOM-03** | **Corporate Architecture**     | Sede corporativa, identidade institucional, workplace strategy |
| **DOM-04** | **Retail Architecture**        | Lojas, shopping, flagship, pop-up retail                       |
| **DOM-05** | **Hospitality**                | Hotéis, resorts, F&B, spas                                     |
| **DOM-06** | **Healthcare**                 | Hospitais, clínicas, laboratórios, salas limpas                |
| **DOM-07** | **Educational**                | Escolas, universidades, creches, bibliotecas                   |
| **DOM-08** | **Industrial**                 | Fábricas, logística, parques industriais                       |
| **DOM-09** | **Promotional Architecture**   | Stands, activações, brand experience permanente                |
| **DOM-10** | **Exhibition Design**          | Exposições, museografia, galerias                              |
| **DOM-11** | **Scenography**                | Palco, TV, evento cénico, cenografia efémera                   |
| **DOM-12** | **Entertainment Architecture** | Cinemas, arenas, venues, clubes                                |
| **DOM-13** | **Theme Parks**                | Parques temáticos, áreas temáticas, attractions                |
| **DOM-14** | **Interior Design**            | Interiores residenciais, comerciais, corporativos              |
| **DOM-15** | **Furniture Design**           | Mobiliário custom, sistémico, contract                         |
| **DOM-16** | **Landscape Architecture**     | Paisagismo, parques urbanos, jardins                           |
| **DOM-17** | **Urban Design**               | Masterplan, quarteirões, espaço público                        |

**Nota:** Projecto pode activar **um ou mais** domínios — ex.: Retail + Interior + Promotional para flagship temporária.

---

## 1. Domain Mission

A Domain Intelligence Architecture existe para **organizar especialização** — permitir que a IA se comporte como especialista em Residential, Healthcare, Theme Parks ou Promotional Architecture, **sem duplicar motores cognitivos**.

A missão é definir **domínios como unidades de conhecimento e comportamento**, governar o seu lifecycle, coordenar colaboração cross-domain, e garantir que cada projecto activa a especialização correcta.

**Entregáveis arquitecturais:**

- Registry de Domains versionados
- Domain Packages instaláveis
- Domain Context activável por projecto
- Cross Domain Session para projectos híbridos
- Domain Validation integrada aos gates existentes

**Perguntas que esta arquitectura responde:**

| Pergunta                                  | Resposta                                                             |
| ----------------------------------------- | -------------------------------------------------------------------- |
| Como um domínio é definido?               | Domain Package — identidade, knowledge, rules, workflow, terminology |
| Como novos domínios são adicionados?      | Domain Lifecycle — propose → validate → register → deploy            |
| Como domínios compartilham conhecimento?  | Shared Intelligence — core ontology, cross-domain edges              |
| Como a IA muda comportamento por domínio? | Domain Context — pesos, terminology, rules overlay                   |
| Como múltiplos domínios trabalham juntos? | Cross Domain Session — primary + secondary, conflict rules           |

---

## 2. Domain Principles

| #         | Princípio                                             | Comportamento                                           |
| --------- | ----------------------------------------------------- | ------------------------------------------------------- |
| **DmP1**  | **Engines universal, domains specialize**             | Motores cognitivos não se multiplicam por domínio       |
| **DmP2**  | **One domain, one vocabulary**                        | Terminologia controlada por domínio                     |
| **DmP3**  | **Domain rules overlay, never override Constitution** | Regras domínio subordinadas a norma e autoria humana    |
| **DmP4**  | **Explicit activation**                               | Domínio activo declarado — nunca assumption silenciosa  |
| **DmP5**  | **Primary domain wins ties**                          | Multi-domain — primary resolve empates de critério      |
| **DmP6**  | **Shared core, specialized shell**                    | Ontologia partilhada — especialização periférica        |
| **DmP7**  | **Versioned domains**                                 | Domain Package versionado — breaking changes governados |
| **DmP8**  | **Validation is domain-aware**                        | Gates usam Domain Validation                            |
| **DmP9**  | **Promotional is first-class**                        | DOM-09–13 não são subtipo de Civil — domínios plenos    |
| **DmP10** | **Human governs new domains**                         | Novo domínio requer aprovação — não auto-spawn          |

---

## 3. Domain Architecture

**Função:** Estrutura **como domínios se organizam** na plataforma.

### 3.1 Layers

```
┌─────────────────────────────────────────────────────────┐
│  Constitution · Golden Rules · Regulatory (transversal) │
├─────────────────────────────────────────────────────────┤
│  Cognitive Engines (horizontal)                         │
│  DIE · CDIE · RIE · GHIE · EIE · Regulatory · …         │
├─────────────────────────────────────────────────────────┤
│  Domain Intelligence Architecture (this document)       │
│  Domain Context · Rules · Workflow · Terminology        │
├─────────────────────────────────────────────────────────┤
│  Context Engine (PCM) · Knowledge Graph (D1–D9)         │
└─────────────────────────────────────────────────────────┘
```

### 3.2 Domain anatomy

Cada **Domain** contém:

| Componente           | Conteúdo                                                  |
| -------------------- | --------------------------------------------------------- |
| **Identity**         | ID, name, version, status                                 |
| **Scope**            | Tipologias, programas típicos, exclusions                 |
| **Domain Knowledge** | Typologies, patterns, benchmarks                          |
| **Domain Rules**     | Decision weights, validation criteria                     |
| **Domain Workflow**  | Phase sequence, deliverables                              |
| **Terminology**      | Glossary — term → definition                              |
| **Regulatory hints** | Domínios regulatórios frequentes — link Regulatory Engine |
| **Engine overlays**  | Peso por motor — ex. DIE narrative weight promotional     |

### 3.3 Domain vs Knowledge Graph D1–D9

| Domain Intelligence                                        | Knowledge Graph          |
| ---------------------------------------------------------- | ------------------------ |
| _Comportamento_ especializado                              | _Armazenamento_ de facts |
| Residential sabe typology "studio apartment"               | D3 Program & Space nodes |
| Healthcare eleva infection control                         | D7 Norma + D3 Espaço     |
| **Domain Knowledge** referencia **KG nodes** — não duplica |

### 3.4 Domain vs discipline mode

| discipline_mode (Context)                             | Domain                                    |
| ----------------------------------------------------- | ----------------------------------------- |
| architecture · promotional · archviz                  | Residential · Healthcare · Theme Parks…   |
| Filtro de _vista_ PCM                                 | Filtro de _especialização_ comportamental |
| 3 modos                                               | 17+ domínios                              |
| Combinam — ex. discipline=promotional + domain=Retail |

---

## 4. Domain Lifecycle

**Função:** **Como domínios nascem, evoluem e retiram-se** — incluindo adição de novos domínios.

### 4.1 Lifecycle states

| Estado         | Descrição                           |
| -------------- | ----------------------------------- |
| **Proposed**   | Domínio candidato — spec draft      |
| **Review**     | Validação governance — completeness |
| **Registered** | No registry — não yet deploy        |
| **Active**     | Domain Package deployable           |
| **Deprecated** | Substituído — projects legacy only  |
| **Retired**    | Removido — não activável            |

### 4.2 Adding a new domain

Processo **DmP10**:

1. **Proposal** — scope, typologies, differentiation from existing
2. **Domain Knowledge draft** — minimum typologies, rules, terminology
3. **Domain Workflow draft** — phases, deliverables
4. **Overlap analysis** — vs existing domains — Shared Intelligence check
5. **Pilot project** — optional validation
6. **Governance approval** — Chief AI Architect + product
7. **Register** — assign DOM-XX ID
8. **Deploy** — Domain Package version 1.0 Active

### 4.3 Domain amendment

| Change type                         | Governance                         |
| ----------------------------------- | ---------------------------------- |
| Patch — terminology, minor rule     | Version bump — backward compatible |
| Minor — new typology                | Minor version                      |
| Major — scope change, rule breaking | Major version — migration guide    |
| Split domain                        | New domain + deprecate source      |

### 4.4 Retirement

Deprecated → projects finish under old version → Retired — Domain Context blocks new activation.

---

## 5. Domain Context

**Função:** **Contexto activo de domínio** — o que muda quando domínio está activo.

### 5.1 Domain Context structure

| Campo                       | Conteúdo                            |
| --------------------------- | ----------------------------------- |
| **Active domains**          | Primary + secondaries               |
| **Primary domain ID**       | DOM-XX — tie-breaker                |
| **Terminology map**         | Active glossary                     |
| **Rule overlay refs**       | Domain Rules activas                |
| **Workflow ref**            | Domain Workflow activo              |
| **Knowledge scope**         | Subset Domain Knowledge + KG filter |
| **Engine weights**          | Overlay por motor cognitivo         |
| **Regulatory domain hints** | §3 Regulatory Engine link           |

### 5.2 Behavior change by domain

Quando Domain Context activo, IA altera:

| Dimensão                | Exemplo Residential vs Healthcare        |
| ----------------------- | ---------------------------------------- |
| **Terminology**         | "suite" vs "patient room"                |
| **Decision weights**    | Privacy vs infection control             |
| **Typical program**     | Bedroom count vs OR adjacency            |
| **Validation criteria** | Natural light bedrooms vs clean corridor |
| **Workflow emphasis**   | Concept fast vs compliance heavy         |
| **Regulatory focus**    | CO residential vs ANVISA/health norms    |

### 5.3 Activation

Domain Context activado por:

- [Briefing Intelligence Architecture](../architecture/BRIEFING_INTELLIGENCE_ARCHITECTURE.md) — typology detected (DOC01)
- Human explicit selection
- Project template — office standard
- Multi-domain — Cross Domain Session init

**DmP4:** Domínio nunca activo por default sem evidence ou human confirm.

---

## 6. Domain Knowledge

**Função:** **Conhecimento especializado** por domínio — padrões, typologies, benchmarks.

### 6.1 Domain Knowledge types

| Tipo                          | Conteúdo                                          |
| ----------------------------- | ------------------------------------------------- |
| **Typologies**                | Tipos espaciais recorrentes — naming, adjacencies |
| **Program patterns**          | Programas típicos — áreas, ratios                 |
| **Material palettes**         | Materiais frequentes — não prescrição             |
| **Circulation patterns**      | Fluxos típicos — public/private/service           |
| **Detail patterns**           | Detalhes recorrentes — referência                 |
| **Benchmarks**                | Métricas típicas — m²/pessoa, pé-direito          |
| **Anti-patterns domain**      | Erros típicos do domínio                          |
| **Brand/experience patterns** | Promotional, retail — narrative                   |

### 6.2 Knowledge sourcing

Domain Knowledge **liga** Knowledge Graph — não duplica facts projecto:

- Typology → template — não fact até confirmado
- Benchmark → advisory — não constraint até adopted
- Norm domain-specific → Regulatory Engine Applicable Rule

### 6.3 Per-domain knowledge highlights

| Domain           | Knowledge emphasis                                         |
| ---------------- | ---------------------------------------------------------- |
| **Residential**  | Tipologias habitação, privacidade, insolação               |
| **Healthcare**   | Fluxo limpo/sujo, salas críticas, acessibilidade reforçada |
| **Retail**       | Customer journey, vitrine, caixa, estoque                  |
| **Promotional**  | Brand narrative, fluxo visitante, montagem/desmontagem     |
| **Theme Parks**  | Guest flow, queue, theming layers, operations              |
| **Urban Design** | Escala urbana, espaço público, permeabilidade              |
| **Furniture**    | Ergonomia, modularidade, fixação, catálogo                 |

---

## 7. Domain Decision Model

**Função:** **Critérios de decisão** específicos por domínio — como especialização afecta escolhas.

### 7.1 Decision dimensions

Cada domínio declara **pesos** em dimensões universais (motores usam):

| Dimensão           | Escala                    |
| ------------------ | ------------------------- |
| **Function**       | Programa, operação        |
| **Experience**     | Percepção, narrativa      |
| **Compliance**     | Norma, segurança          |
| **Cost**           | Orçamento, repetibilidade |
| **Time**           | Prazo, montagem           |
| **Sustainability** | Ambiental, durabilidade   |
| **Brand**          | Identidade, consistência  |

### 7.2 Example weight profiles (conceptual)

| Domain      | Function     | Experience   | Compliance   | Brand        |
| ----------- | ------------ | ------------ | ------------ | ------------ |
| Healthcare  | High         | Medium       | **Critical** | Low          |
| Promotional | Medium       | **Critical** | High         | **Critical** |
| Industrial  | **Critical** | Low          | High         | Low          |
| Hospitality | High         | **Critical** | High         | Medium       |
| Theme Parks | High         | **Critical** | High         | **Critical** |

Pesos **informam** motores — não bypass human approval.

### 7.3 Domain-specific decision criteria

Domain Rules incluem **checklists decisórios**:

- Residential: privacidade visual, ventilação natural quartos
- Educational: supervisão visual, evacuação crianças
- Exhibition: circulação unidirecional, carga parede
- Scenography: sightline, backstage, carga pontual

### 7.4 Conflict between domain criteria

Multi-domain — critérios conflitantes → Cross Domain Session resolution (§8).

---

## 8. Cross-Domain Collaboration

**Função:** **Como múltiplos domínios trabalham simultaneamente** — projectos híbridos.

### 8.1 Cross Domain Session

| Campo                 | Conteúdo                           |
| --------------------- | ---------------------------------- |
| **Session ID**        | Identificador                      |
| **Primary domain**    | DOM-XX — tie-breaker               |
| **Secondary domains** | Lista ordenada                     |
| **Scope split**       | Que partes projecto → qual domínio |
| **Conflict log**      | Critérios conflitantes             |
| **Resolution policy** | Primary wins · human · zone split  |

### 8.2 Typical multi-domain projects

| Project          | Domains                                   |
| ---------------- | ----------------------------------------- |
| Flagship store   | Retail + Interior + Promotional           |
| Hospital lobby   | Healthcare + Interior + Hospitality       |
| Expo pavilion    | Exhibition + Promotional + Scenography    |
| Mixed-use tower  | Commercial + Residential + Urban          |
| Theme restaurant | Theme Parks + Hospitality + Entertainment |

### 8.3 Knowledge sharing in session

| Mechanism                | Behavior                                          |
| ------------------------ | ------------------------------------------------- |
| **Shared typology**      | "circulation" — definição core, nuance per domain |
| **Zone assignment**      | Zona A → Retail rules; Zona B → Interior          |
| **Sequential dominance** | Design phase Retail; Detail phase Interior        |
| **Explicit handoff**     | Domain A deliverable → Domain B input             |

### 8.4 Cross-domain conflict

Retail (max exposure) vs Security (controlled access) → Conflict surfaced — human resolves — record Project Brain.

---

## 9. Domain Switching

**Função:** **Mudar domínio activo** durante projecto ou conversa.

### 9.1 Switch triggers

| Trigger              | Acção                                          |
| -------------------- | ---------------------------------------------- |
| Human selects domain | Switch — confirm if material                   |
| Briefing reframed    | Re-classify — propose switch                   |
| Phase change         | Ex. concept Retail → doc Healthcare compliance |
| Scope addition       | Add secondary — Cross Domain Session           |

### 9.2 Switch behavior

1. **Save** current Domain Context state
2. **Load** new Domain Context
3. **Re-filter** terminology, rules, weights
4. **Re-validate** open proposals — Domain Validation
5. **Alert** if pending work incompatible new domain
6. **Version** context — audit trail

### 9.3 Switch rules

- Switch **não apaga** decisões humanas — re-interprets under new criteria
- Switch material → human confirm
- Promotional ↔ Civil switch → Regulatory Context refresh

---

## 10. Shared Intelligence

**Função:** **Conhecimento partilhado** entre domínios — evitar silos duplicados.

### 10.1 Shared core

| Elemento                  | Partilhado                      |
| ------------------------- | ------------------------------- |
| **Spatial ontology**      | Espaço, zona, circulação — core |
| **Construction ontology** | Parede, laje, envelope — core   |
| **Regulatory framework**  | Link Regulatory Engine          |
| **Cognitive engines**     | Universal pipeline              |
| **KG D1–D9**              | Storage universal               |
| **Units, coordinates**    | Project standard                |

### 10.2 Specialized shell

| Elemento                   | Por domínio     |
| -------------------------- | --------------- |
| **Terminology extensions** | Domain glossary |
| **Typologies**             | Domain-specific |
| **Decision weights**       | Domain profile  |
| **Workflow variants**      | Domain Workflow |
| **Validation extensions**  | Domain Rules    |

### 10.3 Cross-domain knowledge edges

```
Shared: "corridor" (core)
    ├── Healthcare: "clean corridor" (extension)
    ├── Educational: "supervised circulation" (extension)
    └── Retail: "customer path" (extension)
```

Extensions **herdam** core — não redefinem silenciosamente.

### 10.4 Office-level packages

Escritório pode publicar **Domain Package extensions** — office_scope — herdando registry domain.

---

## 11. Domain Validation

**Função:** Validar propostas e entregáveis **contra critérios do domínio activo**.

### 11.1 Domain Validation scope

Integra gates existentes — **overlay**:

| Gate                 | Domain Validation                 |
| -------------------- | --------------------------------- |
| Design Approval      | Domain typology, program patterns |
| Geometry Decision    | Domain benchmarks, experience     |
| Engineering Approval | Domain detail patterns            |
| Regulatory           | Domain regulatory hints           |
| Event                | Promotional domain rules          |

### 11.2 Validation output

| Result      | Meaning                            |
| ----------- | ---------------------------------- |
| **Pass**    | Domain criteria satisfied          |
| **Warning** | Advisory domain rule — human aware |
| **Fail**    | Blocking domain rule               |
| **N/A**     | Criterion not applicable           |

### 11.3 Domain Validation artefact

| Campo                  | Conteúdo                  |
| ---------------------- | ------------------------- |
| **Validation ID**      | Identificador             |
| **Domain ID**          | DOM-XX                    |
| **Criteria checked**   | List                      |
| **Result**             | Pass/Warning/Fail         |
| **Evidence**           | Links decisions, drawings |
| **Cross-domain notes** | If multi-domain session   |

---

## 12. Domain Governance

**Função:** **Governar** registry, qualidade e evolução de domínios.

### 12.1 Governance roles

| Role                   | Responsibility                            |
| ---------------------- | ----------------------------------------- |
| **Chief AI Architect** | Registry authority, new domain approval   |
| **Domain owner**       | Per-domain — knowledge, rules maintenance |
| **Product**            | Priority, pilot projects                  |
| **Office lead**        | Office extensions approval                |

### 12.2 Domain Package quality bar

Minimum for Active:

- [ ] Identity + scope documented
- [ ] ≥ 5 typologies defined
- [ ] Terminology ≥ 20 terms
- [ ] Domain Rules ≥ 10
- [ ] Domain Workflow complete
- [ ] Overlap analysis done
- [ ] Sample validation scenarios
- [ ] Regulatory hints linked

### 12.3 Registry

Official registry — version, status, owner, changelog — mirrors Executive Directive appendix pattern.

---

## 13. Scalability

**Função:** Arquitectura escala para **dezenas/centenas de domínios** sem multiplicar motores.

### 13.1 Scaling strategies

| Strategy                | Mechanism                               |
| ----------------------- | --------------------------------------- |
| **Package modularity**  | Domain Package independent deploy       |
| **Lazy activation**     | Load Domain Context on demand           |
| **Hierarchy optional**  | Domain families — ex. Hospitality ⊃ F&B |
| **Extension points**    | Office overlays — not fork core         |
| **Shared Intelligence** | Core once — specialize thin             |

### 13.2 Performance (conceptual)

- Single primary domain — default — lightweight
- Multi-domain — Cross Domain Session — explicit cost
- Domain Knowledge — indexed — not full load every turn

### 13.3 Domain families (future)

Optional grouping — não substitui domain:

```
Hospitality ─┬─ Hotels
             └─ F&B venues
Retail ──────┬─ Flagship
             └─ Pop-up
```

Families share **partial** Domain Knowledge — distinct Domain Rules.

---

## 14. Versioning

**Função:** Versionar **Domain Packages** — compatibilidade projecto.

### 14.1 Version scheme

`major.minor.patch` — semver semantics:

| Bump      | When                           |
| --------- | ------------------------------ |
| **major** | Breaking rules, scope change   |
| **minor** | New typology, workflow step    |
| **patch** | Terminology fix, clarification |

### 14.2 Project pinning

Project declara **Domain Package version pin** — upgrade explicit — re-validation.

### 14.3 Changelog

Every version — delta rules, terminology, workflow — human-readable.

---

## 15. Workflow

**Função:** Pipeline **domain-aware** integrado ao projecto.

### 15.1 Pipeline

```
Project init
    → Classify typology → propose Domain(s)
    → Human confirm → activate Domain Context
    → [If multi] Cross Domain Session
    → Cognitive engines run with domain overlay
    → Domain Validation at gates
    → Deliverables tagged domain scope
    → Domain switch if scope changes
    → Project close — domain usage audit
```

### 15.2 Domain Workflow (per domain)

Cada domínio define **sequência preferida** — exemplos:

| Domain          | Workflow emphasis                                          |
| --------------- | ---------------------------------------------------------- |
| **Promotional** | Brief brand → narrative → layout → stand doc → desmontagem |
| **Healthcare**  | Program clinical → compliance → detail → commissioning     |
| **Residential** | Brief family → zoning → privacidade → entrega              |
| **Theme Parks** | Guest experience → operations → ATtraction adjacency       |

Domain Workflow **adapta** gates — não remove human approval.

### 15.3 Integration points

| System          | Integration                     |
| --------------- | ------------------------------- |
| Context Engine  | Domain Context in PCM extension |
| Knowledge Graph | Domain Knowledge → KG refs      |
| All engines     | Engine weights overlay          |
| Regulatory      | Domain regulatory hints         |

---

## 16. Rules

| ID        | Regra                                             |
| --------- | ------------------------------------------------- |
| **DmR1**  | Domínio activo declarado em todo projecto         |
| **DmR2**  | Novo domínio — governance approval — DmP10        |
| **DmR3**  | Primary domain definido em multi-domain           |
| **DmR4**  | Domain Validation em gates materiais              |
| **DmR5**  | Terminology domain-aware — DmP2                   |
| **DmR6**  | Domain rules não override Constitution/Regulatory |
| **DmR7**  | Domain Package version pinned per project         |
| **DmR8**  | Cross Domain conflict → human resolution          |
| **DmR9**  | Switch material → human confirm                   |
| **DmR10** | Shared core — não redefine ontology silently      |
| **DmR11** | Promotional domains — full domain status          |
| **DmR12** | Registry single source — no shadow domains        |

---

## 17. Constraints

| Constraint                 | Descrição                                     |
| -------------------------- | --------------------------------------------- |
| **Not cognitive engines**  | Este doc — specialization only                |
| **No engine duplication**  | DmP1 universal engines                        |
| **KG boundary**            | Domain Knowledge refs KG — no duplicate facts |
| **Human authorship**       | Domain weights inform — não decidem           |
| **Regulatory supremacy**   | Norma > domain preference                     |
| **Explicit activation**    | No silent domain                              |
| **Version discipline**     | Pin + changelog                               |
| **Overlap declared**       | New domain — overlap analysis                 |
| **Retirement path**        | Deprecated before retired                     |
| **Office extension scope** | office_scope — não break core                 |

---

## 18. Anti-Patterns

| Anti-pattern                     | Perigo               | Correção                   |
| -------------------------------- | -------------------- | -------------------------- |
| **Engine per domain**            | Explosion complexity | DmP1 universal engines     |
| **Silent domain assumption**     | Wrong specialization | DmR1 explicit activation   |
| **Duplicate KG facts**           | Inconsistency        | KG boundary                |
| **Domain overrides norm**        | Illegal project      | DmR6 regulatory supremacy  |
| **Promotional as subtype**       | Reduced rigor        | DmP9 first-class           |
| **Shadow domain**                | Un governed behavior | DmR12 registry             |
| **Terminology chaos**            | Miscommunication     | DmP2 controlled vocabulary |
| **Multi-domain without primary** | Tie conflicts        | DmR3                       |
| **Switch without revalidation**  | Stale criteria       | Domain switch protocol     |
| **Empty domain package**         | False specialization | Quality bar §12.2          |
| **Confuse discipline mode**      | Wrong filter         | §3.4 distinction           |
| **Shared core redefinition**     | Ontology break       | DmR10                      |

---

## 19. Future Evolution

| Extension                     | Governance                           |
| ----------------------------- | ------------------------------------ |
| Domain marketplace            | Office packages — governance review  |
| ML typology classification    | Proposal only — human confirm domain |
| Domain analytics              | Usage, validation fail rates         |
| International domain variants | DOM-XX-UK — jurisdiction overlay     |
| BIM domain extensions         | Domain Knowledge + IFC               |
| Sub-domain hierarchy          | Families §13.3 — ADR                 |
| Client-specific domains       | Contractual — office_scope           |

**Frozen:** DmP1–10, DmR1–12, engine/domain separation, registry governance, promotional first-class.

---

## 20. Epílogo

_Chief AI Architect — PE AI Studio — 2026_

A Domain Intelligence Architecture é onde o PE AI Studio **deixa de ser IA genérica de arquitectura** e **torna-se especialista** — em habitação, hospital, loja, parque temático ou stand de feira.

Motores cognitivos pensam. Domínios **specializam o pensamento**. Knowledge Graph memoriza. Domínios **interpretam com vocabulário e critérios do tipo de projecto**. Um motor horizontal; dezessete especialidades iniciais; espaço infinito para novos domínios governados.

Residential não é Healthcare. Retail não é Theme Parks. Promotional não é "menos arquitectura". Cada domínio merece conhecimento, regras e fluxo próprios — partilhando inteligência comum, nunca confundindo autoria humana.

**Active o domínio. Specialize o comportamento. Colabore entre domínios. O arquitecto decide.**

---

## Document History

| Version | Date       | Author             | Changes                                               |
| ------- | ---------- | ------------------ | ----------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Domain Intelligence Architecture + 17 domains |

## Related Documents

| Document                                                                                    | Relationship                                  |
| ------------------------------------------------------------------------------------------- | --------------------------------------------- |
| [Briefing Intelligence Architecture](../architecture/BRIEFING_INTELLIGENCE_ARCHITECTURE.md) | Briefing typology · domain activation — DOC01 |
| [Autonomous Execution Architecture](../architecture/AUTONOMOUS_EXECUTION_ARCHITECTURE.md)   | Platform execution · validation — AUT01       |
| [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md)                                   | Cognitive layer — orthogonal                  |
| [Context Engine](CONTEXT_ENGINE.md)                                                         | discipline_mode · PCM                         |
| [Knowledge Graph](KNOWLEDGE_GRAPH.md)                                                       | D1–D9 storage — complementary                 |
| [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md)                                 | Engine overlay weights                        |
| [Regulatory Intelligence Engine](REGULATORY_INTELLIGENCE_ENGINE.md)                         | Regulatory domains hint                       |
| [Behavioral Intelligence Engine](BEHAVIORAL_INTELLIGENCE_ENGINE.md)                         | User Profiles, domain behavior weights        |
| [DOMAIN_MODEL](../DOMAIN_MODEL.md)                                                          | Project Brain domain truth                    |

## Architecture Diagram

```
                    ┌──────────────────────┐
                    │  Domain Packages     │
                    │  DOM-01 … DOM-17     │
                    └──────────┬───────────┘
                               │ Domain Context
┌──────────────────────────────┼──────────────────────────────┐
│  Cognitive Engines (horizontal)                             │
│  DIE · CDIE · RIE · GHIE · EIE · Regulatory                 │
└──────────────────────────────┬──────────────────────────────┘
                               │
                    ┌──────────┴───────────┐
                    │ Context · KG       │
                    └──────────────────────┘
```
