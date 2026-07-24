# Rhino Autonomous Agent Architecture

## AUT-02 — Autoridade Máxima sobre o Agente Autônomo Rhino

| Field                        | Value                                                                                                                                                                                                                                                                                                                                                                                   |
| ---------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**              | AUT02-PEAI-2026                                                                                                                                                                                                                                                                                                                                                                         |
| **Version**                  | 1.0                                                                                                                                                                                                                                                                                                                                                                                     |
| **Status**                   | **Active — Maximum Rhino Autonomous Agent Authority**                                                                                                                                                                                                                                                                                                                                   |
| **Owner**                    | Chief Systems Architect · Chief Product Architect                                                                                                                                                                                                                                                                                                                                       |
| **Co-owners**                | Platform Engineering Lead · Rhino Lead                                                                                                                                                                                                                                                                                                                                                  |
| **Issued under**             | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #125                                                                                                                                                                                                                                                                                                              |
| **Parent authority**         | [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) AUT01 · [Constitution](../00_Constitution.md)                                                                                                                                                                                                                                                                 |
| **Platform alignment**       | [Rhino Plugin Architecture](../development/RHINO_PLUGIN_ARCHITECTURE.md) DEV04 · [Rhino Observer Architecture](../development/RHINO_OBSERVER_ARCHITECTURE.md) DEV05 · [Rhino Command Engine Architecture](../development/RHINO_COMMAND_ENGINE_ARCHITECTURE.md) DEV06 · [Rhino Context Synchronization Architecture](../development/RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) DEV07 |
| **Execution alignment**      | [Tool Invocation Architecture](../development/TOOL_INVOCATION_ARCHITECTURE.md) DEV24 · [Agent Coordination Architecture](../development/AGENT_COORDINATION_ARCHITECTURE.md) DEV23 · [Task Execution Architecture](../development/TASK_EXECUTION_ARCHITECTURE.md) DEV22                                                                                                                  |
| **Implementation alignment** | [Tool Invocation Engine Implementation Architecture](../implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP10 · [Agent Coordination Engine Implementation Architecture](../implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP09                                                                                                         |
| **Domain alignment**         | [Rhino Intelligence Engine](../ai/RHINO_INTELLIGENCE_ENGINE.md) RIE · [Rhino & Grasshopper Copilot Framework](../ai/RHINO_GRASSHOPPER_COPILOT_FRAMEWORK.md)                                                                                                                                                                                                                             |
| **Last Reviewed**            | 2026-07-23                                                                                                                                                                                                                                                                                                                                                                              |
| **Horizon**                  | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                                                                                                                                                                                                                                                 |
| **Nature**                   | **Rhino autonomous agent architecture** — professional modeler workflow — not cognition · not plugin UI                                                                                                                                                                                                                                                                                 |

**Autoridade:** Este documento estabelece **oficialmente** a Rhino Autonomous Agent Architecture do PE AI Studio.

Define **toda a arquitectura do agente responsável por controlar o Rhino** — operando o software **como um modelador profissional**: sessão · documento · camadas · geometria · transformações · booleanas · superfícies · sólidos · meshes · histórico · undo · layouts · materiais · blocos · import/export · validação · auto-correcção · recuperação · performance · auditoria.

**Nenhum subsistema controlará o Rhino autonomamente fora da autoridade definida neste documento e em AUT-01.**

---

## Distinção inviolável

| Documento                                                                                                  | Pergunta                                                   | Escopo                                            |
| ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------- | ------------------------------------------------- |
| **Rhino Autonomous Agent (este doc)**                                                                      | _Como o agente opera o Rhino como modelador profissional?_ | AUT-RH · operações · validação · recovery — AUT02 |
| [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                                  | _Como funciona execução autônoma genérica?_                | AEC · AESM · rollback · audit — AUT01             |
| [Rhino Command Engine Architecture](../development/RHINO_COMMAND_ENGINE_ARCHITECTURE.md)                   | _Como materializar comandos aprovados?_                    | RCG Graph · transactions — DEV06                  |
| [Rhino Observer Architecture](../development/RHINO_OBSERVER_ARCHITECTURE.md)                               | _Como perceber eventos Rhino?_                             | Read-only sensory — DEV05                         |
| [Rhino Plugin Architecture](../development/RHINO_PLUGIN_ARCHITECTURE.md)                                   | _Como apresentar UI no Rhino?_                             | Presentation layer — DEV04                        |
| [Rhino Context Synchronization Architecture](../development/RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) | _Como sincronizar contexto CAD ↔ cognitivo?_               | RCSG Graph — DEV07                                |
| [Rhino Intelligence Engine](../ai/RHINO_INTELLIGENCE_ENGINE.md)                                            | _O que o sistema sabe sobre modelos Rhino?_                | Domain knowledge — RIE                            |
| Direct RhinoCommon calls                                                                                   | _Como aceder API nativa?_                                  | **Forbidden outside Adapters** — DEV06R11         |

**Regra de fronteira:** AUT02 **orquestra** o comportamento do modelador. DEV06 **executa** comandos. DEV05 **observa**. DEV04 **apresenta**. RIE **informa** decisões upstream — AUT02 **não raciocina**.

---

## Princípio Fundamental

Um modelador profissional no Rhino:

- Organiza **camadas** antes de desenhar
- Mantém **seleção** consciente
- Usa **undo** sem medo — porque sabe o que fez
- Valida **geometria** antes de entregar
- **Nunca** corrompe o ficheiro do cliente

O **Rhino Autonomous Agent (AUT-RH)** reproduz esta disciplina operacional — comando a comando, transacção a transacção.

> _"O Rhino Autonomous Agent opera o Rhino com a precisão de um modelador sénior: organizado, reversível, validado e completamente rastreável."_

---

## 1. Architecture Overview

### 1.1 Agent identity

| Field             | Value                                                                         |
| ----------------- | ----------------------------------------------------------------------------- |
| **Agent ID**      | `AUT-RH`                                                                      |
| **Platform**      | McNeel Rhino 8+                                                               |
| **Graph schema**  | `RAH_*` — Rhino Autonomous Agent Graph                                        |
| **Parent cycle**  | [Autonomous Execution Cycle](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) §5 — AUT01 |
| **Command path**  | IMP10 → DEV24 → DEV06 → Rhino Adapters                                        |
| **Observer path** | DEV05 → DEV07 → AUT-RH Validator                                              |

### 1.2 Component stack

| Layer             | Component                                                    | Authority           |
| ----------------- | ------------------------------------------------------------ | ------------------- |
| **Orchestration** | AUT-RH Agent Kernel                                          | AUT02               |
| **Session**       | Rhino Session Manager                                        | AUT02 · IMP11 scope |
| **Document**      | Document Controller                                          | AUT02               |
| **Model**         | Layer · Object · Selection · Block Managers                  | AUT02               |
| **Operations**    | Create · Edit · Transform · Boolean · Surface · Solid · Mesh | AUT02               |
| **History**       | Undo · Redo · Command History                                | AUT02 · DEV06       |
| **Presentation**  | Named Views · Layouts · Materials                            | AUT02               |
| **I/O**           | Import · Export Manager                                      | AUT02               |
| **Execution**     | Command Engine binding                                       | DEV06               |
| **Runtime**       | RhinoCommon · Python · C# · Macro adapters                   | DEV04 · DEV06       |
| **Validation**    | Geometry Validator · Error Detector                          | AUT02               |
| **Recovery**      | Auto Corrector · Recovery Manager                            | AUT02 · AUT01       |
| **Observability** | Performance · Memory · Logs · Audit                          | AUT02 · AUT01       |

### 1.3 Official graph

```mermaid
flowchart TB
    subgraph AUT02["AUT-RH Agent"]
        AK[Agent Kernel]
        SM[Session Manager]
        DC[Document Controller]
        LM[Layer Manager]
        OM[Object Manager]
        SEL[Selection Manager]
        OPS[Operation Engine]
        HV[History Manager]
        GV[Geometry Validator]
        EC[Error Detector]
        AC[Auto Corrector]
        RM[Recovery Manager]
    end

    subgraph DEV["Rhino Stack"]
        DEV05[DEV05 Observer]
        DEV06[DEV06 Command Engine]
        DEV07[DEV07 Context Sync]
        DEV04[DEV04 Plugin Host]
        RC[RhinoCommon Adapter]
    end

    AK --> SM --> DC
    DC --> LM & OM & SEL
    SEL --> OPS
    OPS --> HV
    OPS --> DEV06 --> RC
    DEV05 --> GV & EC
    EC --> AC --> OPS
    AC --> RM
    DEV05 --> DEV07 --> AK
    DEV04 --> RC
```

---

## 2. States

Estados AUT-RH **especializam** estados AUT01 (AESM) para contexto Rhino:

| State               | AUT01 parent | Rhino-specific behavior                      |
| ------------------- | ------------ | -------------------------------------------- |
| **Idle**            | Idle         | No active Rhino document binding             |
| **SessionOpening**  | Planning     | Attach to Rhino instance · verify version    |
| **DocumentBinding** | Planning     | Open/create `.3dm` · validate integrity      |
| **LayerSetup**      | Planning     | Initialize layer schema per project template |
| **Ready**           | Planning     | Document ready · no pending mutations        |
| **Selecting**       | Executing    | Selection operations active                  |
| **Modeling**        | Executing    | Create · edit · transform · boolean          |
| **Observing**       | Observing    | DEV05 read cycle post-operation              |
| **Validating**      | Validating   | Geometry · topology · layer · block checks   |
| **Correcting**      | Correcting   | Undo · redo · fix · re-model                 |
| **Saving**          | Executing    | Auto-save · checkpoint — AUT01R10            |
| **ImportExport**    | Executing    | I/O operations · format validation           |
| **Waiting**         | Waiting      | User input · render · external ref           |
| **Recovering**      | Correcting   | Crash recovery · file repair                 |
| **Paused**          | Paused       | Session preserved · no mutations             |
| **HumanReview**     | Human Review | Ambiguous geometry · client file risk        |
| **Failed**          | Failed       | Unrecoverable · sealed audit                 |
| **Completed**       | Completed    | Validated deliverable                        |

### 2.1 State transitions

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> SessionOpening : attach_rhino
    SessionOpening --> DocumentBinding : session_ok
    DocumentBinding --> LayerSetup : doc_open
    LayerSetup --> Ready : schema_applied
    Ready --> Selecting : select_required
    Ready --> Modeling : operation_start
    Selecting --> Modeling : selection_set
    Modeling --> Observing : op_complete
    Observing --> Validating : snapshot_read
    Validating --> Saving : pass
    Validating --> Correcting : fail_recoverable
    Validating --> HumanReview : fail_ambiguous
    Correcting --> Modeling : retry
    Modeling --> ImportExport : io_request
    ImportExport --> Observing : io_complete
    Saving --> Ready : save_ok
    Ready --> Completed : goal_met
    Correcting --> Recovering : crash_detected
    Recovering --> Ready : recovered
    Recovering --> Failed : unrecoverable
    HumanReview --> Modeling : approved
    Completed --> Idle : release
    Failed --> Idle : acknowledge
```

**AUT02R1:** Toda transição de estado AUT-RH **herda** logging AUT01R5 · AUT01R17.

---

## 3. Session

### 3.1 Session model

| Field               | Description                        |
| ------------------- | ---------------------------------- |
| `session_id`        | UUID — bound to IMP11 Session      |
| `rhino_instance_id` | Process · port · plugin attachment |
| `rhino_version`     | Major.minor — compatibility gate   |
| `plugin_version`    | DEV04 manifest version             |
| `autonomy_tier`     | T1–T4 from AUT01 §7                |
| `document_ref`      | Active document binding            |
| `checkpoint_ref`    | Latest CP — AUT01 §10              |
| `started_at`        | ISO8601                            |
| `correlation_id`    | AUT01 log correlation              |

### 3.2 Session lifecycle

1. **Attach** — verify Rhino running · plugin loaded · DEV04 health
2. **Authorize** — autonomy policy · tool capability matrix — DEV24
3. **Bind document** — open or create — §4
4. **Operate** — modeling cycle — §5–§15
5. **Validate & deliver** — §16–§17
6. **Release** — detach · archive audit — §28

**AUT02R2:** Session **never** shared across projects without explicit re-authorization.

**AUT02R3:** Session attach **must** verify Rhino version against Command Manifest — DEV06.

---

## 4. Document

### 4.1 Document controller

| Operation   | Behavior                                       |
| ----------- | ---------------------------------------------- |
| **Open**    | Validate `.3dm` · checksum · units · tolerance |
| **Create**  | Template · units · tolerance · layer seed      |
| **Save**    | Native save + AUT snapshot ref — AUT01 §11     |
| **SaveAs**  | Human Review if overwrite existing — AUT02R4   |
| **Close**   | Checkpoint CP-final · audit seal               |
| **Recover** | Emergency open from autosave · backup          |

### 4.2 Document metadata tracked

| Property            | Source               |
| ------------------- | -------------------- |
| File path · name    | Rhino document       |
| Units (mm · m · ft) | Document settings    |
| Absolute tolerance  | Model tolerances     |
| Angle tolerance     | Document settings    |
| Object count        | DEV05 observer       |
| Layer count         | Layer Manager        |
| Block count         | Block Manager        |
| File size · hash    | Pre/post operation   |
| Modified flag       | Dirty state tracking |

**AUT02R4:** SaveAs overwriting client file → mandatory `HumanReview`.

**AUT02R5:** Document open **must** record baseline hash before first mutation.

---

## 5. Layers

### 5.1 Layer manager

| Capability              | Description                                             |
| ----------------------- | ------------------------------------------------------- |
| **Create layer**        | Name · color · linetype · print color · material        |
| **Rename / delete**     | With dependency check · objects reassignment policy     |
| **Hierarchy**           | Parent/child · full path naming — `Project::Area::Type` |
| **Visibility / lock**   | Per layer · per viewport                                |
| **Current layer**       | Set before create operations                            |
| **Layer schema import** | From project template · office standard                 |
| **Purge empty**         | After validation pass only                              |

### 5.2 Professional conventions

| Convention                  | Rule                                             |
| --------------------------- | ------------------------------------------------ |
| **Naming**                  | No spaces in production layers — use `_` or `::` |
| **Color by discipline**     | Schema from project template                     |
| **Reference layers locked** | Xref · survey · context                          |
| **Current layer explicit**  | AUT02R6 — never create on wrong layer            |

**AUT02R6:** Toda operação de criação **must** declare target layer — default forbidden.

---

## 6. Objects

### 6.1 Object manager

| Concern        | Behavior                                                    |
| -------------- | ----------------------------------------------------------- |
| **Identity**   | GUID tracking via DEV05                                     |
| **Type**       | Curve · surface · brep · mesh · block instance · annotation |
| **Attributes** | User strings · name · url · custom                          |
| **Groups**     | Group create · add · remove                                 |
| **Visibility** | Hide · show · isolate                                       |
| **Lock**       | Per-object lock                                             |
| **Duplicate**  | With transform option                                       |
| **Delete**     | Soft-check · dependency · checkpoint first                  |
| **Properties** | Color · material · render material assignment               |

### 6.2 Object registry (AUT-RH)

```yaml
object_entry:
    guid: '{rhino_guid}'
    type: curve | surface | brep | mesh | instance | annotation
    layer: 'Project::Walls'
    name: optional
    created_by: operation_id
    modified_by: [operation_ids]
    validation_status: pending | pass | fail
    bbox: [min, max]
```

---

## 7. Selection

### 7.1 Selection manager

| Mode           | Use                                  |
| -------------- | ------------------------------------ |
| **None**       | Clear selection before sensitive ops |
| **By ID**      | GUID list — deterministic            |
| **By layer**   | All on layer                         |
| **By type**    | Curves · surfaces · …                |
| **By filter**  | Custom filter expression             |
| **By window**  | Bounding box — viewport coords       |
| **Sub-object** | Face · edge · vertex when editing    |

### 7.2 Selection rules

**AUT02R7:** Destructive operation **requires** explicit selection set or documented select-all policy.

**AUT02R8:** Selection state **logged** before every mutation — DEV05 snapshot.

---

## 8. Creation

### 8.1 Creation operations

| Category         | Operations                                                                      |
| ---------------- | ------------------------------------------------------------------------------- |
| **Curves**       | Line · polyline · arc · circle · ellipse · nurbs · interpolate · control points |
| **Annotations**  | Text · leader · dimension · hatch                                               |
| **Construction** | Plane · point · vector · cs                                                     |
| **Primitives**   | Box · sphere · cylinder · cone · torus                                          |
| **From curves**  | Extrude · loft · sweep · rail sweep · revolve                                   |
| **Surfaces**     | Edge srf · network srf · patch · drape                                          |
| **Solids**       | Extrude solid · loft solid · cap planar                                         |
| **Meshes**       | From brep · from surface · manual                                               |

### 8.2 Creation pipeline

```
Set current layer → Validate inputs → Checkpoint if complex
    → DEV06 command → Observe → Register object → Validate geometry
```

---

## 9. Editing

| Operation                  | Notes                               |
| -------------------------- | ----------------------------------- |
| **Trim / split / join**    | Curve and surface — tolerance aware |
| **Fillet / chamfer**       | Radius validation                   |
| **Extend / fillet curves** | Continuity check                    |
| **Rebuild / refine**       | NURBS quality                       |
| **Control point edit**     | Sub-object mode                     |
| **Replace geometry**       | Preserve attributes · GUID policy   |
| **Match properties**       | Source → targets                    |

**AUT02R9:** Edit operations on shared blocks → block edit mode or Human Review.

---

## 10. Transformations

| Transform  | Parameters validated         |
| ---------- | ---------------------------- |
| **Move**   | Vector · distance            |
| **Copy**   | Count · array option         |
| **Rotate** | Axis · angle · center        |
| **Scale**  | Factor · plane · 1D/2D/3D    |
| **Mirror** | Plane                        |
| **Orient** | Source/target CS             |
| **Array**  | Linear · polar · rectangular |

**AUT02R10:** Transform de client reference geometry → checkpoint mandatory — AUT01R9.

---

## 11. Booleans

| Operation        | Validation                   |
| ---------------- | ---------------------------- |
| **Union**        | Closed breps · overlap check |
| **Difference**   | Tool/subject orientation     |
| **Intersection** | Result non-empty check       |
| **Split**        | Fragment count · naming      |

### 11.1 Boolean failure handling

1. Detect non-manifold · open brep · tolerance failure
2. Log Boolean Failure Report
3. Attempt auto-fix: shrink gap · rebuild · alternate tolerance
4. If fail → undo to checkpoint → Human Review

**AUT02R11:** Boolean on production solids **requires** pre-boolean validation pass.

---

## 12. Surfaces

| Domain         | Operations                                   |
| -------------- | -------------------------------------------- |
| **Analysis**   | Curvature · zebra · continuity · naked edges |
| **Repair**     | Shrink · rebuild · merge edges               |
| **Conversion** | To brep · to mesh                            |
| **Offset**     | Thickness validation                         |
| **Shell**      | Wall thickness check                         |

---

## 13. Solids

| Domain              | Operations                     |
| ------------------- | ------------------------------ |
| **Validation**      | Closed · manifold · volume > 0 |
| **Mass properties** | Volume · area · centroid       |
| **Shell / hollow**  | Wall thickness min             |
| **Extract**         | Face · edge · vertex           |
| **Cap**             | Planar holes                   |

**AUT02R12:** Solid declared complete **must** pass closed brep + positive volume validation.

---

## 14. Meshes

| Domain          | Operations                              |
| --------------- | --------------------------------------- |
| **Creation**    | From brep · quad remesh · reduce        |
| **Repair**      | Unify normals · fill holes · weld       |
| **Analysis**    | Face count · naked edges · non-manifold |
| **Export prep** | Decimate · UV check                     |

**AUT02R13:** Mesh export **requires** mesh validation report attached.

---

## 15. History

| Type                | Scope                                 |
| ------------------- | ------------------------------------- |
| **Rhino history**   | Record/update children — when enabled |
| **Command history** | AUT-RH operation log                  |
| **Object history**  | Modification chain per GUID           |
| **Session history** | All operations in session             |

History **does not replace** undo stack — complements audit.

---

## 16. Undo

| Level                  | Mechanism                             |
| ---------------------- | ------------------------------------- |
| **Transaction undo**   | DEV06 transaction boundary — primary  |
| **Multi-step undo**    | Grouped operations — single undo unit |
| **Undo to checkpoint** | Restore CP-n — AUT01 §9               |
| **Undo limit**         | Policy max depth — memory aware       |

**AUT02R14:** Every DEV06 command **must** participate in undo transaction — DEV06R5.

**AUT02R15:** Auto Corrector **prefers** undo over forward delete when fixing errors.

---

## 17. Redo

| Rule                | Behavior                              |
| ------------------- | ------------------------------------- |
| **Stack integrity** | Redo invalid after divergent branch   |
| **Post-checkpoint** | Redo cleared after checkpoint restore |
| **Audit**           | Redo operations logged — not silent   |

---

## 18. Named Views

| Operation         | Description                                |
| ----------------- | ------------------------------------------ |
| **Create**        | Name · camera · target · lens              |
| **Restore**       | Switch viewport                            |
| **Update**        | Replace definition                         |
| **Delete**        | With confirmation policy                   |
| **Batch capture** | Standard views — top · front · perspective |

Used for validation screenshots · deliverable views · observer consistency.

---

## 19. Layouts

| Operation              | Description                            |
| ---------------------- | -------------------------------------- |
| **Create layout**      | Page size · scale                      |
| **Add detail**         | Viewport · scale · layer visibility    |
| **Title block**        | Block insertion                        |
| **Annotation**         | Layout-space dims · text               |
| **Print / PDF export** | Human Review for client PDF — AUT02R16 |

**AUT02R16:** Client-facing PDF export → Human Review unless policy T4 + template approved.

---

## 20. Materials

| Operation           | Description                                 |
| ------------------- | ------------------------------------------- |
| **Assign**          | By layer · by object                        |
| **Create / edit**   | Diffuse · reflectivity — via material table |
| **Render material** | RDK materials when render prep              |
| **Purge unused**    | After validation                            |

Materials **do not** affect geometric validation — render validation separate.

---

## 21. Blocks

| Operation         | Description                    |
| ----------------- | ------------------------------ |
| **Define**        | From selection · origin · name |
| **Insert**        | Transform · scale · array      |
| **Edit**          | In-place block edit mode       |
| **Replace**       | Block swap                     |
| **Purge**         | Unused definitions             |
| **Linked blocks** | Xref path validation           |

**AUT02R17:** Block definition edit on shared office block → Human Review.

---

## 22. Imports

| Format          | Validation                                   |
| --------------- | -------------------------------------------- |
| **DWG/DXF**     | Units · layer mapping · block explode policy |
| **STEP/IGES**   | Tolerance · repair naked edges               |
| **OBJ/STL**     | Mesh validation — §14                        |
| **SKP**         | Layer · scale check                          |
| **PDF vector**  | Scale verification                           |
| **Point cloud** | Crop · decimate policy                       |

### Import pipeline

```
Human Review if client file → Checkpoint CP-0
    → Import via DEV06 → Observe → Layer remap
    → Geometry validation → Import Report
```

**AUT02R18:** Import of client-provided file **must** create Import Report before mutation.

---

## 23. Exports

| Format           | Pre-export validation         |
| ---------------- | ----------------------------- |
| **3DM**          | Native — full validation pass |
| **DWG/DXF**      | Layer mapping · units         |
| **STEP/IGES**    | Solid validity                |
| **OBJ/FBX/GLTF** | Mesh quality                  |
| **PDF**          | Layout completeness — §19     |
| **STL/3MF**      | Print mesh check              |

**AUT02R19:** Export **blocked** if geometry validation fails — unless Human Review override.

---

## 24. RhinoCommon

### 24.1 Access policy

| Rule            | Detail                                                          |
| --------------- | --------------------------------------------------------------- |
| **Isolation**   | RhinoCommon **only** in `adapters/rhino/` — DEV04R10 · DEV06R11 |
| **No Core SDK** | Core SDK **forbidden** RhinoCommon — DEV02                      |
| **AUT-RH path** | AUT-RH → DEV06 → Rhino Adapter → RhinoCommon                    |
| **Threading**   | UI thread marshaling — DEV04                                    |
| **Dispose**     | IDisposable pattern enforced — memory §27                       |

### 24.2 Adapter surface (conceptual)

| Adapter module     | Responsibility          |
| ------------------ | ----------------------- |
| `DocumentAdapter`  | Doc open/save/units     |
| `GeometryAdapter`  | Create · edit · analyze |
| `LayerAdapter`     | Layer CRUD              |
| `SelectionAdapter` | Selection ops           |
| `TransformAdapter` | Transforms              |
| `BlockAdapter`     | Block ops               |
| `ViewAdapter`      | Named views · layouts   |
| `FileIOAdapter`    | Import/export           |
| `UndoAdapter`      | Transaction boundaries  |

**AUT02R20:** Direct RhinoCommon from AUT-RH kernel **forbidden** — DEV06 only.

---

## 25. Python

| Use case                 | Context                                   |
| ------------------------ | ----------------------------------------- |
| **Rhino Python scripts** | Invoked via registered macro/tool — DEV24 |
| **ScriptLibrary**        | Versioned · audited scripts only          |
| **IronPython / CPython** | Per Rhino version matrix                  |
| **Input validation**     | All script params validated pre-run       |

**AUT02R21:** Arbitrary Python execution **forbidden** — registered scripts only — DEV24 policy.

---

## 26. C#

| Use case                      | Context                      |
| ----------------------------- | ---------------------------- |
| **Plugin commands**           | DEV04 registered commands    |
| **Command Engine executors**  | DEV06 executor classes       |
| **Grasshopper C# components** | Out of AUT-RH scope — AUT-GH |
| **Compiled scripts**          | Signed · registry only       |

**AUT02R22:** C# execution **only** via DEV06 executors or signed script registry.

---

## 27. Macros

| Type                      | Policy                                     |
| ------------------------- | ------------------------------------------ |
| **Rhino macros**          | String command sequences — logged          |
| **Alias expansion**       | Mapped to DEV06 commands                   |
| **Custom macro registry** | Approved macros only                       |
| **Echo off**              | Macro contents in audit — redacted secrets |

**AUT02R23:** Macro containing `_-Save` or `_-Delete` → checkpoint or Human Review.

---

## 28. Command Engine Integration

AUT-RH **never** bypasses [Rhino Command Engine](../development/RHINO_COMMAND_ENGINE_ARCHITECTURE.md) (DEV06).

### 28.1 Command mapping

| AUT-RH operation | DEV06 command category |
| ---------------- | ---------------------- |
| Create curve     | `RCG_Create_*`         |
| Transform        | `RCG_Transform_*`      |
| Boolean          | `RCG_Boolean_*`        |
| Layer            | `RCG_Layer_*`          |
| Block            | `RCG_Block_*`          |
| Import/Export    | `RCG_IO_*`             |
| View             | `RCG_View_*`           |

### 28.2 Transaction contract

Every AUT-RH operation batch:

1. `BeginTransaction` — DEV06
2. Execute command sequence
3. `Commit` or `Rollback`
4. Emit to Observer — DEV05
5. Sync context — DEV07

```mermaid
sequenceDiagram
    participant RAH as AUT-RH
    participant DEV06 as Command Engine
    participant DEV05 as Observer
    participant DEV07 as Context Sync
    participant Rhino as Rhino Document

    RAH->>DEV06: BeginTransaction
    RAH->>DEV06: Execute(command_batch)
    DEV06->>Rhino: RhinoCommon ops
    Rhino-->>DEV05: Events
    DEV05-->>RAH: Observation
    DEV05->>DEV07: Context delta
    DEV07-->>RAH: Synced state
    RAH->>RAH: Validate
    alt pass
        RAH->>DEV06: Commit
    else fail
        RAH->>DEV06: Rollback
    end
```

**AUT02R24:** Every mutation **must** flow DEV06 transaction — no orphan commands.

---

## 29. Geometric Validation

### 29.1 Validation suite

| Check                     | Applies to                 |
| ------------------------- | -------------------------- |
| **Closed curve**          | Profiles before extrude    |
| **Planar check**          | Hatches · caps             |
| **Naked edges**           | Breps · meshes             |
| **Non-manifold**          | Solids · meshes            |
| **Duplicate edges**       | Boolean pre-check          |
| **Self-intersection**     | Surfaces · curves          |
| **Tolerance consistency** | All ops vs document tol    |
| **BBox sanity**           | Expected scale             |
| **Layer compliance**      | Object on correct layer    |
| **Block integrity**       | Insert scale · missing def |

### 29.2 Validation report

```yaml
validation_report:
    goal_id: AUT-GOAL-{id}
    operation_id: OP-{uuid}
    timestamp: ISO8601
    checks:
        - id: naked_edges
          result: pass | fail | warn
          object_guids: [...]
          evidence_ref: storage://...
    overall: pass | fail | review_required
```

**AUT02R25:** `Completed` state **forbidden** without overall validation pass — aligns AUT01R8.

---

## 30. Automatic Error Detection

| Error class            | Detection source                |
| ---------------------- | ------------------------------- |
| **Command failure**    | DEV06 result code               |
| **Exception**          | Adapter catch · typed           |
| **Geometry invalid**   | Validator §29                   |
| **Tolerance overflow** | Numeric compare                 |
| **Missing reference**  | Block · xref · layer            |
| **Memory pressure**    | §27 threshold                   |
| **Timeout**            | Operation timer                 |
| **Observer mismatch**  | Expected vs actual object count |
| **File corruption**    | Hash drift                      |

### Error severity

| Severity     | Response                  |
| ------------ | ------------------------- |
| **LOW**      | Log · continue            |
| **MEDIUM**   | Auto correct · retry      |
| **HIGH**     | Undo · checkpoint · retry |
| **CRITICAL** | Pause · Human Review      |
| **FATAL**    | Rollback · Failed state   |

---

## 31. Auto Correction

| Strategy                       | When                      |
| ------------------------------ | ------------------------- |
| **Undo last**                  | Command failure · MEDIUM  |
| **Rebuild curve**              | Self-intersection · LOW   |
| **Shrink gap + boolean retry** | Boolean fail              |
| **Re-layer**                   | Wrong layer · LOW         |
| **Tolerance adjust**           | Within policy bounds      |
| **Replace with backup**        | Checkpoint restore        |
| **Skip non-critical**          | Optional element · logged |

**AUT02R26:** Max 5 correction attempts per operation — aligns AUT01R6.

**AUT02R27:** Auto correction **must** log strategy + before/after evidence.

---

## 32. Recovery

| Scenario                    | Recovery path                            |
| --------------------------- | ---------------------------------------- |
| **Rhino crash**             | Autosave · CP restore · session reattach |
| **Plugin crash**            | DEV04 diagnostics · restart attach       |
| **Partial transaction**     | DEV06 rollback                           |
| **Corrupt geometry**        | Delete + rebuild from checkpoint         |
| **Network loss (CloudZoo)** | Pause · local autosave                   |

```mermaid
flowchart TD
    CRASH[Crash detected] --> AS{Autosave exists?}
    AS -->|Yes| LOAD[Load autosave]
    AS -->|No| CP{Checkpoint exists?}
    CP -->|Yes| REST[Restore CP-n]
    CP -->|No| HR[Human Review]
    LOAD --> VAL[Validate integrity]
    REST --> VAL
    VAL -->|Pass| RESUME[Resume Ready state]
    VAL -->|Fail| HR
```

**AUT02R28:** Recovery **must** produce Recovery Report — AUT01 §13.

---

## 33. Performance

| Metric                | Budget (default)              |
| --------------------- | ----------------------------- |
| Command latency p95   | < 500ms simple · < 5s complex |
| Boolean on < 50 breps | < 30s                         |
| Import 50MB DWG       | < 120s                        |
| Observer cycle        | < 200ms                       |
| Validation suite      | < 10s per checkpoint          |
| Session attach        | < 5s                          |

| Optimization         | Rule                             |
| -------------------- | -------------------------------- |
| **Batch commands**   | Single transaction when safe     |
| **Selection filter** | Avoid select-all on large models |
| **Lazy observe**     | Full snapshot on checkpoint only |
| **Mesh decimate**    | Before heavy export              |
| **Block instances**  | Prefer over duplicate geometry   |

---

## 34. Memory Control

| Control                | Threshold                  |
| ---------------------- | -------------------------- |
| **Object count watch** | Warn > 100k · pause > 500k |
| **Mesh face count**    | Warn > 10M faces           |
| **Undo stack depth**   | Cap per policy             |
| **Observer buffer**    | Ring buffer · bounded      |
| **Adapter dispose**    | After each heavy operation |
| **GC hint**            | Post import · post boolean |

**AUT02R29:** Memory threshold exceeded → pause · checkpoint · Human Review before continue.

---

## 35. Logs

AUT-RH extends AUT01 log layers (§12):

| Log              | Rhino-specific content             |
| ---------------- | ---------------------------------- |
| **L2**           | DEV06 command · args hash · result |
| **L3**           | Transaction id · undo depth        |
| **L4**           | DEV05 selection · object snapshots |
| **L5**           | Validation reports                 |
| **L6**           | Correction strategies              |
| **L8 — RAH Log** | Session · layer · document events  |

Every entry: `correlation_id` · `session_id` · `document_hash` · `operation_id`.

---

## 36. Audit

### 36.1 RAH Audit Package (extends AAP)

| Artefact                     | Content                       |
| ---------------------------- | ----------------------------- |
| **Rhino Session Summary**    | Version · duration · document |
| **Document Mutation Report** | All changes · hashes          |
| **Layer Change Log**         | Created · modified · deleted  |
| **Command Timeline**         | Full DEV06 sequence           |
| **Validation Index**         | All validation reports        |
| **Correction Index**         | Auto-fix attempts             |
| **Import/Export Register**   | Files · formats · results     |
| **Checkpoint Index**         | CP-* for Rhino document       |
| **Compliance**               | AUT02R1–R30 attestation       |

---

## 37. Mermaid — End-to-End Rhino Agent Flow

```mermaid
flowchart TB
    subgraph Input
        GOAL[Execution Goal]
        PLAN[Published Plan]
    end

    subgraph AUTRH["AUT-RH"]
        S[Session] --> D[Document]
        D --> L[Layers]
        L --> SEL[Selection]
        SEL --> CR[Create/Edit/Transform]
        CR --> BOO[Boolean/Surface/Solid]
        BOO --> OBS[Observe]
        OBS --> VAL[Validate]
        VAL -->|fail| COR[Auto Correct]
        COR --> UNDO[Undo/Redo]
        UNDO --> CR
        VAL -->|pass| SAVE[Auto Save]
        SAVE --> EXP[Export optional]
    end

    subgraph Output
        DEL[Deliverable .3dm]
        AUD[RAH Audit Package]
    end

    GOAL --> S
    PLAN --> CR
    EXP --> DEL
    SAVE --> AUD
```

---

## 38. Rules — AUT02R1–AUT02R30

| Rule         | Statement                                                                       |
| ------------ | ------------------------------------------------------------------------------- |
| **AUT02R1**  | Toda transição de estado AUT-RH herda logging AUT01R5 · AUT01R17.               |
| **AUT02R2**  | Session **never** shared across projects without re-authorization.              |
| **AUT02R3**  | Session attach **must** verify Rhino version against Command Manifest.          |
| **AUT02R4**  | SaveAs overwriting client file → mandatory Human Review.                        |
| **AUT02R5**  | Document open **must** record baseline hash before first mutation.              |
| **AUT02R6**  | Toda criação **must** declare target layer — default layer forbidden.           |
| **AUT02R7**  | Destructive operation **requires** explicit selection set or documented policy. |
| **AUT02R8**  | Selection state **logged** before every mutation.                               |
| **AUT02R9**  | Edit on shared blocks → block edit mode or Human Review.                        |
| **AUT02R10** | Transform of client reference geometry → checkpoint mandatory.                  |
| **AUT02R11** | Boolean on production solids **requires** pre-boolean validation.               |
| **AUT02R12** | Solid complete **must** pass closed brep + positive volume.                     |
| **AUT02R13** | Mesh export **requires** mesh validation report.                                |
| **AUT02R14** | Every DEV06 command **must** participate in undo transaction.                   |
| **AUT02R15** | Auto Corrector **prefers** undo over forward delete.                            |
| **AUT02R16** | Client-facing PDF export → Human Review unless approved T4 policy.              |
| **AUT02R17** | Shared office block edit → Human Review.                                        |
| **AUT02R18** | Client file import **must** produce Import Report before mutation.              |
| **AUT02R19** | Export **blocked** on validation fail — unless Human Review override.           |
| **AUT02R20** | Direct RhinoCommon from AUT-RH kernel **forbidden** — DEV06 only.               |
| **AUT02R21** | Arbitrary Python **forbidden** — registered scripts only.                       |
| **AUT02R22** | C# execution **only** via DEV06 executors or signed registry.                   |
| **AUT02R23** | Macro with Save/Delete → checkpoint or Human Review.                            |
| **AUT02R24** | Every mutation **must** flow DEV06 transaction.                                 |
| **AUT02R25** | Completed **forbidden** without validation pass — AUT01R8 aligned.              |
| **AUT02R26** | Max 5 correction attempts per operation — AUT01R6 aligned.                      |
| **AUT02R27** | Auto correction **must** log strategy + evidence.                               |
| **AUT02R28** | Recovery **must** produce Recovery Report.                                      |
| **AUT02R29** | Memory threshold exceeded → pause · checkpoint · Human Review.                  |
| **AUT02R30** | AUT02 **fully compatible** with AUT01 — no rule may contradict AUT01R1–R20.     |

**Status:** Frozen — public Rhino Autonomous Agent contract changes require EDR + AUT02 amendment.

---

## 39. Compatibility with AUT-01

| AUT01 concept            | AUT02 implementation                       |
| ------------------------ | ------------------------------------------ |
| **AEC cycle**            | AUT-RH implements platform-specific phases |
| **AESM states**          | AUT-RH states specialize §2                |
| **Autonomy tiers T0–T4** | Inherited — §3.1                           |
| **Checkpoints CP-***     | Document snapshots — §4 · DEV06            |
| **Rollback R1–R4**       | Transaction + CP restore — §16 · §32       |
| **Auto-save**            | `.3dm` policy — §4 · §35                   |
| **Logs L1–L7**           | Extended L8 RAH — §35                      |
| **AAP audit**            | RAH Audit Package — §36                    |
| **AUT01R1–R20**          | Extended by AUT02R1–R30 — no contradiction |

**Declaration:** AUT02 **extends** AUT01 for Rhino platform. AUT-RH is agent type **AUT-RH** defined in AUT01 §3.3. All AUT01 gates apply unless AUT02 specifies stricter Rhino-specific rule.

---

## 40. Integration Index

| Document                                                                                                                            | Integration                                |
| ----------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------ |
| [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                                                           | Parent — AEC · AESM · audit — AUT01        |
| [Rhino Command Engine Architecture](../development/RHINO_COMMAND_ENGINE_ARCHITECTURE.md)                                            | Command execution — DEV06                  |
| [Rhino Observer Architecture](../development/RHINO_OBSERVER_ARCHITECTURE.md)                                                        | Perception — DEV05                         |
| [Rhino Plugin Architecture](../development/RHINO_PLUGIN_ARCHITECTURE.md)                                                            | Host · UI — DEV04                          |
| [Rhino Context Synchronization Architecture](../development/RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)                          | Context bridge — DEV07                     |
| [Tool Invocation Architecture](../development/TOOL_INVOCATION_ARCHITECTURE.md)                                                      | Tool access — DEV24                        |
| [Agent Coordination Architecture](../development/AGENT_COORDINATION_ARCHITECTURE.md)                                                | AUT-RH assignment — DEV23                  |
| [Rhino Intelligence Engine](../ai/RHINO_INTELLIGENCE_ENGINE.md)                                                                     | Domain knowledge — RIE                     |
| [Rhino & Grasshopper Copilot Framework](../ai/RHINO_GRASSHOPPER_COPILOT_FRAMEWORK.md)                                               | Product identity                           |
| [Tool Invocation Engine Implementation Architecture](../implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)       | IMP10                                      |
| [Agent Coordination Engine Implementation Architecture](../implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | IMP09                                      |
| [Architecture Baseline](../development/ARCHITECTURE_BASELINE_GOVERNANCE.md)                                                         | DEV30                                      |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                                 | #125                                       |
| [Governance](../GOVERNANCE.md)                                                                                                      | Documentation hierarchy #71                |
| [OpenAI Cognitive Runtime Architecture](OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md)                                                   | Cognitive inference upstream — AUT14       |
| [Software Orchestrator Architecture](SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md)                                                         | Multi-software pipeline · handoffs — AUT15 |
| [Grasshopper Autonomous Agent Architecture](GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md)                                           | Sibling · bake handoff — AUT03             |

---

## 41. Epilogue

O Rhino Autonomous Agent não é um script que desenha linhas. É a **materialização operacional de um modelador profissional** — com camadas organizadas, geometria validada, undo sempre disponível, e o ficheiro do cliente tratado como sagrado.

Quando o PE AI Studio modela no Rhino, deve ser indistinguível de um sénior em disciplina — e superior em rastreabilidade.

> _"O Rhino Autonomous Agent opera o Rhino como um modelador profissional: cada camada no lugar certo, cada sólido validado, cada erro corrigido ou escalado — nunca ignorado."_

---

## Document History

| Version | Date       | Author                               | Changes                                                       |
| ------- | ---------- | ------------------------------------ | ------------------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Systems Architect · Rhino Lead | Initial Rhino Autonomous Agent Architecture — AUT02-PEAI-2026 |

**Retention:** Permanent — Rhino autonomous agent governance record.
