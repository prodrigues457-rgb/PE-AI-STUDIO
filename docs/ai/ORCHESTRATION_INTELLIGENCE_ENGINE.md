# Orchestration Intelligence Engine

## Motor de Orquestração — PE AI Studio

| Field             | Value                                                                                                                                                                                                                                                                                                                                               |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**   | OIE-PEAI-2026                                                                                                                                                                                                                                                                                                                                       |
| **Version**       | 1.0                                                                                                                                                                                                                                                                                                                                                 |
| **Status**        | **Active — Central Nervous System Authority**                                                                                                                                                                                                                                                                                                       |
| **Owner**         | Chief AI Architect                                                                                                                                                                                                                                                                                                                                  |
| **Co-owners**     | CTO · Chief Software Architect                                                                                                                                                                                                                                                                                                                      |
| **Parent**        | [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md) · [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) · [Multi-Agent Orchestration Architecture](../architecture/MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md) · [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) · coordination meta-layer |
| **Dependencies**  | [Context Engine](CONTEXT_ENGINE.md) · [Knowledge Graph](KNOWLEDGE_GRAPH.md) · All registered intelligence engines                                                                                                                                                                                                                                   |
| **Last Reviewed** | 2026-07-23                                                                                                                                                                                                                                                                                                                                          |
| **Horizon**       | Permanent                                                                                                                                                                                                                                                                                                                                           |
| **Nature**        | **Orchestration specification** — coordination only, not intelligence, not code                                                                                                                                                                                                                                                                     |

**Autoridade:** Este documento define **como todos os motores de inteligência colaboram** durante um projecto desenvolvido no Rhino e no Grasshopper. O PE AI Studio possui dezenas de motores especializados — este documento define como trabalham como **um único organismo**.

**Regra inviolável:** O Orchestration Intelligence Engine **coordena** — não pensa, não decide, não modela, não desenha. **Não define inteligência.** Define **activação, partilha, sincronização, conflitos e pipeline**.

**O que este documento NÃO é:**

- Não duplica lógica de nenhum motor especializado
- Não substitui [Context Engine](CONTEXT_ENGINE.md) — delega contexto
- Não substitui [Knowledge Graph](KNOWLEDGE_GRAPH.md) — delega memória
- Não substitui Project Brain — delega decisões confirmadas
- Não prescreve implementação de event bus, filas ou APIs

**Metáfora:** Se os motores são órgãos, a Orquestração é o **sistema nervoso** — sinal, timing, estado partilhado, reflexos de conflito.

---

## Official Artifacts

| Artefacto                   | Definição                                                                                                            |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| **Engine Session**          | Sessão de projecto — motores activos, fase, Engine Pipeline corrente, Execution State                                |
| **Shared Context**          | Contexto partilhado — PCM + Domain Context + engine overlays — autoridade [Context Engine](CONTEXT_ENGINE.md)        |
| **Shared Memory**           | Memória partilhada — Knowledge Graph snapshot + artefactos engine — autoridade [Knowledge Graph](KNOWLEDGE_GRAPH.md) |
| **Decision Package**        | Pacote de decisões confirmadas — Project Brain facts + approvals — consumo read-only por motores                     |
| **Execution Graph**         | Grafo de dependências entre motores e gates — quem espera quem                                                       |
| **Engine Pipeline**         | Pipeline activo — sequência de motores para fase/tarefa corrente                                                     |
| **Execution State**         | Estado de execução — idle, running, blocked, completed, failed per engine                                            |
| **Synchronization Session** | Sessão de sync Rhino ↔ Grasshopper ↔ motores — workspace alinhado                                                    |
| **Conflict Report**         | Conflito cross-engine — origem, motores envolvidos, severidade, resolução                                            |
| **Orchestration Report**    | Relatório de sessão — pipeline, activações, conflitos, redundância evitada                                           |

---

## 1. Mission

A missão da Orquestração é **fazer dezenas de motores especializados um organismo coerente** — iniciando projectos, activando motores na ordem certa, partilhando contexto e memória, coordenando decisões, resolvendo conflitos, sincronizando Rhino e Grasshopper, reutilizando resultados e evitando processamento redundante.

A missão não é ser mais um motor inteligente. É **governar a colaboração** — para que Site, Spatial, Design, Computational, Rhino, Grasshopper, Engineering e Regulatory **actuem em concerto**, não em silos.

**Perguntas que este documento responde:**

| Pergunta                    | Resposta orquestrada                              |
| --------------------------- | ------------------------------------------------- |
| Quem inicia um projecto?    | Human + Context Engine → Engine Session bootstrap |
| Como motores são activados? | Engine Activation — fase, tarefa, Execution Graph |
| Como partilham contexto?    | Shared Context — PCM único, snapshots             |
| Como partilham memória?     | Shared Memory — KG + artefactos versionados       |
| Como partilham decisões?    | Decision Package — Project Brain read-only        |
| Como resolvem conflitos?    | Conflict Resolution — Conflict Report, humano     |
| Como actualizam estados?    | Execution State + Event Bus conceptual            |
| Como sincronizam Rhino/GH?  | Synchronization Session                           |
| Como reutilizam resultados? | Cache cognitivo — artefacto + version ref         |
| Como evitam redundância?    | Idempotency rules — não re-run sem trigger        |

---

## 2. Orchestration Principles

