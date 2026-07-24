# Architectural Style Intelligence Architecture

## DES-06 — Autoridade Máxima sobre Princípios de Linguagem Arquitectónica

| Field                 | Value                                                                                                                                                                                                 |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**       | DES06-PEAI-2026                                                                                                                                                                                       |
| **Version**           | 1.0                                                                                                                                                                                                   |
| **Status**            | **Active — Maximum Architectural Style Principles Authority**                                                                                                                                         |
| **Owner**             | Chief Design Intelligence Officer · Chief Architecture Intelligence Officer                                                                                                                           |
| **Co-owners**         | Domain Intelligence Lead · Chief Product Architect                                                                                                                                                    |
| **Issued under**      | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #140                                                                                                                            |
| **Parent authority**  | [Architectural Design Intelligence Architecture](ARCHITECTURAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) DES01 · [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md) INT01 |
| **Sibling alignment** | [Computational Design Intelligence Architecture](COMPUTATIONAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) DES02                                                                                             |
| **Last Reviewed**     | 2026-07-23                                                                                                                                                                                            |
| **Horizon**           | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                                                               |
| **Nature**            | **Style principles intelligence** — design language methods — not reproduction · not copying                                                                                                          |

**Autoridade:** Este documento modela **princípios de linguagens arquitectónicas e processos projetuais** — nunca reprodução de obras nem cópia de estilos.

Referências a métodos associados a **Zaha Hadid, Ross Lovegrove, H.R. Giger** e similares são **estudo de linguagem e processo** — continuidade espacial, superfícies fluidas, biomimetismo, geometrias complexas — **nunca replicação de projectos específicos**.

---

## Distinção inviolável — CRITICAL

| Permitted                                    | Forbidden                                     |
| -------------------------------------------- | --------------------------------------------- |
| Extract **design principles**                | Reproduce **built works**                     |
| Study **formal vocabulary**                  | Copy **signature forms**                      |
| Apply **method** (continuity, fluidity)      | Generate **counterfeit** of named projects    |
| Reference **movement** (parametric, organic) | Train on ** copyrighted imagery** as template |
| Inform **DEC · AIL · DES** process           | Present output as **work of** named architect |

**DES06R1:** Reproduction of identifiable built works **strictly forbidden**.

**DES06R2:** Named references **methodology only** — disclaimer mandatory in artifacts.

---

## Princípio Arquitetural Oficial

> _"Estilo é princípio, não pastiche. O PE AI Studio estuda linguagem formal — ritmo, proporção, continuidade — nunca copia obras."_

---

## 1. Style Catalog — Principles Not Copies

| ID        | Style / Movement     | Principles (not works)                         | Geometry hint       |
| --------- | -------------------- | ---------------------------------------------- | ------------------- |
| **ST-01** | Moderna              | Form follows function · free plan · pilotis    | orthogonal · clean  |
| **ST-02** | Contemporânea        | Contextual · material honesty · sustainability | mixed               |
| **ST-03** | Paramétrica          | Algorithm-driven · continuous variation        | NURBS · fields      |
| **ST-04** | Orgânica             | Flow · natural metaphor · seamless surfaces    | curved · continuous |
| **ST-05** | Biomimética          | Nature-inspired structure · efficiency         | lattice · branching |
| **ST-06** | Minimalista          | Reduction · essential · void as form           | simple volumes      |
| **ST-07** | High-Tech            | Exposed structure · services · flexibility     | steel · glass       |
| **ST-08** | Brutalista           | Raw material · mass · civic scale              | concrete · bold     |
| **ST-09** | Deconstrutivista     | Fragment · instability · collision             | angular · disjoint  |
| **ST-10** | Vernacular           | Local material · climate response · typology   | regional            |
| **ST-11** | Promocional          | Impact · narrative · temporality               | scenographic        |
| **ST-12** | Cenografia           | Illusion · sequence · audience                 | ephemeral           |
| **ST-13** | Design Computacional | Rule · parameter · iteration                   | graph-driven        |

### 1.1 Methodology studies (principles extracted)

