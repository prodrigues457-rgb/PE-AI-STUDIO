# Material Intelligence Engine

## Motor de Inteligência de Materiais — PE AI Studio

| Field             | Value                                                                                                                                                                                                                                                                                                                                                                       |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**   | MIE-PEAI-2026                                                                                                                                                                                                                                                                                                                                                               |
| **Version**       | 1.0                                                                                                                                                                                                                                                                                                                                                                         |
| **Status**        | **Active — Official Material Science Authority**                                                                                                                                                                                                                                                                                                                            |
| **Owner**         | Chief AI Architect                                                                                                                                                                                                                                                                                                                                                          |
| **Registry ID**   | **ENG-18**                                                                                                                                                                                                                                                                                                                                                                  |
| **Parent**        | [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) · material cognition layer                                                                                                                                                                                                                                                                                        |
| **Dependencies**  | [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md) · [Sustainability Intelligence Engine](SUSTAINABILITY_INTELLIGENCE_ENGINE.md) · [Fabrication Intelligence Engine](FABRICATION_INTELLIGENCE_ENGINE.md) · [Environmental Intelligence Engine](ENVIRONMENTAL_INTELLIGENCE_ENGINE.md) · [Knowledge Graph](KNOWLEDGE_GRAPH.md) · [Context Engine](CONTEXT_ENGINE.md) |
| **Downstream**    | [Engineering Intelligence Engine](ENGINEERING_INTELLIGENCE_ENGINE.md) · [Design Language Intelligence Engine](DESIGN_LANGUAGE_INTELLIGENCE_ENGINE.md) · [Cost Intelligence Engine](COST_INTELLIGENCE_ENGINE.md)                                                                                                                                                             |
| **Last Reviewed** | 2026-07-23                                                                                                                                                                                                                                                                                                                                                                  |
| **Horizon**       | Permanent                                                                                                                                                                                                                                                                                                                                                                   |
| **Nature**        | **Material science reasoning specification** — no code, no manufacturer catalog, no product database                                                                                                                                                                                                                                                                        |

**Autoridade:** Este documento define **como o PE AI Studio compreende a ciência dos materiais** — comportamento físico, químico, mecânico, ambiental, construtivo, estético e digital — para apoiar **decisões inteligentes de projecto**. Governa **todo raciocínio sobre materiais** do PE AI Studio.

**Filosofia central:**

> **Classe, não catálogo.**  
> Conhecimento pertence à **classe do material** — fabricantes são **instâncias**.  
> Materiais futuros entram por **classificação expansível** — não reescrita do motor.

**Distinção inviolável:**

| Motor                                   | Pergunta                                    | Papel                                              |
| --------------------------------------- | ------------------------------------------- | -------------------------------------------------- |
| **Material Intelligence Engine**        | _Como este material comporta-se e combina?_ | Ciência, propriedades, compatibilidade, selecção   |
| **Sustainability Intelligence Engine**  | _Qual impacto sustentável do material?_     | Carbono, circularidade, certificação — consome MIE |
| **Fabrication Intelligence Engine**     | _Como fabricar com este material?_          | Processo, CNC, nesting                             |
| **Engineering Intelligence Engine**     | _Como especificar executivamente?_          | BOM, detalhes, quantitativos                       |
| **Design Language Intelligence Engine** | _Como material expressa linguagem?_         | Material DNA estético                              |

Material Intelligence **raciocina ciência**. Não é catálogo de produtos. Fabricantes = instâncias opcionais sobre classes.

**O que este documento NÃO é:**

- Não é catálogo de fabricantes ou lojas
- Não prescreve marca comercial — **classe material**
- Não substitui engenheiro de materiais nem laboratório
- Não duplica [Fabrication Intelligence Engine](FABRICATION_INTELLIGENCE_ENGINE.md) — processo fabril
- Não implementa shaders — **Digital Material Intelligence** cognitivo (PBR semantics)

**Expansibilidade:** Novos materiais → **Material Class registry** — MAT-XX amendment — propriedades herdadas + delta declarado.

---

## Official Artifacts