| #         | Princípio                                    | Comportamento                                                |
| --------- | -------------------------------------------- | ------------------------------------------------------------ |
| **OrP1**  | **Single context authority**                 | Um Shared Context por Engine Session — Context Engine        |
| **OrP2**  | **Single memory authority**                  | Shared Memory — Knowledge Graph — motores não duplicam facts |
| **OrP3**  | **Decisions are read-only downstream**       | Decision Package — motores propõem, Brain decide             |
| **OrP4**  | **Activate on demand**                       | Motor só activo quando pipeline/fase exige                   |
| **OrP5**  | **Explicit dependencies**                    | Execution Graph — sem activação out-of-order                 |
| **OrP6**  | **Conflict is broadcast**                    | Conflito → Event Bus → Conflict Report                       |
| **OrP7**  | **Rhino and GH are synchronized workspaces** | Synchronization Session — não divergência silenciosa         |
| **OrP8**  | **Reuse before recompute**                   | Artefacto válido → referência — não re-processar             |
| **OrP9**  | **Human gates are hard stops**               | Approval bloqueia pipeline downstream                        |
| **OrP10** | **Orchestration is dumb about domain**       | Coordena — não interpreta norma, espaço ou forma             |

---

## 3. Engine Registry

**Função:** Registo oficial de **motores orquestráveis** — identidade, fase, inputs, outputs, dependências.

### 3.1 Foundation layer (always available)

| ID         | Engine                               | Role                                   | Document                                                                                     |
| ---------- | ------------------------------------ | -------------------------------------- | -------------------------------------------------------------------------------------------- |
| **ENG-00** | Context Engine                       | Shared Context authority               | [CONTEXT_ENGINE.md](CONTEXT_ENGINE.md)                                                       |
| **ENG-01** | Knowledge Graph                      | Shared Memory authority                | [KNOWLEDGE_GRAPH.md](KNOWLEDGE_GRAPH.md)                                                     |
| **ENG-02** | Domain Intelligence                  | Specialization overlay                 | [DOMAIN_INTELLIGENCE_ARCHITECTURE.md](DOMAIN_INTELLIGENCE_ARCHITECTURE.md)                   |
| **ENG-03** | Regulatory Intelligence              | Compliance transversal                 | [REGULATORY_INTELLIGENCE_ENGINE.md](REGULATORY_INTELLIGENCE_ENGINE.md)                       |
| **ENG-04** | Design Language Intelligence         | Language / DNA                         | [DESIGN_LANGUAGE_INTELLIGENCE_ENGINE.md](DESIGN_LANGUAGE_INTELLIGENCE_ENGINE.md)             |
| **ENG-05** | Orchestration Intelligence           | **This document**                      | ORCHESTRATION_INTELLIGENCE_ENGINE.md                                                         |
| **ENG-06** | Parametric Intelligence Framework    | Parametric strategy & libraries        | [PARAMETRIC_INTELLIGENCE_FRAMEWORK.md](PARAMETRIC_INTELLIGENCE_FRAMEWORK.md)                 |
| **ENG-13** | Sustainability Intelligence          | Sustentabilidade transversal           | [SUSTAINABILITY_INTELLIGENCE_ENGINE.md](SUSTAINABILITY_INTELLIGENCE_ENGINE.md)               |
| **ENG-14** | Cost Intelligence                    | Economia transversal                   | [COST_INTELLIGENCE_ENGINE.md](COST_INTELLIGENCE_ENGINE.md)                                   |
| **ENG-15** | Environmental Intelligence           | Ambiente natural e climático           | [ENVIRONMENTAL_INTELLIGENCE_ENGINE.md](ENVIRONMENTAL_INTELLIGENCE_ENGINE.md)                 |
| **ENG-16** | Certification Intelligence           | Certificação voluntária                | [CERTIFICATION_INTELLIGENCE_ENGINE.md](CERTIFICATION_INTELLIGENCE_ENGINE.md)                 |
| **ENG-17** | Design Philosophy Intelligence       | Filosofia e teoria design              | [DESIGN_PHILOSOPHY_INTELLIGENCE_ENGINE.md](DESIGN_PHILOSOPHY_INTELLIGENCE_ENGINE.md)         |
| **ENG-18** | Material Intelligence                | Ciência e raciocínio materiais         | [MATERIAL_INTELLIGENCE_ENGINE.md](MATERIAL_INTELLIGENCE_ENGINE.md)                           |
| **ENG-19** | Lighting Intelligence                | Raciocínio luz natural e artificial    | [LIGHTING_INTELLIGENCE_ENGINE.md](LIGHTING_INTELLIGENCE_ENGINE.md)                           |
| **ENG-21** | Acoustics Intelligence               | Raciocínio som e paisagem sonora       | [ACOUSTICS_INTELLIGENCE_ENGINE.md](ACOUSTICS_INTELLIGENCE_ENGINE.md)                         |
| **ENG-22** | Human Experience Intelligence        | Percepção, emoção, bem-estar, inclusão | [HUMAN_EXPERIENCE_INTELLIGENCE_ENGINE.md](HUMAN_EXPERIENCE_INTELLIGENCE_ENGINE.md)           |
| **ENG-23** | Simulation Intelligence              | Coordenação e interpretação simulações | [SIMULATION_INTELLIGENCE_ENGINE.md](SIMULATION_INTELLIGENCE_ENGINE.md)                       |
| **ENG-24** | Digital Twin Intelligence            | Gêmeo digital vivo — lifecycle T0–T4   | [DIGITAL_TWIN_INTELLIGENCE_ENGINE.md](DIGITAL_TWIN_INTELLIGENCE_ENGINE.md)                   |
| **ENG-25** | Creativity & Innovation Intelligence | Criatividade e inovação arquitectónica | [CREATIVITY_INNOVATION_INTELLIGENCE_ENGINE.md](CREATIVITY_INNOVATION_INTELLIGENCE_ENGINE.md) |
| **ENG-26** | Communication Intelligence           | Comunicação, narrativa, documentação   | [COMMUNICATION_INTELLIGENCE_ENGINE.md](COMMUNICATION_INTELLIGENCE_ENGINE.md)                 |