| Study ref        | Principles extracted                                                  | DES06 use     |
| ---------------- | --------------------------------------------------------------------- | ------------- |
| **METH-FLUID**   | Spatial continuity · seamless interior-exterior · fluid circulation   | ST-03 · ST-04 |
| **METH-BIOFORM** | Ergonomic organic forms · material flow · structural skin logic       | ST-05 · ST-04 |
| **METH-BIOMECH** | Hybrid natural-mechanical morphology · layered depth · texture rhythm | ST-05 · ST-09 |

**DES06R3:** METH-* blocks **must not** contain project names as generation targets.

**DES06R4:** Style selection **must** declare ST-* + principles applied — not "in style of X".

---

## 2. Formal Vocabulary (`ST_VOC_*`)

| Dimension        | Examples                                   |
| ---------------- | ------------------------------------------ |
| **Geometria**    | curve · fold · rib · shell · voxel         |
| **Material**     | concrete raw · glass seamless · metal skin |
| **Composição**   | axis · symmetry break · cluster            |
| **Ritmo**        | bay · module · repetition · variation      |
| **Proporção**    | golden · modular · human scale             |
| **Continuidade** | surface flow · no corner · blend           |

**DES06R5:** Vocabulary **extends** INT_VOC — no collision.

---

## 3. Rules Engine (`ST_RULE_*`)

| Rule type       | Example                                            |
| --------------- | -------------------------------------------------- |
| **Composition** | Maintain rhythm module X across facade             |
| **Proportion**  | Height:width ratio band                            |
| **Continuity**  | No abrupt 90° without transition when ST-04 active |
| **Material**    | Expressed structure when ST-07                     |
| **Validation**  | Style coherence score ≥ threshold                  |

**DES06R6:** Style rules **advisory** to DEC — not override INT05 normative.

**DES06R7:** Promotional + Vernacular **may** mix — declare primary ST-*.

---

## 4. Validation

```
Style intent declaration (ST-* + principles)
    ↓ Anti-copy check (no project fingerprint)
    ↓ ST_VOC compliance
    ↓ ST_RULE coherence score
    ↓ Human Review if named-methodology study cited
    ↓ ST_VAL report
```

**DES06R8:** Anti-copy heuristic fail → **block** generation · Human Review.

**DES06R9:** Coherence score < 0.6 → refine — not AUT handoff for concept images.

---

## 5. Mermaid

### 5.1 Style in design process

```mermaid
flowchart TB
    subgraph DES06["DES-06 Style Principles"]
        ST[Style Catalog ST-*]
        VOC[Formal Vocabulary]
        RULE[Style Rules]
        VAL[Anti-copy Validation]
    end
    subgraph Process["DES · DEC"]
        DES01[DES01 F05 Concept]
        DEC01[DEC01 Strategy]
        AIL[AIL geometry_intent]
    end
    ST --> DES01
    RULE --> DEC01
    VOC --> AIL
    VAL --> DES01
    DES02[DES02 Computational] --> AIL
```

### 5.2 Principle extraction (not reproduction)

```mermaid
flowchart LR
    REF[Design Method Study] --> EXT[Extract Principles]
    EXT --> ST[ST-* Registry]
    ST --> APP[Apply to New Program]
    APP --> VAL{Anti-copy OK?}
    VAL -->|Yes| OUT[Concept · AIL]
    VAL -->|No| BLOCK[Blocked]
```

---

## 6. Rules — DES06R1–DES06R50