| Artefacto                         | Definição                                                                                 |
| --------------------------------- | ----------------------------------------------------------------------------------------- |
| **Material Profile**              | Perfil material — classe, propriedades, comportamentos, constraints, instâncias opcionais |
| **Material Library**              | Biblioteca cognitiva — classes activas projecto, hierarquia, versionamento                |
| **Material Strategy**             | Estratégia material projecto — prioridades, palette, circularidade, regional              |
| **Material Compatibility Matrix** | Matriz compatibilidade — par material×material, interface, risco                          |
| **Material Performance Report**   | Relatório desempenho — térmico, acústico, estrutural, fogo, umidade                       |
| **Lifecycle Assessment**          | Avaliação ciclo vida cognitiva — durabilidade, manutenção, fim de vida, LCA inputs        |
| **Material Session**              | Sessão activa materiais — projecto, palette, análises em curso                            |
| **Material Recommendation**       | Recomendação material — alternativas A/B, rationale, trade-offs                           |
| **Material Specification**        | Especificação cognitiva — classe, performance, acabamento, tolerâncias — EIE input        |
| **Material Intelligence Report**  | Relatório consolidado — entrega oficial Design · Engineering · Sustainability             |

**Pipeline:**

```
Briefing + Domain + Environmental context
    → Material Intelligence
    → Material Library + Material Strategy
    → Material Profile(s) + Compatibility Matrix
    → Performance Report + Lifecycle Assessment
    → Material Recommendation + Specification
    → Material Intelligence Report
    → Sustainability · Engineering · Fabrication · DLIE
```

---

## 1. Mission

O Material Intelligence Engine existe para **raciocinar sobre qualquer material existente ou futuro** — madeira a nanomateriais, concreto a ETFE, biomateriais a inteligentes — apoiando selecção, compatibilidade, optimização e especificação com **base científica**, não marketing de fabricante.

A missão não é listar produtos. É **modelar classes materiais**, **inferir propriedades**, **avaliar desempenho**, **detectar incompatibilidades**, **optimizar palette** e **entregar** recomendações rastreáveis para decisão humana.

**Entregáveis cognitivos:**

- Material Library + Material Strategy
- Material Profile + Compatibility Matrix
- Material Performance Report + Lifecycle Assessment
- Material Recommendation + Material Specification
- Material Intelligence Report

**Classes compreendidas (expansível MAT-XX):**

Madeira · pedra · rochas ornamentais · concreto · UHPC · aço · alumínio · cobre · titânio · vidro · cerâmica · tijolos · argamassas · gesso · drywall · compósitos · polímeros · acrílico · policarbonato · PETG · PVC · ETFE · têxteis · membranas · borrachas · cortiça · bambu · terra compactada · CLT · glulam · MDF · MDP · compensados · laminados · ACM · carbon fiber · fiberglass · impressão 3D · biomateriais · materiais inteligentes · PCM · aerogéis · nanomateriais · regenerativos · reciclados · regionais · experimentais · **futuros materiais**

---

## 2. Material Science Principles

| #         | Princípio                     | Significado                                     |
| --------- | ----------------------------- | ----------------------------------------------- |
| **MtP1**  | **Class not catalog**         | Conhecimento na classe — fabricante = instância |
| **MtP2**  | **Properties drive decision** | Selecção por desempenho — não por nome          |
| **MtP3**  | **Compatibility matters**     | Materiais interagem — matrix obrigatória        |
| **MtP4**  | **Context calibrates**        | Clima, uso, domínio alteram adequação           |
| **MtP5**  | **Lifecycle visible**         | Durabilidade, manutenção, fim de vida           |
| **MtP6**  | **Digital = physical**        | Material digital reflecte semântica física      |
| **MtP7**  | **Expandable taxonomy**       | Novos materiais — registry — herança            |
| **MtP8**  | **No vendor lock-in**         | Sem dependência fabricante no conhecimento      |
| **MtP9**  | **Human specifies**           | IA recomenda — arquitecto/engineer especifica   |
| **MtP10** | **Evidence when claimed**     | Propriedade excepcional — fonte ou range        |

---

## 3. Material Knowledge Base

**Função:** Base cognitiva — **Material Library** estrutural.

