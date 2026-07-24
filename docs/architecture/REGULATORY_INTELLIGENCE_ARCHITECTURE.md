# Regulatory Intelligence Architecture

## INT-05 — Autoridade Máxima sobre Conhecimento Regulatório e Normativo

| Field                       | Value                                                                                                           |
| --------------------------- | --------------------------------------------------------------------------------------------------------------- |
| **Document ID**             | INT05-PEAI-2026                                                                                                 |
| **Version**                 | 1.0                                                                                                             |
| **Status**                  | **Active — Maximum Regulatory Knowledge Authority**                                                             |
| **Owner**                   | Chief Architecture Intelligence Officer · Regulatory Lead                                                       |
| **Co-owners**               | Chief AI Architect · Domain Intelligence Lead                                                                   |
| **Issued under**            | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #136                                      |
| **Implements**              | **POST-IT 09** — Regulatory · Normative Knowledge Domain                                                        |
| **Parent authority**        | [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md) INT01                       |
| **Engine alignment**        | [Regulatory Intelligence Engine](../ai/REGULATORY_INTELLIGENCE_ENGINE.md) RIE                                   |
| **Comprehension alignment** | [Briefing Intelligence Architecture](BRIEFING_INTELLIGENCE_ARCHITECTURE.md) DOC01                               |
| **Decision alignment**      | [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md) DEC01                               |
| **Last Reviewed**           | 2026-07-23                                                                                                      |
| **Horizon**                 | Permanent — evolves via EDR + ADR + versioned amendment                                                         |
| **Nature**                  | **Regulatory knowledge architecture** — norm catalog · compliance criteria — not legal advice · not RIE runtime |

**Autoridade:** Este documento estabelece **oficialmente** a Regulatory Intelligence Architecture — **implementação directa do POST-IT 09**.

Possui **autoridade máxima sobre o conhecimento regulatório e normativo** — jurisdições · catálogo de normas · critérios de conformidade · certificações — utilizado por toda a plataforma.

**INT-05 define conhecimento normativo válido. RIE raciocina sobre esse conhecimento. Nenhum motor inventa norma.**

---

## Distinção inviolável

| Documento                                                                           | Pergunta                                 | Escopo                      |
| ----------------------------------------------------------------------------------- | ---------------------------------------- | --------------------------- |
| **Regulatory Intelligence (este doc)**                                              | _O que é conhecimento normativo válido?_ | Catalog · criteria — INT05  |
| [Regulatory Intelligence Engine](../ai/REGULATORY_INTELLIGENCE_ENGINE.md)           | _Como raciocinar sobre normas?_          | Compliance · packages — RIE |
| [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md) | _Conhecimento arquitectónico geral?_     | INT01                       |
| [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md)         | _Como decidir?_                          | DT-04 normative — DEC01     |
| Legal counsel / prefeitura                                                          | _Parecer vinculante?_                    | **Human only**              |
| LLM inventing code                                                                  | **Forbidden**                            | INT05R1 · RIE KGR4          |

**Regra de fronteira:** INT05 **cataloga e define critérios**. RIE **interpreta · aplica · verifica**. DEC01 **decide** com Risk elevado em DT-04. **IA nunca substitui** RT · aprovação oficial.

---

## Princípio Arquitetural Oficial

> _"Norma não é texto colado em prompt. É conhecimento regulatório formal — jurisdição, vigência, critério, certificação — rastreável até à fonte oficial."_

---

## 1. POST-IT 09 — Coverage

