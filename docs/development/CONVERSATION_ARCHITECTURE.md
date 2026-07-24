# Conversation Architecture

## Conversation — Ciclo de Vida e Estrutura de Diálogos

| Field                    | Value                                                                                                                                     |
| ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**          | DEV28-PEAI-2026                                                                                                                           |
| **Version**              | 1.0                                                                                                                                       |
| **Status**               | **Active — Maximum Conversation Authority**                                                                                               |
| **Owner**                | Chief Software Architect · Chief AI Architect                                                                                             |
| **Co-owners**            | CTO · Chief Product Architect                                                                                                             |
| **Issued under**         | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                                       |
| **Parent authority**     | [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV02 · [Session Architecture](SESSION_ARCHITECTURE.md) DEV27                           |
| **Upstream alignment**   | [Session Architecture](SESSION_ARCHITECTURE.md) DEV27                                                                                     |
| **Downstream alignment** | [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md) DEV20 · [Workflow Architecture](WORKFLOW_ARCHITECTURE.md) DEV26 |
| **Execution alignment**  | [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV03                                                                                     |
| **Last Reviewed**        | 2026-07-23                                                                                                                                |
| **Horizon**              | Permanent — evolves via ADR + versioned amendment only                                                                                    |
| **Nature**               | **Conversation management layer** — dialogue structure, messages — no intent · no task execution · no planning                            |

**Autoridade:** Este documento define **oficialmente a Conversation Architecture** do PE AI Studio — camada responsável por **estruturar, organizar, versionar e governar diálogos** entre utilizadores, agentes e o sistema.

**Distinção inviolável:**

| Documento                                                                                                               | Pergunta                                    | Escopo                              |
| ----------------------------------------------------------------------------------------------------------------------- | ------------------------------------------- | ----------------------------------- |
| **Conversation (este doc)**                                                                                             | _Como estruturar diálogos?_                 | Messages, timeline, context — DEV28 |
| [Conversation Engine Implementation Architecture](../implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | _Como materializar gestão de conversações?_ | Messages · turns · history — IMP12  |
| [Session Architecture](SESSION_ARCHITECTURE.md)                                                                         | _Como manter continuidade operacional?_     | Session lifecycle — DEV27           |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md)                                               | _Como transformar mensagens em objetivos?_  | Execution Plan — DEV20              |
| [Workflow Architecture](WORKFLOW_ARCHITECTURE.md)                                                                       | _Como orquestrar processos?_                | Workflow Graph — DEV26              |
| [Multi-Agent Collaboration Architecture](MULTI_AGENT_COLLABORATION_ARCHITECTURE.md)                                     | _Como agentes colaboram?_                   | Agent protocols — DEV25             |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)                                                                       | _Onde vive ConversationService?_            | DEV02 API alignment                 |

**Regras de isolamento:**

- Conversation **NÃO interpreta** intenções — DEV20
- Conversation **NÃO executa** Tasks — DEV22
- Conversation **NÃO realiza** planejamento — DEV21
- **Única** responsabilidade: **gerir ciclo de vida e estrutura das conversações** — DEV28R12
- Toda comunicação via **Runtime** — DEV28R7
- **Session** mantém continuidade; **Conversation** organiza diálogo; **Intent** transforma mensagens em objetivos — visão oficial

---

## Princípio Fundamental

A Conversation Architecture constitui o **mecanismo oficial de gerenciamento de conversações** do PE AI Studio.

Uma **Conversation** representa uma **sequência lógica de interações** pertencente a uma [Session](SESSION_ARCHITECTURE.md), podendo conter múltiplas intenções, workflows e execuções.

**Session** mantém continuidade.  
**Conversation** organiza o diálogo.  
**Intent** transforma mensagens em objetivos.

---

## Princípio Arquitetural Oficial

> _"A Conversation Architecture estabelece o mecanismo oficial de gerenciamento de conversações do PE AI Studio, organizando diálogos como estruturas persistentes, versionáveis e auditáveis, preservando a separação entre continuidade operacional, interação conversacional e execução cognitiva."_

---

## Official Artifacts

| Artefacto                 | Definição                          |
| ------------------------- | ---------------------------------- |
| **Conversation Registry** | Registered conversations — DEV28R1 |
| **Conversation Manifest** | Schema version, policy refs        |
| **Conversation Timeline** | Ordered dialogue events — DEV28R4  |
| **Message Index**         | Message lookup — DEV28R3           |
| **Lifecycle Report**      | State transition trace             |
| **Conversation Audit**    | Conformidade DEV28R — DEV28R10     |

---

## Official Conversation Graph

O **Conversation Graph (CNV Graph)** — node type `CNV_*`:

```
Session (DEV27)
    ↓
Conversation Manager (DEV28)
    ↓
Conversation Registry · Conversation Context Manager
    ↓
Message Manager · Timeline Manager
    ↓
Intent Orchestration (DEV20)
    ↓
Workflow (DEV26) · Planning · Execution (DEV21–25)
    ↓
Runtime (DEV03)
```

---

## Platform Stack Position

| Layer                 | DEV                 | Conversation role                                         |
| --------------------- | ------------------- | --------------------------------------------------------- |
| Application           | DEV04 · DEV08 · CLI | **Channel adapters** — no interaction logic               |
| **Human Interaction** | **DEV29**           | **Normalizes input · composes output** — DEV29R3, DEV29R4 |
| Session               | DEV27               | Hosts one or more conversations — DEV28R2, DEV28R11       |
| **Conversation**      | **DEV28**           | **Dialogue structure** — DEV28R1                          |
| Orchestration         | DEV20               | Transforms messages → Execution Plan                      |
| Workflow              | DEV26               | Processes triggered from conversation                     |
| Planning · Execution  | DEV21–25            | Scoped to conversation + session                          |
| Runtime host          | DEV03               | Hosts I/O — DEV28R7                                       |

---

## 1. Mission

Organizar **diálogos** de forma **persistente**, **rastreável**, **reproduzível** e **independente da interface** utilizada.

**Objectivos:**

1. Autoridade oficial sobre conversações — DEV28R12
2. Identidade persistente — DEV28R1
3. Uma conversation por session scope — DEV28R2
4. Messages owned by conversation — DEV28R3
5. Conversation Timeline — DEV28R4
6. Conversation Context — DEV28R5
7. Interface-independent — DEV28R6
8. Runtime-only I/O — DEV28R7
9. Versionamento — DEV28R8
10. Telemetria — DEV28R9
11. Multi-conversation per session — DEV28R11
12. Auditabilidade — DEV28R10

---

## 2. Vision

**Visão:** Session mantém continuidade. Conversation organiza o diálogo. Intent transforma mensagens em objetivos.

| Dimensão                 | Estado alvo                                     |
| ------------------------ | ----------------------------------------------- |
| **Conversation First**   | Every dialogue scoped to conversation — DEV28R1 |
| **Message Oriented**     | Message Model — DEV28R3                         |
| **Context Aware**        | Conversation Context — DEV28R5                  |
| **Platform Independent** | Same model in Rhino, GH, CLI — DEV28R6          |
| **Persistent**           | Durable registry + timeline                     |
| **Versionable**          | Conversation Version Manager — DEV28R8          |
| **Deterministic**        | Same message sequence → same timeline           |
| **Observable**           | Conversation Monitor + telemetry — DEV28R9      |
| **Composable**           | Multiple conversations per session — DEV28R11   |
| **Auditable**            | Conversation Audit — DEV28R10                   |

---

## 3. Development Principles

### 3.1 Conversation qualities (DEV28P1–10)

| ID           | Princípio                          |
| ------------ | ---------------------------------- |
| **DEV28P1**  | **Conversation First** — DEV28R1   |
| **DEV28P2**  | **Message Oriented** — DEV28R3     |
| **DEV28P3**  | **Context Aware** — DEV28R5        |
| **DEV28P4**  | **Platform Independent** — DEV28R6 |
| **DEV28P5**  | **Persistent**                     | Registry + timeline      |
| **DEV28P6**  | **Versionable** — DEV28R8          |
| **DEV28P7**  | **Deterministic**                  | Ordered Message Timeline |
| **DEV28P8**  | **Observable** — DEV28R9           |
| **DEV28P9**  | **Composable** — DEV28R11          |
| **DEV28P10** | **Auditable** — DEV28R10           |

### 3.2 Inviolable rules (DEV28R1–12)

| ID           | Regra                                                                                                              |
| ------------ | ------------------------------------------------------------------------------------------------------------------ |
| **DEV28R1**  | **Toda Conversation possui identidade persistente**                                                                |
| **DEV28R2**  | **Toda Conversation pertence exatamente a uma Session**                                                            |
| **DEV28R3**  | **Toda Message pertence exatamente a uma Conversation**                                                            |
| **DEV28R4**  | **Toda alteração gera Conversation Timeline**                                                                      |
| **DEV28R5**  | **Toda Conversation mantém Conversation Context**                                                                  |
| **DEV28R6**  | **Toda Conversation é independente da interface**                                                                  |
| **DEV28R7**  | **Toda comunicação ocorre exclusivamente através do Runtime**                                                      |
| **DEV28R8**  | **Toda Conversation suporta versionamento**                                                                        |
| **DEV28R9**  | **Toda Conversation produz telemetria**                                                                            |
| **DEV28R10** | **Toda Conversation é auditável**                                                                                  |
| **DEV28R11** | **Uma Session pode conter múltiplas Conversations**                                                                |
| **DEV28R12** | **A Conversation Architecture constitui a autoridade oficial sobre gerenciamento de conversações do PE AI Studio** |

---

## 4. Repository Architecture

### 4.1 Code location

```
packages/core-sdk/
└── conversation/                   # DEV28 authority
    ├── manager/                    # Conversation Manager
    ├── registry/                   # Conversation Registry
    ├── context/                    # Conversation Context Manager
    ├── state/                      # Conversation State Manager
    ├── lifecycle/                  # Conversation Lifecycle Manager
    ├── messages/                   # Message Manager
    ├── timeline/                   # Timeline Manager
    ├── validator/                  # Conversation Validator
    ├── monitor/                    # Conversation Monitor
    ├── version/                    # Conversation Version Manager
    ├── telemetry/                  # Conversation Telemetry
    ├── audit/                      # Conversation Audit Manager
    ├── models/                     # Conversation, Message, Context
    └── pipelines/                  # Official pipelines §15.1
```

**Note:** Conversation **never** parses intent — DEV20. **Never** executes tasks — DEV22. Messages flow to Intent Orchestration via Runtime — DEV28R7.

### 4.2 Conversation flow

```
Runtime receives CreateConversationRequest (session_id from DEV27)
    → Conversation Creation Pipeline — DEV28R1, DEV28R2
    → Initialization Pipeline — Conversation Context — DEV28R5
    → Message Registration Pipeline — Message Manager — DEV28R3
    → Context Synchronization Pipeline
    → On user/agent message → Timeline update — DEV28R4
    → Runtime dispatches to DEV20 Intent Orchestration (message → plan)
    → Conversation Telemetry + Audit — DEV28R9, DEV28R10
    → Completed / Cancelled → Archived
```

### 4.3 Forbidden locations

- **No intent parsing in** conversation/ — DEV20
- **No planning in** conversation/ — DEV21
- **No message storage in** apps/rhino-plugin/ — DEV04 thin
- **No conversation without session_id** — DEV28R2
- **Orphan messages** — DEV28R3 forbidden
- **No bypass Runtime** — DEV28R7

---

## 5. Package Architecture

### 5.1 Official components

| Component                          | Responsibility                                |
| ---------------------------------- | --------------------------------------------- |
| **Conversation Manager**           | Orchestrate conversation pipelines — DEV28R12 |
| **Conversation Registry**          | Conversation identity — DEV28R1               |
| **Conversation Context Manager**   | Persistent dialogue context — DEV28R5         |
| **Conversation State Manager**     | State machine — §5.2                          |
| **Conversation Lifecycle Manager** | Create, pause, resume, close                  |
| **Message Manager**                | Register, index messages — DEV28R3            |
| **Timeline Manager**               | Conversation Timeline — DEV28R4               |
| **Conversation Validator**         | Policy on create/message                      |
| **Conversation Monitor**           | Live dialogue trace — DEV28R9                 |
| **Conversation Version Manager**   | Version lineage — DEV28R8                     |
| **Conversation Telemetry**         | Metrics — DEV28R9                             |
| **Conversation Audit Manager**     | Conversation Audit — DEV28R10                 |

### 5.2 Conversation states (canonical)

| State           | Description                       |
| --------------- | --------------------------------- |
| **Created**     | Conversation registered — DEV28R1 |
| **Initialized** | Context bound — DEV28R5           |
| **Active**      | Accepting messages                |
| **Waiting**     | Awaiting user or system response  |
| **Paused**      | Temporarily suspended             |
| **Resumed**     | Returned from pause               |
| **Completed**   | Dialogue closed normally          |
| **Cancelled**   | Explicit cancel                   |
| **Archived**    | Immutable history — DEV28R8       |

### 5.3 Canonical models

| Model                     | Schema owner | Required                            |
| ------------------------- | ------------ | ----------------------------------- |
| **Conversation Model**    | DEV28        | Per conversation — DEV28R1          |
| **Message Model**         | DEV28        | Per message — DEV28R3               |
| **Conversation Context**  | DEV28        | Yes — DEV28R5                       |
| **Conversation State**    | DEV28        | State machine                       |
| **Conversation Timeline** | DEV28        | Append-only — DEV28R4               |
| **Conversation Metadata** | DEV28        | session_id, interface ref — DEV28R2 |
| **Conversation Policy**   | DEV28        | Retention, message limits           |
| **Conversation Version**  | DEV28        | Version lineage — DEV28R8           |

### 5.4 Message model — DEV28R3

Every message includes:

| Field               | Description                                        |
| ------------------- | -------------------------------------------------- |
| **Message ID**      | Persistent identity — DEV28R3                      |
| **Conversation ID** | Owning conversation — DEV28R1                      |
| **Session ID**      | Parent session — DEV28R2                           |
| **Role**            | user · agent · system                              |
| **Content ref**     | Normalized payload — not raw platform widget state |
| **Timestamp**       | Ordered in Timeline — DEV28R4                      |
| **Interface ref**   | Origin UI — DEV28R6 — audit only                   |

---

## 6. Application Architecture

### 6.1 Session → Conversation → Intent pipeline

```
Active Session (DEV27)
    → CreateConversation(session_id) — DEV28R2
    → User message registered — Message Manager — DEV28R3
    → Conversation Timeline updated — DEV28R4
    → Runtime → DEV20 Intent Orchestration (message → Execution Plan)
    → DEV26 Workflow / DEV21–25 as triggered
    → Agent/system reply → Message Manager → Timeline
    → Conversation Audit
```

### 6.2 Multi-conversation sessions — DEV28R11

One session may host **multiple** conversations:

```
Session (DEV27)
    ├── Conversation A — design exploration
    ├── Conversation B — code review thread
    └── Conversation C — agent handoff log
```

Each conversation has **isolated** Conversation Context — DEV28R5. Shared Session Context (DEV27) remains session-level only.

### 6.3 Integration with DEV27 (Session)

| DEV27             | DEV28                                                           |
| ----------------- | --------------------------------------------------------------- |
| Session lifecycle | Conversation scoped to session_id — DEV28R2                     |
| Session Context   | Session-level; Conversation Context is dialogue-level — DEV28R5 |
| Session suspend   | Conversations → Paused                                          |
| DEV28R11          | Multiple conversations per session                              |

### 6.4 Integration with DEV20 (Intent)

Conversation **registers** messages; Intent Orchestration **interprets**:

```
Message (DEV28) → Runtime → Intent Orchestration (DEV20) → Execution Plan
```

Conversation **never** embeds intent parsing — DEV28R12 boundary with DEV20.

---

## 7. SDK Architecture

| Direction                           | Allowed                                     |
| ----------------------------------- | ------------------------------------------- |
| Application → Runtime               | send_message, create_conversation — DEV28R7 |
| Runtime → Conversation              | ConversationManager API                     |
| Conversation → Intent Orchestration | **Via Runtime** — message dispatch          |
| Conversation → Workflow             | **Via Runtime** — after DEV20               |
| Application → Conversation direct   | **No** — DEV28R7                            |
| Message → Conversation bypass       | **No** — DEV28R3                            |

DTOs published in `sdk/` — `PeAiStudio.Conversation.*`.

---

## 8. Runtime Architecture

### 8.1 End-to-end flow (DEV27 → DEV28 → DEV20)

```
User
    → DEV27 Session
    → DEV28 Conversation — messages + timeline
    → DEV20 Intent — message → Execution Plan
    → DEV26 Workflow → DEV21–25
    → DEV03 Runtime
```

### 8.2 Interface independence — DEV28R6

Same Conversation Model whether the user interacts via:

| Interface            | DEV            | Conversation role            |
| -------------------- | -------------- | ---------------------------- |
| Rhino Plugin         | DEV04          | Submits messages via Runtime |
| Grasshopper Platform | DEV08          | Submits messages via Runtime |
| CLI                  | DEV01 apps/cli | Submits messages via Runtime |
| Cloud / API          | headless       | Same Message Model           |

UI widgets **never** own conversation state — DEV28R6.

---

## 9. State Management

### 9.1 Conversation lifecycle transitions

```
Created → Initialized → Active ↔ Waiting
              ↘ Paused → Resumed → Active
              ↘ Completed → Archived
              ↘ Cancelled → Archived
```

### 9.2 Persistence — DEV28R1

| Artifact                  | Persistence            |
| ------------------------- | ---------------------- |
| **Conversation Registry** | Durable                |
| **Message Index**         | Durable — DEV28R3      |
| **Conversation Timeline** | Append-only — DEV28R4  |
| **Conversation Context**  | Durable — DEV28R5      |
| **Conversation Audit**    | Append-only — DEV28R10 |

---

## 10. Dependency Rules

### 10.1 Dependency matrix

| From                  | To                    | Allowed                            |
| --------------------- | --------------------- | ---------------------------------- |
| conversation/         | session/ models       | Read session_id — DEV28R2          |
| conversation/         | intent-orchestration/ | **Via Runtime** — message dispatch |
| conversation/         | workflow/             | **Via Runtime** — after intent     |
| conversation/         | Runtime API           | Yes — DEV28R7                      |
| intent-orchestration/ | conversation/         | Read message refs — lineage        |
| apps/                 | conversation/         | **Via Runtime only**               |
| session/              | conversation/         | List by session_id — DEV28R11      |

---

## 11. Coding Standards

| Standard                                         | Rule                                                                  |
| ------------------------------------------------ | --------------------------------------------------------------------- |
| **Namespace**                                    | `PeAiStudio.Core.Conversation.<area>`                                 |
| **session_id + conversation_id** on all messages | DEV28R2, DEV28R3                                                      |
| **Timeline on every mutation**                   | DEV28R4                                                               |
| **No intent logic in conversation/**             | DEV20 boundary                                                        |
| **Logging**                                      | `conversation_id`, `message_id`, `session_id`, `conversation_version` |
| **Tests**                                        | Golden conversation + message fixtures                                |

---

## 12. Testing Strategy

**Location:** `tests/core-sdk/conversation/`.

| Test type                      | Scope                                       |
| ------------------------------ | ------------------------------------------- |
| **Unit**                       | Message manager, timeline, state, validator |
| **Contract**                   | DEV28R1–R12 compliance                      |
| **Session binding**            | DEV28R2                                     |
| **Message ownership**          | DEV28R3                                     |
| **Timeline**                   | DEV28R4                                     |
| **Multi-conversation session** | DEV28R11                                    |
| **Interface independence**     | DEV28R6                                     |
| **Versioning**                 | DEV28R8                                     |
| **Integration**                | Mock Runtime → DEV20 intent from message    |

---

## 13. Build Pipeline

- Built as part of `packages/core-sdk/conversation/`
- **Conversation Manifest** in CI
- **Golden conversation fixtures** regression suite

---

## 14. Release Strategy

- Conversation schema version in Conversation Manifest
- New message type → minor version
- Breaking Conversation Model → major

---

## 15. Rules

### 15.1 Official pipelines

| Pipeline                             | Purpose                                  |
| ------------------------------------ | ---------------------------------------- |
| **Conversation Creation Pipeline**   | Register conversation — DEV28R1, DEV28R2 |
| **Message Registration Pipeline**    | Message Manager — DEV28R3                |
| **Context Synchronization Pipeline** | Conversation Context — DEV28R5           |
| **Lifecycle Management Pipeline**    | Active, pause, complete                  |
| **Versioning Pipeline**              | Conversation Version Manager — DEV28R8   |
| **Telemetry Pipeline**               | DEV28R9                                  |
| **Archiving Pipeline**               | Completed → Archived                     |
| **Audit Pipeline**                   | Conversation Audit — DEV28R10            |

### 15.2 Public API

| API                  | Purpose                               |
| -------------------- | ------------------------------------- |
| **Conversation API** | Create, list, close — Runtime bridge  |
| **Message API**      | Send, list messages — DEV28R3         |
| **Timeline API**     | Query Conversation Timeline — DEV28R4 |
| **Lifecycle API**    | Pause, resume, cancel                 |
| **Registry API**     | Conversation Registry — DEV28R1       |
| **Telemetry API**    | Metrics export — DEV28R9              |

---

## 16. Constraints

| Constraint                     | Descrição |
| ------------------------------ | --------- |
| **Persistent identity**        | DEV28R1   |
| **Single session parent**      | DEV28R2   |
| **Message ownership**          | DEV28R3   |
| **Conversation Context**       | DEV28R5   |
| **No intent parsing**          | DEV20     |
| **Runtime only**               | DEV28R7   |
| **Multi-conversation allowed** | DEV28R11  |

---

## 17. Anti-Patterns

| Anti-pattern                            | Violation                         | Correctivo                   |
| --------------------------------------- | --------------------------------- | ---------------------------- |
| **Chat history in plugin localStorage** | DEV28R6, DEV28R7                  | Conversation API via Runtime |
| **Message without conversation_id**     | DEV28R3                           | Message Manager              |
| **Intent parsing in conversation/**     | DEV20 boundary                    | intent-orchestration/        |
| **Conversation without session**        | DEV28R2                           | Session first — DEV27        |
| **Skip Conversation Timeline**          | DEV28R4                           | Timeline Manager             |
| **Execute task in conversation/**       | DEV22 boundary                    | task-execution/              |
| **Confuse DEV27 with DEV28**            | DEV27 = session; DEV28 = dialogue |
| **Confuse DEV28 with DEV20**            | DEV28 stores; DEV20 interprets    |
| **Silent message drop**                 | DEV28R10                          | Conversation Audit           |
| **Skip conversation telemetry**         | DEV28R9                           | Conversation Telemetry       |

---

## 18. Future Evolution

| Horizon                           | Capability                      |
| --------------------------------- | ------------------------------- |
| **Thread branching**              | Fork conversation from message  |
| **Cross-conversation references** | Explicit link model             |
| **Encrypted message store**       | At-rest policy                  |
| **Multimodal message types**      | Image, geometry ref attachments |

**Frozen:** DEV28R1–12, components §5.1, states §5.2, pipelines §15.1, CNV Graph schema.

---

## 19. Integration

### 19.1 Development stack

| Documento                                                                                                                               | Integração                            |
| --------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------- |
| [Human Interaction Architecture](HUMAN_INTERACTION_ARCHITECTURE.md) DEV-29                                                              | Upstream input — DEV29R2, DEV29R3     |
| [Human Interaction Engine Implementation Architecture](../implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP13 | Message source — IMP13R2              |
| [Session Architecture](SESSION_ARCHITECTURE.md) DEV-27                                                                                  | Parent session — DEV28R2, DEV28R11    |
| [Session Engine Implementation Architecture](../implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP11                     | Session parent scope — IMP11R4        |
| [Conversation Engine Implementation Architecture](../implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP12           | Conversation implementation — IMP12R4 |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md) DEV-20                                                        | Message → Execution Plan              |
| [Workflow Architecture](WORKFLOW_ARCHITECTURE.md) DEV-26                                                                                | Processes from conversation           |
| [Planning Architecture](PLANNING_ARCHITECTURE.md) DEV-21                                                                                | Scoped to conversation                |
| [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md) DEV-22                                                                    | Execution scoped                      |
| [Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md) DEV-23                                                            | Agent messages in timeline            |
| [Tool Invocation Architecture](TOOL_INVOCATION_ARCHITECTURE.md) DEV-24                                                                  | Tool results as messages              |
| [Multi-Agent Collaboration Architecture](MULTI_AGENT_COLLABORATION_ARCHITECTURE.md) DEV-25                                              | Agent dialogue protocols              |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV-03                                                                                  | Host — DEV28R7                        |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV-02                                                                                | ConversationService alignment         |
| [Rhino Plugin Architecture](RHINO_PLUGIN_ARCHITECTURE.md) DEV-04                                                                        | Message UI consumer                   |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV-08                                                        | Message UI consumer                   |

### 19.2 Ownership matrix

| Topic                                                        | Owner                |
| ------------------------------------------------------------ | -------------------- |
| **Conversation Architecture**                                | **DEV28 (this doc)** |
| **Conversation implementation (messages · turns · history)** | **IMP12**            |
| **CNV Graph schema**                                         | **DEV28** (`CNV_*`)  |
| **Session parent**                                           | DEV27                |
| **Intent interpretation**                                    | DEV20                |
| **Runtime host**                                             | DEV03                |

### 19.3 Cross-platform stack summary

| Layer                 | DEV                 |
| --------------------- | ------------------- |
| Application           | DEV04 · DEV08 · CLI |
| **Human Interaction** | **DEV29**           |
| Session               | DEV27               |
| **Conversation**      | **DEV28**           |
| Orchestration         | DEV20               |
| Workflow              | DEV26               |
| Planning · Execution  | DEV21–25            |
| Runtime host          | DEV03               |

---

## 20. Epilogue

Continuidade de sessão não é diálogo. A Conversation Architecture é a **estrutura formal do diálogo** — mensagens identificadas, timeline auditável, contexto conversacional persistente, múltiplas conversas por sessão, independente de Rhino, Grasshopper ou CLI.

A [Session Architecture](SESSION_ARCHITECTURE.md) **mantém continuidade**. A **Conversation Architecture** **organiza o diálogo**. A [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md) **transforma mensagens em objetivos**.

Sem DEV28, mensagens seriam efémeras ou presas à UI. Com DEV28, **cada mensagem tem conversation_id**, **cada diálogo é versionável**, **cada alteração entra na timeline** — pronto para intent, workflow e execução downstream.

> _"A Conversation Architecture estabelece o mecanismo oficial de gerenciamento de conversações do PE AI Studio, organizando diálogos como estruturas persistentes, versionáveis e auditáveis, preservando a separação entre continuidade operacional, interação conversacional e execução cognitiva."_

---

## Document History

| Version | Date       | Author                   | Changes                                             |
| ------- | ---------- | ------------------------ | --------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Conversation Architecture — DEV28-PEAI-2026 |

## Related Documents

| Document                                                                                                                          | Relationship                           |
| --------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------- |
| [Development Index](README.md)                                                                                                    | Navigation                             |
| [Architecture Baseline & Governance](ARCHITECTURE_BASELINE_GOVERNANCE.md) DEV-30                                                  | Baseline scope — DEV30R1               |
| [Human Interaction Architecture](HUMAN_INTERACTION_ARCHITECTURE.md) DEV-29                                                        | Upstream input normalization — DEV29R2 |
| [Human Interaction Engine Implementation Architecture](../implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | Message source — IMP13                 |
| [Session Architecture](SESSION_ARCHITECTURE.md)                                                                                   | Parent session — DEV27                 |
| [Conversation Engine Implementation Architecture](../implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)           | Conversation packages — IMP12          |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md)                                                         | Downstream — DEV20                     |
| [Rhino Plugin Architecture](RHINO_PLUGIN_ARCHITECTURE.md)                                                                         | UI consumer — DEV04                    |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                                                         | UI consumer — DEV08                    |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                                                                | tests/core-sdk/conversation/           |

## Conversation Pipeline

```
Session → Create Conversation → Register Message → Timeline → Intent → Workflow
```