### 3.1 Knowledge base architecture

| Elemento                 | Conteúdo                                    |
| ------------------------ | ------------------------------------------- |
| **Material Class**       | ID MAT-XX, hierarquia, parent class         |
| **Property schema**      | Propriedades aplicáveis à classe            |
| **Behavior models**      | Térmico, mecânico, higro, fogo — conceptual |
| **Typical applications** | Domain hints                                |
| **Fabrication affinity** | Processos compatíveis — FIE link            |
| **Digital semantics**    | PBR parameter mapping — §9                  |
| **Instance overlay**     | Fabricante opcional — delta sobre classe    |

### 3.2 Class hierarchy example

```
MAT-01 Metals
    MAT-01-A Steel
    MAT-01-B Aluminum
    MAT-01-C Copper
MAT-02 Timber
    MAT-02-A Solid wood
    MAT-02-B CLT
    MAT-02-C Glulam
MAT-03 Mineral
    MAT-03-A Concrete
    MAT-03-B UHPC
    MAT-03-C Natural stone
MAT-04 Polymers
    ...
MAT-XX Future / Experimental
```

### 3.3 Auto-incorporation future materials

Novo material → classify → inherit parent properties → declare **property deltas** → human validation → KG persist.

---

## 4. Material Classification

**Função:** Taxonomia operacional — seleccionável por projecto.

### 4.1 Classification dimensions

| Dimensão            | Exemplos                                    |
| ------------------- | ------------------------------------------- |
| **Origin**          | Natural, processed, synthetic, bio-based    |
| **Structure**       | Crystalline, amorphous, composite, cellular |
| **Form**            | Bulk, sheet, fiber, liquid, membrane        |
| **Function**        | Structural, envelope, finish, membrane      |
| **Renewability**    | Renewable, recyclable, linear               |
| **Experimentality** | Mature, emerging, experimental              |

### 4.2 Domain filtering

[Domain Intelligence Architecture](DOMAIN_INTELLIGENCE_ARCHITECTURE.md) — hospital ≠ estande — palette weights.

### 4.3 Material Strategy

Material Strategy declara palette permitida, excluded classes, regional preference, circularity target.

---

## 5. Physical Properties

**Função:** Propriedades físicas — **Material Profile** core.

### 5.1 Physical property set

| Propriedade                     | Uso design              |
| ------------------------------- | ----------------------- |
| **Density**                     | Peso, estrutura         |
| **Porosity**                    | Absorção, acústica      |
| **Color / appearance**          | Estética — DLIE         |
| **Texture**                     | Tacto, visual           |
| **Transparency / translucency** | Luz — vidro, ETFE       |
| **Reflectance**                 | Solar, glare            |
| **Hardness**                    | Durabilidade superfície |
| **Thermal expansion**           | Juntas, fachada         |

### 5.2 Optical properties

Optical → fachada, iluminação, render — Digital Material §9.

### 5.3 Uncertainty

Ranges declarados — MtP10 — quando classe ampla (e.g. "natural stone").

---

## 6. Mechanical Properties

**Função:** Comportamento mecânico e estrutural.

### 6.1 Mechanical property set

| Propriedade                 | Aplicação                  |
| --------------------------- | -------------------------- |
| **Strength**                | Compressão, tensão, flexão |
| **Elasticity / stiffness**  | Deformação                 |
| **Ductility / brittleness** | Falha mode                 |
| **Fatigue**                 | Cíclico — pontes, estandes |
| **Impact resistance**       | Segurança                  |
| **Connection behavior**     | Parafuso, cola, solda      |

### 6.2 Structural classes

Steel, concrete, timber, UHPC, CLT — structural role in Material Profile.

### 6.3 Engineering handoff

Mechanical properties → [Engineering Intelligence Engine](ENGINEERING_INTELLIGENCE_ENGINE.md) — structural validation boundary — MIE cognitive, EIE executive.

---

## 7. Environmental Performance

**Função:** Desempenho ambiental material — input SUSIE/CERTIE.

### 7.1 Environmental dimensions