### 3.2 Pre-design layer

| ID         | Engine                  | Role                              | Document                                                               |
| ---------- | ----------------------- | --------------------------------- | ---------------------------------------------------------------------- |
| **ENG-10** | Site Intelligence       | Terreno, implantação              | [SITE_INTELLIGENCE_ENGINE.md](SITE_INTELLIGENCE_ENGINE.md)             |
| **ENG-11** | Spatial Intelligence    | Programa, fluxos, layout          | [SPATIAL_INTELLIGENCE_ENGINE.md](SPATIAL_INTELLIGENCE_ENGINE.md)       |
| **ENG-12** | Behavioral Intelligence | Comportamento humano, experiência | [BEHAVIORAL_INTELLIGENCE_ENGINE.md](BEHAVIORAL_INTELLIGENCE_ENGINE.md) |

### 3.3 Design layer

| ID         | Engine              | Role              | Document                                                       |
| ---------- | ------------------- | ----------------- | -------------------------------------------------------------- |
| **ENG-20** | Design Intelligence | Decisão, approval | [DESIGN_INTELLIGENCE_ENGINE.md](DESIGN_INTELLIGENCE_ENGINE.md) |

### 3.4 Computational layer

| ID         | Engine                            | Role             | Document                                                                                   |
| ---------- | --------------------------------- | ---------------- | ------------------------------------------------------------------------------------------ |
| **ENG-30** | Computational Design Intelligence | Parametric logic | [COMPUTATIONAL_DESIGN_INTELLIGENCE_ENGINE.md](COMPUTATIONAL_DESIGN_INTELLIGENCE_ENGINE.md) |
| **ENG-31** | Grasshopper Intelligence          | GH definitions   | [GRASSHOPPER_INTELLIGENCE_ENGINE.md](GRASSHOPPER_INTELLIGENCE_ENGINE.md)                   |

### 3.5 Execution layer (Rhino workspace)

| ID         | Engine             | Role         | Document                                                     |
| ---------- | ------------------ | ------------ | ------------------------------------------------------------ |
| **ENG-40** | Rhino Intelligence | Modelo Rhino | [RHINO_INTELLIGENCE_ENGINE.md](RHINO_INTELLIGENCE_ENGINE.md) |

### 3.6 Production layer

| ID         | Engine                    | Role                         | Document                                                                   |
| ---------- | ------------------------- | ---------------------------- | -------------------------------------------------------------------------- |
| **ENG-50** | Engineering Intelligence  | Documentação executiva       | [ENGINEERING_INTELLIGENCE_ENGINE.md](ENGINEERING_INTELLIGENCE_ENGINE.md)   |
| **ENG-52** | Fabrication Intelligence  | Manufactura, nesting, CNC    | [FABRICATION_INTELLIGENCE_ENGINE.md](FABRICATION_INTELLIGENCE_ENGINE.md)   |
| **ENG-51** | Construction Intelligence | Planejamento obra, logística | [CONSTRUCTION_INTELLIGENCE_ENGINE.md](CONSTRUCTION_INTELLIGENCE_ENGINE.md) |

### 3.7 Media / visualization registry

| ID         | Engine                        | Role                        | Document                                                         |
| ---------- | ----------------------------- | --------------------------- | ---------------------------------------------------------------- |
| **ENG-60** | ArchViz Intelligence          | Visualização arquitectónica | [ARCHVIZ_INTELLIGENCE_ENGINE.md](ARCHVIZ_INTELLIGENCE_ENGINE.md) |
| **ENG-61** | Media Generation Intelligence | Reserved                    |

### 3.8 Reserved / future registry slots

| ID         | Engine      | Status                                     |
| ---------- | ----------- | ------------------------------------------ |
| **ENG-XX** | New engines | Registry amendment — System Governance §19 |

### 3.9 Cognitive reference (not orchestrated as motor)

| Document                                                            | Role                                                  |
| ------------------------------------------------------------------- | ----------------------------------------------------- |
| [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md) | System cognitive parent — six layers, Cognitive Graph |
| [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md)           | Process parent — motores implementam camadas          |

_Nota:_ ACA documenta cognição — Orquestração regista motores **activáveis**.

---

## 4. Engine Lifecycle

**Função:** Ciclo de vida de cada motor **dentro de Engine Session**.

### 4.1 Engine states (per motor, per session)

| Estado         | Descrição                                        |
| -------------- | ------------------------------------------------ |
| **Registered** | No registry — disponível                         |
| **Dormant**    | Session activa — motor não necessário nesta fase |
| **Activated**  | Pipeline inclui — pronto                         |
| **Running**    | Processamento corrente                           |
| **Blocked**    | Aguarda gate, decisão ou upstream                |
| **Completed**  | Output entregue — versão registada               |
| **Stale**      | Input upstream mudou — re-run required           |
| **Failed**     | Erro — Conflict Report ou retry                  |

