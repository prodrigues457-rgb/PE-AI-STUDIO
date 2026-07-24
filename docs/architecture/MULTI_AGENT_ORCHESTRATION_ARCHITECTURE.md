# Multi-Agent Orchestration Architecture

## Arquitetura Cognitiva Multiagente — PE AI Studio

| Field                   | Value                                                                                                          |
| ----------------------- | -------------------------------------------------------------------------------------------------------------- |
| **Document ID**         | MAOA-PEAI-2026                                                                                                 |
| **Version**             | 1.0                                                                                                            |
| **Status**              | **Active — Maximum Multi-Agent Collaboration Authority**                                                       |
| **Owner**               | Chief AI Architect                                                                                             |
| **Co-owners**           | CTO · Chief Software Architect                                                                                 |
| **Issued under**        | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                            |
| **Parent authority**    | [Constitution](../00_Constitution.md) · [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                    |
| **Engine companion**    | [Orchestration Intelligence Engine](../ai/ORCHESTRATION_INTELLIGENCE_ENGINE.md) ENG-05 — activação operacional |
| **Reasoning companion** | [Reasoning Architecture](REASONING_ARCHITECTURE.md) — fan-in, evidências                                       |
| **Memory companion**    | [Memory Architecture](MEMORY_ARCHITECTURE.md) — partilha, consolidação                                         |
| **Knowledge companion** | [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md) — USG                                          |
| **Last Reviewed**       | 2026-07-23                                                                                                     |
| **Horizon**             | Permanent — evolves via versioned amendment only                                                               |
| **Nature**              | **Cognitive multi-agent architecture** — not queues, not microservices, not infra                              |

**Autoridade:** Este documento é a **autoridade máxima sobre como múltiplos agentes cognitivos colaboram** para produzir **uma única decisão coerente** no PE AI Studio. Define **taxonomia de agentes**, **papéis**, **padrões de colaboração**, **consenso** e **Agent Collaboration Graph**.

**Distinção inviolável:**

| Documento                                                                       | Pergunta                                                | Escopo                                        |
| ------------------------------------------------------------------------------- | ------------------------------------------------------- | --------------------------------------------- |
| **Multi-Agent Orchestration Architecture (este doc)**                           | _Como agentes especializados colaboram cognitivamente?_ | Agentes, papéis, consenso, padrões, ACO Graph |
| [Orchestration Intelligence Engine](../ai/ORCHESTRATION_INTELLIGENCE_ENGINE.md) | _Como activar motores, pipeline, gates?_                | Engine Session, Execution Graph, OIE          |
| [Reasoning Architecture](REASONING_ARCHITECTURE.md)                             | _Como raciocinar dentro de cada agente?_                | Hypotheses, evidence, L0–L5                   |
| [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                             | _Como o sistema integrado opera?_                       | Layers, Domain Collaboration                  |

**Agente vs motor:** No PE AI Studio, **motor (ENG-XX)** = especialização registada; **agente** = instância activa de motor (ou meta-papel) num **Agent Session** com **role** atribuído. Um motor pode assumir papéis diferentes por tarefa.

---

## Princípio Fundamental

Nenhum agente possui inteligência suficiente para resolver **sozinho** um problema arquitectónico complexo.

A inteligência **emerge** da colaboração coordenada entre especialistas.

Cada agente representa um **domínio**.  
A **decisão pertence ao sistema**.  
**Nunca ao agente.**

---

## Princípio Arquitetural Oficial

> _"A inteligência coletiva do PE AI Studio emerge da coordenação entre especialistas que compartilham contexto, conhecimento, memória e objetivos."_

---

## Official Artifacts

| Artefacto                           | Definição                                                          |
| ----------------------------------- | ------------------------------------------------------------------ |
| **Agent Session**                   | Sessão multiagente — intent, agentes activos, modo colaboração     |
| **Agent Registry**                  | Registo agentes — ENG-XX, tipos, capabilities, constraints         |
| **Agent Profile**                   | Perfil agente — domain, roles permitidos, I/O contract             |
| **Collaboration Map**               | Mapa colaboração — agentes, edges, fase, artefactos                |
| **Consensus Report**                | Relatório consenso — acordo, dissensos, confiança colectiva        |
| **Conflict Report**                 | Relatório conflito — agentes, claims, severidade, estado           |
| **Task Graph**                      | Grafo tarefas — decomposição, dependências, assignees              |
| **Execution Trace**                 | Rastreio execução — ordem, parallel/sequential, timings cognitivos |
| **Agent Audit**                     | Auditoria — rastreabilidade, isolamento, KG writes                 |
| **Multi-Agent Architecture Report** | Relatório consolidado — saúde colaboração projecto                 |

---

## Official Collaboration Cycle

Ciclo oficial de colaboração multiagente:

```
Intent
    ↓
Planner
    ↓
Task Decomposition
    ↓
Agent Selection
    ↓
Context Distribution
    ↓
Parallel Reasoning
    ↓
Evidence Aggregation
    ↓
Conflict Resolution
    ↓
Consensus Building
    ↓
Decision
    ↓
Communication
    ↓
Memory Update
```

---

## Official Agent Collaboration Graph

O **Agent Collaboration Graph (ACO Graph)** conecta colaboração a decisão — [Knowledge Graph](../ai/KNOWLEDGE_GRAPH.md) — node type `ACO_*`:

```
Intent
    ↓
Planner
    ↓
Tasks
    ↓
Agents
    ↓
Knowledge
    ↓
Evidence
    ↓
Consensus
    ↓
Decision
    ↓
Communication
    ↓
Memory
```

**Regra:** toda decisão colectiva **requer** Consensus node explícito — MAOAR5.

---

## Official Collaboration Modes

| Mode  | Name              | Pattern                                   | When                             |
| ----- | ----------------- | ----------------------------------------- | -------------------------------- |
| **A** | Sequential        | Pipeline — agente → agente                | Dependência forte, ordem física  |
| **B** | Parallel          | Fan-out / fan-in                          | Domínios independentes           |
| **C** | Hierarchical      | Coordinator → specialists → Synthesizer   | Grandes tarefas, sub-delegation  |
| **D** | Debate            | Critic ↔ Specialist rounds                | Design alternatives, high stakes |
| **E** | Consensus         | All specialists → Synthesizer → Validator | Cross-domain decision            |
| **F** | Human-in-the-Loop | Any mode + hard human gates               | Approval, L5, client-facing      |

Mode **declared** in Agent Session — never implicit.

---

## 1. Mission

A missão da Multi-Agent Orchestration Architecture é definir **oficialmente** como **todos os agentes cognitivos** do PE AI Studio **colaboram**, **coordenam decisões**, **resolvem conflitos** e produzem **inteligência colectiva superior** à soma das especializações.

Não descrevemos filas, microsserviços ou infraestrutura. Descrevemos **arquitectura cognitiva multiagente** — decomposição, seleção, consenso, mediação.

**Objectivos:**

1. Taxonomia clara — tipos e papéis de agentes
2. Dez padrões de colaboração oficiais
3. Seis modos de colaboração A–F
4. Consenso explícito — nunca decisão silenciosa
5. Conflitos registados — nunca ignorados
6. Contexto partilhado — nunca silo
7. Rastreabilidade total — Execution Trace + ACO Graph

---

## 2. Vision

**Visão:** Um observador externo — auditor, arquitecto, cliente — pode **reconstruir** exactamente quais agentes contribuíram, como discordaram, como convergiram, e porque a decisão colectiva é coerente.

| Dimensão                  | Estado alvo                    |
| ------------------------- | ------------------------------ |
| **Transparency**          | Collaboration Map on demand    |
| **Coherence**             | Single Decision — system-owned |
| **Specialization**        | Each agent stays in domain     |
| **Collective confidence** | Weighted, declared             |
| **Human sovereignty**     | Mode F — Constitution          |
| **No hero agent**         | MAOAR1 enforced                |

---

## 3. Multi-Agent Principles

### 3.1 Core principles (MAOAP1–12)

| ID          | Princípio                                                                 |
| ----------- | ------------------------------------------------------------------------- |
| **MAOAP1**  | **Collective intelligence** — emergência, não herói                       |
| **MAOAP2**  | **Decision belongs to system** — Synthesizer output, not Specialist alone |
| **MAOAP3**  | **Shared context** — PCM único — OrP1                                     |
| **MAOAP4**  | **Traceable collaboration** — ACO Graph complete                          |
| **MAOAP5**  | **Explicit consensus** — Consensus Report                                 |
| **MAOAP6**  | **Conflict registered** — never silent                                    |
| **MAOAP7**  | **Role separation** — Planner ≠ Specialist ≠ Synthesizer                  |
| **MAOAP8**  | **KG-mediated knowledge** — no direct orphan writes                       |
| **MAOAP9**  | **Mode declared** — A–F visible                                           |
| **MAOAP10** | **Human gates sacred** — Mode F                                           |
| **MAOAP11** | **Reuse context** — no redundant re-fetch                                 |
| **MAOAP12** | **Isolation of responsibility** — agent owns slice only                   |

### 3.2 Regras Obrigatórias (Invioláveis)

| ID         | Regra                                                                    |
| ---------- | ------------------------------------------------------------------------ |
| **MAOAR1** | **Nenhum agente decide sozinho**                                         |
| **MAOAR2** | **Todo agente trabalha sobre contexto compartilhado**                    |
| **MAOAR3** | **Toda colaboração rastreável**                                          |
| **MAOAR4** | **Todo conflito registrado**                                             |
| **MAOAR5** | **Toda decisão colectiva possui consenso explícito**                     |
| **MAOAR6** | **Nenhum agente modifica conhecimento directamente sem Knowledge Graph** |

---

## 4. Agent Taxonomy

**Função:** Dez tipos oficiais de agentes — mapeamento ENG-XX.

### 4.1 Agent types

| Type                     | Description                     | Examples (ENG / role)                           |
| ------------------------ | ------------------------------- | ----------------------------------------------- |
| **Core Agents**          | Infra cognitiva transversal     | Context ENG-00, KG ENG-01, Orchestration ENG-05 |
| **Domain Agents**        | Especialistas domínio projecto  | SPIE, MIE, LTIE, DIE, EIE…                      |
| **Computational Agents** | Execução paramétrica/geométrica | CDIE ENG-30, GHIE ENG-31, RIE ENG-40            |
| **Lifecycle Agents**     | Ciclo de vida activo            | DTIE ENG-24, SUSIE ENG-13, Cost ENG-14          |
| **Communication Agents** | Tradução e visual               | COMIE ENG-26, AVIE ENG-60                       |
| **Validation Agents**    | Conformidade e verificação      | Regulatory ENG-03, Validation Graph             |
| **Planning Agents**      | Decomposição e scheduling       | Planner role — Orchestration                    |
| **Coordination Agents**  | Sincronização multiagente       | Coordinator role — Orchestration                |
| **Memory Agents**        | Consolidate, index, promote     | Memory governance — MA + ENG-01 path            |
| **Knowledge Agents**     | Semantic integrity, ontology    | KGA schema — ENG-01 operations                  |

### 4.2 Agent Registry

Agent Registry = **catalog** of all orchestratable agents:

| Field             | Content                |
| ----------------- | ---------------------- |
| **agent_id**      | ENG-XX or meta-role    |
| **type**          | From §4.1              |
| **capabilities**  | Task types handled     |
| **roles_allowed** | Planner, Specialist, … |
| **dependencies**  | Upstream agents        |
| **outputs**       | Artifact types         |

Aligned [Orchestration §3](../ai/ORCHESTRATION_INTELLIGENCE_ENGINE.md) engine registry.

### 4.3 Meta-agents vs engine agents

|                  | Meta-agent                        | Engine agent       |
| ---------------- | --------------------------------- | ------------------ |
| **Nature**       | Role without domain intelligence  | ENG-XX motor       |
| **Examples**     | Planner, Coordinator, Synthesizer | MIE, LTIE, SPIE    |
| **Intelligence** | Coordination only — OrP10         | Domain reasoning   |
| **Owner**        | MAOA + OIE                        | Respective ENG doc |

---

## 5. Collaboration Model

**Função:** Como agentes trabalham juntos.

### 5.1 Official agent roles

| Role             | Responsibility                       | Typical assignee             |
| ---------------- | ------------------------------------ | ---------------------------- |
| **Planner**      | Intent → Task Graph                  | Planning Agent               |
| **Coordinator**  | Mode, timing, dependencies           | Coordination Agent           |
| **Specialist**   | Domain reasoning slice               | Domain Agent                 |
| **Reviewer**     | Quality check on output              | Peer Specialist or Validator |
| **Validator**    | Rules, schema, compliance            | Validation Agent             |
| **Critic**       | Challenge hypothesis — Debate mode   | Domain or cross-domain       |
| **Explainer**    | Reasoning Trace for humans           | Reasoning layer              |
| **Recorder**     | Execution Trace, ACO Graph           | Orchestration                |
| **Synthesizer**  | Fan-in — merge evidence              | Coordination + Reasoning     |
| **Communicator** | Package for audience — post-decision | COMIE — not alter facts      |

One **physical agent instance** may hold **one role per task** — role switching logged.

### 5.2 Task decomposition

| Step | Actor                 | Output                    |
| ---- | --------------------- | ------------------------- |
| 1    | Planner parses Intent | Task candidates           |
| 2    | Dependency analysis   | Task Graph edges          |
| 3    | Mode selection (A–F)  | Collaboration mode        |
| 4    | Agent Selection       | Agent Profile assignments |
| 5    | Coordinator schedules | Execution Trace plan      |

Decomposition **minimal** — task-scoped pipelines per Orchestration — não activar todos os agentes sempre.

### 5.3 Dynamic agent selection

| Criterion      | Selection                       |
| -------------- | ------------------------------- |
| Task type      | Registry capability match       |
| Domain Context | Domain IE overlay weights       |
| Phase          | Design vs construction agents   |
| Dependencies   | Execution Graph                 |
| Stale state    | Skip if artifact valid — OrP8   |
| Human request  | "Compliance only" → minimal set |

### 5.4 Parallel vs sequential collaboration

|             | Sequential           | Parallel           |
| ----------- | -------------------- | ------------------ |
| **Pattern** | Pipeline             | Fan-out            |
| **Sync**    | Output N = input N+1 | Independent slices |
| **Merge**   | Implicit chain       | Synthesizer fan-in |
| **Mode**    | A                    | B                  |
| **Risk**    | Bottleneck           | Conflict at merge  |

### 5.5 Fan-out / fan-in (official)

```
Fan-out:
    Planner → [Specialist A, Specialist B, Specialist C] parallel

Fan-in:
    [Evidence A, Evidence B, Evidence C] → Synthesizer → Consensus
```

Synthesizer **never** adds domain facts — merges, weights, surfaces conflicts — [Reasoning Architecture](REASONING_ARCHITECTURE.md) ReR7.

---

## 6. Coordination Model

**Função:** Coordenação — quem comanda, quem espera.

### 6.1 Coordinator responsibilities

| Duty                     | Description                          |
| ------------------------ | ------------------------------------ |
| **Mode enforcement**     | A–F active                           |
| **Context Distribution** | PCM snapshot + scope tags per agent  |
| **Execution state**      | idle / running / blocked / completed |
| **Gate management**      | Human stops — OrP9                   |
| **Recorder trigger**     | Execution Trace                      |
| **Escalation**           | Unresolved conflict → human          |

Coordinator = **OrP10** — no domain interpretation.

### 6.2 Hub-and-Spoke pattern

```
         Specialist A
              ↑
Specialist B ← Coordinator → Specialist C
              ↓
         Specialist D
```

Default for **Mode C Hierarchical** and **Mode E Consensus**.

### 6.3 Hierarchical delegation

Planner → sub-Planner (sub-task) → Specialists → sub-Synthesizer → top Synthesizer — **Recursive** pattern — depth limit declared.

### 6.4 Context distribution

| Mechanism            | Content                     |
| -------------------- | --------------------------- |
| **Full PCM**         | Core Agents, Synthesizer    |
| **Scoped snapshot**  | `for_engine: ENG-XX` — OrP1 |
| **Task slice**       | Task Graph subtree          |
| **Decision Package** | Read-only downstream        |

**Reutilização de contexto:** agents receive **reference** — not copy — MAOAP11.

### 6.5 Isolation of responsibilities

Specialist **must not**:

- Write another agent's artifact
- Alter Shared Context directly
- Emit final Decision
- Skip Recorder

Violations → Agent Audit failure.

---

## 7. Consensus Model

**Função:** Consenso explícito — MAOAR5.

### 7.1 Consensus Report structure

| Section                   | Content                                                 |
| ------------------------- | ------------------------------------------------------- |
| **Decision question**     | System-level                                            |
| **Participating agents**  | IDs + roles                                             |
| **Agreement summary**     | Aligned conclusions                                     |
| **Dissent log**           | Minority views — preserved                              |
| **Collective confidence** | Weighted L0–L5                                          |
| **Consensus type**        | unanimous · supermajority · mediated · human-arbitrated |
| **Evidence refs**         | Aggregated chains                                       |

### 7.2 Consensus building steps

```
Evidence Aggregation (Synthesizer)
    → Conflict surfacing (if any)
    → Conflict Resolution (mediation / debate)
    → Weighted synthesis
    → Validator check
    → Consensus Report
    → System Decision (recommendation until human L5)
```

### 7.3 Weighted voting (when applicable)

| Agent slice     | Weight factor                         |
| --------------- | ------------------------------------- |
| Hard regulatory | Veto on violation                     |
| Domain owner    | 1.0 on own domain                     |
| Cross-domain    | 0.7 default                           |
| Critic          | Flags only — no veto unless Validator |
| Human           | Infinite on approval — Mode F         |

**Votação ponderada** — transparent in Consensus Report — not black box.

### 7.4 Collective confidence

Collective confidence = f(individual L levels, agreement breadth, conflict status):

| Situation                 | Max collective    |
| ------------------------- | ----------------- |
| Unanimous L4 slices       | L4                |
| One L2 dissent unresolved | L2                |
| Human L5 approval         | L5                |
| Open Conflict Report      | L1 until resolved |

Aligned [Reasoning Architecture](REASONING_ARCHITECTURE.md) L0–L5.

---

## 8. Conflict Resolution

**Função:** Conflitos entre agentes — MAOAR4.

### 8.1 Conflict types

| Type           | Example                | Resolver           |
| -------------- | ---------------------- | ------------------ |
| **Factual**    | MIE vs render material | Evidence re-check  |
| **Constraint** | Regulatory vs design   | Validator + human  |
| **Priority**   | Cost vs experience     | Trade-off — human  |
| **Scope**      | Agent overreach        | Coordinator rebuke |
| **Stale**      | Outdated artifact      | Invalidate — MA    |

### 8.2 Conflict Report (official)

Aligned OIE Conflict Report + Validation Graph — agents involved, claims, `contradicts` edges.

### 8.3 Resolution patterns

| Pattern         | When                                          |
| --------------- | --------------------------------------------- |
| **Mediation**   | Coordinator facilitates evidence compare      |
| **Arbitration** | Human decision — Mode F                       |
| **Debate**      | Mode D — Critic rounds                        |
| **Escalation**  | Unresolved → block pipeline — OrP9 downstream |
| **Supersede**   | New evidence — KG revision                    |

### 8.4 Debate mode (Mode D)

```
Round 1: Specialist A proposes
Round 2: Critic challenges
Round 3: Specialist B alternative
Round 4: Evidence Aggregation
Round 5: Synthesizer + Consensus
Max rounds declared — time-box — COMIE juror rule for competition
```

---

## 9. Context Sharing

**Função:** Contexto partilhado — MAOAR2.

### 9.1 Shared context stack

```
Project Context Model (PCM) — ENG-00 authority
    + Domain Context overlay — ENG-02
    + Task Graph scope
    + Agent Session metadata
    + Decision Package (read-only)
```

### 9.2 Persistent vs temporary context

|               | Persistent              | Temporary                      |
| ------------- | ----------------------- | ------------------------------ |
| **Session**   | Agent Session record    | In-flight Specialist draft     |
| **Context**   | PCM versions            | Task-scoped overlay            |
| **Promotion** | Via Memory Architecture | Working only until consolidate |

### 9.3 Context reuse rules

| Rule    | Description                                  |
| ------- | -------------------------------------------- |
| **CS1** | Same Agent Session — reuse PCM hash if valid |
| **CS2** | Specialist receives min necessary scope      |
| **CS3** | No agent-specific PCM fork                   |
| **CS4** | Context change broadcasts to active agents   |

---

## 10. Shared Memory

**Função:** Memória partilhada na colaboração — MAOAR6.

### 10.1 Memory in multi-agent flow

```
Agents produce Claims / Episodes / Artifacts
    → Recorder logs in Execution Trace
    → Validator + Memory Agent path
    → Knowledge Graph (governed promote)
    → Memory Update — post-Decision
```

### 10.2 Write contract

| Agent type      | May propose       | May promote canonical         |
| --------------- | ----------------- | ----------------------------- |
| Specialist      | Claims, art:*     | No — unless governed          |
| Memory Agent    | Promotion package | Via KGR rules                 |
| Knowledge Agent | Schema validation | Ontology amendment — governed |
| Human           | L5 decision       | Project Brain                 |

**Nenhum agente modifica KG directamente** — MAOAR6 — propose → validate → promote.

### 10.3 Shared memory views

| View                  | Consumer                    |
| --------------------- | --------------------------- |
| **KG project slice**  | All agents                  |
| **Episodic timeline** | Planner, Synthesizer        |
| **Operational**       | Lifecycle agents            |
| **Organizational**    | Precedent — authorized only |

Detailed types: [Memory Architecture](MEMORY_ARCHITECTURE.md).

---

## 11. Runtime Interaction

**Função:** Boundary cognitivo multiagente ↔ plataforma — **not infra**.

### 11.1 Mapping to Orchestration Engine

| MAOA concept      | OIE operational artifact               |
| ----------------- | -------------------------------------- |
| Agent Session     | Engine Session                         |
| Agent Registry    | ENG-XX registry §3                     |
| Task Graph        | Execution Graph + Planning Graph       |
| Collaboration Map | Engine Collaboration Map               |
| Execution Trace   | Orchestration Report + Reasoning Trace |
| Conflict Report   | OIE Conflict Report                    |
| Coordinator       | Orchestration logic — OrP10            |

MAOA = **why and how cognitively**; OIE = **operational specification**.

### 11.2 Runtime MUST

- Declare collaboration Mode A–F
- Persist ACO Graph
- Block Decision on open unresolved Conflict (high severity)
- Human gate on Mode F

### 11.3 Runtime MUST NOT

- Single agent final decision without Synthesizer + Consensus
- Message queue as substitute for Collaboration Map
- Microservice per agent as architecture definition

[AI Platform Architecture](../AI_PLATFORM_ARCHITECTURE.md) implements events — ADR-0013 — **not** this doc.

---

## 12. Computational Workflow

**Função:** Multi-agent no pipeline Rhino · GH.

### 12.1 Computational agent collaboration

```
Planner decomposes parametric task
    → CDIE Specialist (strategy)
    → GHIE Specialist (definition) — parallel with MIE if materials
    → RIE Specialist (geometry) — sequential after bake gate
    → Validator (human bake)
    → Synthesizer → Consensus
```

### 12.2 Synchronization Session (multi-agent)

Rhino ↔ Grasshopper ↔ Computational agents — OIE Synchronization Session — agents **blocked** until sync complete — OrP7.

### 12.3 Example — lobby decision (Mode E)

```
Intent: "Accept lobby design?"
Mode E — Consensus
Planner → Task Graph
Parallel Specialists:
    HXIE, MIE, LTIE, ACOIE, SIMIE, REG (Validator role)
Fan-in Synthesizer → Consensus Report
Communicator (COMIE) — post-decision packaging
ArchViz (AVIE) — post-consensus illustration only
Human Mode F — L5 approval
Recorder → Memory Update
```

---

## 13. Agent Lifecycle

**Função:** Ciclo de vida de agente numa sessão.

### 13.1 States

| State              | Description                  |
| ------------------ | ---------------------------- |
| **registered**     | In Agent Registry — inactive |
| **selected**       | Assigned to task             |
| **context_loaded** | PCM scope received           |
| **running**        | Specialist/role active       |
| **blocked**        | Dependency or conflict       |
| **completed**      | Slice delivered              |
| **dissent_logged** | Debate minority recorded     |
| **archived**       | Session closed               |

### 13.2 Lifecycle per collaboration mode

| Mode | Lifecycle note                                |
| ---- | --------------------------------------------- |
| A    | Sequential activation — one running typically |
| B    | Multiple running — merge at Synthesizer       |
| C    | Tree activation — hierarchical                |
| D    | Iterative rounds — Critic cycles              |
| E    | Parallel then single Synthesizer              |
| F    | Human state gates between phases              |

### 13.3 Agent Session bootstrap

```
Human intent → Cognitive Session
    → Orchestration creates Agent Session
    → Planner assigned
    → Coordinator assigned
    → Recorder active
    → Specialists selected per Task Graph
```

---

## 14. Workflow

**Função:** Workflow oficial multiagente.

### 14.1 Standard workflow

```
[1] Intent → Agent Session open
[2] Planner → Task Graph
[3] Mode A–F selected
[4] Agent Selection → Collaboration Map
[5] Context Distribution
[6] Specialists execute (parallel/sequential)
[7] Recorder → Execution Trace
[8] Synthesizer → Evidence Aggregation
[9] Conflict Resolution (if needed)
[10] Consensus Building → Consensus Report
[11] Validator pass
[12] System Decision (recommendation)
[13] Mode F human gate (if required)
[14] Communicator + Memory Update
[15] Multi-Agent Architecture Report (milestone)
```

### 14.2 Escalation workflow

```
Conflict unresolved after Debate max rounds
    → Escalation pattern
    → Human arbitration (Mode F)
    → Decision or defer
    → Conflict Report closed
    → Pipeline unblock or halt
```

### 14.3 Minimal task workflow

_"Compliance check only"_ — Mode A sequential — Regulatory Validator only — still Recorder + trace — MAOAR3.

---

## 15. Rules

### Regras Multiagente (MAOAR1–6 + operacionais)

| ID          | Regra                               |
| ----------- | ----------------------------------- |
| **MAOAR1**  | Nenhum agente decide sozinho        |
| **MAOAR2**  | Contexto compartilhado              |
| **MAOAR3**  | Colaboração rastreável              |
| **MAOAR4**  | Conflito registrado                 |
| **MAOAR5**  | Consenso explícito                  |
| **MAOAR6**  | KG mediated writes                  |
| **MAOAR7**  | Mode A–F declared                   |
| **MAOAR8**  | Planner before Specialists          |
| **MAOAR9**  | Synthesizer before Decision         |
| **MAOAR10** | Communicator after Decision         |
| **MAOAR11** | Validator before Consensus seal     |
| **MAOAR12** | Human L5 — Mode F — approvals       |
| **MAOAR13** | Specialist isolation — MAOAP12      |
| **MAOAR14** | Agent Audit on external deliverable |

---

## 16. Constraints

| Constraint                  | Descrição                    |
| --------------------------- | ---------------------------- |
| **Not message queues**      | Cognitive collaboration      |
| **Not microservices**       | Agent = cognitive role       |
| **No solo decision**        | MAOAR1                       |
| **No private context fork** | MAOAR2                       |
| **OrP10**                   | Coordinator domain-dumb      |
| **ReR7 alignment**          | Multi-agent = reasoning rule |
| **Constitution**            | Human authorship             |

---

## 17. Anti-Patterns

| Anti-pattern                   | Porquê errado     | Correctivo               |
| ------------------------------ | ----------------- | ------------------------ |
| **Hero agent**                 | MAOAR1            | Synthesizer + Consensus  |
| **Chat room chaos**            | No Task Graph     | Planner first            |
| **Silent disagreement**        | MAOAR4            | Dissent log              |
| **Fake consensus**             | MAOAR5            | Consensus Report         |
| **Direct KG write**            | MAOAR6            | Promote path             |
| **All agents always on**       | Waste, conflict   | Task-scoped selection    |
| **Coordinator decides design** | OrP10             | Specialist + Synthesizer |
| **COMIE before consensus**     | Ordering          | MAOAR10                  |
| **Skip Recorder**              | MAOAR3            | Execution Trace          |
| **Queue as architecture**      | Wrong abstraction | Collaboration Map        |

---

## 18. Future Evolution

| Horizon                          | Capability                          |
| -------------------------------- | ----------------------------------- |
| **Live Collaboration Map UI**    | Agent states real-time              |
| **Auto mode selection**          | Planner AI-assisted — human confirm |
| **Cross-session agent learning** | Organizational — governed           |
| **Agent reputation weight**      | Historical accuracy — optional      |
| **Debate summarization**         | Explainer role enhanced             |

**Frozen:** MAOAP1–12, MAOAR1–14, ten agent types, ten roles, ten patterns, modes A–F, ACO Graph schema, collaboration cycle.

---

## 19. Integration

**Função:** Integrações **obrigatórias**.

### 19.1 Architecture stack

| Documento                                                                           | Integração                      |
| ----------------------------------------------------------------------------------- | ------------------------------- |
| [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                                 | Domain Collaboration §6, layers |
| [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md)                     | Shared knowledge, writes        |
| [Memory Architecture](MEMORY_ARCHITECTURE.md)                                       | Memory Update, types            |
| [Reasoning Architecture](REASONING_ARCHITECTURE.md)                                 | Specialist reasoning, fan-in    |
| [Multi-Agent Orchestration Architecture](MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md) | Agent Manager, collaboration    |
| [PE AI Studio Operating System](PE_AI_STUDIO_OPERATING_SYSTEM.md)                   | Parent OS — Operating Session   |
| [Orchestration Intelligence Engine](../ai/ORCHESTRATION_INTELLIGENCE_ENGINE.md)     | Operational twin — ENG-05       |
| [AI Platform Architecture](../AI_PLATFORM_ARCHITECTURE.md)                          | Runtime events — not semantics  |

### 19.2 All cognitive engines as agents

Every ENG-XX = **Domain**, **Computational**, **Lifecycle**, or **Communication** agent per taxonomy — [AI Stack Index](../ai/AI_STACK_INDEX.md).

### 19.3 Operational interface agents

| Interface       | Agent type           |
| --------------- | -------------------- |
| **Rhino**       | Computational — RIE  |
| **Grasshopper** | Computational — GHIE |

### 19.4 Collaboration patterns registry

| Pattern           | Mode typical | Use                   |
| ----------------- | ------------ | --------------------- |
| **Pipeline**      | A            | Sequential dependency |
| **Parallel**      | B            | Independent slices    |
| **Hierarchical**  | C            | Large decomposition   |
| **Hub-and-Spoke** | C, E         | Coordinator center    |
| **Recursive**     | C            | Nested tasks          |
| **Review**        | A, F         | Validator gate        |
| **Debate**        | D            | Alternatives          |
| **Consensus**     | E            | Cross-domain decision |
| **Validation**    | A, F         | Compliance path       |
| **Escalation**    | F            | Human arbitration     |

### 19.5 Ownership matrix

| Topic                                  | Owner                                                             |
| -------------------------------------- | ----------------------------------------------------------------- |
| **Multi-agent cognitive architecture** | **MAOA (this doc)**                                               |
| **Agent Collaboration Graph schema**   | **MAOA** (stored KG)                                              |
| **Operating Session lifecycle**        | [PE AI Studio Operating System](PE_AI_STUDIO_OPERATING_SYSTEM.md) |
| **Engine activation & pipeline**       | OIE ENG-05                                                        |
| **Reasoning within agent**             | RA                                                                |
| **Consensus confidence L0–L5**         | RA                                                                |
| **Shared Context**                     | Context Engine                                                    |
| **KG writes**                          | KGA + ENG-01 path                                                 |

---

## 20. Epílogo

O PE AI Studio não é um monólito que finge saber tudo. É uma **orquestra de especialistas** — cada agente profundo no seu domínio, nenhum suficiente sozinho, todos ligados por contexto, memória e objectivos partilhados.

O Planner decompõe. O Coordinator sincroniza. Os Specialists raciocinam. O Critic desafia. O Synthesizer compõe. O Validator verifica. O Recorder testemunha. O Communicator traduz — depois. O humano decide — quando importa.

A decisão **pertence ao sistema** — consenso explícito, conflitos registados, rastos completos — nunca ao agente que gritou mais forte.

> _"A inteligência coletiva do PE AI Studio emerge da coordenação entre especialistas que compartilham contexto, conhecimento, memória e objetivos."_

---

## Document History

| Version | Date       | Author             | Changes                                                         |
| ------- | ---------- | ------------------ | --------------------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Multi-Agent Orchestration Architecture — MAOA-PEAI-2026 |

## Related Documents

| Document                                                                                           | Relationship                                |
| -------------------------------------------------------------------------------------------------- | ------------------------------------------- |
| [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                                                | System parent — collaboration               |
| [Orchestration Intelligence Engine](../ai/ORCHESTRATION_INTELLIGENCE_ENGINE.md)                    | Operational ENG-05                          |
| [Reasoning Architecture](REASONING_ARCHITECTURE.md)                                                | Fan-in, evidence                            |
| [Memory Architecture](MEMORY_ARCHITECTURE.md)                                                      | Shared memory                               |
| [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md)                                    | KG writes                                   |
| [PE AI Studio Operating System](PE_AI_STUDIO_OPERATING_SYSTEM.md)                                  | Cognitive OS parent                         |
| [Agent Coordination Architecture](../development/AGENT_COORDINATION_ARCHITECTURE.md)               | Operational assignment authority — DEV23    |
| [Tool Invocation Architecture](../development/TOOL_INVOCATION_ARCHITECTURE.md)                     | Operational tool access authority — DEV24   |
| [Multi-Agent Collaboration Architecture](../development/MULTI_AGENT_COLLABORATION_ARCHITECTURE.md) | Operational collaboration authority — DEV25 |
| [Human Interaction Architecture](../development/HUMAN_INTERACTION_ARCHITECTURE.md)                 | Human I/O authority — DEV29                 |
| [Conversation Architecture](../development/CONVERSATION_ARCHITECTURE.md)                           | Operational conversation authority — DEV28  |
| [Session Architecture](../development/SESSION_ARCHITECTURE.md)                                     | Operational session authority — DEV27       |
| [Workflow Architecture](../development/WORKFLOW_ARCHITECTURE.md)                                   | Operational workflow authority — DEV26      |
| [Architecture Index](README.md)                                                                    | Navigation                                  |

## Collaboration Pipeline

```
Intent → Planner → Tasks → Agents → Knowledge → Evidence
    → Consensus → Decision → Communication → Memory
    → Collective intelligence — system-owned decision
```