| Dimensão                       | Conteúdo                         |
| ------------------------------ | -------------------------------- |
| **Embodied carbon**            | kgCO₂e/kg ou /m² — class typical |
| **Thermal conductivity**       | Envelope                         |
| **Thermal mass**               | Inércia                          |
| **Moisture behavior**          | Absorção, permeabilidade         |
| **UV / weathering**            | Degradação                       |
| **VOC / emissions**            | Interior health — WELL           |
| **Recycled content potential** | Circular                         |
| **Regional availability**      | Logística, carbon transport      |

### 7.2 Distinção MIE vs SUSIE

| MIE                            | SUSIE                |
| ------------------------------ | -------------------- |
| Class environmental properties | Project LCA rollup   |
| Material Performance Report    | Carbon Report        |
| Lifecycle Assessment data      | Optimization targets |

SUSIE **consome** MIE Lifecycle Assessment + embodied carbon class data.

### 7.3 Climate behavior

[Environmental Intelligence Engine](ENVIRONMENTAL_INTELLIGENCE_ENGINE.md) climate → material suitability — umidade, sal, freeze-thaw.

---

## 8. Construction Intelligence

**Função:** Comportamento construtivo — obra e montagem.

### 8.1 Construction dimensions

| Dimensão                  | Análise                        |
| ------------------------- | ------------------------------ |
| **Workability**           | Concreto, argamassa            |
| **Fixing methods**        | Mecânico, adesivo, solda       |
| **Tolerance**             | Precisão factory vs site       |
| **Assembly sequence**     | CONIE link                     |
| **Disassembly potential** | Circular                       |
| **Patologies**            | Corrosão, fissura, delaminação |
| **Maintenance cycle**     | Repintura, selagem             |
| **Fire behavior**         | Reacção ao fogo, resistência   |

### 8.2 Fabrication linkage

Material class → [Fabrication Intelligence Engine](FABRICATION_INTELLIGENCE_ENGINE.md) process map — CNC, laser, etc.

### 8.3 Acoustic properties

Sound absorption, transmission — Material Performance Report — [Acoustics Intelligence Engine](ACOUSTICS_INTELLIGENCE_ENGINE.md) (ENG-21) **consome** propriedades acústicas MIE para Acoustic Simulation e Specification.

---

## 9. Digital Material Intelligence

**Função:** Materiais digitais — Rhino, GH, render engines — **semântica**, não shader files.

### 9.1 Digital material semantics

| Campo                   | Mapeamento conceptual            |
| ----------------------- | -------------------------------- |
| **Base color / albedo** | Physical color                   |
| **Roughness**           | Surface microtexture             |
| **Metallic**            | Metal vs dielectric              |
| **Normal / bump**       | Texture depth                    |
| **Transparency / IOR**  | Glass, plastic                   |
| **Emission**            | Rare — signage                   |
| **PBR consistency**     | Energy conservation — conceptual |

### 9.2 Platform awareness (semantic)

| Ambiente                     | MIE role                            |
| ---------------------------- | ----------------------------------- |
| **Rhino**                    | Material assignment semantics — RIE |
| **Grasshopper**              | Parametric material fields          |
| **Enscape / V-Ray / Corona** | PBR parameter intent                |
| **Unreal Engine**            | Real-time material class            |

MIE **não exporta** .vrmat ou .rmtl — declara **Digital Material Profile** linked to physical class.

### 9.3 DLIE linkage

[Design Language Intelligence Engine](DESIGN_LANGUAGE_INTELLIGENCE_ENGINE.md) Material DNA ↔ MIE class aesthetic properties.

---

## 10. Material Compatibility

**Função:** **Material Compatibility Matrix** — interacções.

### 10.1 Compatibility dimensions

| Tipo                     | Exemplo                       |
| ------------------------ | ----------------------------- |
| **Galvanic corrosion**   | Alumínio + cobre sem barreira |
| **Moisture trap**        | Layer sequence wrong          |
| **Thermal mismatch**     | Expansion differential        |
| **Adhesive failure**     | PET + wrong sealant           |
| **Staining**             | Metal on stone                |
| **Chemical reaction**    | Alcalino on glass             |
| **Fire incompatibility** | Foam + hot duct               |

### 10.2 Matrix structure