### 4.2 Lifecycle transitions

```
Registered → Dormant (session start)
    → Activated (pipeline schedule)
    → Running → Completed
    → Stale (upstream change) → Activated
    → Blocked (gate) → Activated when gate opens
    → Failed → human / retry
```

### 4.3 Session lifecycle

| Fase session  | Conteúdo                         |
| ------------- | -------------------------------- |
| **Bootstrap** | Project init, Context, Domain    |
| **Active**    | Pipelines running                |
| **Gate hold** | Human approval pending           |
| **Sync**      | Rhino/GH Synchronization Session |
| **Close**     | Orchestration Report, archive    |

---

## 5. Engine Activation

**Função:** **Como e quando** motores são activados.

### 5.1 Activation triggers

| Trigger                 | Exemplo                                 |
| ----------------------- | --------------------------------------- |
| **Project phase**       | Concept → Site + Spatial + Design       |
| **User task**           | "Optimizar implantação" → Site only     |
| **Upstream completion** | Design Approval → CDIE + GHIE           |
| **Event**               | Model updated → RIE stale → re-activate |
| **Regulatory update**   | Norm change → Regulatory refresh        |
| **Sync request**        | GH bake → RIE + Synchronization Session |

### 5.2 Activation rules

1. Consult **Execution Graph** — dependencies satisfied?
2. Load **Shared Context** snapshot filtrado
3. Load **Decision Package** — blocking facts
4. Check **reuse** — artefacto Stale? (OrP8)
5. Set Execution State → Running
6. On complete → artefact refs → Shared Memory
7. Emit completion event → Event Bus

### 5.3 Parallel vs sequential

| Pattern        | When                                                      |
| -------------- | --------------------------------------------------------- |
| **Sequential** | Site → Spatial → Behavioral → Design (default pre-design) |
| **Parallel**   | Regulatory + Design Language durante briefing             |
| **Fan-out**    | Design Approval → CDIE + DLIE refresh parallel            |
| **Join**       | Engineering requires RIE Completed + DIE Decision         |

Execution Graph declara **parallel groups** e **join gates**.

### 5.4 Minimum pipeline by project type

| Type                       | Minimum Engine Pipeline                                                                                                                                                                                                                                                                                                |
| -------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Civil building**         | Context → Domain → Regulatory + Environmental + Material + Lighting + Acoustics + Human Experience + Simulation + Digital Twin + Sustainability + Certification + Cost + Design Philosophy → Site → Spatial → Behavioral → Creativity → Design → Communication + ArchViz → PIF → CDIE → GHIE → RIE → EIE → FIE → CONIE |
| **Promotional stand**      | Context → Domain → Regulatory → Spatial → DLIE → Design → PIF → GHIE → RIE                                                                                                                                                                                                                                             |
| **Parametric exploration** | Context → PIF → CDIE → GHIE → RIE                                                                                                                                                                                                                                                                                      |
| **Documentation only**     | Context → RIE → EIE                                                                                                                                                                                                                                                                                                    |

Orchestration **propõe** pipeline — humano confirma em Engine Session bootstrap.

---

## 6. Context Sharing

**Função:** **Shared Context** — um contexto, múltiplas vistas de motor.

### 6.1 Authority

[Context Engine](CONTEXT_ENGINE.md) é **única fonte** de Shared Context. Orquestração **não constrói** contexto paralelo.

### 6.2 Context sharing model

| Mechanism             | Behavior                             |
| --------------------- | ------------------------------------ |
| **PCM master**        | Project Cognitive Model — versioned  |
| **Context Snapshot**  | Point-in-time para activação motor   |
| **Discipline filter** | architecture · promotional · archviz |
| **Domain overlay**    | Domain Context — ENG-02              |
| **Engine scope tag**  | Snapshot tagged `for_engine: ENG-11` |

### 6.3 Context update propagation

1. Motor completa → pode emitir **context delta proposal** (não fact until validated)
2. Context Engine merge → new PCM version
3. Event Bus → `context.updated`
4. Downstream motors → Stale if affected
5. Orquestração schedules re-run **only** Stale engines — OrP8

### 6.4 Anti-pattern prevented

Motor A constrói contexto local ≠ PCM → **proibido** — OrP1.

---

## 7. Memory Sharing

**Função:** **Shared Memory** — facts, artefactos, referências.

### 7.1 Authority

[Knowledge Graph](KNOWLEDGE_GRAPH.md) + Project Brain + artefactos engine versionados.

### 7.2 Memory layers

| Layer                | Content                      | Write authority                     |
| -------------------- | ---------------------------- | ----------------------------------- |
| **KG facts**         | Nodes, claims, evidence      | Validated ingestion + human confirm |
| **Project Brain**    | Decisions                    | Human approval only                 |
| **Engine artefacts** | Site Model, Design DNA, etc. | Owning engine → refs in KG          |
| **Workspace refs**   | Rhino file, GH definition    | RIE/GHIE — reference only           |

### 7.3 Memory sharing rules

| Rule                   | Behavior                                            |
| ---------------------- | --------------------------------------------------- |
| **Read via snapshot**  | Motor lê Shared Memory snapshot — não live mutation |
| **Write via owner**    | Só motor owner escreve artefacto tipo               |
| **Reference edges**    | KG `references` — Rhino/GH meshes                   |
| **No duplicate facts** | OrP2 — Spatial Program lives once — SPIE owns       |
| **Version pin**        | Artefact `@v3` — consumer declares version          |