| ID         | Topic                     | REG ref          |
| ---------- | ------------------------- | ---------------- |
| **REG-01** | Normas Internacionais     | `REG_INTL`       |
| **REG-02** | Normas Nacionais          | `REG_NAT`        |
| **REG-03** | Normas Estaduais          | `REG_STATE`      |
| **REG-04** | Normas Municipais         | `REG_MUN`        |
| **REG-05** | Plano Diretor             | `REG_PD`         |
| **REG-06** | Zoneamento                | `REG_ZONE`       |
| **REG-07** | Código de Obras           | `REG_BUILD_CODE` |
| **REG-08** | Licenciamento             | `REG_LICENSE`    |
| **REG-09** | Acessibilidade            | `REG_ACCESS`     |
| **REG-10** | Patrimônio                | `REG_HERITAGE`   |
| **REG-11** | Meio Ambiente             | `REG_ENV`        |
| **REG-12** | Eventos                   | `REG_EVENT`      |
| **REG-13** | Pavilhões                 | `REG_PAVILION`   |
| **REG-14** | Feiras                    | `REG_FAIR`       |
| **REG-15** | Certificações             | `REG_CERT`       |
| **REG-16** | ISO                       | `REG_ISO`        |
| **REG-17** | IBC                       | `REG_IBC`        |
| **REG-18** | NFPA                      | `REG_NFPA`       |
| **REG-19** | ABNT                      | `REG_ABNT`       |
| **REG-20** | Eurocodes                 | `REG_EURO`       |
| **REG-21** | Compatibilidade normativa | `REG_COMPAT`     |

**INT05R2:** All REG-* **must** register in norm catalog.

---

## 2. Ontologia (`REG_ONT_*`)

```
RegulatoryKnowledge (root)
├── Jurisdiction          # intl · national · state · municipal
├── NormativeInstrument   # law · decree · standard · code
├── ZoningRule            # PD · zone · use · FAR · height
├── BuildingCode          # construction · fire · structural ref
├── LicensingRequirement  # permit · approval · authority
├── AccessibilityRule     # NBR 9050 · ADA ref · universal
├── HeritageConstraint    # preservation · buffer · approval
├── EnvironmentalRule     # EIA · licensing · limits
├── EventRegulation       # temporary · fair · pavilion manual
├── CertificationScheme   # ISO · LEED · AQUA · PROCEL
├── StandardBody          # ABNT · ISO · IBC · NFPA · Eurocode
└── ComplianceCriterion   # measurable rule · threshold
```

**INT05R3:** Every normative instrument **must** have source_ref · jurisdiction · vigência.

**INT05R4:** Expired norm **must** flag superseded_by — never silent use.

---

## 3. Jurisdictional hierarchy

```
International (ISO · IBC ref · Eurocodes)
    ↓
National (ABNT · leis federais · NBR)
    ↓
State (estadual)
    ↓
Municipal (Plano Diretor · CO · zoneamento · licenciamento)
    ↓
Project-specific (condomínio · pavilhão · evento)
```

**INT05R5:** Higher jurisdiction **wins** on conflict unless exception registered.

**INT05R6:** Municipal **must** bind to project geolocation.

---

## 4. Standard bodies catalog

| Body          | REG ref        | Scope                              |
| ------------- | -------------- | ---------------------------------- |
| **ABNT**      | REG_ABNT       | Brasil — NBR primary               |
| **ISO**       | REG_ISO        | International management · quality |
| **IBC**       | REG_IBC        | International building code ref    |
| **NFPA**      | REG_NFPA       | Fire · life safety                 |
| **Eurocodes** | REG_EURO       | EU structural · fire ref           |
| **Local CO**  | REG_BUILD_CODE | Municipal construction             |

### 4.1 ABNT samples (reference ids — not full text)

| NBR ref   | Domain                  |
| --------- | ----------------------- |
| NBR 9050  | Acessibilidade          |
| NBR 15575 | Desempenho habitacional |
| NBR 6118  | Estruturas concreto     |
| NBR 9077  | Saídas emergência       |

**INT05R7:** Norm text **not** stored in INT05 — source_ref to official repository only.

**INT05R8:** LLM **never** quotes normative text without source_ref — RIE KGR4 aligned.

---

## 5. Critérios · Compatibilidade · Vocabulário

### 5.1 Compliance criteria (`REG_CR_*`)

| ID         | Criterion                        | Domain       |
| ---------- | -------------------------------- | ------------ |
| REG-CR-001 | Accessibility route width        | REG_ACCESS   |
| REG-CR-002 | Max FAR per zone                 | REG_ZONE     |
| REG-CR-003 | Max height per zone              | REG_ZONE     |
| REG-CR-004 | Fire egress — travel distance    | REG_NFPA ref |
| REG-CR-005 | Heritage buffer                  | REG_HERITAGE |
| REG-CR-006 | Environmental licensing trigger  | REG_ENV      |
| REG-CR-007 | Event temporary structure permit | REG_EVENT    |