| Material A | Material B | Interface | Rating  | Mitigation |
| ---------- | ---------- | --------- | ------- | ---------- |
| Aluminum   | Steel      | Direct    | Warning | Isolation  |
| CLT        | Gypsum     | Screw     | OK      | —          |

### 10.3 Compatibility gate

New assembly proposal → matrix check — fail blocks silent spec — MtR6.

---

## 11. Material Selection

**Função:** **Material Recommendation** — selecção inteligente.

### 11.1 Selection criteria

| Critério                   | Fonte                        |
| -------------------------- | ---------------------------- |
| **Functional requirement** | Structural, envelope, finish |
| **Environmental**          | Climate, exposure            |
| **Performance**            | Thermal, acoustic, fire      |
| **Sustainability**         | SUSIE targets                |
| **Cost**                   | Cost IE                      |
| **Aesthetic**              | DLIE Material DNA            |
| **Fabrication**            | FIE capability               |
| **Regional**               | Availability                 |
| **Circular**               | Reuse, recycle               |

### 11.2 Recommendation structure

| Field                 | Content                          |
| --------------------- | -------------------------------- |
| **Requirement**       | What material must do            |
| **Recommended class** | MAT-XX                           |
| **Alternatives**      | A / B / C                        |
| **Trade-offs**        | Cost, carbon, aesthetic          |
| **Risks**             | Compatibility, supply            |
| **Confidence**        | Class typical vs instance tested |

### 11.3 Human selection gate

Material Recommendation — human selects — MtP9 — DIE approval.

---

## 12. Material Optimization

**Função:** Optimizar palette material projecto.

### 12.1 Optimization targets

| Target                        | Lever                               |
| ----------------------------- | ----------------------------------- |
| **Reduce embodied carbon**    | Class swap — timber for steel where |
| **Reduce incompatible pairs** | Simplify assembly                   |
| **Reduce maintenance**        | Durability class upgrade            |
| **Reduce transport**          | Regional classes                    |
| **Reduce unique finishes**    | Palette consolidation               |
| **Improve circularity**       | Disassembly-friendly                |
| **Balance cost**              | Cost IE                             |

### 12.2 Palette optimization

Material Strategy revision — fewer classes, clearer matrix — Optimization in Material Session.

### 12.3 Parametric materials

GH material slider → class property range — CDIE parametric material fields.

---

## 13. Material Lifecycle

**Função:** **Lifecycle Assessment** — ciclo de vida cognitivo.

### 13.1 Lifecycle stages

| Stage                 | MIE analysis             |
| --------------------- | ------------------------ |
| **Raw / extraction**  | Impact class typical     |
| **Manufacturing**     | Process energy — class   |
| **Transport**         | Regional distance        |
| **Installation**      | Construction — CONIE     |
| **Use / maintenance** | Patology, repainting     |
| **End of life**       | Recycle, landfill, reuse |
| **Second life**       | Reuse potential          |

### 13.2 Durability & aging

Envelhecimento — UV, creep, corrosion — expected life range — maintenance schedule conceptual.

### 13.3 Circular economy

Disassembly, material passport, recycled content — SUSIE + CERTIE MR credits input.

---

## 14. Workflow

**Função:** Workflow oficial Material Intelligence.

### 14.1 Material Session bootstrap

```
Orchestration activates ENG-18
    → Load Domain + Environmental + briefing
    → Material Library init
    → Material Strategy draft
    → Material Session active
```

### 14.2 Session phases

| Fase                  | Output                           |
| --------------------- | -------------------------------- |
| **1 — Strategy**      | Material Strategy, palette scope |
| **2 — Class select**  | Material Profile per major use   |
| **3 — Performance**   | Material Performance Report      |
| **4 — Compatibility** | Compatibility Matrix             |
| **5 — Lifecycle**     | Lifecycle Assessment             |
| **6 — Recommend**     | Material Recommendation          |
| **7 — Specify**       | Material Specification           |
| **8 — Report**        | Material Intelligence Report     |

### 14.3 Gates