### 7.4 Reuse (OrP8)

Before activation:

- Required output artefact exists?
- Version still valid (inputs unchanged)?
- **Yes** → skip Running — link existing
- **No** → Stale → activate

---

## 8. Decision Coordination

**Função:** **Decision Package** — decisões humanas fluem downstream sem re-litígio.

### 8.1 Decision Package structure

| Component                       | Source                        |
| ------------------------------- | ----------------------------- |
| **Design Decisions**            | DIE approvals → Project Brain |
| **Geometry Decisions**          | CDIE + human → Project Brain  |
| **Site approval**               | Site Strategy confirmed       |
| **Spatial approval**            | Spatial Strategy confirmed    |
| **Engineering Approval**        | EIE gate                      |
| **Regulatory certificates**     | Validation Certificate        |
| **Original Design Certificate** | DLIE                          |

### 8.2 Decision flow

```
Motor proposes → Human approves → Project Brain fact
    → Decision Package updated
    → Event Bus: decision.confirmed
    → Downstream motors unlock (Blocked → Activated)
```

### 8.3 Read-only contract

Motors **read** Decision Package — **never** treat proposal as decision. OrP3.

### 8.4 Decision conflict

New decision contradicts prior → Context Engine Conflict Record → Conflict Resolution §9.

---

## 9. Conflict Resolution

**Função:** Conflitos **cross-engine** — não silenciosos.

### 9.1 Conflict types

| Tipo                 | Exemplo                                      |
| -------------------- | -------------------------------------------- |
| **Context**          | SCU semantic clash                           |
| **Decision**         | New layout vs approved Design Decision       |
| **Regulatory**       | Spatial vs Compliance Matrix fail            |
| **Workspace**        | Rhino model vs GH bake mismatch              |
| **Artefact version** | CDIE intent vs stale GH definition           |
| **Resource**         | Two motors require human gate simultaneously |

### 9.2 Conflict Report (orchestration)

| Campo                      | Conteúdo                        |
| -------------------------- | ------------------------------- |
| **Conflict ID**            | Identificador                   |
| **Engines involved**       | ENG-XX list                     |
| **Type**                   | §9.1                            |
| **Severity**               | Blocking / Major / Minor        |
| **Execution State impact** | Which motors Blocked            |
| **Resolution owner**       | Human role                      |
| **Status**                 | Open / Resolved / Accepted risk |

### 9.3 Resolution process

1. Detect — engine or Context Engine
2. Broadcast — Event Bus
3. Block downstream per Execution Graph
4. Surface — Conversation Layer / user
5. Human resolves
6. Update PCM / Decision Package
7. Unblock — Stale affected engines
8. Log — Orchestration Report

### 9.4 Orchestration never auto-resolves

Orquestração **coordena** resolução — não escolhe design, norma ou geometria.

---

## 10. Event Bus

**Função:** **Barramento conceptual de eventos** — motores notificam, Orquestração despatacha.

### 10.1 Event categories (conceptual)

| Category       | Examples                                                            |
| -------------- | ------------------------------------------------------------------- |
| **Lifecycle**  | `session.started`, `engine.completed`, `engine.failed`              |
| **Context**    | `context.updated`, `conflict.detected`                              |
| **Decision**   | `decision.confirmed`, `approval.pending`                            |
| **Workspace**  | `rhino.model.updated`, `gh.bake.completed`, `gh.definition.changed` |
| **Regulatory** | `compliance.fail`, `norm.updated`                                   |
| **Gate**       | `gate.open`, `gate.blocked`                                         |

### 10.2 Event anatomy

| Field              | Content                              |
| ------------------ | ------------------------------------ |
| **Event ID**       | Unique                               |
| **Type**           | Category.type                        |
| **Source engine**  | ENG-XX                               |
| **Timestamp**      | ISO                                  |
| **Payload ref**    | Artefact/version IDs — not bulk data |
| **Correlation ID** | Engine Session                       |

### 10.3 Orchestration as dispatcher

Event Bus **não implementa** lógica de negócio. Orquestração:

1. Receives event
2. Updates Execution State
3. Evaluates Execution Graph
4. Schedules activations / marks Stale
5. Triggers Synchronization Session if workspace event

### 10.4 Idempotency

Same event twice → second ignored if state unchanged — evita redundant processing.

---

## 11. Rhino Workspace Synchronization

**Função:** Manter **workspace Rhino** alinhado com decisões e motores.

### 11.1 Synchronization Session (Rhino)

| Campo               | Conteúdo                                   |
| ------------------- | ------------------------------------------ |
| **Session ID**      | Identificador                              |
| **Rhino model ref** | Version, path ref                          |
| **Source of truth** | Decision Package + Production Model policy |
| **Pending changes** | RIE proposals not applied                  |
| **GH bake queue**   | Pending bakes from GHIE                    |
| **Sync state**      | In sync / Drift / Conflict                 |

### 11.2 Sync triggers

| Event                     | Action                                        |
| ------------------------- | --------------------------------------------- |
| `decision.confirmed`      | RIE may propose model update                  |
| `gh.bake.completed`       | RIE ingest — layer policy                     |
| Human edit in Rhino       | `rhino.model.updated` → GHIE Stale if managed |
| RIE organization proposal | Human authorize before apply                  |

### 11.3 Drift detection

Rhino model diverged from Decision Package / last validated state → **Drift** → Conflict Report if material.

