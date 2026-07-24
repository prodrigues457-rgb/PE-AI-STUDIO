# Reasoning Architecture

## Arquitetura Cognitiva de Raciocínio — PE AI Studio

| Field                      | Value                                                                                          |
| -------------------------- | ---------------------------------------------------------------------------------------------- |
| **Document ID**            | RA-PEAI-2026                                                                                   |
| **Version**                | 1.0                                                                                            |
| **Status**                 | **Active — Maximum Reasoning Architecture Authority**                                          |
| **Owner**                  | Chief AI Architect                                                                             |
| **Co-owners**              | CTO · Chief Software Architect                                                                 |
| **Issued under**           | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                            |
| **Parent authority**       | [Constitution](../00_Constitution.md) · [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)    |
| **Process companion**      | [AI Cognitive Architecture](../ai/AI_COGNITIVE_ARCHITECTURE.md) — pipeline inferencial interno |
| **Knowledge companion**    | [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md) — evidências, claims           |
| **Memory companion**       | [Memory Architecture](MEMORY_ARCHITECTURE.md) — retrieval, learning                            |
| **Coordination companion** | [Orchestration Intelligence Engine](../ai/ORCHESTRATION_INTELLIGENCE_ENGINE.md)                |
| **Last Reviewed**          | 2026-07-23                                                                                     |
| **Horizon**                | Permanent — evolves via versioned amendment only                                               |
| **Nature**                 | **Cognitive reasoning architecture** — not LLM, not model, not prompt engineering              |

**Autoridade:** Este documento é a **autoridade máxima sobre como o PE AI Studio transforma conhecimento em decisões justificáveis**. Define **tipos de raciocínio**, **ciclo cognitivo**, **colaboração entre motores**, **confiança** e **Reasoning Graph** — sem prescrever modelos de IA ou LLMs.

**Distinção inviolável:**