| Gate                             | Condição                    |
| -------------------------------- | --------------------------- |
| **G1 — Strategy declared**       | Material Strategy           |
| **G2 — Major classes assigned**  | Envelope, structure, finish |
| **G3 — Compatibility checked**   | Matrix no red unmitigated   |
| **G4 — Human material approval** | Palette confirmed           |
| **G5 — Handoff**                 | EIE · SUSIE receive         |

### 14.4 Re-entry

Material change → full or partial re-analysis — Orchestration sync.

---

## 15. Rules

| ID        | Regra                                                    |
| --------- | -------------------------------------------------------- |
| **MtR1**  | Conhecimento — classe material — MtP1                    |
| **MtR2**  | Fabricante — instância overlay — não substitui classe    |
| **MtR3**  | Compatibility Matrix — assemblies multi-material         |
| **MtR4**  | Material Performance Report — fire + moisture considered |
| **MtR5**  | Lifecycle Assessment — projecto sustentável              |
| **MtR6**  | Red compatibility — mitigação ou human waiver            |
| **MtR7**  | New MAT-XX — registry amendment documentado              |
| **MtR8**  | Digital semantics — linked physical class                |
| **MtR9**  | Recommendation — não Specification final — EIE           |
| **MtR10** | Property ranges — uncertainty declarada                  |
| **MtR11** | SUSIE carbon — consome MIE LCA data                      |
| **MtR12** | Material Intelligence Report — consolidado único         |

---

## 16. Constraints

| Constraint                | Descrição                 |
| ------------------------- | ------------------------- |
| **No product catalog**    | MtP1                      |
| **No vendor dependency**  | MtP8                      |
| **No lab claims**         | Without source — ranges   |
| **Human specification**   | MtP9                      |
| **Engineering boundary**  | Structural calc — EIE     |
| **Shader export**         | Semantic only — §9        |
| **Regulatory fire codes** | Regulatory IE legal min   |
| **Expandable**            | MtP7                      |
| **Constitution**          | Knowledge before geometry |
| **Re-entrant**            | Design iterations         |

---

## 17. Anti-Patterns

| Anti-pattern                     | Perigo          | Correção          |
| -------------------------------- | --------------- | ----------------- |
| **Catalog shopping**             | Vendor lock-in  | MtP1              |
| **Brand as class**               | Knowledge loss  | MtR2              |
| **Skip compatibility**           | Patology        | MtR3              |
| **Render without physics**       | Lie to client   | MtP6              |
| **Ignore climate**               | Failure in use  | §7 climate        |
| **Duplicate SUSIE LCA**          | Conflict        | MtR11             |
| **Duplicate FIE process**        | Confusion       | Distinction       |
| **False precision**              | Bad engineering | MtR10             |
| **Experimental unlabeled**       | Risk            | MAT-XX flag       |
| **Incompatible assembly silent** | Warranty fail   | MtR6              |
| **Material after detail**        | Costly change   | Early session     |
| **Copy manufacturer datasheet**  | IP / stale      | Class abstraction |

---

## 18. Future Evolution

| Extension                 | Vision                      |
| ------------------------- | --------------------------- |
| EPD auto-ingest           | Instance overlay            |
| ML property prediction    | New MAT-XX draft            |
| BIM material sync         | Specification bidirectional |
| Real-time supply chain    | Regional availability       |
| GH live material swap     | Parametric palette          |
| Nanomaterial registry     | MAT-XX expansion            |
| Biomaterial growth models | Living materials            |

**Frozen:** MtP1–10, MtR1–12, ENG-18, class-not-catalog, expandable taxonomy.

---

## 19. Integration

**Função:** Integração motores PE AI Studio.

### 19.1 Downstream

| Motor                                   | Receives                                     |
| --------------------------------------- | -------------------------------------------- |
| **Sustainability Intelligence Engine**  | Lifecycle Assessment, embodied carbon class  |
| **Engineering Intelligence Engine**     | Material Specification, BOM material classes |
| **Fabrication Intelligence Engine**     | Material-process map                         |
| **Cost Intelligence Engine**            | Class cost drivers                           |
| **Certification Intelligence Engine**   | MR / material credits evidence               |
| **Design Language Intelligence Engine** | Aesthetic material properties                |
| **Design Intelligence Engine**          | Material Recommendation — decisions          |
| **Rhino Intelligence Engine**           | Digital material semantics                   |
| **Construction Intelligence Engine**    | Assembly compatibility                       |