### 11.4 RIE as Rhino workspace governor

[Rhino Intelligence Engine](RHINO_INTELLIGENCE_ENGINE.md) executa inteligência — Orquestração **schedules** RIE activations e **tracks** sync state.

---

## 12. Grasshopper Workspace Synchronization

**Função:** Manter **workspace Grasshopper** alinhado com Parametric Intent e Rhino.

### 12.1 Synchronization Session (Grasshopper)

| Campo                     | Conteúdo                         |
| ------------------------- | -------------------------------- |
| **Session ID**            | Identificador                    |
| **GH definition ref**     | Computational Asset version      |
| **Parametric Intent ref** | CDIE                             |
| **Bake policy**           | Add / replace — human authorized |
| **Slider state hash**     | Exploration state — conceptual   |
| **Sync state**            | In sync / Drift / Conflict       |

### 12.2 Sync triggers

| Event                           | Action                                   |
| ------------------------------- | ---------------------------------------- |
| `decision.confirmed` (geometry) | GHIE may propose definition update       |
| Parametric Intent change        | GHIE Stale — regenerate Definition Graph |
| GH bake                         | Event → RIE Synchronization Session      |
| Human edit definition           | Mark fork — GHIE re-validate             |

### 12.3 GH ↔ Rhino coupling

```
CDIE Parametric Intent
    → GHIE Computational Asset
    → [Human bake gate]
    → RIE Construction Model
```

Orquestração **never** bake without G6 gate ([Grasshopper Intelligence Engine](GRASSHOPPER_INTELLIGENCE_ENGINE.md)).

### 12.4 Avoid redundant recompute

GH definition unchanged + Parametric Intent unchanged → skip GHIE Running — reuse Computational Asset.

---

## 13. Multi-Agent Collaboration

**Função:** Múltiplos motores (e humanos) **collaboram** sem sobrescrever.

### 13.1 Collaboration model

| Actor               | Role                           |
| ------------------- | ------------------------------ |
| **Human architect** | Approvals, edits, authorship   |
| **Orchestration**   | Schedule, state, sync          |
| **Engines**         | Specialized propose + artefact |
| **Context/Memory**  | Shared substrate               |

### 13.2 Concurrent engine rules

| Situation                              | Rule                            |
| -------------------------------------- | ------------------------------- |
| Two engines write same artefact type   | **Forbidden** — single owner    |
| Two engines read same snapshot         | **Allowed**                     |
| Engine running + human gate same scope | **Blocked** until human         |
| Parallel read-only analysis            | **Allowed** — Regulatory + DLIE |

### 13.3 Human-in-the-loop gates (orchestration enforced)

| Gate                        | Blocks                   |
| --------------------------- | ------------------------ |
| Design Approval             | CDIE, GHIE, RIE material |
| Geometry Decision           | GH bake, RIE execute     |
| Engineering Approval        | Fabrication release      |
| Site / Spatial Strategy     | DIE layout final         |
| Original Design Certificate | Aesthetic finalize       |

OrP9 — pipeline **hard stop** at gate.

### 13.4 Conversation as coordination UI

[AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) §11 Conversation Layer — surface blocked state, pending approvals, Conflict Reports.

---

## 14. Workflow

**Função:** **Master workflow** — projecto completo Rhino/GH.

### 14.1 Master Engine Pipeline (default civil)

```
[1] Bootstrap
    Human creates project
    → Context Engine (ENG-00) → Shared Context
    → Knowledge Graph (ENG-01) → Shared Memory init
    → Domain Intelligence (ENG-02) → Domain Context
    → Engine Session created

[2] Intake
    → Regulatory (ENG-03) — Regulatory Context
    → Environmental (ENG-15) — Environmental Profile draft
    → Material (ENG-18) — Material Strategy + Library draft
    → Lighting (ENG-19) — Lighting Strategy draft
    → Acoustics (ENG-21) — Acoustic Strategy draft
    → Human Experience (ENG-22) — Experience Strategy draft
    → Simulation (ENG-23) — Simulation Strategy draft
    → Digital Twin (ENG-24) — Digital Twin Profile seed draft
    → Certification (ENG-16) — Certification Profile draft (when targeted)
    → Sustainability (ENG-13) — Sustainability Profile draft (consumes MIE)
    → Cost (ENG-14) — Cost Profile draft
    → Design Language (ENG-04) — Reference Profiles
    → Design Philosophy (ENG-17) — Design Philosophy Profile draft

[3] Territorial
    → Environmental Report available → Site Intelligence (ENG-10) → Site Strategy
    → Human Site Approval → Decision Package

[4] Spatial
    → Spatial Intelligence (ENG-11) → Optimized Layout
    → Human Spatial Approval → Decision Package

[4b] Behavioral + Human Experience
    → Behavioral Intelligence (ENG-12) → Behavior Report
    → Human Experience (ENG-22) → Human Experience Intelligence Report
    → Human Behavior + Experience Approval → Decision Package

[5] Design
    → Creativity (ENG-25) — Creative Session, Concept Generator, Idea Graph
    → Design Intelligence (ENG-20) → Design Approval
    → Decision Package

[5b] Communication (transversal — on demand + phase gates)
    → Communication (ENG-26) — Communication Profile, Story Graph, deliverables
    → Human comms approval gate (client-facing)

[5c] ArchViz (transversal — on demand + phase gates — requires RIE handoff for T2+)
    → ArchViz (ENG-60) — Visualization Profile, Visual Knowledge Graph, render intent
    → Human viz approval gate (client-facing T3+)

[6] Parametric
    → Parametric Intelligence Framework — Parametric Strategy
    → Computational Design (ENG-30) → Computational Proposal
    → Grasshopper Intelligence (ENG-31) → Computational Asset
    → Human bake gate

[7] Rhino workspace
    → Synchronization Session (GH→Rhino)
    → Rhino Intelligence (ENG-40) → Production Model path
    → Human validation

[8] Production
    → Engineering Intelligence (ENG-50) → Fabrication Package
    → Engineering Approval

[8a] Fabrication
    → Fabrication Intelligence (ENG-52) → Production Package
    → Human Production Package approval

[8b] Construction
    → Construction Intelligence (ENG-51) → Construction Report
    → Human Construction Plan approval

[9] Close
    → Orchestration Report
    → Session archive
```

