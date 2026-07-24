# Tool Invocation Architecture

## Tool Invocation — Seleção, Autorização e Invocação Segura de Ferramentas

| Field                   | Value                                                                                                                                                                                               |
| ----------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**         | DEV24-PEAI-2026                                                                                                                                                                                     |
| **Version**             | 1.0                                                                                                                                                                                                 |
| **Status**              | **Active — Maximum Tool Invocation Authority**                                                                                                                                                      |
| **Owner**               | Chief Software Architect · Chief AI Architect                                                                                                                                                       |
| **Co-owners**           | CTO · Chief Product Architect                                                                                                                                                                       |
| **Issued under**        | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                                                                                                 |
| **Parent authority**    | [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV02 · [Monorepo Architecture](MONOREPO_ARCHITECTURE.md) DEV01                                                                                   |
| **Upstream alignment**  | [Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md) DEV23 · [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md) DEV22                                                   |
| **Cognitive alignment** | [Multi-Agent Orchestration Architecture](../architecture/MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md) CA-05 · [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) CA-06 |
| **Execution alignment** | [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV03 — invocation dispatch                                                                                                                         |
| **Last Reviewed**       | 2026-07-23                                                                                                                                                                                          |
| **Horizon**             | Permanent — evolves via ADR + versioned amendment only                                                                                                                                              |
| **Nature**              | **Tool invocation layer** — capability → tool call — no intent · no planning · no cognitive logic                                                                                                   |

**Autoridade:** Este documento define **oficialmente a Tool Invocation Architecture** do PE AI Studio — camada responsável por **selecionar, validar, autorizar, invocar e monitorar ferramentas** utilizadas por agentes especializados durante a execução de Tasks.

**Distinção inviolável:**

| Documento                                                                                                                     | Pergunta                                                | Escopo                                        |
| ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------- | --------------------------------------------- |
| **Tool Invocation (este doc)**                                                                                                | _Como agentes acedem a ferramentas?_                    | Resolve, authorize, invoke, normalize — DEV24 |
| [Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md)                                                         | _Quem executa cada task?_                               | Assignment — DEV23                            |
| [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md)                                                                 | _Como executar tasks?_                                  | Schedule, queue, execute — DEV22              |
| [Planning Architecture](PLANNING_ARCHITECTURE.md)                                                                             | _Como decompor planos?_                                 | Task Graph — DEV21                            |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md)                                                     | _Como transformar pedidos?_                             | Execution Plan — DEV20                        |
| [Rhino Command Engine Architecture](RHINO_COMMAND_ENGINE_ARCHITECTURE.md)                                                     | _Como materializar comandos Rhino?_                     | Platform tool adapter — DEV06                 |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)                                         | _Como materializar comandos GH?_                        | Platform tool adapter — DEV16                 |
| [Tool Invocation Engine Implementation Architecture](../implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | _Como materializar invocação de ferramentas?_           | Registry · invoke · normalize — IMP10         |
| [Autonomous Execution Architecture](../architecture/AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                                     | _Como seleccionar e invocar ferramentas autonomamente?_ | Tool selection · autonomy limits — AUT01      |
| [Capability Routing Architecture](../architecture/CAPABILITY_ROUTING_ARCHITECTURE.md)                                         | _Quais tools usar por objectivo?_                       | Tool routing intent — DEC07                   |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)                                                                             | _Onde vive a cognição?_                                 | **Not in Tool Invocation** — DEV02            |

**Regras de isolamento:**

- Nenhum agente acede a ferramentas **directamente** — DEV24R2
- Toda invocação ocorre através da **Tool Invocation Layer** — DEV24R12
- Tool Invocation **NÃO interpreta** intenções — DEV24
- Tool Invocation **NÃO realiza** planejamento — DEV24
- Tool Invocation **NÃO executa** lógica cognitiva — DEV24
- **Única** responsabilidade: **orquestrar acesso seguro às ferramentas** — DEV24R12
- Toda comunicação via **Runtime** — DEV24R7
- Agentes conhecem **capacidades**; Tool Invocation traduz em **chamadas concretas** — visão oficial

---

## Princípio Fundamental

A Tool Invocation Architecture constitui o **mecanismo oficial de utilização de ferramentas** por agentes especializados do PE AI Studio.

**Os agentes não conhecem APIs.**  
**Os agentes conhecem capacidades.**  
**A Tool Invocation traduz capacidades em chamadas concretas às ferramentas.**

Permite utilização **padronizada**, **segura**, **rastreável**, **reproduzível** e **independente da implementação**.

---

## Princípio Arquitetural Oficial

> _"A Tool Invocation Architecture estabelece o mecanismo oficial de utilização de ferramentas do PE AI Studio, convertendo capacidades abstratas em invocações concretas, preservando segurança, rastreabilidade, independência de implementação e separação entre agentes, ferramentas e cognição."_

---

## Official Artifacts

| Artefacto               | Definição                                |
| ----------------------- | ---------------------------------------- |
| **Tool Registry**       | Registered tools + identity — DEV24R3    |
| **Invocation Manifest** | Schema version, tool refs, policy refs   |
| **Capability Matrix**   | Tool × capability map — DEV24R1, DEV24R4 |
| **Permission Report**   | Authorization evidence — DEV24R5         |
| **Invocation Report**   | Per-invocation trace — DEV24R10          |
| **Telemetry Report**    | Metrics aggregates — DEV24R9             |
| **Invocation Audit**    | Conformidade DEV24R — traceability       |

---

## Official Invocation Graph

O **Tool Invocation Graph (TIV Graph)** — node type `TIV_*`:

```
Agent (assigned — DEV23)
    ↓
Capability Request
    ↓
Tool Resolver (DEV24)
    ↓
Authorization Engine
    ↓
Invocation Engine
    ↓
Tool Adapter
    ↓
External Tool (DEV06 · DEV16 · DEV17–19 · connectors)
    ↓
Response Normalizer
    ↓
Runtime (DEV03)
    ↓
Agent / Task Execution (DEV22)
```

---

## Platform Stack Position

| Layer               | DEV            | Tool Invocation role                         |
| ------------------- | -------------- | -------------------------------------------- |
| Orchestration       | DEV20          | Upstream lineage                             |
| Workflow            | DEV26          | Process orchestration scope                  |
| Planning            | DEV21          | Produces Execution Graph                     |
| Coordination        | DEV23          | Assigns owning agent                         |
| Task Execution      | DEV22          | Hosts agent execution — triggers invocations |
| **Tool Invocation** | **DEV24**      | **Capability → tool call**                   |
| Collaboration       | DEV25          | Multi-agent protocols                        |
| Runtime host        | DEV03          | Hosts invocation I/O — DEV24R7               |
| Platform tools      | DEV06 · DEV16  | Rhino / GH Command Engine adapters           |
| Parametric engines  | DEV17–19       | Generation / Analysis / Debug adapters       |
| Cognitive tools     | DEV02 services | Memory, Knowledge, Reasoning adapters        |

---

## 1. Mission

Permitir que agentes especializados utilizem ferramentas de maneira **padronizada**, **segura**, **rastreável**, **reproduzível** e **independente da implementação**.

**Objectivos:**

1. Autoridade oficial sobre utilização de ferramentas — DEV24R12
2. Invocação derivada de Capability registrada — DEV24R1
3. Zero acesso directo agente → ferramenta — DEV24R2
4. Identidade persistente por ferramenta — DEV24R3
5. Capacidades declaradas por ferramenta — DEV24R4
6. Autorização pré-execução — DEV24R5
7. Resposta normalizada — DEV24R6
8. Runtime-only I/O — DEV24R7
9. Implementação-agnóstico — DEV24R8
10. Telemetria obrigatória — DEV24R9
11. Falha → Invocation Report — DEV24R10
12. Invocação reproduzível — DEV24R11

---

## 2. Vision

**Visão:** Os agentes não conhecem APIs. Os agentes conhecem capacidades. A Tool Invocation traduz capacidades em chamadas concretas às ferramentas.

| Dimensão                 | Estado alvo                                            |
| ------------------------ | ------------------------------------------------------ |
| **Capability First**     | Every invocation from registered capability — DEV24R1  |
| **Tool Agnostic**        | Adapter Manager hides implementation — DEV24R8         |
| **Deterministic**        | Same capability + context → same resolution — DEV24R11 |
| **Secure by Default**    | Authorization Engine — DEV24R5                         |
| **Least Privilege**      | Permission Model per agent + task                      |
| **Replayable**           | Full invocation trace — DEV24R11                       |
| **Observable**           | Invocation Monitor + telemetry — DEV24R9               |
| **Extensible**           | Custom Tool registration                               |
| **Platform Independent** | Capability refs — DEV24R8                              |
| **Auditable**            | Invocation Audit                                       |

---

## 3. Development Principles

### 3.1 Invocation qualities (DEV24P1–10)

| ID           | Princípio                          |
| ------------ | ---------------------------------- |
| **DEV24P1**  | **Capability First** — DEV24R1     |
| **DEV24P2**  | **Tool Agnostic** — DEV24R8        |
| **DEV24P3**  | **Deterministic** — DEV24R11       |
| **DEV24P4**  | **Secure by Default** — DEV24R5    |
| **DEV24P5**  | **Least Privilege**                | Permission Model |
| **DEV24P6**  | **Replayable** — DEV24R11          |
| **DEV24P7**  | **Observable** — DEV24R9           |
| **DEV24P8**  | **Extensible**                     | Tool Registry    |
| **DEV24P9**  | **Platform Independent** — DEV24R8 |
| **DEV24P10** | **Auditable**                      | Invocation Audit |

### 3.2 Inviolable rules (DEV24R1–12)

| ID           | Regra                                                                                                             |
| ------------ | ----------------------------------------------------------------------------------------------------------------- |
| **DEV24R1**  | **Toda invocação deriva de uma Capability registrada**                                                            |
| **DEV24R2**  | **Nenhum agente acessa ferramentas diretamente**                                                                  |
| **DEV24R3**  | **Toda ferramenta possui identidade persistente**                                                                 |
| **DEV24R4**  | **Toda ferramenta declara capacidades suportadas**                                                                |
| **DEV24R5**  | **Toda invocação é autorizada antes da execução**                                                                 |
| **DEV24R6**  | **Toda resposta é normalizada antes de retornar ao Runtime**                                                      |
| **DEV24R7**  | **Toda comunicação ocorre exclusivamente através do Runtime**                                                     |
| **DEV24R8**  | **Toda invocação é independente da implementação da ferramenta**                                                  |
| **DEV24R9**  | **Toda execução gera telemetria**                                                                                 |
| **DEV24R10** | **Toda falha produz Invocation Report**                                                                           |
| **DEV24R11** | **Toda invocação é reproduzível**                                                                                 |
| **DEV24R12** | **A Tool Invocation Architecture constitui a autoridade oficial sobre utilização de ferramentas no PE AI Studio** |

---

## 4. Repository Architecture

### 4.1 Code location

```
packages/core-sdk/
└── tool-invocation/              # DEV24 authority
    ├── registry/                 # Tool Registry · Capability Registry
    ├── resolver/                 # Tool Resolver
    ├── authorization/            # Authorization Engine
    ├── invocation/               # Invocation Engine
    ├── adapters/                 # Adapter Manager · Tool Adapters
    ├── normalization/            # Response Normalizer
    ├── retry/                    # Retry Manager
    ├── timeout/                  # Timeout Controller
    ├── sandbox/                  # Sandbox Manager
    ├── monitor/                  # Invocation Monitor
    ├── telemetry/                # Telemetry Collector
    ├── models/                   # Tool, Capability, Invocation, Permission
    └── pipelines/                # Official pipelines §15.1
```

**Note:** Agents **never** import tool SDKs directly — DEV24R2. All tool access flows through Invocation Engine via Runtime — DEV24R7.

### 4.2 Invocation flow

```
Agent emits CapabilityRequest (via Runtime — during DEV22 task execution)
    → Capability Resolution Pipeline — Tool Resolver — DEV24R1
    → Authorization Pipeline — Authorization Engine — DEV24R5
    → Invocation Pipeline — Invocation Engine → Tool Adapter — DEV24R8
    → External Tool (DEV06 · DEV16 · DEV17–19 · connector)
    → Normalization Pipeline — Response Normalizer — DEV24R6
    → Retry Pipeline (on transient failure) — Retry Manager
    → Monitoring Pipeline — Invocation Monitor — DEV24R9
    → On failure → Invocation Report — DEV24R10
    → Runtime delivers normalized InvocationResult to agent
    → Telemetry + Invocation Audit
```

### 4.3 Forbidden locations

- **No direct agent → tool** calls — DEV24R2
- **No tool access in** agent-coordination/ — assignment only — DEV23
- **No tool logic in** task-execution/ scheduler — DEV22 dispatches via Runtime
- **No intent parsing in** tool-invocation/ — DEV20
- **No planning in** tool-invocation/ — DEV21
- **No cognitive reasoning in** tool-invocation/ — DEV02 services invoked as tools only
- **No bypass Runtime** — DEV24R7

---

## 5. Package Architecture

### 5.1 Official components

| Component                | Responsibility                               |
| ------------------------ | -------------------------------------------- |
| **Tool Registry**        | Tool identity + metadata — DEV24R3           |
| **Capability Registry**  | Capability → tool mapping — DEV24R1, DEV24R4 |
| **Tool Resolver**        | Capability Request → Tool Model — DEV24R1    |
| **Authorization Engine** | Permission check — DEV24R5                   |
| **Invocation Engine**    | Execute invocation lifecycle                 |
| **Adapter Manager**      | Load and route Tool Adapters — DEV24R8       |
| **Response Normalizer**  | Canonical InvocationResult — DEV24R6         |
| **Retry Manager**        | Transient failure retry policy               |
| **Timeout Controller**   | Per-tool timeout enforcement                 |
| **Sandbox Manager**      | Isolated execution for untrusted tools       |
| **Telemetry Collector**  | Metrics — DEV24R9                            |
| **Invocation Monitor**   | Live invocation trace — DEV24R9              |

### 5.2 Tool types (canonical registry)

| Tool type              | Typical adapter target                             |
| ---------------------- | -------------------------------------------------- |
| **Platform Tool**      | DEV06 Rhino CE · DEV16 GH CE                       |
| **Runtime Tool**       | DEV03 Runtime services                             |
| **Memory Tool**        | cognitive.memory — DEV02                           |
| **Knowledge Tool**     | cognitive.knowledge — DEV02                        |
| **Reasoning Tool**     | cognitive.reason — DEV02                           |
| **Planning Tool**      | planning.advise — read-only — **not** DEV21 replan |
| **Analysis Tool**      | grasshopper.analyze → DEV18                        |
| **Generation Tool**    | grasshopper.generate → DEV17                       |
| **Debug Tool**         | grasshopper.debug → DEV19                          |
| **External Connector** | HTTP, MCP, third-party APIs                        |
| **System Tool**        | OS-level utilities — sandboxed                     |
| **Custom Tool**        | Registered extension — DEV24R3                     |

Tool types map to **adapters** — agents see **capabilities only** — DEV24R1, DEV24R2.

### 5.3 Canonical models

| Model                  | Schema owner | Required                             |
| ---------------------- | ------------ | ------------------------------------ |
| **Tool Model**         | DEV24        | Per registered tool — DEV24R3        |
| **Capability Model**   | DEV24        | Per capability — DEV24R1             |
| **Invocation Model**   | DEV24        | Per invocation request/response      |
| **Invocation Context** | DEV24        | task_id, agent_id, session — DEV23R1 |
| **Invocation Result**  | DEV24        | Normalized output — DEV24R6          |
| **Permission Model**   | DEV24        | Agent × capability × tool — DEV24R5  |
| **Tool Policy**        | DEV24        | Timeout, retry, sandbox rules        |

### 5.4 Permission model — DEV24R5

Every invocation requires:

| Field                | Description                    |
| -------------------- | ------------------------------ |
| **Invocation ID**    | Stable identifier              |
| **Agent ID**         | Requesting agent — DEV23R1     |
| **Task ID**          | Owning task — DEV22            |
| **Capability ref**   | Requested capability — DEV24R1 |
| **Tool ID**          | Resolved tool — DEV24R3        |
| **Permission grant** | Authorization Engine decision  |
| **Policy refs**      | Least privilege evidence       |

---

## 6. Application Architecture

### 6.1 Capability → Invocation pipeline

```
CapabilityRequest (from agent via Runtime — DEV22 execution context)
    → Capability Resolution Pipeline — Tool Resolver — DEV24R1
    → Authorization Pipeline — Permission Model — DEV24R5
    → Invocation Pipeline — Invocation Engine + Adapter — DEV24R8
    → Normalization Pipeline — Response Normalizer — DEV24R6
    → InvocationResult → Runtime → Agent
    → Invocation Audit — DEV24R11
```

### 6.2 Agent isolation — DEV24R2

Agents **never** hold tool credentials or SDK handles:

```
Agent → CapabilityRequest("grasshopper.generate") → Runtime
    → DEV24 resolves → authorizes → invokes DEV17 adapter
    → Normalized result → Runtime → Agent
```

Direct `import rhino` or `Grasshopper` API from agent code is **forbidden** — DEV24R2.

### 6.3 Reproducibility — DEV24R11

Deterministic invocation requires:

- Immutable **Capability Registry** snapshot — DEV24R1
- Versioned **Tool Registry** — DEV24R3
- Stable **Tool Resolver** rules
- Configuration hash in Invocation Audit
- Full invocation trace for replay

---

## 7. SDK Architecture

| Direction                       | Allowed                            |
| ------------------------------- | ---------------------------------- |
| Agent → Runtime                 | CapabilityRequest only — DEV24R2   |
| Runtime → Tool Invocation       | InvokeCapabilityRequest            |
| Tool Invocation → Runtime       | InvocationResult, events — DEV24R7 |
| Tool Invocation → Tool Adapters | Yes — internal — DEV24R8           |
| Tool Invocation → External Tool | Via Adapter only                   |
| Agent → Tool direct             | **No** — DEV24R2                   |
| Application → Tool Invocation   | **No** direct — via Runtime        |

DTOs published in `sdk/` — `PeAiStudio.ToolInvocation.*`.

---

## 8. Runtime Architecture

### 8.1 End-to-end flow (DEV20 → DEV24)

```
UserRequest
    → DEV20 → Execution Plan
    → DEV26 → Workflow Graph → orchestrated phases
    → DEV21 → DEV23 → DEV22 → DEV25
    → Agent CapabilityRequest → DEV24 → Tool → normalized result
    → DEV06 / DEV16 / DEV17–19 / connectors
```

### 8.2 Integration with DEV23 (Agent Coordination)

| DEV23                    | DEV24                                            |
| ------------------------ | ------------------------------------------------ |
| Assigns agent to task    | Agent invokes tools within assignment scope      |
| Capability Model (agent) | Capability Model (tool) — DEV24R1                |
| Execution Ownership      | Invocation Context agent_id + task_id            |
| DEV23R6 capability gate  | DEV24R5 authorization extends agent capabilities |

Agent capabilities (DEV23) define **what the agent may request**; Tool Invocation validates **what tools may satisfy** the request — DEV24R5.

### 8.3 Integration with Command Engines (DEV06 · DEV16)

Platform Command Engines register as **Platform Tools**:

| Capability ref          | Adapter                            |
| ----------------------- | ---------------------------------- |
| `rhino.*`               | DEV06 Rhino Command Engine adapter |
| `grasshopper.command.*` | DEV16 GH Command Engine adapter    |

DEV24 **does not replace** Command Engines — it **routes** capability requests to them — DEV24R8.

---

## 9. State Management

### 9.1 Invocation job states

```
Requested → Resolving → Authorizing → Invoking → Normalizing → Completed
                              ↘ Denied → Permission Report
                              ↘ Failed → Invocation Report — DEV24R10
                              ↘ Retrying → Invoking
                              ↘ TimedOut → Invocation Report
```

### 9.2 Invocation context

| Field              | Description                    |
| ------------------ | ------------------------------ |
| **Invocation ID**  | Unique trace                   |
| **Task ID**        | DEV22 task scope               |
| **Agent ID**       | DEV23 owner — DEV23R1          |
| **Capability ref** | Requested capability — DEV24R1 |
| **Tool ID**        | Resolved tool — DEV24R3        |
| **Session ref**    | Runtime session — DEV03        |

---

## 10. Dependency Rules

### 10.1 Dependency matrix

| From             | To                         | Allowed                           |
| ---------------- | -------------------------- | --------------------------------- |
| tool-invocation/ | agent-coordination/ models | Read agent capabilities — DEV23R2 |
| tool-invocation/ | task-execution/            | Read task context — via Runtime   |
| tool-invocation/ | command-engine adapters    | Yes — DEV06, DEV16                |
| tool-invocation/ | grasshopper/* engines      | Yes — DEV17–19 adapters           |
| tool-invocation/ | Runtime API                | Yes — DEV24R7                     |
| agents/          | tool-invocation/           | **Via Runtime only** — DEV24R2    |
| agents/          | external tools             | **No** — DEV24R2                  |
| task-execution/  | tool-invocation/           | **Via Runtime** — DEV24R7         |

---

## 11. Coding Standards

| Standard                             | Rule                                                                |
| ------------------------------------ | ------------------------------------------------------------------- |
| **Namespace**                        | `PeAiStudio.Core.ToolInvocation.<area>`                             |
| **Capability-only surface**          | Agents emit capability refs — DEV24R1                               |
| **No direct tool imports in agents** | DEV24R2                                                             |
| **Normalize all responses**          | DEV24R6                                                             |
| **Authorize before invoke**          | DEV24R5                                                             |
| **Logging**                          | `invocation_id`, `capability_ref`, `tool_id`, `agent_id`, `task_id` |
| **Tests**                            | Golden capability → invocation fixtures                             |

---

## 12. Testing Strategy

**Location:** `tests/core-sdk/tool-invocation/`.

| Test type              | Scope                                      |
| ---------------------- | ------------------------------------------ |
| **Unit**               | Resolver, authorization, normalizer        |
| **Contract**           | DEV24R1–R12 compliance                     |
| **No direct access**   | Agent cannot bypass layer — DEV24R2        |
| **Authorization gate** | Deny unauthorized — DEV24R5                |
| **Normalization**      | Canonical InvocationResult — DEV24R6       |
| **Traceability**       | Invocation Report — DEV24R10               |
| **Reproducibility**    | Same input → same resolution — DEV24R11    |
| **Integration**        | Mock Runtime → mock adapter → agent result |
| **Adapter contract**   | DEV06/DEV16 adapter conformance            |

---

## 13. Build Pipeline

- Built as part of `packages/core-sdk/tool-invocation/`
- **Invocation Manifest** in CI
- **Golden invocation fixtures** regression suite
- **Capability Matrix** validation in CI

---

## 14. Release Strategy

- Invocation schema version in Invocation Manifest
- New tool type → minor version
- Breaking Invocation Model → major
- New adapter registration → patch + registry update

---

## 15. Rules

### 15.1 Official pipelines

| Pipeline                           | Purpose                               |
| ---------------------------------- | ------------------------------------- |
| **Capability Resolution Pipeline** | Tool Resolver — DEV24R1               |
| **Authorization Pipeline**         | Authorization Engine — DEV24R5        |
| **Invocation Pipeline**            | Invocation Engine + Adapter — DEV24R8 |
| **Monitoring Pipeline**            | Invocation Monitor — DEV24R9          |
| **Retry Pipeline**                 | Retry Manager                         |
| **Normalization Pipeline**         | Response Normalizer — DEV24R6         |
| **Telemetry Pipeline**             | DEV24R9                               |
| **Audit Pipeline**                 | Invocation Audit — DEV24R11           |

### 15.2 Public API

| API                   | Purpose                            |
| --------------------- | ---------------------------------- |
| **Tool API**          | Tool Registry CRUD — DEV24R3       |
| **Invocation API**    | Invoke capability — Runtime bridge |
| **Capability API**    | Capability Matrix — DEV24R4        |
| **Authorization API** | Permission queries — DEV24R5       |
| **Registry API**      | Tool + capability registration     |
| **Telemetry API**     | Metrics export — DEV24R9           |

---

## 16. Constraints

| Constraint                   | Descrição |
| ---------------------------- | --------- |
| **Capability-derived only**  | DEV24R1   |
| **No direct agent access**   | DEV24R2   |
| **Persistent tool identity** | DEV24R3   |
| **Pre-invoke authorization** | DEV24R5   |
| **Normalized responses**     | DEV24R6   |
| **Runtime only**             | DEV24R7   |
| **Implementation agnostic**  | DEV24R8   |

---

## 17. Anti-Patterns

| Anti-pattern                       | Violation        | Correctivo                    |
| ---------------------------------- | ---------------- | ----------------------------- |
| **Agent imports Rhino/GH SDK**     | DEV24R2          | CapabilityRequest via Runtime |
| **Skip authorization**             | DEV24R5          | Authorization Engine          |
| **Raw tool response to agent**     | DEV24R6          | Response Normalizer           |
| **Unregistered capability invoke** | DEV24R1          | Capability Registry           |
| **Direct agent → Command Engine**  | DEV24R2, DEV24R7 | DEV24 Invocation API          |
| **Silent invocation failure**      | DEV24R10         | Invocation Report             |
| **Cognitive logic in resolver**    | DEV02 boundary   | Tool adapter only             |
| **Planning in tool-invocation/**   | DEV21 boundary   | planning/                     |
| **Intent in tool-invocation/**     | DEV20 boundary   | intent-orchestration/         |
| **Skip invocation telemetry**      | DEV24R9          | Telemetry Collector           |

---

## 18. Future Evolution

| Horizon                           | Capability                   |
| --------------------------------- | ---------------------------- |
| **MCP connector standardization** | External Connector adapter   |
| **Dynamic tool discovery**        | Runtime tool registration    |
| **Invocation cost accounting**    | Telemetry extensions         |
| **Cross-tenant tool isolation**   | Sandbox Manager enhancements |
| **Streaming invocation results**  | Partial normalization        |

**Frozen:** DEV24R1–12, components §5.1, tool types §5.2, pipelines §15.1, TIV Graph schema.

---

## 19. Integration

### 19.1 Development stack

| Documento                                                                                                                           | Integração                             |
| ----------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------- |
| [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md) DEV-20                                                    | Lineage — no direct invoke             |
| [Planning Architecture](PLANNING_ARCHITECTURE.md) DEV-21                                                                            | Task graph context                     |
| [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md) DEV-22                                                                | Invocation during task execution       |
| [Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md) DEV-23                                                        | Agent capability scope — DEV23R2       |
| [Multi-Agent Collaboration Architecture](MULTI_AGENT_COLLABORATION_ARCHITECTURE.md) DEV-25                                          | Agent collaboration context — DEV25R2  |
| [Workflow Architecture](WORKFLOW_ARCHITECTURE.md) DEV-26                                                                            | Process scope — DEV26R2                |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV-03                                                                              | Host — DEV24R7                         |
| [Tool Invocation Engine Implementation Architecture](../implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP10 | Tool invocation — IMP10R4              |
| [Capability Routing Architecture](../architecture/CAPABILITY_ROUTING_ARCHITECTURE.md) DEC-07                                        | Tool routing intent upstream — DEC07R7 |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV-02                                                                            | Cognitive tool adapters                |
| [Rhino Command Engine Architecture](RHINO_COMMAND_ENGINE_ARCHITECTURE.md) DEV-06                                                    | Platform Tool adapter                  |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) DEV-16                                        | Platform Tool adapter                  |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) DEV-17                                  | Generation Tool adapter                |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV-18                                      | Analysis Tool adapter                  |
| [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) DEV-19                                            | Debug Tool adapter                     |
| [Multi-Agent Orchestration Architecture](../architecture/MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md) CA-05                           | Agent tool policy                      |
| [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) CA-06                                             | Agent Manager                          |

### 19.2 Ownership matrix

| Topic                                        | Owner                |
| -------------------------------------------- | -------------------- |
| **Tool Invocation**                          | **DEV24 (this doc)** |
| **Tool invocation (capability → tool call)** | **IMP10**            |
| **TIV Graph schema**                         | **DEV24** (`TIV_*`)  |
| **Agent assignment**                         | DEV23                |
| **Agent collaboration**                      | DEV25                |
| **Task execution**                           | DEV22                |
| **Platform command materialization**         | DEV06 · DEV16        |
| **Runtime host**                             | DEV03                |

### 19.3 Cross-platform stack summary

| Layer               | DEV                      |
| ------------------- | ------------------------ |
| Orchestration       | DEV20                    |
| **Workflow**        | **DEV26**                |
| Planning            | DEV21                    |
| Coordination        | DEV23                    |
| Task Execution      | DEV22                    |
| Collaboration       | DEV25                    |
| **Tool Invocation** | **DEV24**                |
| Runtime host        | DEV03                    |
| Actuation           | DEV06 · DEV16 · DEV17–19 |

---

## 20. Epilogue

Agentes especializados precisam de ferramentas — mas **nunca** devem conhecer implementações. A Tool Invocation Architecture é a **fronteira segura** entre capacidade abstracta e chamada concreta.

A [Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md) **atribui**. A [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md) **executa**. A **Tool Invocation Architecture** **traduz capacidades em invocações** — autorizadas, normalizadas, rastreáveis, reproduzíveis.

Sem DEV24, cada agente seria um acoplamento directo a APIs, SDKs e motores. Com DEV24, **uma capability, uma invocação auditável** — independente de plataforma, segura por defeito, extensível por registo.

> _"A Tool Invocation Architecture estabelece o mecanismo oficial de utilização de ferramentas do PE AI Studio, convertendo capacidades abstratas em invocações concretas, preservando segurança, rastreabilidade, independência de implementação e separação entre agentes, ferramentas e cognição."_

---

## Document History

| Version | Date       | Author                   | Changes                                                |
| ------- | ---------- | ------------------------ | ------------------------------------------------------ |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Tool Invocation Architecture — DEV24-PEAI-2026 |

## Related Documents

| Document                                                                                                                      | Relationship                     |
| ----------------------------------------------------------------------------------------------------------------------------- | -------------------------------- |
| [Development Index](README.md)                                                                                                | Navigation                       |
| [Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md)                                                         | Agent capability scope — DEV23   |
| [Tool Invocation Engine Implementation Architecture](../implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | Tool invocation packages — IMP10 |
| [Multi-Agent Collaboration Architecture](MULTI_AGENT_COLLABORATION_ARCHITECTURE.md)                                           | Agent collaboration — DEV25      |
| [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md)                                                                 | Execution host — DEV22           |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                                                               | Host — DEV03                     |
| [Rhino Command Engine Architecture](RHINO_COMMAND_ENGINE_ARCHITECTURE.md)                                                     | Platform adapter — DEV06         |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)                                         | Platform adapter — DEV16         |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                                                            | tests/core-sdk/tool-invocation/  |

## Invocation Pipeline

```
Capability Request → Resolve → Authorize → Invoke → Normalize → Runtime → Agent
```