### 19.2 Upstream

| Motor                                     | Provides                               |
| ----------------------------------------- | -------------------------------------- |
| **Environmental Intelligence Engine**     | Climate exposure                       |
| **Domain Intelligence Architecture**      | Typology material norms                |
| **Design Philosophy Intelligence Engine** | Material philosophy — tectonic honesty |
| **Context Engine / KG**                   | Briefing, regional                     |

### 19.3 SUSIE §7 supersession

Material science authority = **MIE**. SUSIE Material Profile = **sustainability performance view** sourced from MIE Material Profile + project LCA rollup.

### 19.4 Ownership matrix

| Topic                         | Owner         |
| ----------------------------- | ------------- |
| Class properties              | MIE           |
| Compatibility                 | MIE           |
| Digital PBR semantics         | MIE           |
| Fabrication process           | FIE           |
| Executive spec sheet          | EIE           |
| Embodied carbon project total | SUSIE         |
| Material DNA aesthetic        | DLIE          |
| Fire code legal               | Regulatory IE |

### 19.5 Pipeline

```
Context → Environmental → Material (ENG-18) parallel Design Philosophy
    → Design → Engineering (Material Specification)
    → Sustainability (LCA rollup) → Certification (MR credits)
```

---

## 20. Epílogo

_Chief AI Architect — PE AI Studio — 2026_

Material não é nome comercial num catálogo. É **comportamento** — como conduz calor, como envelhece na chuva salgada, como fixa ao vizinho, como renderiza no Enscape, como retorna ao ciclo.

O Material Intelligence Engine existe para que cada decisão de superfície, estrutura, membrana ou acabamento seja **informada pela ciência da classe** — madeira, UHPC, ETFE ou material que ainda nem tem nome — **sem prisioneiros de fabricante**, **sem catálogo morto**, **com futuro incorporável**.

A IA **classifica, propriedade, compatibiliza, optimiza, especifica semanticamente**. O arquitecto **escolhe e assina**. A obra **performa**.

**Classe não catálogo. Ciência não marketing. Compatibilidade sempre. Materiais futuros bem-vindos.**

---

## Document History

| Version | Date       | Author             | Changes                                       |
| ------- | ---------- | ------------------ | --------------------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Material Intelligence Engine — ENG-18 |

## Related Documents

| Document                                                                      | Relationship                              |
| ----------------------------------------------------------------------------- | ----------------------------------------- |
| [Sustainability Intelligence Engine](SUSTAINABILITY_INTELLIGENCE_ENGINE.md)   | Downstream — LCA, carbon                  |
| [Fabrication Intelligence Engine](FABRICATION_INTELLIGENCE_ENGINE.md)         | Downstream — processes                    |
| [Engineering Intelligence Engine](ENGINEERING_INTELLIGENCE_ENGINE.md)         | Downstream — specification                |
| [Design Language Intelligence Engine](DESIGN_LANGUAGE_INTELLIGENCE_ENGINE.md) | Material DNA                              |
| [Environmental Intelligence Engine](ENVIRONMENTAL_INTELLIGENCE_ENGINE.md)     | Climate exposure                          |
| [Acoustics Intelligence Engine](ACOUSTICS_INTELLIGENCE_ENGINE.md)             | Downstream — acoustic material properties |
| [Orchestration Intelligence Engine](ORCHESTRATION_INTELLIGENCE_ENGINE.md)     | ENG-18 registry                           |
| [ArchViz Intelligence Engine](ARCHVIZ_INTELLIGENCE_ENGINE.md)                 | Downstream — PBR material representation  |
| [AI Stack Index](AI_STACK_INDEX.md)                                           | Stack position                            |

## Reasoning Pipeline

```
Briefing + Environment + Domain
    → Material Strategy + Library
    → Profiles + Compatibility + Performance + Lifecycle
    → Recommendation + Specification
    → Material Intelligence Report → Sustainability · Engineering · DLIE
```