| Documento                                                                   | Pergunta                                                | Escopo                                                |
| --------------------------------------------------------------------------- | ------------------------------------------------------- | ----------------------------------------------------- |
| **Reasoning Architecture (este doc)**                                       | _Como raciocinar de forma justificável e reproduzível?_ | Hipóteses, evidências, trade-offs, Reasoning Graph    |
| [AI Cognitive Architecture](../ai/AI_COGNITIVE_ARCHITECTURE.md)             | _Como a IA processa inferência passo a passo?_          | Parsing, hypothesis layers, conversational refinement |
| [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                         | _Como o sistema integrado opera?_                       | Reasoning Model §9 summary, collaboration             |
| [Orchestration](../ai/ORCHESTRATION_INTELLIGENCE_ENGINE.md)                 | _Quem activa motores no raciocínio?_                    | Engine Session, fan-in/fan-out                        |
| [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md) | _Como comprometer após raciocínio?_                     | MCDA · trade-offs · commitment — DEC01                |

---

## Princípio Fundamental

Conhecimento **não produz** decisões.  
**Raciocínio produz decisões.**

O PE AI Studio **não responde apenas perguntas**. **Constrói linhas de raciocínio.**

Cada decisão deverá possuir **justificativa explícita**.  
Cada conclusão deverá ser **reproduzível**.  
Todo raciocínio deverá ser **rastreável**.

---

## Princípio Arquitetural Oficial

> _"O valor do PE AI Studio não está nas respostas que produz. Está na qualidade, rastreabilidade e explicabilidade do raciocínio que conduz a essas respostas."_

---

## Official Artifacts

| Artefacto                         | Definição                                                    |
| --------------------------------- | ------------------------------------------------------------ |
| **Reasoning Session**             | Sessão raciocínio activa — intent, motores, fase do ciclo    |
| **Reasoning Trace**               | Rastreio ordenado — passos, hipóteses, evidências, confiança |
| **Hypothesis Graph**              | Grafo hipóteses — alternativas, relações, estado             |
| **Evidence Chain**                | Cadeia evidência — Source → Claim → Hypothesis → Decision    |
| **Constraint Matrix**             | Matriz restrições — origem, severidade, satisfação           |
| **Decision Tree**                 | Árvore decisão — opções, critérios, folhas recomendadas      |
| **Trade-off Analysis**            | Análise trade-offs — dimensões, pesos, explícito             |
| **Confidence Report**             | Relatório confiança — L0–L5 por conclusão                    |
| **Reasoning Audit**               | Auditoria — reproduzibilidade, proveniência, gaps            |
| **Reasoning Architecture Report** | Relatório consolidado — saúde raciocínio projecto            |

---

## Official Reasoning Cycle

Ciclo cognitivo oficial do raciocínio:

```
Intent
    ↓
Context
    ↓
Memory Retrieval
    ↓
Knowledge Retrieval
    ↓
Hypothesis Generation
    ↓
Evidence Collection
    ↓
Constraint Analysis
    ↓
Multi-engine Collaboration
    ↓
Evaluation
    ↓
Decision
    ↓
Validation
    ↓
Learning
```

---

## Official Reasoning Graph

O **Reasoning Graph** conecta raciocínio a decisão — [Knowledge Graph](../ai/KNOWLEDGE_GRAPH.md) — node type `REA_*`:

```
Intent
    ↓
Context
    ↓
Memory
    ↓
Knowledge
    ↓
Hypotheses
    ↓
Evidence
    ↓
Constraints
    ↓
Alternatives
    ↓
Decision
    ↓
Validation
    ↓
Learning
```

**Regra:** todo Decision node **requer** ≥1 Hypothesis + Evidence Chain — ReR2, ReR3.

**Relação Cognitive Graph:** `cog:Reasoning` → `REA_*` subgraph — [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md).

---

## Official Confidence Levels

Todo resultado **declara** nível de confiança:

| Level  | Name            | Meaning                                 | Typical use                |
| ------ | --------------- | --------------------------------------- | -------------------------- |
| **L0** | Unknown         | Insufficient evidence — cannot conclude | Block high-consequence act |
| **L1** | Weak Evidence   | Single weak source or inference         | Exploration only           |
| **L2** | Plausible       | Corroborated inference, not confirmed   | Internal design iteration  |
| **L3** | Supported       | Multiple sources or engine synthesis    | Design proposal            |
| **L4** | Strong Evidence | Sourced + cross-engine agreement        | Client deliverable         |
| **L5** | Verified        | Human confirmed or normative proof      | Approval, regulatory       |

**Regra ReR6:** conclusão sem nível declarado = **inválida** para entrega externa.

Mapping to numeric confidence (KGA): L0 `<0.4` · L1 `0.4–0.59` · L2 `0.6–0.74` · L3 `0.75–0.84` · L4 `0.85–0.94` · L5 `≥0.95` or human verified.

---

## 1. Mission

A missão da Reasoning Architecture é definir **oficialmente** como o PE AI Studio **raciocina**, **compara alternativas**, **resolve conflitos**, **justifica decisões** e **aprende** continuamente a partir das evidências disponíveis.

Não descrevemos modelos de IA nem LLMs. Descrevemos **arquitectura cognitiva de raciocínio** — hipóteses explícitas, evidências rastreáveis, trade-offs visíveis, colaboração multi-motor.

**Objectivos:**

1. Toda decisão com hipótese e justificativa
2. Raciocínio reproduzível — Reasoning Trace completo
3. Vinte tipos de raciocínio mapeados a motores
4. Colaboração multi-motor para decisão única
5. Confiança L0–L5 — nunca certeza falsa
6. Validação antes de decisão registada
7. Learning fechando ciclo com Memory Architecture

---

## 2. Vision

**Visão:** Qualquer stakeholder pode **reproduzir** o raciocínio que levou a uma recomendação — desde intent até evidências — e **confiar** no nível de confiança declarado, sabendo onde incerteza permanece.

| Dimensão            | Estado alvo                                |
| ------------------- | ------------------------------------------ |
| **Explainability**  | Reasoning Trace + Decision Tree on demand  |
| **Reproducibility** | Same inputs → same trace structure         |
| **Collaboration**   | Multi-engine fan-in transparent            |
| **Honesty**         | L0/L1 never sold as L4                     |
| **Learning**        | Every validated decision → Learning Record |
| **Human gate**      | L5 for approvals — Constitution            |

---

## 3. Reasoning Principles

### 3.1 Core principles (ReP1–12)

| ID        | Princípio                                        |
| --------- | ------------------------------------------------ |
| **ReP1**  | **Knowledge ≠ decision** — raciocínio transforma |
| **ReP2**  | **Explicit reasoning lines** — não resposta órfã |
| **ReP3**  | **Hypothesis-first** — toda decisão tem hipótese |
| **ReP4**  | **Evidence-bound** — hipótese ligada a evidência |
| **ReP5**  | **Provenance chain** — evidência com origem      |
| **ReP6**  | **Explicit trade-offs** — multi-objective honest |
| **ReP7**  | **Reproducible** — Reasoning Trace suficiente    |
| **ReP8**  | **Confidence declared** — L0–L5 sempre           |
| **ReP9**  | **Collaborative** — multi-engine — nunca silo    |
| **ReP10** | **Human decides** — IA recomenda — L5 human      |
| **ReP11** | **Validate before register**                     | Validation gate      |
| **ReP12** | **Learn from outcome**                           | Learning closes loop |

### 3.2 Regras Obrigatórias (Invioláveis)

| ID       | Regra                                              |
| -------- | -------------------------------------------------- |
| **ReR1** | **Toda decisão deve possuir hipótese**             |
| **ReR2** | **Toda hipótese deve possuir evidências**          |
| **ReR3** | **Toda evidência deve possuir proveniência**       |
| **ReR4** | **Todo trade-off deve ser explícito**              |
| **ReR5** | **Todo raciocínio deve ser reproduzível**          |
| **ReR6** | **Toda conclusão deve possuir nível de confiança** |
| **ReR7** | **Nenhum motor pode tomar decisões isoladamente**  |

### 3.3 Deterministic vs probabilistic reasoning

| Mode              | When                                             | Confidence                   |
| ----------------- | ------------------------------------------------ | ---------------------------- |
| **Deterministic** | Regulatory rule, arithmetic, normative threshold | L4–L5 when sourced           |
| **Probabilistic** | Simulation bands, inference, prediction          | L1–L3 — uncertainty explicit |
| **Hybrid**        | Compliance + performance trade-off               | Per-component level          |

Never present probabilistic output as deterministic — ReP8.

---

## 4. Reasoning Model

**Função:** Modelo integrado de raciocínio no sistema cognitivo.

### 4.1 Reasoning in the cognitive stack

```
[Cognitive Architecture] Intent → Context → Planning
    → [Reasoning Architecture] THIS — hypothesis to decision
    → [Validation] → [Memory Update]
    → [Communication / ArchViz] — package only, not reason
```

### 4.2 Reasoning Session

| Field                   | Descrição                               |
| ----------------------- | --------------------------------------- |
| **Session ID**          | Links Orchestration + Cognitive Session |
| **Intent**              | REA_Intent node                         |
| **Active hypotheses**   | Hypothesis Graph roots                  |
| **Engines active**      | ENG-XX participating                    |
| **Phase**               | Cycle step 1–12                         |
| **Human gates pending** | Hard stops                              |

### 4.3 Reasoning modes

| Mode                     | Description                        | Trigger               |
| ------------------------ | ---------------------------------- | --------------------- |
| **Single-engine**        | One domain — e.g. regulatory check | Task-scoped pipeline  |
| **Multi-engine fan-out** | Parallel slices                    | Domain question       |
| **Multi-engine fan-in**  | Synthesis                          | Cross-domain decision |
| **Iterative**            | Hypothesis refine loop             | Design exploration    |
| **Collaborative**        | Human-in-loop each iteration       | Approval gates        |

### 4.4 Incremental vs one-shot decisions

| Type                    | Pattern                                          |
| ----------------------- | ------------------------------------------------ |
| **Incremental**         | Series of small decisions — Decision Chain grows |
| **One-shot**            | Single gate — full Reasoning Trace at once       |
| **Reversible proposal** | Hypothesis until L5 human                        |

---

## 5. Types of Reasoning

**Função:** Vinte tipos oficiais — mapeamento motor.

| Type                | Primary owner                     | ENG            | Question example                                     |
| ------------------- | --------------------------------- | -------------- | ---------------------------------------------------- |
| **Deductive**       | Regulatory IE                     | ENG-03         | _Does layout comply with egress rule X?_             |
| **Inductive**       | Simulation IE                     | ENG-23         | _Pattern from scenarios suggests overheating risk?_  |
| **Abductive**       | Design / Creativity IE            | ENG-20, ENG-25 | _Best explanation for brief constraints?_            |
| **Analogical**      | Creativity IE                     | ENG-25         | _What cross-domain analogy fits program?_            |
| **Spatial**         | Spatial IE                        | ENG-11         | _Optimal zoning for flow and program?_               |
| **Geometric**       | Rhino IE                          | ENG-40         | _Is geometry constructible as modeled?_              |
| **Visual**          | ArchViz IE                        | ENG-60         | _Does frame communicate design intent?_              |
| **Temporal**        | Orchestration / Twin              | ENG-05, ENG-24 | _Sequence valid across phases?_                      |
| **Causal**          | Simulation / Environmental        | ENG-23, ENG-15 | _If orientation changes, what causes comfort shift?_ |
| **Constraint**      | Regulatory + Domain               | ENG-03, ENG-02 | _Which constraints bind?_                            |
| **Multi-objective** | Orchestration synthesis           | ENG-05         | _Cost vs carbon vs experience Pareto?_               |
| **Design**          | Design IE                         | ENG-20         | _Approve concept A vs B?_                            |
| **Engineering**     | Engineering IE                    | ENG-50         | _Fabrication package viable?_                        |
| **Regulatory**      | Regulatory IE                     | ENG-03         | _Permit pathway clear?_                              |
| **Economic**        | Cost IE                           | ENG-14         | _Value engineering options?_                         |
| **Sustainability**  | Sustainability IE                 | ENG-13         | _Performance vs targets?_                            |
| **Human-centered**  | Human Experience IE               | ENG-22         | _Experience goals met?_                              |
| **Computational**   | CDIE                              | ENG-30         | _Parametric system satisfies constraints?_           |
| **Parametric**      | GHIE / PIF                        | ENG-31, ENG-06 | _Parameter space valid?_                             |
| **Strategic**       | Design Philosophy + Orchestration | ENG-17, ENG-05 | _Aligns with project strategy?_                      |

Motors **own** reasoning type in domain — **synthesize** via Orchestration fan-in.

---

## 6. Hypothesis Generation

**Função:** Geração de hipóteses — ReR1 foundation.

### 6.1 Hypothesis structure

| Field                  | Required                               |
| ---------------------- | -------------------------------------- |
| **Hypothesis ID**      | REA_Hypothesis/*                       |
| **Statement**          | Testable proposition                   |
| **Type**               | Reasoning type(s)                      |
| **Parent intent**      | REA_Intent                             |
| **Alternatives**       | Sibling hypotheses                     |
| **Initial confidence** | L0–L5                                  |
| **Status**             | open · supported · rejected · selected |

### 6.2 Generation sources

| Source                 | Mechanism              |
| ---------------------- | ---------------------- |
| Briefing + Domain      | Abductive / Design     |
| Engine analysis        | Domain hypothesis      |
| Creativity exploration | Analogical / divergent |
| Simulation             | Inductive pattern      |
| Regulatory scan        | Deductive / Constraint |
| Human proposal         | L5 seed hypothesis     |

### 6.3 Hypothesis Graph

Nodes: Hypotheses. Edges: `alternative_to`, `refines`, `contradicts`, `supports`.

```
H1: North orientation optimal — LTIE, ENVIE
H2: East orientation optimal — LTIE, ENVIE
    alternative_to(H1, H2)
```

### 6.4 Comparison of alternatives

| Step | Action                                             |
| ---- | -------------------------------------------------- |
| 1    | Enumerate alternatives — min 2 for decisions       |
| 2    | Same evidence standard per alternative             |
| 3    | Constraint Matrix per alternative                  |
| 4    | Trade-off Analysis                                 |
| 5    | Confidence Report per alternative                  |
| 6    | Recommendation — not decision — L3 max until human |

---

## 7. Evidence Evaluation

**Função:** Evidências para hipóteses — ReR2, ReR3.

### 7.1 Evidence types

| Type                 | Source              | Typical level |
| -------------------- | ------------------- | ------------- |
| **Normative**        | Regulatory document | L4–L5         |
| **Measured**         | Simulation output   | L3–L4         |
| **Sourced document** | Brief, study        | L3–L4         |
| **Engine synthesis** | ENG-XX Report       | L2–L3         |
| **Inference**        | Reasoning step      | L1–L2         |
| **Analogical**       | CIIE                | L1–L2         |
| **Human testimony**  | Confirmed           | L5            |

### 7.2 Evidence Chain artifact

Aligned [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md) — links REA_Hypothesis:

```
Source → Extraction → Claim → supports → REA_Hypothesis → REA_Decision
```

### 7.3 Evidence collection workflow

```
Knowledge Retrieval (semantic)
    → Memory Retrieval (episodic context)
    → Engine Reports (domain evidence)
    → Simulation slices (measured)
    → Regulatory nodes (normative)
    → Aggregate Evidence Chain per hypothesis
```

### 7.4 Sufficiency rules

| Decision tier        | Min evidence               | Min confidence |
| -------------------- | -------------------------- | -------------- |
| Internal exploration | 1 source                   | L2             |
| Design proposal      | 2+ sources or engines      | L3             |
| Client deliverable   | Cross-engine + limitations | L4             |
| Human approval       | Explicit human L5          | L5             |

---

## 8. Constraint Analysis

**Função:** Restrições que bound raciocínio.

### 8.1 Constraint Matrix structure

| Column               | Content                            |
| -------------------- | ---------------------------------- |
| **Constraint ID**    | core:Constraint or norm ref        |
| **Source**           | Regulatory, brief, physics, budget |
| **Severity**         | hard · soft · preference           |
| **Hypothesis A**     | satisfied / violated / unknown     |
| **Hypothesis B**     | …                                  |
| **Engine authority** | ENG-XX                             |

### 8.2 Constraint reasoning types

**Constraint Reasoning** = Deductive + Regulatory + Domain overlay — hard constraints **cannot** be traded away without explicit waiver + human.

### 8.3 Conflict resolution in reasoning

| Conflict             | Resolution path                        |
| -------------------- | -------------------------------------- |
| Evidence contradicts | Surface — contradicts edge — block L4+ |
| Engine disagreement  | Trade-off Analysis + human             |
| Norm vs design       | Regulatory wins hard — or waiver L5    |
| Stale evidence       | Invalidate — re-reason                 |

Orchestration **blocks** fan-in synthesis until conflicts declared resolved or accepted.

---

## 9. Decision Model

**Função:** Da avaliação à decisão registada.

### 9.1 Evaluation phase

| Input                       | Output                         |
| --------------------------- | ------------------------------ |
| Hypothesis Graph + Evidence | Scored alternatives            |
| Constraint Matrix           | Feasible set                   |
| Trade-off Analysis          | Pareto / weighted view         |
| Confidence Report           | L0–L5 per option               |
| **Recommendation**          | Preferred option — IA — L3 max |

### 9.2 Decision artifact

```
REA_Decision {
  question, selected_hypothesis_id,
  alternatives_considered[],
  evidence_chain_ids[],
  trade_off_ref, confidence_level,
  participating_engines[], recommendation_only: bool
}
```

Human approval → Project Brain immutable — L5 — [Cognitive Architecture §11](COGNITIVE_ARCHITECTURE.md).

### 9.3 Decision Tree artifact

Visual/logical tree — options, criteria, leaves — exported for COMIE Decision Package.

### 9.4 Multi-objective decisions

| Dimension        | Typical engine                               |
| ---------------- | -------------------------------------------- |
| Experience       | HXIE                                         |
| Performance      | SIMIE, SUSIE                                 |
| Cost             | Cost IE                                      |
| Compliance       | Regulatory                                   |
| Constructibility | EIE, CONIE                                   |
| Communication    | COMIE — **packages** — does not alter scores |

**Trade-off Analysis** mandatory — ReR4 — weights explicit or Pareto frontier shown.

### 9.5 Collaborative decisions

Multiple engines contribute slices — Orchestration **synthesizes** — single REA_Decision node — Engine Collaboration Map attached.

---

## 10. Explainability

**Função:** Explicabilidade oficial — ReR5.

### 10.1 Explainability layers

| Layer          | Artifact                         | Audience            |
| -------------- | -------------------------------- | ------------------- |
| **Summary**    | Recommendation + confidence      | Client              |
| **Structured** | Decision Tree + Trade-off        | Board               |
| **Full**       | Reasoning Trace + Evidence Chain | Architect / auditor |
| **Technical**  | Engine Reports + SIMIE data      | Engineer            |

COMIE **translates** — never alters reasoning facts — CoR4.

### 10.2 Reasoning Trace (official structure)

| Step | Content                    |
| ---- | -------------------------- |
| n    | Intent restatement         |
| n+1  | Retrieved knowledge IDs    |
| n+2  | Hypothesis generated       |
| n+3  | Evidence collected         |
| n+4  | Constraint check           |
| n+5  | Engine ENG-XX contribution |
| n+6  | Evaluation                 |
| n+7  | Conclusion + confidence    |

### 10.3 Reproducibility

Reproducibility = given **same** Intent + Context snapshot + KG snapshot → **same Reasoning Graph structure** (confidence may update with new evidence).

Reasoning Audit verifies: all steps present, evidence complete, confidence justified.

### 10.4 Uncertainty honesty

| Forbidden                   | Required                   |
| --------------------------- | -------------------------- |
| Omit L0/L1 in external docs | Limitations section        |
| Single-source L4            | Corroboration or downgrade |
| Hide engine disagreement    | Trade-off explicit         |

---

## 11. Validation

**Função:** Validação antes de decisão registada — ReP11.

### 11.1 Validation checks

| Check                       | Validator    |
| --------------------------- | ------------ |
| Hypothesis present          | ReR1         |
| Evidence sufficient         | ReR2         |
| Provenance complete         | ReR3         |
| Trade-offs documented       | ReR4         |
| Trace complete              | ReR5         |
| Confidence declared         | ReR6         |
| Multi-engine when required  | ReR7         |
| Regulatory hard constraints | ENG-03       |
| Human gate when L5 required | Constitution |

### 11.2 Validation vs reasoning

|              | Reasoning                  | Validation               |
| ------------ | -------------------------- | ------------------------ |
| **Produces** | Hypotheses, recommendation | Pass/fail                |
| **Creative** | Yes — exploration          | No — verify              |
| **Owner**    | Engines + Orchestration    | Validation Graph + human |

### 11.3 Reasoning Audit

Pre-delivery checklist:

- [ ] Reasoning Trace ID linked
- [ ] All hypotheses have evidence or marked L0
- [ ] Constraint Matrix complete
- [ ] No orphan conclusions
- [ ] Confidence Report matches claims

---

## 12. Runtime Interaction

**Função:** Boundary raciocínio cognitivo ↔ plataforma — **not LLM**.

### 12.1 Runtime mapping (conceptual)

```
User intent (Rhino/API/dialogue)
    → Orchestration activates Reasoning Session
    → Context + Memory + KG retrieval
    → Engine reasoning slices (rules + analysis + optional AI assist)
    → Fan-in synthesis (Orchestration)
    → Reasoning Trace persisted (KG)
    → Validation → Human gate → Decision register
```

**AI models** (platform layer) may **assist** text generation or pattern suggestion — **never** replace Reasoning Graph — [AI Platform Architecture](../AI_PLATFORM_ARCHITECTURE.md).

### 12.2 What runtime MUST persist

- Reasoning Trace
- Hypothesis Graph snapshot
- Evidence Chain IDs
- Confidence Report
- Engine participation record

### 12.3 What runtime MUST NOT do

- Return answer without Reasoning Trace
- Auto-register L5 decision
- Skip Validation for client-facing
- Let single engine emit final decision without Orchestration

---

## 13. Computational Workflow

**Função:** Raciocínio no pipeline Rhino · GH · engines.

### 13.1 Parametric reasoning path

```
PIF strategy → CDIE constraints → GHIE parameter space
    → REA_Hypothesis (parametric alternatives)
    → SIMIE validation (if performance-bound)
    → RIE geometry check
    → Evaluation → human bake gate
```

### 13.2 Rhino workspace reasoning

Geometric Reasoning in RIE — constructibility, layer semantics — **feeds** Engineering Reasoning — não substitui EIE.

### 13.3 Simulation-informed reasoning

SIMIE coordinates slices — **Inductive + Causal** — outputs with tier honesty — L2–L3 unless calibrated L4.

---

## 14. Workflow

**Função:** Workflow oficial de raciocínio.

### 14.1 Standard reasoning workflow

```
[1] Intent captured (REA_Intent)
[2] Context + Memory + Knowledge retrieval
[3] Hypothesis Generation (Hypothesis Graph)
[4] Evidence Collection (per hypothesis)
[5] Constraint Analysis (Constraint Matrix)
[6] Multi-engine Collaboration (fan-out/in)
[7] Evaluation + Trade-off Analysis
[8] Confidence Report
[9] Recommendation (L3 max IA)
[10] Validation
[11] Human Decision (L5 if approval)
[12] Learning Record → Memory Update
[13] Reasoning Architecture Report (milestone)
```

### 14.2 Multi-engine collaboration workflow (official)

Exemplo — _"Is this lobby design acceptable?"_

```
Intent → Context
    → Parallel:
        HXIE  (Human-centered) — experience hypothesis
        MIE   (Material) — material feasibility evidence
        LTIE  (Lighting) — visual comfort evidence
        ACOIE (Acoustics) — acoustic comfort evidence
        SIMIE (Simulation) — inductive performance band
        REG   (Regulatory) — egress / accessibility hard
        EIE   (Engineering) — detail constructibility (if detailed)
        CONIE (Construction) — sequence impact (if phase)
    → Orchestration fan-in synthesis
        → COMIE (Communication) — packages for audience — post-decision
        → AVIE (ArchViz) — illustrates selected option — post-hypothesis
    → Trade-off Analysis
    → REA_Decision recommendation
    → Validation → Human gate
```

**Order of contribution** (logical, often parallel):

```
Human Experience → Material → Lighting → Acoustics → Simulation
    → Regulatory → Engineering → Construction
    → Synthesis → Communication → ArchViz (downstream packaging / illustration)
```

COMIE and AVIE **do not** alter reasoning scores — **translate and illustrate** validated reasoning.

### 14.3 Task-scoped short reasoning

_"Compliance only"_ → Regulatory deductive path — minimal trace still required — ReR5.

---

## 15. Rules

### Regras de Raciocínio (ReR1–7 + operacionais)

| ID        | Regra                                      |
| --------- | ------------------------------------------ |
| **ReR1**  | Decisão com hipótese                       |
| **ReR2**  | Hipótese com evidências                    |
| **ReR3**  | Evidência com proveniência                 |
| **ReR4**  | Trade-off explícito                        |
| **ReR5**  | Raciocínio reproduzível                    |
| **ReR6**  | Confiança L0–L5 declarada                  |
| **ReR7**  | Sem decisão isolada por motor              |
| **ReR8**  | Reasoning Session obrigatória — multi-step |
| **ReR9**  | Validation antes de Decision register      |
| **ReR10** | Recommendation ≠ Decision                  |
| **ReR11** | Human L5 para approval                     |
| **ReR12** | Reasoning Trace imutável após seal         |
| **ReR13** | Learning após Validation pass              |
| **ReR14** | ArchViz/COMIE downstream only              |

---

## 16. Constraints

| Constraint                         | Descrição                      |
| ---------------------------------- | ------------------------------ |
| **No LLM as reasoning authority**  | This doc — cognitive not model |
| **No orphan answer**               | ReR5                           |
| **No decision without hypothesis** | ReR1                           |
| **No L4 without evidence depth**   | ReR2                           |
| **Constitution**                   | Human authorship               |
| **Orchestration**                  | Fan-in mandatory multi-domain  |
| **CaR1 alignment**                 | No isolated engine             |

---

## 17. Anti-Patterns

| Anti-pattern               | Porquê errado  | Correctivo           |
| -------------------------- | -------------- | -------------------- |
| **Answer without trace**   | ReR5 violation | Reasoning Trace      |
| **Single engine decides**  | ReR7           | Orchestration fan-in |
| **Hidden trade-off**       | ReR4           | Trade-off Analysis   |
| **False certainty**        | ReR6           | L0–L5 honest         |
| **Chatbot conclusion**     | No hypothesis  | Hypothesis Graph     |
| **Evidence-free design**   | ReR2           | Evidence Chain       |
| **Render drives decision** | AVIE upstream  | AVIE downstream      |
| **COMIE alters facts**     | CoR4           | Package only         |
| **Norm guessed**           | KGR4           | Regulatory sourced   |
| **Skip validation**        | ReR9           | Validation gate      |

---

## 18. Future Evolution

| Horizon                              | Capability                    |
| ------------------------------------ | ----------------------------- |
| **Reasoning Graph UI**               | Interactive trace explorer    |
| **Auto Hypothesis Graph**            | AI-assisted — human validate  |
| **Confidence calibration**           | Outcome vs predicted L        |
| **Cross-project reasoning patterns** | Organizational — governed     |
| **Real-time fan-in**                 | Live engine collaboration map |

**Frozen:** ReP1–12, ReR1–14, Reasoning cycle, Reasoning Graph schema, L0–L5 levels, multi-engine collaboration model.

---

## 19. Integration

**Função:** Integrações **obrigatórias**.

### 19.1 Architecture integrations

| Documento                                                                           | Integração                                  |
| ----------------------------------------------------------------------------------- | ------------------------------------------- |
| [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                                 | Parent — Reasoning Model §9, Decision Model |
| [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md)                     | Evidence, Claims, USG                       |
| [Memory Architecture](MEMORY_ARCHITECTURE.md)                                       | Retrieval, Learning                         |
| [AI Cognitive Architecture](../ai/AI_COGNITIVE_ARCHITECTURE.md)                     | Process pipeline                            |
| [Orchestration Intelligence Engine](../ai/ORCHESTRATION_INTELLIGENCE_ENGINE.md)     | Session, fan-in/out                         |
| [Multi-Agent Orchestration Architecture](MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md) | Agent collaboration, consensus, ACO Graph   |
| [PE AI Studio Operating System](PE_AI_STUDIO_OPERATING_SYSTEM.md)                   | OS execution, Operating Graph               |
| [AI Platform Architecture](../AI_PLATFORM_ARCHITECTURE.md)                          | Runtime boundary                            |

### 19.2 Engine reasoning ownership

All ENG-XX in [AI Stack Index](../ai/AI_STACK_INDEX.md) — §5 Types of Reasoning mapping.

Key collaboration chain owners:

| Engine            | Reasoning contribution  |
| ----------------- | ----------------------- |
| HXIE ENG-22       | Human-centered          |
| MIE ENG-18        | Material science        |
| LTIE ENG-19       | Lighting phenomenon     |
| ACOIE ENG-21      | Acoustics               |
| EIE ENG-50        | Engineering             |
| SIMIE ENG-23      | Simulation coordination |
| Regulatory ENG-03 | Compliance              |
| CONIE ENG-51      | Construction            |
| COMIE ENG-26      | Communication packaging |
| AVIE ENG-60       | Visual illustration     |

### 19.3 Operational interface

| Interface       | Reasoning type             |
| --------------- | -------------------------- |
| **Rhino**       | Geometric                  |
| **Grasshopper** | Parametric / Computational |

### 19.4 Ownership matrix

| Topic                                  | Owner                        |
| -------------------------------------- | ---------------------------- |
| **Reasoning architecture (cognitive)** | **RA (this doc)**            |
| **Reasoning Graph schema**             | **RA** (stored KG)           |
| **Cognitive Graph**                    | Cognitive Architecture       |
| **Evidence Chain schema**              | KGA                          |
| **Reasoning Trace in session**         | Orchestration + RA           |
| **Confidence L0–L5**                   | **RA**                       |
| **Process inference layers**           | AI Cognitive Architecture    |
| **Human L5 approval**                  | Project Brain / Constitution |

---

## 20. Epílogo

Respostas são commodities. **Raciocínio justificável** é o diferencial do PE AI Studio.

Quando um cliente pergunta _"porque esta solução?"_, o sistema não devolve marketing — devolve **Reasoning Trace**, **Evidence Chain**, **Trade-off Analysis** e **Confidence Report** — honestos sobre o que sabe e o que não sabe.

Cada motor contribui **a sua especialidade** — experiência humana, material, luz, som, simulação, norma, engenharia, obra — e a Orquestração **compõe** uma linha de raciocínio única, rastreável, reproduzível. A comunicação e a visualização **servem** esse raciocínio — nunca o substituem.

> _"O valor do PE AI Studio não está nas respostas que produz. Está na qualidade, rastreabilidade e explicabilidade do raciocínio que conduz a essas respostas."_

---

## Document History

| Version | Date       | Author             | Changes                                       |
| ------- | ---------- | ------------------ | --------------------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Reasoning Architecture — RA-PEAI-2026 |

## Related Documents

| Document                                                                                                         | Relationship                                    |
| ---------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- |
| [Briefing Intelligence Architecture](BRIEFING_INTELLIGENCE_ARCHITECTURE.md)                                      | Briefing inference · cognitive pipeline — DOC01 |
| [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                                        | Execution validation · evidence — AUT01         |
| [OpenAI Cognitive Runtime Architecture](OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md)                                | Inference runtime · model outputs — AUT14       |
| [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                                                              | System parent — Reasoning Model §9              |
| [Memory Architecture](MEMORY_ARCHITECTURE.md)                                                                    | Retrieval, Learning                             |
| [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md)                                                  | Evidence, semantic                              |
| [AI Cognitive Architecture](../ai/AI_COGNITIVE_ARCHITECTURE.md)                                                  | Process companion                               |
| [Orchestration Intelligence Engine](../ai/ORCHESTRATION_INTELLIGENCE_ENGINE.md)                                  | Multi-engine coordination                       |
| [Multi-Agent Orchestration Architecture](MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md)                              | Agent collaboration — consensus, modes A–F      |
| [PE AI Studio Operating System](PE_AI_STUDIO_OPERATING_SYSTEM.md)                                                | Reasoning Manager, OS cycle                     |
| [Rhino Context Synchronization Architecture](../development/RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)       | Context model for reasoning — DEV07             |
| [Grasshopper Platform Architecture](../development/GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                         | Parametric graph context — DEV08                |
| [Grasshopper Definition Model](../development/GRASSHOPPER_DEFINITION_MODEL.md)                                   | GDM — structural — DEV09                        |
| [Parametric Semantic Graph Architecture](../development/PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)               | PSG — reasoning input — DEV10                   |
| [Grasshopper Definition Lifecycle Architecture](../development/GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md) | State-gated reasoning — DEV11                   |
| [Grasshopper Execution Model Architecture](../development/GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)           | Execution results input — DEV12                 |
| [Architecture Index](README.md)                                                                                  | Navigation                                      |

## Reasoning Pipeline

```
Intent → Context → Memory + Knowledge → Hypotheses → Evidence → Constraints
    → Multi-engine Evaluation → Decision → Validation → Learning
    → Reasoning Graph complete — justified and reproducible
```