### 14.2 Execution Graph (simplified)

```mermaid
flowchart TD
    C[Context + KG] --> D[Domain + Regulatory]
    D --> ENV[Environmental IE]
    ENV --> S[Site IE]
    S --> SP[Spatial IE]
    SP --> BH[Behavioral IE]
    BH --> DI[Design IE]
    DI --> CD[CDIE]
    CD --> GH[GHIE]
    GH -->|bake gate| R[Rhino IE]
    R --> E[Engineering IE]
    E --> FAB[Fabrication IE]
    FAB --> CON[Construction IE]
```

### 14.3 Task-scoped pipelines

User task **"check compliance only"** → Orchestration builds minimal pipeline: Context → Regulatory → Report — não activar Site/GH.

---

## 15. Rules

| ID        | Regra                                              |
| --------- | -------------------------------------------------- |
| **OrR1**  | Engine Session obrigatória por projecto activo     |
| **OrR2**  | Shared Context só via Context Engine               |
| **OrR3**  | Shared Memory — single fact source — KG            |
| **OrR4**  | Decision Package read-only para motores            |
| **OrR5**  | Execution Graph respeitado — no skip dependency    |
| **OrR6**  | Human gate — hard stop — OrP9                      |
| **OrR7**  | Conflict blocking → downstream Blocked             |
| **OrR8**  | Reuse artefact if not Stale — OrP8                 |
| **OrR9**  | Rhino/GH sync after bake — Synchronization Session |
| **OrR10** | Orchestration Report em session close              |
| **OrR11** | New engine — registry amendment only               |
| **OrR12** | Event correlation ID — traceability                |

---

## 16. Constraints

| Constraint                       | Descrição                             |
| -------------------------------- | ------------------------------------- |
| **Coordination only**            | No domain intelligence                |
| **No parallel context**          | OrP1                                  |
| **No decision write by engines** | OrP3                                  |
| **No auto-approval**             | Gates human                           |
| **No silent drift**              | Sync sessions mandatory               |
| **Registry authority**           | ENG-XX official list                  |
| **Implementation agnostic**      | Event Bus conceptual                  |
| **Constitution alignment**       | Human authorship                      |
| **Stale honesty**                | Re-run when inputs change             |
| **Promotion stand parity**       | Same orchestration — shorter pipeline |

---

## 17. Anti-Patterns

| Anti-pattern                             | Perigo           | Correção        |
| ---------------------------------------- | ---------------- | --------------- |
| **Orchestration thinks**                 | Duplica motores  | OrP10           |
| **Silent engine skip**                   | Missing analysis | OrR5            |
| **Context silo per engine**              | Inconsistency    | OrR2            |
| **Proposal as decision**                 | False progress   | OrR4            |
| **GH bake without gate**                 | Lost authorship  | OrR9            |
| **Rhino/GH drift ignored**               | Wrong model      | Sync sessions   |
| **Redundant full pipeline**              | Waste            | OrR8 reuse      |
| **Parallel write same artefact**         | Corruption       | §13.2           |
| **Shadow engine unregistered**           | Ungoverned       | OrR11           |
| **Event storm re-run**                   | Idempotency fail | §10.4           |
| **Skip Regulatory**                      | Illegal project  | Master pipeline |
| **Orchestration auto-resolves conflict** | Wrong fix        | §9.4            |

---

## 18. Future Evolution

| Extension                        | Governance                                             |
| -------------------------------- | ------------------------------------------------------ |
| ArchViz Intelligence ENG-60      | Active — Visual Knowledge Graph, Visualization Session |
| Real-time collaborative sessions | Multi-user Engine Session                              |
| Distributed engine execution     | Execution Graph extension — EDR                        |
| Visual pipeline editor           | UX — OrR5 preserved                                    |
| ML pipeline optimizer            | Schedule proposal — human confirm                      |
| External tool plugins            | Registry ENG-XX                                        |

**Frozen:** OrP1–10, OrR1–12, context/memory/decision authority split, human gates.

---

## 19. System Governance

**Função:** Governar **registry, amendments, ownership**.

### 19.1 Registry amendment process

1. New engine spec document — AI-XX prompt
2. Assign ENG-XX ID
3. Define inputs, outputs, owner, Execution Graph edges
4. Overlap analysis with existing
5. Chief AI Architect approval
6. Update Engine Registry §3
7. Update Executive Directive Appendix A
8. Update [docs/ai/README.md](README.md)

### 19.2 Ownership

