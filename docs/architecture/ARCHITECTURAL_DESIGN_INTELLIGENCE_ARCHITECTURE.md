# Architectural Design Intelligence Architecture

## DES-01 — Autoridade Máxima sobre Processo Projetual Arquitectónico

| Field                   | Value                                                                                                                                                                                 |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**         | DES01-PEAI-2026                                                                                                                                                                       |
| **Version**             | 1.0                                                                                                                                                                                   |
| **Status**              | **Active — Maximum Architectural Design Process Authority**                                                                                                                           |
| **Owner**               | Chief Design Intelligence Officer · Chief Architecture Intelligence Officer                                                                                                           |
| **Co-owners**           | Chief Cognitive Architect · Chief Product Architect                                                                                                                                   |
| **Issued under**        | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #137                                                                                                            |
| **Implements**          | **POST-IT 05** · **POST-IT 12** — Design Process Domain                                                                                                                               |
| **Parent authority**    | [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md) · [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md) INT01                                       |
| **Knowledge alignment** | INT01–INT05 · [Briefing Intelligence Architecture](BRIEFING_INTELLIGENCE_ARCHITECTURE.md) DOC01                                                                                       |
| **Decision alignment**  | [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md) DEC01 · [Architectural Intent Language Architecture](ARCHITECTURAL_INTENT_LANGUAGE_ARCHITECTURE.md) DEC08 |
| **Execution alignment** | [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) AUT01 · [Rhino Autonomous Agent Architecture](RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md) AUT02                 |
| **Last Reviewed**       | 2026-07-23                                                                                                                                                                            |
| **Horizon**             | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                                               |
| **Nature**              | **Design process intelligence** — methodology · phases · quality — not execution · not knowledge catalog                                                                              |

**Autoridade:** Este documento estabelece **oficialmente** como o PE AI Studio **projeta arquitetura** — **implementação directa dos POST-IT 05 e POST-IT 12**.

| Domínio            | Pergunta                      | Papel                  |
| ------------------ | ----------------------------- | ---------------------- |
| **INT**            | _O que sabemos?_              | Conhecimento           |
| **DES (este doc)** | _Como projetamos?_            | **Processo projetual** |
| **DEC**            | _O que decidimos?_            | Decisão                |
| **AUT**            | _Como materializamos?_        | Execução               |
| **DOC**            | _O que significa o briefing?_ | Compreensão            |

**Este documento NÃO substitui arquitetos.** Formaliza o **processo de projeto** utilizado pelo sistema — com fases, gates, métricas e rastreabilidade.

---

## Distinção inviolável