| Rule         | Statement                                              |
| ------------ | ------------------------------------------------------ |
| **DES06R1**  | Reproduction identifiable works **forbidden**.         |
| **DES06R2**  | Named refs **methodology only** + disclaimer.          |
| **DES06R3**  | METH-* **no** project names as targets.                |
| **DES06R4**  | Style declare ST-* — not "in style of X".              |
| **DES06R5**  | ST_VOC **extends** INT_VOC.                            |
| **DES06R6**  | Style rules **advisory** — not override INT05.         |
| **DES06R7**  | Mixed styles **declare** primary.                      |
| **DES06R8**  | Anti-copy fail → block · Human Review.                 |
| **DES06R9**  | Coherence < 0.6 → refine.                              |
| **DES06R10** | Copyrighted imagery **not** generation template.       |
| **DES06R11** | Client brand guidelines **override** ST when conflict. |
| **DES06R12** | Heritage sites **ST-10** primary unless DEC override.  |
| **DES06R13** | Parametric ST-03 **pairs** DES02 graph.                |
| **DES06R14** | Organic ST-04 **pairs** NURBS/SubD intent.             |
| **DES06R15** | Biomimetic **structure hint** — not structural calc.   |
| **DES06R16** | Minimalist **reduction log** — removed elements.       |
| **DES06R17** | Brutalist **material honesty** declare.                |
| **DES06R18** | Deconstructivist **must** resolve circulation DEC.     |
| **DES06R19** | Promotional **temporal** scope declare.                |
| **DES06R20** | Cenography **audience flow** mandatory.                |
| **DES06R21** | Continuity principle **measurable** coherence metric.  |
| **DES06R22** | Rhythm **declare** module basis.                       |
| **DES06R23** | Proportion **cite** rule source.                       |
| **DES06R24** | Material palette **max 5** primary unless DEC.         |
| **DES06R25** | Geometry complexity **match** phase — concept vs DD.   |
| **DES06R26** | LLM **never** output "replica of".                     |
| **DES06R27** | AUT **never** import trademarked form libraries.       |
| **DES06R28** | Style package **versioned**.                           |
| **DES06R29** | Validation reports **retained**.                       |
| **DES06R30** | Human architect **owns** aesthetic approval.           |
| **DES06R31** | ST selection **Human Review** L3+ public buildings.    |
| **DES06R32** | METH-FLUID **no** fingerprint match threshold.         |
| **DES06R33** | Educational use **principle cards** only in docs.      |
| **DES06R34** | DES06 **subordinate** DES01 F05 concept.               |
| **DES06R35** | DES06 **compatible** DES02 computational.              |
| **DES06R36** | DES06 **compatible** INT01 typology.                   |
| **DES06R37** | DES06 **compatible** DEC01 · DEC03 AIL.                |
| **DES06R38** | DES06 **compatible** AUT02 · AUT03 — abstract intent.  |
| **DES06R39** | DES06 **does not** train ML on copyrighted portfolios. |
| **DES06R40** | Competitions **declare** stylistic freedom level.      |
| **DES06R41** | Mixed cultural context **sensitivity** Human Review.   |
| **DES06R42** | ST-* deprecated **map** successor.                     |
| **DES06R43** | Formal vocabulary **PT primary**.                      |
| **DES06R44** | Style intent in **AIL** metadata block.                |
| **DES06R45** | DES06 **does not alter** DEV30R12.                     |
| **DES06R46** | Anti-copy **CI** check on concept outputs.             |
| **DES06R47** | Reference boards **user-provided** — not scraped.      |
| **DES06R48** | Principle count **max 7** per concept — clarity.       |
| **DES06R49** | ST catalog checklist **100%** registered.              |
| **DES06R50** | Retention permanent — style governance audit.          |

---

## Integration Index

| Document                                                                                            | Integration             |
| --------------------------------------------------------------------------------------------------- | ----------------------- |
| [Architectural Design Intelligence Architecture](ARCHITECTURAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) | F05 Concept — DES01     |
| [Computational Design Intelligence Architecture](COMPUTATIONAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) | ST-03 · ST-13 — DES02   |
| [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md)                 | Typology — INT01        |
| [Architectural Intent Language Architecture](ARCHITECTURAL_INTENT_LANGUAGE_ARCHITECTURE.md)         | geometry_intent — DEC08 |
| [Governance](../GOVERNANCE.md)                                                                      | #86                     |

---

## Document History

| Version | Date       | Author                            | Changes                   |
| ------- | ---------- | --------------------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Design Intelligence Officer | Initial — DES06-PEAI-2026 |