| Component          | Owner              |
| ------------------ | ------------------ |
| Orchestration spec | Chief AI Architect |
| Context Engine     | Context owner      |
| Knowledge Graph    | Knowledge owner    |
| Each ENG-XX        | Document owner     |
| Registry           | Chief AI Architect |

### 19.3 Versioning orchestration spec

OIE versioned — breaking pipeline change → major bump — migration notes for active sessions.

### 19.4 Audit

Orchestration Report archived — activations, skips, conflicts, reuse stats — project audit trail.

---

## 20. Epílogo

_Chief AI Architect — PE AI Studio — 2026_

O Orchestration Intelligence Engine é o **sistema nervoso** — não o cérebro, não o músculo, não o olho.

Dezenas de motores sabem pensar sítio, espaço, forma, norma, paramétrica, Rhino, Grasshopper e obra. Sem orquestração, são coro sem maestro — cada um canta a sua partitura, o projecto desintegra-se em silos, o Rhino diverge do Grasshopper, a decisão humana perde-se entre propostas.

Orquestração **inicia a sessão, activa no momento certo, partilha contexto e memória, respeita decisões, para nos gates, sincroniza workspaces, reutiliza o já calculado, e reporta**. A inteligência continua nos motores. A **coerência** vive aqui.

**Coordene. Sincronize. Não pense pelo projecto. O organismo inteiro serve o arquitecto.**

---

## Document History

| Version | Date       | Author             | Changes                                   |
| ------- | ---------- | ------------------ | ----------------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Orchestration Intelligence Engine |

## Related Documents

| Document                                                                                            | Relationship                          |
| --------------------------------------------------------------------------------------------------- | ------------------------------------- |
| [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md)                                 | System parent — Engine Collaboration  |
| [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md)                                           | Cognitive parent                      |
| [Context Engine](CONTEXT_ENGINE.md)                                                                 | Shared Context authority              |
| [Knowledge Graph](KNOWLEDGE_GRAPH.md)                                                               | Shared Memory authority               |
| [Multi-Agent Orchestration Architecture](../architecture/MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md) | MAOA — cognitive multi-agent parent   |
| [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md)                   | PAOS — cognitive OS parent            |
| [Knowledge Graph Architecture](../architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md)                     | Semantic architecture — USG           |
| [AI Platform Architecture](../AI_PLATFORM_ARCHITECTURE.md)                                          | Runtime implementation boundary       |
| All ENG-XX engines                                                                                  | Registry §3                           |
| [Rhino & Grasshopper Copilot Framework](RHINO_GRASSHOPPER_COPILOT_FRAMEWORK.md)                     | Live behavioral assistance            |
| [Behavioral Intelligence Engine](BEHAVIORAL_INTELLIGENCE_ENGINE.md)                                 | ENG-12 — human behavior               |
| [Sustainability Intelligence Engine](SUSTAINABILITY_INTELLIGENCE_ENGINE.md)                         | ENG-13 — environmental transversal    |
| [Cost Intelligence Engine](COST_INTELLIGENCE_ENGINE.md)                                             | ENG-14 — economic transversal         |
| [Construction Intelligence Engine](CONSTRUCTION_INTELLIGENCE_ENGINE.md)                             | ENG-51 — construction execution       |
| [Fabrication Intelligence Engine](FABRICATION_INTELLIGENCE_ENGINE.md)                               | ENG-52 — manufacturing                |
| [Environmental Intelligence Engine](ENVIRONMENTAL_INTELLIGENCE_ENGINE.md)                           | ENG-15 — natural/climate intelligence |
| [Certification Intelligence Engine](CERTIFICATION_INTELLIGENCE_ENGINE.md)                           | ENG-16 — voluntary certification      |
| [Design Philosophy Intelligence Engine](DESIGN_PHILOSOPHY_INTELLIGENCE_ENGINE.md)                   | ENG-17 — design philosophy            |
| [Material Intelligence Engine](MATERIAL_INTELLIGENCE_ENGINE.md)                                     | ENG-18 — material science             |
| [Lighting Intelligence Engine](LIGHTING_INTELLIGENCE_ENGINE.md)                                     | ENG-19 — lighting reasoning           |
| [Acoustics Intelligence Engine](ACOUSTICS_INTELLIGENCE_ENGINE.md)                                   | ENG-21 — acoustics reasoning          |
| [Human Experience Intelligence Engine](HUMAN_EXPERIENCE_INTELLIGENCE_ENGINE.md)                     | ENG-22 — human experience             |
| [Simulation Intelligence Engine](SIMULATION_INTELLIGENCE_ENGINE.md)                                 | ENG-23 — simulation reasoning         |
| [Digital Twin Intelligence Engine](DIGITAL_TWIN_INTELLIGENCE_ENGINE.md)                             | ENG-24 — digital twin lifecycle       |
| [Creativity & Innovation Intelligence Engine](CREATIVITY_INNOVATION_INTELLIGENCE_ENGINE.md)         | ENG-25 — creativity & innovation      |
| [Communication Intelligence Engine](COMMUNICATION_INTELLIGENCE_ENGINE.md)                           | ENG-26 — communication & narrative    |
| [ArchViz Intelligence Engine](ARCHVIZ_INTELLIGENCE_ENGINE.md)                                       | ENG-60 — architectural visualization  |
| [Spatial Intelligence Engine](SPATIAL_INTELLIGENCE_ENGINE.md)                                       | Upstream — spatial structure          |

## Master Pipeline Reference

See §14.1 — default civil building pipeline. Promotional, parametric-only, and documentation-only variants in §5.4.