| Documento                                                                                           | Escopo                                                |
| --------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| **DES-01 (este doc)**                                                                               | Processo projetual completo — levantamento → execução |
| [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md)                 | Conhecimento — INT01                                  |
| [Site Planning Intelligence Architecture](SITE_PLANNING_INTELLIGENCE_ARCHITECTURE.md)               | Implantação · terreno — DES03                         |
| [Computational Design Intelligence Architecture](COMPUTATIONAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) | Design paramétrico — DES02                            |
| [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md)                         | Commitment — DEC01                                    |
| [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                           | Execução CAD — AUT01                                  |

**Regra:** INT **informa** · DES **orquestra processo** · DEC **compromete** · AUT **executa**.

---

## Princípio Arquitetural Oficial

> _"Projeto não é desenho. É processo disciplinado — levantamento, diagnóstico, partido, iteração, compatibilização — formalizado e auditável."_

---

## 1. Objectives

| #      | Objective                                   | Success criterion              |
| ------ | ------------------------------------------- | ------------------------------ |
| **O1** | Formalizar processo projetual completo      | DES phases · gates · artifacts |
| **O2** | Integrar INT knowledge em cada fase         | INT refs per phase             |
| **O3** | Produzir AIL · Decision handoffs            | DEC08 · DEC01 aligned          |
| **O4** | Métricas de qualidade projetual             | DES_QM_*                       |
| **O5** | Human gates em fases críticas               | Constitution compliance        |
| **O6** | Compatibilidade DOC · INT · DEC · AIL · AUT | DES01R46–R50                   |

---

## 2. Scope

| In scope                                      | Out of scope               |
| --------------------------------------------- | -------------------------- |
| Processo levantamento → preparação execução   | Knowledge ontology (INT01) |
| Programa · partido · volumetria · implantação | Site detail (DES03)        |
| Fluxos · setorização · circulações            | Parametric graphs (DES02)  |
| Iteração · avaliação · refinamento            | Style principles (DES06)   |
| Compatibilização · métricas qualidade         | Legal sign-off             |

---

## 3. Processo Completo de Projeto

```
F01 Levantamento
    ↓
F02 Diagnóstico
    ↓
F03 Programa de Necessidades
    ↓
F04 Partido Arquitetônico  ← DEC gate
    ↓
F05 Conceito
    ↓
F06 Estudos Volumétricos
    ↓
F07 Implantação            ← DES03 handoff
    ↓
F08 Fluxos · Setorização · Relações · Circulações
    ↓
F09 Massa Construída
    ↓
F10 Iterações
    ↓
F11 Avaliação
    ↓
F12 Refinamento
    ↓
F13 Compatibilização
    ↓
F14 Preparação para Execução → AUT
```

**DES01R1:** Nenhuma fase **skip** sem Human Review justification.

**DES01R2:** Cada fase **produces** DES artifact — no silent advance.

---

## 4–20. Fases Detalhadas

| Phase                  | ID      | Output                        | INT/DEC ref     |
| ---------------------- | ------- | ----------------------------- | --------------- |
| **Levantamento**       | DES-F01 | Survey register · constraints | INT02 · DOC01   |
| **Diagnóstico**        | DES-F02 | SWOT · opportunities · risks  | INT01 · RA      |
| **Programa**           | DES-F03 | Program matrix · areas        | INT01 · AIL     |
| **Partido**            | DES-F04 | Design strategy statement     | **DEC01 DT-01** |
| **Conceito**           | DES-F05 | Concept narrative · diagrams  | AIL objectives  |
| **Volumetria**         | DES-F06 | Massing options · studies     | AUT02           |
| **Implantação**        | DES-F07 | Site layout                   | **DES03**       |
| **Fluxos**             | DES-F08 | Flow diagrams                 | INT01 concepts  |
| **Setorização**        | DES-F09 | Sector map                    | AIL spaces      |
| **Relações espaciais** | DES-F10 | Adjacency matrix              | AIL relations   |
| **Circulações**        | DES-F11 | Circulation hierarchy         | INT01           |
| **Massa construída**   | DES-F12 | Built mass definition         | AIL elements    |
| **Iterações**          | DES-F13 | Iteration log                 | DES01R15        |
| **Avaliação**          | DES-F14 | Evaluation report             | DEC01 criteria  |
| **Refinamento**        | DES-F15 | Refined design package        | —               |
| **Compatibilização**   | DES-F16 | Clash · discipline sync       | INT-P05         |
| **Prep. execução**     | DES-F17 | Execution handoff             | **AUT01**       |

**DES01R3:** Partido (F04) **requires** DEC01 Decision Record before F05.

**DES01R4:** Implantação (F07) **delegates** site logic to DES03 — not duplicate.

**DES01R5:** Compatibilização (F16) **mandatory** before AUT execution handoff.

---

## 21. Métricas de Qualidade (`DES_QM_*`)

| Metric    | Description                 | Threshold                      |
| --------- | --------------------------- | ------------------------------ |
| **QM-01** | Program compliance          | ≥ 95% area targets             |
| **QM-02** | Circulation efficiency      | dead-end ratio ≤ policy        |
| **QM-03** | Iteration convergence       | score delta < 5% last 2 cycles |
| **QM-04** | Criteria pass rate          | INT_CR + REG_CR                |
| **QM-05** | Decision trace completeness | 100% phases with DEC/AIL ref   |

**DES01R6:** QM fail → return to Refinamento — not AUT handoff.

---

## 22. Mermaid

### 22.1 Design process stack

```mermaid
flowchart TB
    subgraph Knowledge["INT · DOC"]
        DOC01[DOC01 Briefing]
        INT[INT01–05]
    end
    subgraph DES["DES-01 Process"]
        F1[F01–F03 Survey · Program]
        F2[F04–F06 Partido · Massing]
        F3[F07–F11 Site · Flows]
        F4[F12–F17 Refine · AUT prep]
    end
    subgraph Decision["DEC · AIL"]
        DEC01[DEC01]
        AIL[DEC08 AIL]
    end
    subgraph Exec["AUT"]
        AUT01[AUT01 · AUT02]
    end
    DOC01 --> F1
    INT --> F1
    F1 --> F2
    F2 --> DEC01
    DEC01 --> AIL
    AIL --> F3
    F3 --> F4
    F4 --> AUT01
```

### 22.2 Iteration loop

```mermaid
flowchart LR
    EVAL[Avaliação F14] --> MET{QM pass?}
    MET -->|No| REF[Refinamento F15]
    REF --> ITER[Iteração F13]
    ITER --> EVAL
    MET -->|Yes| COMPAT[Compatibilização F16]
```

---

## 23. Rules — DES01R1–DES01R50

| Rule         | Statement                                               |
| ------------ | ------------------------------------------------------- |
| **DES01R1**  | Phase skip **forbidden** without Human Review.          |
| **DES01R2**  | Each phase **produces** artifact.                       |
| **DES01R3**  | Partido **requires** DEC01 before concept.              |
| **DES01R4**  | Implantação **delegates** to DES03.                     |
| **DES01R5**  | Compatibilização **mandatory** before AUT.              |
| **DES01R6**  | QM fail → Refinamento — not AUT.                        |
| **DES01R7**  | DES **does not** replace human architect sign-off.      |
| **DES01R8**  | Program **must** trace to DOC01 objectives.             |
| **DES01R9**  | Partido **must** cite INT01 typology.                   |
| **DES01R10** | Volumetric studies **≥2** alternatives when feasible.   |
| **DES01R11** | Fluxos **must** separate public/private/service.        |
| **DES01R12** | Circulações **must** declare hierarchy.                 |
| **DES01R13** | Setorização **must** map to AIL spaces.                 |
| **DES01R14** | Iteration log **immutable** append-only.                |
| **DES01R15** | Max 5 design iterations auto — then Human Review.       |
| **DES01R16** | Evaluation **must** use INT_CR + REG_CR.                |
| **DES01R17** | Refinement **must** address evaluation gaps.            |
| **DES01R18** | Prep execução **publishes** AIL + DEC bundle.           |
| **DES01R19** | Levantamento **must** include INT02 when site exists.   |
| **DES01R20** | Diagnóstico **must** register risks · opportunities.    |
| **DES01R21** | Massa **must** declare GFA · footprint.                 |
| **DES01R22** | Relations matrix **symmetric** where required.          |
| **DES01R23** | DES process **model-neutral** — not Rhino-specific.     |
| **DES01R24** | AUT02 **consumes** DES-F17 — not earlier phases direct. |
| **DES01R25** | Promotional projects **may** compress F06–F09 — logged. |
| **DES01R26** | Hospitalar **enhanced** flow validation — INT-T05.      |
| **DES01R27** | Retrofit **must** declare existing conditions F01.      |
| **DES01R28** | LLM **never** skips DEC for partido.                    |
| **DES01R29** | DES artifacts **versioned** semver.                     |
| **DES01R30** | Phase transitions **logged**.                           |
| **DES01R31** | Human gate L4+ at F04 · F16 · F17 default.              |
| **DES01R32** | DES01 **subordinate** Constitution · INT05.             |
| **DES01R33** | Style exploration **references** DES06 — not copy.      |
| **DES01R34** | Computational iteration **references** DES02.           |
| **DES01R35** | Site implant **references** DES03.                      |
| **DES01R36** | POST-IT 05 + 12 checklist **100%** at publish.          |
| **DES01R37** | DES **never** invents program silently — DOC01.         |
| **DES01R38** | Conflicting program vs norm → DEC DT-04.                |
| **DES01R39** | Quality metrics **published** every F14.                |
| **DES01R40** | Failed compatibilização **blocks** F17.                 |
| **DES01R41** | DES01 **compatible** DOC01 · INT01–05.                  |
| **DES01R42** | DES01 **compatible** DEC01 · DEC08.                     |
| **DES01R43** | DES01 **compatible** AUT01 · AUT02 · AUT15.             |
| **DES01R44** | DES01 **compatible** DES02 · DES03 · DES06.             |
| **DES01R45** | DES01 **does not alter** public contracts — DEV30R12.   |
| **DES01R46** | INT informs · DES processes — boundary inviolable.      |
| **DES01R47** | DEC commits · DES does not override post-DEC.           |
| **DES01R48** | AUT executes · DES does not CAD directly.               |
| **DES01R49** | AIL **canonical** handoff format F17.                   |
| **DES01R50** | Retention permanent — design process audit.             |

---

## Integration Index

| Document                                                                                            | Integration       |
| --------------------------------------------------------------------------------------------------- | ----------------- |
| [Architecture Intelligence Architecture](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md)                 | Knowledge — INT01 |
| [Site Planning Intelligence Architecture](SITE_PLANNING_INTELLIGENCE_ARCHITECTURE.md)               | F07 — DES03       |
| [Computational Design Intelligence Architecture](COMPUTATIONAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) | Iteration — DES02 |
| [Architectural Style Intelligence Architecture](ARCHITECTURAL_STYLE_INTELLIGENCE_ARCHITECTURE.md)   | Concept — DES06   |
| [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md)                         | F04 — DEC01       |
| [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                           | F17 — AUT01       |
| [Governance](../GOVERNANCE.md)                                                                      | #83               |

---

## Document History

| Version | Date       | Author                            | Changes                                     |
| ------- | ---------- | --------------------------------- | ------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Design Intelligence Officer | Initial — DES01-PEAI-2026 · POST-IT 05 · 12 |