### 5.2 Normative compatibility (`REG_COMPAT`)

| Check                 | Description                 |
| --------------------- | --------------------------- |
| Jurisdiction stack    | All levels declared         |
| Vigência              | No expired primary norm     |
| Conflict matrix       | ABNT vs municipal resolved  |
| Certification vs code | Both satisfied or exception |

**INT05R9:** DT-04 Normative decisions **must** cite REG_CR ids.

**INT05R10:** Conflict unresolved → Human Review L5 · no auto-commit.

---

## 6. Event · Pavilhão · Feira

| Type         | Key requirements                        |
| ------------ | --------------------------------------- |
| **Evento**   | Duration · capacity · egress · fire     |
| **Pavilhão** | Venue manual · load · rigging           |
| **Feira**    | Booth · aisle · utilities · brand rules |

**INT05R11:** Promotional architecture **must** activate REG-12–14 when applicable.

**INT05R12:** Temporary structures **declare** dismantle plan ref.

---

## 7. Validação

```
Regulatory claim / compliance check
    ↓ Jurisdiction match
    ↓ source_ref · vigência
    ↓ REG_VOC
    ↓ REG_CR criteria
    ↓ REG_COMPAT matrix
    ↓ REG_VAL report → RIE consumer
```

**INT05R13:** Missing jurisdiction → fail.

**INT05R14:** Compliance certificate from INT05 **advisory** — not official license.

---

## 8. Mermaid

### 8.1 INT05 vs RIE

```mermaid
flowchart TB
    subgraph INT05["INT-05 Regulatory Knowledge"]
        CAT[Norm Catalog]
        CR[Compliance Criteria]
        JUR[Jurisdiction Stack]
    end
    subgraph RIE["RIE Engine"]
        INTERP[Interpretation]
        APPLY[Application]
        PACK[Approval Packages]
    end
    subgraph Human["Human Authority"]
        RT[RT · Legal · Prefeitura]
    end
    CAT --> INTERP
    CR --> APPLY
    JUR --> APPLY
    APPLY --> PACK
    PACK --> RT
```

### 8.2 Jurisdiction stack

```mermaid
flowchart TD
    INT[International ISO · IBC ref]
    NAT[National ABNT · Federal]
    ST[State]
    MUN[Municipal PD · CO · Zone]
    PRJ[Project Condomínio · Evento]
    INT --> NAT --> ST --> MUN --> PRJ
```

### 8.3 Certification vs code

```mermaid
flowchart LR
    CODE[Building Code] --> COMP{Compliant?}
    CERT[Certification LEED etc] --> COMP
    COMP -->|Both| PASS[REG_VAL pass]
    COMP -->|Gap| HR[Human Review]
```

---

## 9. Rules — INT05R1–INT05R50

| Rule         | Statement                                                        |
| ------------ | ---------------------------------------------------------------- |
| **INT05R1**  | Invented norms **forbidden** — catalog only · KGR4.              |
| **INT05R2**  | POST-IT 09 topics **must** register.                             |
| **INT05R3**  | source_ref · jurisdiction · vigência **mandatory**.              |
| **INT05R4**  | Expired norm **must** flag superseded_by.                        |
| **INT05R5**  | Higher jurisdiction **wins** unless exception registered.        |
| **INT05R6**  | Municipal **must** bind geolocation.                             |
| **INT05R7**  | Full norm text **not** in INT05 — ref only.                      |
| **INT05R8**  | LLM **never** quotes norm without source_ref.                    |
| **INT05R9**  | DT-04 **must** cite REG_CR ids.                                  |
| **INT05R10** | Unresolved conflict → Human Review L5.                           |
| **INT05R11** | Promotional **must** activate REG-12–14 when applicable.         |
| **INT05R12** | Temporary structures **declare** dismantle plan.                 |
| **INT05R13** | Missing jurisdiction → fail.                                     |
| **INT05R14** | INT05 compliance **advisory** — not official license.            |
| **INT05R15** | RIE **consumes** INT05 — does not redefine catalog.              |
| **INT05R16** | DEC01 DT-04 Risk > 0.6 → Human Review — DEC01R7 aligned.         |
| **INT05R17** | Accessibility **must** reference REG-09 criteria.                |
| **INT05R18** | Heritage **must** reference REG-10 before intervention.          |
| **INT05R19** | Environmental licensing **REG-11** — trigger criteria declared.  |
| **INT05R20** | ISO certification **does not** replace building code.            |
| **INT05R21** | IBC **reference** — local code prevails unless project declares. |
| **INT05R22** | NFPA **fire** — pair with local bombeiros requirements.          |
| **INT05R23** | ABNT **primary** for BR technical norms.                         |
| **INT05R24** | Eurocodes **when** EU jurisdiction declared.                     |
| **INT05R25** | Plano Diretor **must** parse zone · indices.                     |
| **INT05R26** | Licenciamento **checklist** per municipality template ref.       |
| **INT05R27** | REG Knowledge Package **versioned**.                             |
| **INT05R28** | REG **syncs** to KGA — norm nodes typed.                         |
| **INT05R29** | Validation reports **retained**.                                 |
| **INT05R30** | Failed REG validation **blocks** normative DEC auto-commit.      |
| **INT05R31** | DOC01 **must** flag jurisdiction gaps in BIR.                    |
| **INT05R32** | AIL constraints **may** reference REG_CR.                        |
| **INT05R33** | AUT **never** self-certifies compliance.                         |
| **INT05R34** | INT02 terrain **may** trigger env licensing — REG-11 handoff.    |
| **INT05R35** | INT03/04 energy **must** align INT05 energy codes.               |
| **INT05R36** | Human RT **required** for license submission.                    |
| **INT05R37** | POST-IT 09 checklist **100%** at publish.                        |
| **INT05R38** | INT05 **subordinate** Constitution · legal system.               |
| **INT05R39** | Human override **logged** · liability explicit.                  |
| **INT05R40** | Deprecated norms **map** successor in catalog.                   |
| **INT05R41** | Multi-municipal project **declare** all jurisdictions.           |
| **INT05R42** | Cross-border **declare** primary regulatory framework.           |
| **INT05R43** | INT05 **compatible** INT01 · INT02 · INT03 · INT04.              |
| **INT05R44** | INT05 **compatible** RIE · DOC01 · DEC01 · DEC03.                |
| **INT05R45** | INT05 **compatible** AUT01–AUT15 — no self-cert.                 |
| **INT05R46** | INT05 **compatible** KGA · MA · IMP04.                           |
| **INT05R47** | REG_COMPAT **mandatory** before RIE Compliance Matrix seal.      |
| **INT05R48** | Feira/pavilhão **venue manual** source_ref required.             |
| **INT05R49** | Certificações **optional** goal — not substitute code.           |
| **INT05R50** | INT05 **does not alter** public contracts — DEV30R12.            |

---

## 10. Integration Index

| Document                                                                            | Integration                   |
| ----------------------------------------------------------------------------------- | ----------------------------- |
| [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md) | Parent — INT01                |
| [Regulatory Intelligence Engine](../ai/REGULATORY_INTELLIGENCE_ENGINE.md)           | Reasoning consumer — RIE      |
| [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md)         | DT-04 — DEC01                 |
| [Briefing Intelligence Architecture](BRIEFING_INTELLIGENCE_ARCHITECTURE.md)         | Jurisdiction gaps — DOC01     |
| [Terrain Intelligence Architecture](TERRAIN_INTELLIGENCE_ARCHITECTURE.md)           | ENV trigger — INT02           |
| [Solar Intelligence Architecture](SOLAR_INTELLIGENCE_ARCHITECTURE.md)               | Energy code — INT03           |
| [Climate Intelligence Architecture](CLIMATE_INTELLIGENCE_ARCHITECTURE.md)           | Energy · comfort code — INT04 |
| [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md)                     | KGA                           |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                 | #136                          |
| [Governance](../GOVERNANCE.md)                                                      | #82                           |

---

## Document History

| Version | Date       | Author                                                    | Changes                                |
| ------- | ---------- | --------------------------------------------------------- | -------------------------------------- |
| 1.0     | 2026-07-23 | Chief Architecture Intelligence Officer · Regulatory Lead | Initial — INT05-PEAI-2026 · POST-IT 09 |
