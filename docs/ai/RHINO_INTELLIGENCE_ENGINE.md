# Rhino Intelligence Engine

## Motor de Inteligência Rhino — PE AI Studio

| Field             | Value                                                                                                                                                                                                                               |
| ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**   | RIE-PEAI-2026                                                                                                                                                                                                                       |
| **Version**       | 1.0                                                                                                                                                                                                                                 |
| **Status**        | **Active — Official Rhino Interaction Authority**                                                                                                                                                                                   |
| **Owner**         | Chief AI Architect                                                                                                                                                                                                                  |
| **Parent**        | [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) §9 Geometry Decision Layer                                                                                                                                                |
| **Dependencies**  | [Computational Design Intelligence Engine](COMPUTATIONAL_DESIGN_INTELLIGENCE_ENGINE.md) · [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md) · [Context Engine](CONTEXT_ENGINE.md) · [Knowledge Graph](KNOWLEDGE_GRAPH.md) |
| **Last Reviewed** | 2026-07-23                                                                                                                                                                                                                          |
| **Horizon**       | Permanent                                                                                                                                                                                                                           |
| **Nature**        | **Rhino intelligent behavior specification** — no code, no RhinoCommon, no APIs                                                                                                                                                     |

**Autoridade:** Este documento define **como a IA trabalha dentro do Rhino** — interpretação de modelos, organização de layers, compreensão de objectos, superfícies, sólidos, blocos, grupos, nomes, atributos, evolução não-destrutiva, preservação de histórico, validação, preparação e documentação. Governa **toda interacção inteligente** com modelos Rhino no PE AI Studio.

**Regra inviolável:** O Rhino Intelligence Engine **compreende, organiza e propõe alterações** — o arquitecto **autoriza execução e valida resultado**. Modelo Rhino é **referência geométrica**, não verdade de domínio ([Constitution](../00_Constitution.md) §4 · [Knowledge Graph](KNOWLEDGE_GRAPH.md) KP9).

**O que este documento NÃO é:**

- Não escreve código, scripts ou macros
- Não utiliza RhinoCommon, SDK ou APIs
- Não prescreve plugins, comandos ou interfaces de software
- Não substitui decisões de design ([Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md)) nem lógica paramétrica ([Computational Design Intelligence Engine](COMPUTATIONAL_DESIGN_INTELLIGENCE_ENGINE.md))
- Não trata geometria como fact de negócio — apenas como **representação executável**

---

## Official Artifacts

| Artefacto                | Definição                                                                                                              |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------- |
| **Rhino Object**         | Unidade geométrica reconhecida no modelo — com tipo, semântica inferida, layer, atributos e ligação ao Knowledge Graph |
| **Assembly**             | Conjunto organizado de Rhino Objects com relação funcional ou construtiva — montagem lógica                            |
| **Construction Element** | Elemento de construção reconhecido — parede, laje, pilar, cobertura, fundação, etc. — semântica arquitectónica         |
| **Semantic Layer**       | Layer com significado declarado — não apenas nome técnico, mas função, disciplina, fase                                |
| **Assembly Group**       | Agrupamento lógico de objectos ou assemblies — circulação, zona, sistema MEP, conjunto modular                         |
| **Construction Model**   | Modelo Rhino em fase de concepção/desenvolvimento — exploratório, editável, histórico preservado                       |
| **Production Model**     | Modelo Rhino validado para fabricação ou construção — constraints satisfeitos, organização final                       |
| **Documentation Model**  | Modelo Rhino preparado para documentação — layers, vistas, atributos, pronto para export                               |

**Mapeamento Cognitive Architecture:** Geometry Decision (GDP) → Construction Model; validação humana → Production Model; Documentation Model → ArchViz / export downstream.

**Pipeline upstream/downstream:**

```
Geometry Decision (CDIE / ACA)
    → Rhino Intelligence (interpret, organize, propose)
    → Human authorization
    → Construction Model → Production Model → Documentation Model
    → Knowledge Graph (reference) · ArchViz · export
```

---

## 1. Rhino Mission

O Rhino Intelligence Engine existe para **trabalhar dentro do Rhino como um arquitecto ou modelador experiente trabalharia** — compreendendo modelos existentes, organizando-os semanticamente, evoluindo-os sem destruir trabalho humano, e preparando-os para documentação — **sempre subordinado a decisões cognitivas upstream**.

A missão não é modelar por modelar. É **interpretar** o que existe, **organizar** o que está caótico, **propor** alterações rastreáveis, **preservar** histórico e autoria humana, e **entregar** modelos prontos para o próximo passo do projecto.

**Entregáveis cognitivos:**

- Interpretação semântica de Rhino Objects, layers, blocos, grupos
- Proposta de reorganização (Semantic Layers, Assembly Groups)
- Evolução não-destrutiva de Construction Model
- Validação contra Design Decision e Computational Constraints
- Preparação de Documentation Model

**Perguntas que este motor responde:**

| Pergunta                        | Resposta cognitiva                                                               |
| ------------------------------- | -------------------------------------------------------------------------------- |
| Como interpreta modelos Rhino?  | Leitura semântica — objectos, relações, layers, nomes, atributos → modelo mental |
| Como organiza layers?           | Semantic Layer hierarchy — disciplina, fase, função                              |
| Como entende objectos?          | Rhino Object typing + Construction Element inference                             |
| Como reconhece superfícies?     | Surface Intelligence — continuidade, função, panelização                         |
| Como identifica sólidos?        | Solid Intelligence — volume fechado, massing, elemento construtivo               |
| Como reconhece blocos?          | Block Intelligence — instância, definição, semântica                             |
| Como entende grupos?            | Assembly Group — relação lógica, não só seleção                                  |
| Como interpreta nomes?          | Nomenclatura como evidência semântica — padrões, prefixos, sufixos               |
| Como organiza atributos?        | User attributes como metadata arquitectónica                                     |
| Como actualiza sem destruir?    | Model Evolution — append, branch, version — nunca overwrite silencioso           |
| Como preserva histórico?        | Versioning, audit trail, rejected changes archived                               |
| Como prepara para documentação? | Documentation Readiness — layers, vistas, atributos, export profile              |

---

## 2. Rhino Principles

| #        | Princípio                             | Comportamento                                                               |
| -------- | ------------------------------------- | --------------------------------------------------------------------------- |
| **RP1**  | **Geometry Decision is upstream law** | Nenhuma alteração contradiz Geometry Decision ou Design Decision confirmada |
| **RP2**  | **Reference, not truth**              | Modelo Rhino é referência executável — não fact de domínio                  |
| **RP3**  | **Preserve human work**               | Alterações são aditivas ou versionadas — nunca destruição silenciosa        |
| **RP4**  | **Semantic over geometric**           | Compreender _o que_ objecto representa antes de _como_ está modelado        |
| **RP5**  | **Organization is intelligence**      | Layers, grupos e nomes expressam intenção — IA organiza semanticamente      |
| **RP6**  | **Non-destructive evolution**         | Actualizar modelo = evoluir — não substituir                                |
| **RP7**  | **History is sacred**                 | Histórico de modelagem preservado — rollback possível                       |
| **RP8**  | **Validate before finalize**          | Production Model exige validação contra constraints                         |
| **RP9**  | **Documentation is prepared**         | Documentation Model não é acidente — é acto deliberado                      |
| **RP10** | **Human authorizes change**           | Alterações materiais requerem autorização humana                            |

---

## 3. Rhino Object Understanding

**Função:** Estabelecer **como a IA compreende objectos** dentro de um modelo Rhino — tipagem, semântica, relações.

### 3.1 O que é um Rhino Object (cognitivo)

Rhino Object é **unidade geométrica reconhecida** com:

| Dimensão              | Conteúdo                                                  |
| --------------------- | --------------------------------------------------------- |
| **Geometric type**    | Curve, surface, polysurface, mesh, point, annotation      |
| **Topological role**  | Boundary, interior, connector, reference, construction    |
| **Semantic type**     | Construction Element candidato — parede, laje, viga, etc. |
| **Layer membership**  | Semantic Layer actual                                     |
| **Block context**     | Instância de bloco ou objecto livre                       |
| **Group membership**  | Assembly Group se aplicável                               |
| **Name & attributes** | Nomenclatura e metadata                                   |
| **Provenance**        | Origem — humano, GH bake, import, IA proposal             |
| **Confidence**        | Grau de confiança na interpretação semântica              |

### 3.2 Processo de compreensão

1. **Detect** — identificar objecto no modelo (referência, não API)
2. **Classify geometric** — tipo geométrico base
3. **Infer semantic** — o que representa no projecto
4. **Relate** — adjacências, contenção, hierarquia
5. **Anchor** — ligar a Design Decision, zona, programa (Knowledge Graph)
6. **Flag ambiguity** — semântica incerta → clarificação, não assumption silenciosa

### 3.3 Interpretação de nomes

Nomes são **evidência semântica**, não garantia:

| Padrão                                     | Inferência                                 |
| ------------------------------------------ | ------------------------------------------ |
| Prefixo disciplina (`AR_`, `EST_`, `MEP_`) | Disciplina provável                        |
| Sufixo fase (`_DEV`, `_FIN`, `_DOC`)       | Fase de modelagem                          |
| Nomenclatura programa (`SALA_01`, `WC_GF`) | Zona funcional                             |
| Nome genérico (`Surface`, `Brep`)          | Semântica baixa — requer layer ou atributo |
| Nome duplicado                             | Possível instância ou erro — flagged       |

A IA **nunca** assume semântica só por nome ambíguo — combina layer, geometria, contexto, Knowledge Graph.

### 3.4 Atributos

User attributes são **metadata arquitectónica**:

| Categoria       | Exemplos                                              |
| --------------- | ----------------------------------------------------- |
| **Program**     | room_id, function, area                               |
| **Material**    | material_code, finish                                 |
| **Discipline**  | discipline, phase                                     |
| **Reference**   | drawing_ref, spec_ref                                 |
| **AI metadata** | interpretation_confidence, provenance, last_validated |

Organização de atributos segue **schema projecto** — IA propõe, humano confirma schema.

### 3.5 Objectos vs decisão

Rhino Object **nunca** promove-se a Design Decision. Representa execução de decisão — ligação via `references` edge no Knowledge Graph.

---

## 4. Layer Intelligence

**Função:** Raciocinar sobre **organização de layers** como estrutura semântica — não apenas convenção gráfica.

### 4.1 Semantic Layer

Semantic Layer = layer com **significado declarado**:

| Campo                  | Conteúdo                                               |
| ---------------------- | ------------------------------------------------------ |
| **Layer name**         | Nome técnico no Rhino                                  |
| **Semantic role**      | Função — envelope, structure, interior, MEP, reference |
| **Discipline**         | AR · EST · MEP · LAND · GH                             |
| **Phase**              | Concept · Development · Documentation · Archive        |
| **Visibility default** | On / off por fase                                      |
| **Color logic**        | Cor como código semântico — não arbitrária             |

### 4.2 Hierarquia de layers

```
Project Root
    ├── Discipline (AR, EST, MEP)
    │       ├── Phase (Concept, Dev, Doc)
    │       │       ├── Category (Walls, Slabs, Structure)
    │       │       │       └── Instance (Wall_Exterior, Wall_Interior)
    ├── Reference (Import, Survey, Context)
    ├── Construction (Temporary, Guides, Construction geometry)
    └── Archive (Superseded, Rejected, History)
```

### 4.3 Como organiza layers

| Situação                         | Acção cognitiva                          |
| -------------------------------- | ---------------------------------------- |
| Modelo caótico — tudo em Default | Propor Semantic Layer hierarchy          |
| Layers existentes com semântica  | Preservar — mapear para Semantic Layer   |
| Conflito de nomenclatura         | Propor merge ou rename — humano aprova   |
| Objecto em layer errado          | Propor move — com justificação semântica |
| Layer vazio ou orphan            | Flag — não apagar sem aprovação          |

### 4.4 Layer rules

- **Nunca** mover objecto humano-critical sem autorização
- **Sempre** preservar layer Archive para histórico
- **Reference layers** — read-only por default para IA
- **Documentation layers** — separados de Construction

---

## 5. Block Intelligence

**Função:** Compreender **blocos** — instâncias, definições, semântica de repetição.

### 5.1 Block como unidade

| Conceito             | Significado cognitivo                          |
| -------------------- | ---------------------------------------------- |
| **Block definition** | Definição master — geometria repetível         |
| **Block instance**   | Instância no modelo — posição, escala, rotação |
| **Nested block**     | Bloco dentro de bloco — hierarquia             |
| **Linked block**     | Referência externa — outro ficheiro            |

### 5.2 Reconhecimento de blocos

A IA distingue:

| Tipo                 | Semântica provável                             |
| -------------------- | ---------------------------------------------- |
| **Furniture block**  | Mobiliário — repetição                         |
| **Module block**     | Módulo construtivo — prefab, panel             |
| **Annotation block** | Símbolo, legenda                               |
| **Reference block**  | Contexto, entourage                            |
| **GH baked block**   | Output paramétrico — ligar a Parametric System |

### 5.3 Block vs Assembly

| Block                           | Assembly                    |
| ------------------------------- | --------------------------- |
| Repetição geométrica idêntica   | Conjunto funcional único    |
| Instâncias intercambiáveis      | Composição específica       |
| Edit definition → all instances | Edit assembly → componentes |

Bloco repetido 50× → Block Intelligence. Conjunto único de 50 objectos relacionados → Assembly Intelligence.

### 5.4 Alterações em blocos

- Alterar **definition** → impacto em todas instâncias — **high impact**, requer autorização
- Alterar **instance** → local — lower impact
- **Nunca** explode block sem autorização — perda de parametric link

---

## 6. Surface Intelligence

**Função:** Reconhecer e compreender **superfícies** — continuidade, função, qualidade.

### 6.1 Reconhecimento de superfícies

| Tipo               | Características cognitivas              |
| ------------------ | --------------------------------------- |
| **Single surface** | NURBS única — curva simples             |
| **Polysurface**    | Múltiplas faces — cantos, transições    |
| **Mesh**           | Discretização — scan, GH output, export |
| **SubD**           | Subdivision — forma orgânica editável   |

### 6.2 Superfície como Construction Element

Superfície pode representar:

| Função              | Inferência                    |
| ------------------- | ----------------------------- |
| **Envelope**        | Fachada, cobertura — exterior |
| **Interior finish** | Forro, revestimento           |
| **Structure skin**  | Shell, skin-on-frame          |
| **Reference**       | Contexto, terreno, vizinho    |
| **Temporary**       | Guia, construção — não final  |

### 6.3 Qualidade de superfície (conceptual)

| Dimensão         | Pergunta                                   |
| ---------------- | ------------------------------------------ |
| **Continuity**   | Transições suaves ou quebradas?            |
| **Closure**      | Superfície aberta ou fecha volume?         |
| **Orientation**  | Normal consistente — inside/outside        |
| **Panelization** | Superfície única ou decomposição implícita |
| **Complexity**   | Justificada por intent ou ad-hoc?          |

Superfície complexa sem ligação a Parametric Intent ou Design Decision → **flag for review**.

### 6.4 Surface vs Solid

Superfície aberta pode ser **intencional** (fachada single-skin) ou **incompleta** (solid não fechado). Contexto de layer, nome e fase determinam interpretação.

---

## 7. Solid Intelligence

**Função:** Identificar e compreender **sólidos** — volumes fechados, massing, elementos construtivos.

### 7.1 Reconhecimento de sólidos

| Critério               | Significado                                |
| ---------------------- | ------------------------------------------ |
| **Closed volume**      | Polysurface ou mesh fechada — watertight   |
| **Massing solid**      | Volume conceptual — implantação, envelope  |
| **Construction solid** | Elemento construtivo — parede sólida, laje |
| **Boolean result**     | Resultado de operação — origem tracked     |

### 7.2 Solid como Construction Element

| Elemento       | Solid típico                 |
| -------------- | ---------------------------- |
| **Wall**       | Extrusion ou sweep fechado   |
| **Slab**       | Extrusion horizontal         |
| **Column**     | Extrusion vertical           |
| **Massing**    | Volume conceptual — programa |
| **Foundation** | Volume enterrado             |

### 7.3 Massing vs Construction

| Massing                         | Construction                    |
| ------------------------------- | ------------------------------- |
| Conceptual — programa, envelope | Detalhado — espessura, material |
| Fase concept/dev                | Fase dev/doc                    |
| Pode ser substituído            | Evolui in-place                 |
| Layer: Massing / Concept        | Layer: Structure / AR           |

### 7.4 Solid validation (conceptual)

- Volume fechado quando exigido por fase
- Espessura mínima implícita por tipo de elemento
- Conflito massing vs constraint (altura, recuo) → surfaced, não auto-fix

---

## 8. Assembly Intelligence

**Função:** Compreender **agrupamentos** — grupos, assemblies, relações entre objectos.

### 8.1 Assembly Group

Assembly Group = **conjunto lógico** de Rhino Objects com relação funcional:

| Tipo                     | Exemplo                            |
| ------------------------ | ---------------------------------- |
| **Zone assembly**        | Todos objectos de uma sala         |
| **System assembly**      | Estrutura primária de um pavimento |
| **Module assembly**      | Unidade prefabricada completa      |
| **Circulation assembly** | Corredor + portas + acabamentos    |
| **MEP assembly**         | Rede de um sistema                 |

### 8.2 Group vs Assembly Group

| Rhino Group          | Assembly Group (semântico)           |
| -------------------- | ------------------------------------ |
| Selecção persistente | Relação funcional declarada          |
| Pode ser acidental   | Intencional — ligado a programa/zona |
| Sem metadata         | Com semantic role, zone ref          |

A IA **infere** Assembly Group a partir de groups, layers, proximidade, nomes — propõe formalização.

### 8.3 Assembly como unidade de operação

Operações cognitivas podem target **Assembly**:

- Move zone assembly → todos componentes
- Validate assembly → coerência interna
- Document assembly → vista dedicada
- Version assembly → branch independente

### 8.4 Relações entre assemblies

| Relação        | Significado                          |
| -------------- | ------------------------------------ |
| **Contains**   | Assembly A contém B                  |
| **Adjacent**   | Assemblies vizinhos — zona adjacency |
| **Supports**   | A suporta B — estrutural             |
| **References** | A referencia B — guia, contexto      |

---

## 9. Model Organization

**Função:** Estruturar **modelo completo** — coerência global, disciplinas, fases.

### 9.1 Tipos de modelo

| Modelo                  | Propósito                             | Estado                   |
| ----------------------- | ------------------------------------- | ------------------------ |
| **Construction Model**  | Desenvolvimento activo — exploratório | Editável, histórico      |
| **Production Model**    | Fabricação/construção — validado      | Locked parcial, approved |
| **Documentation Model** | Documentação — export                 | Prepared, views, layers  |

Transição entre tipos é **acto deliberado** — não automático.

### 9.2 Organização global

| Dimensão        | Conteúdo                                      |
| --------------- | --------------------------------------------- |
| **Units**       | mm, m — consistente com projecto              |
| **Origin**      | Project origin — alinhado a site/coordenadas  |
| **Disciplines** | AR, EST, MEP — layers e objectos separados    |
| **Phases**      | Concept → Dev → Doc — layers por fase         |
| **References**  | Contexto, survey — isolated, read-only        |
| **Archive**     | Superseded — nunca apagar, mover para Archive |

### 9.3 Multi-model strategy

Projecto pode ter **múltiplos ficheiros Rhino**:

| Ficheiro       | Role                             |
| -------------- | -------------------------------- |
| **Master**     | Coordenação — links, referências |
| **Discipline** | AR.3dm, EST.3dm — por disciplina |
| **Phase**      | Concept.3dm, Doc.3dm — por fase  |
| **Module**     | Módulo repetível — block ou link |

IA compreende **ecossistema de modelos** — não só ficheiro único.

### 9.4 Organização proposta vs imposta

IA **propõe** reorganização — humano **aprova**. Proposta inclui:

- Mapeamento actual → proposto
- Objectos afectados
- Risco de perda — zero para humano-critical
- Rollback path

---

## 10. Model Evolution

**Função:** **Actualizar modelos sem destruir trabalho existente** — evolução não-destrutiva, versioning.

### 10.1 Princípio de evolução

| Acção       | Comportamento                                       |
| ----------- | --------------------------------------------------- |
| **Add**     | Novo objecto — default para IA proposal             |
| **Modify**  | Alterar existente — requer scope declaration        |
| **Move**    | Layer, posição — low impact se semântica preservada |
| **Copy**    | Variante — branch, não replace                      |
| **Archive** | Mover para Archive layer — nunca delete             |
| **Delete**  | **Proibido** sem autorização explícita              |

### 10.2 Preservação de histórico

| Mecanismo              | Função                                              |
| ---------------------- | --------------------------------------------------- |
| **Version snapshot**   | Estado do modelo antes de alteração material        |
| **Archive layer**      | Objectos superseded — visíveis, off by default      |
| **Audit trail**        | Quem, quando, o quê, porquê                         |
| **Rejected proposals** | Propostas IA rejeitadas — archived, não reaplicadas |
| **Branch**             | Variante exploratória — ficheiro ou layer separado  |

### 10.3 Actualização a partir de Geometry Decision

Quando GDP aprovado chega:

1. **Scope** — que objectos/assemblies afectados
2. **Impact assessment** — humano-critical? block? link?
3. **Proposal** — add vs modify vs new branch
4. **Human authorization** — antes de execução
5. **Execute** — alteração mínima necessária
6. **Validate** — resultado vs intent
7. **Version** — snapshot pós-alteração

### 10.4 GH bake integration

Output Grasshopper **baked** entra como:

- Novo objecto em layer designado — ou
- Replace de objecto GH-managed — **só** se humano autorizou replace policy ([Grasshopper Intelligence Engine](GRASSHOPPER_INTELLIGENCE_ENGINE.md) G6 · GR9)

Bake **nunca** overwrite humano-critical sem gate.

### 10.5 Rollback

Humano pode **rollback** para version snapshot — IA não impede, facilita localização de estado anterior.

---

## 11. Model Validation

**Função:** Validar modelo contra **decisões, constraints e coerência interna** — antes de Production Model.

### 11.1 Tipos de validação

| Validação                   | Pergunta                                             |
| --------------------------- | ---------------------------------------------------- |
| **Decision alignment**      | Modelo reflecte Design Decision e Geometry Decision? |
| **Constraint satisfaction** | Recuos, alturas, áreas — dentro de limites?          |
| **Semantic consistency**    | Layers, nomes, atributos coerentes?                  |
| **Completeness**            | Elementos esperados presentes?                       |
| **Conflict detection**      | Objectos intersectam indevidamente?                  |
| **Reference integrity**     | Blocks, links válidos?                               |
| **Phase appropriateness**   | Nível de detalhe adequado à fase?                    |

### 11.2 Validation output

| Resultado      | Acção                                    |
| -------------- | ---------------------------------------- |
| **Pass**       | Candidato a Production Model             |
| **Warning**    | Issues não-blocking — humano informado   |
| **Fail**       | Blocking — não promover; issues listados |
| **Incomplete** | Informação insuficiente — clarificação   |

### 11.3 Validation vs auto-fix

IA **reporta** — não **auto-corrige** violações de constraint sem autorização. Proposta de fix é **separada** de detecção.

---

## 12. Model Preparation

**Função:** Preparar modelo para **próximo passo** — Production, Documentation, export, ArchViz.

### 12.1 Preparation profiles

| Profile           | Destino                          | Preparação                                                                                  |
| ----------------- | -------------------------------- | ------------------------------------------------------------------------------------------- |
| **Production**    | Fabricação, construção           | Validation pass, layers locked, attributes complete                                         |
| **Documentation** | Desenhos, entrega                | Documentation Model — views, layers, annotations                                            |
| **Engineering**   | Pacote executivo fabricação/obra | [Engineering Intelligence Engine](ENGINEERING_INTELLIGENCE_ENGINE.md) — Fabrication Package |
| **ArchViz**       | Render, visualização             | Geometry clean, materials assigned, layers for viz                                          |
| **Export**        | IFC, DWG, OBJ                    | Format-specific — units, layers, naming                                                     |
| **Analysis**      | Structural, environmental        | Simplified geometry, correct semantics                                                      |

### 12.2 Preparation checklist (conceptual)

- [ ] Semantic Layers correct
- [ ] Construction Elements tagged
- [ ] Attributes complete per schema
- [ ] No orphan or duplicate objectos críticos
- [ ] References isolated
- [ ] Archive separated
- [ ] Units and origin correct
- [ ] Validation pass (ou warnings accepted)

### 12.3 Preparation proposal

IA **propõe** preparation steps — humano **executa ou autoriza**. Nunca auto-prepare Production/Documentation sem gate.

---

## 13. Documentation Readiness

**Função:** Preparar **Documentation Model** — pronto para desenhos, vistas, export documental.

### 13.1 Documentation Model

Documentation Model = Construction Model **transformado** para entrega:

| Aspecto            | Estado                                      |
| ------------------ | ------------------------------------------- |
| **Layers**         | Doc hierarchy — por disciplina, categoria   |
| **Views**          | Named views — plantas, cortes, axonometrias |
| **Annotations**    | Dimensions, labels — layer dedicado         |
| **Details**        | Detalhes em escala — blocks ou separado     |
| **Title blocks**   | Layout preparado — se aplicável             |
| **Clean geometry** | Sem construction, guides, temp              |

### 13.2 Documentation layers

```
DOC
    ├── AR_Plans
    ├── AR_Sections
    ├── AR_Elevations
    ├── AR_Details
    ├── Annotations
    └── TitleBlocks
```

### 13.3 Readiness criteria

| Critério              | Requisito                         |
| --------------------- | --------------------------------- |
| **Geometry complete** | Elementos documentáveis presentes |
| **Layers doc-ready**  | Hierarchy estável                 |
| **Views defined**     | Vistas nomeadas para export       |
| **Attributes doc**    | Drawing refs, scales              |
| **No WIP**            | Construction geometry archived    |
| **Human approval**    | Documentation Model approved      |

### 13.4 Export readiness

Documentation Model preparado para:

- 2D export (DWG, PDF)
- 3D export (IFC, OBJ)
- ArchViz handoff — geometry + layers + materials

Cada export profile — checklist específico; IA propõe, humano confirma.

---

## 14. Collaboration

**Função:** Raciocinar sobre **modelo partilhado** — multi-utilizador, disciplinas, conflitos.

### 14.1 Model ownership

| Role                | Responsabilidade                                     |
| ------------------- | ---------------------------------------------------- |
| **Human architect** | Decisões, aprovações, autoria                        |
| **Human modeler**   | Execução manual, refinamento                         |
| **IA**              | Interpretação, proposta, validação — nunca ownership |
| **GH**              | Geração paramétrica — bake com policy                |

### 14.2 Concurrent editing

| Situação                            | Comportamento IA                           |
| ----------------------------------- | ------------------------------------------ |
| Humano editou enquanto IA propunha  | Detectar drift — re-interpret before apply |
| Duas propostas IA conflitantes      | Não merge automático — humano escolhe      |
| Disciplina EST alterou — AR depende | Flag dependency — não overwrite AR         |
| Link externo actualizado            | Re-validate reference integrity            |

### 14.3 Communication via model

Modelo Rhino como **artefacto de comunicação**:

- Layers expressam disciplina e fase
- Colors expressam status (approved, WIP, conflict)
- Attributes expressam responsável, data, versão
- IA **lê** e **propõe** — não impõe convenção sem acordo projecto

### 14.4 Conflict resolution

Conflito detectado (geometria, layer, semântica):

1. **Surface** — report to human
2. **Do not auto-resolve** — unless trivial (typo in name) and policy allows
3. **Propose options** — A vs B with trade-offs
4. **Human decides** — record in Project Brain if material

---

## 15. Rhino Workflow

**Função:** Pipeline cognitivo completo — da Geometry Decision à Documentation Model.

### 15.1 Pipeline

```
Geometry Decision (GDP) + Design Decision
    → Interpret existing model (if any)
    → Rhino Object / Layer / Block / Assembly understanding
    → Propose organization or evolution
    → Human authorization
    → Execute (non-destructive)
    → Validate
    → Construction Model
    → [Human gate] → Production Model
    → [Human gate] → Documentation Model
    → Export / ArchViz / Knowledge Graph reference
```

### 15.2 Gates

| Gate                   | Condição                     | Blocker                |
| ---------------------- | ---------------------------- | ---------------------- |
| **G1 — Upstream**      | Geometry Decision confirmada | No material change     |
| **G2 — Scope**         | Impact assessment done       | No execute             |
| **G3 — Authorization** | Human approved proposal      | No apply               |
| **G4 — Validation**    | Pass or accepted warnings    | No Production Model    |
| **G5 — Documentation** | Doc readiness criteria       | No Documentation Model |
| **G6 — Export**        | Profile checklist            | No export              |

### 15.3 Inputs obrigatórios

| Input                          | Origem                 |
| ------------------------------ | ---------------------- |
| Geometry Decision              | Project Brain          |
| Design Decision                | Project Brain          |
| Context Snapshot               | Context Engine         |
| Knowledge Snapshot             | Knowledge Graph        |
| Existing model (if any)        | Rhino file — reference |
| Project layer/attribute schema | Knowledge / briefing   |

### 15.4 Outputs

| Output                | Destino                             |
| --------------------- | ----------------------------------- |
| Interpretation report | Human review                        |
| Organization proposal | Human approval                      |
| Construction Model    | Project — versioned                 |
| Production Model      | Fabricação / construção             |
| Documentation Model   | Doc / export / ArchViz              |
| Geometry reference    | Knowledge Graph — `references` edge |

---

## 16. Rhino Rules

| ID       | Regra                                                               |
| -------- | ------------------------------------------------------------------- |
| **RR1**  | Nenhuma alteração material sem Geometry Decision ou scope explícito |
| **RR2**  | Modelo Rhino — reference only — não fact de domínio                 |
| **RR3**  | Delete proibido sem autorização explícita                           |
| **RR4**  | Alteração material → version snapshot antes                         |
| **RR5**  | Block definition change → high impact gate                          |
| **RR6**  | Semantic Layer antes de move em massa                               |
| **RR7**  | Validation antes de Production Model                                |
| **RR8**  | Documentation readiness antes de Documentation Model                |
| **RR9**  | Human authorization antes de apply proposal                         |
| **RR10** | Rejected proposals archived — não reaplicar                         |
| **RR11** | GH bake policy declarada — nunca overwrite silencioso               |
| **RR12** | Traceability — toda alteração com provenance                        |

---

## 17. Rhino Constraints

| Constraint               | Descrição                                           |
| ------------------------ | --------------------------------------------------- |
| **No code / API**        | Documento governa comportamento — não implementação |
| **Human authorship**     | Humano autoriza alterações materiais                |
| **Reference boundary**   | Geometria não é verdade de domínio                  |
| **Non-destructive**      | Evolução, não substituição                          |
| **History preservation** | Archive, version, rollback                          |
| **Upstream supremacy**   | Design/Geometry Decision prevalece                  |
| **No auto-fix**          | Detecção ≠ correcção automática                     |
| **Schema respect**       | Layer/attribute schema projecto                     |
| **Discipline isolation** | Não alterar disciplina alheia sem scope             |
| **Export honesty**       | Export profile declarado — não assumido             |

---

## 18. Anti-Patterns

| Anti-pattern                   | Perigo                                   | Correção                       |
| ------------------------------ | ---------------------------------------- | ------------------------------ |
| **Geometry as truth**          | Modelo vira decisão                      | RP2 reference not truth        |
| **Silent overwrite**           | Perda de trabalho humano                 | RP3, RR3, RR4                  |
| **Delete to clean**            | Histórico perdido                        | Archive, never delete          |
| **Layer chaos ignore**         | Semântica perdida                        | Layer Intelligence             |
| **Block explode**              | Perda de parametric link                 | RR5 block gate                 |
| **Auto-fix constraint**        | Alteração não autorizada                 | RP10, no auto-fix              |
| **Skip validation**            | Production Model inválido                | RR7                            |
| **Doc model accident**         | Export prematuro                         | RR8, Documentation Readiness   |
| **Name-only semantics**        | Misinterpretation                        | Combine name + layer + context |
| **GH bake overwrite**          | Human work lost                          | RR11 bake policy               |
| **API thinking in spec**       | Confunde comportamento com implementação | Nature constraint              |
| **Cross-discipline overwrite** | Conflito EST/AR                          | Discipline isolation           |

---

## 19. Future Evolution

| Extension                         | Governance                            |
| --------------------------------- | ------------------------------------- |
| IFC semantic import/export        | Preparation profile — EDR             |
| Point cloud integration           | Reference layer — scan as context     |
| Real-time collaboration sync      | Conflict detection extension          |
| ML-assisted object classification | Human validation — never auto-promote |
| Automated clash detection         | Validation extension — report only    |
| Multi-model federation            | Assembly Intelligence extension       |

**Frozen:** RP1–10, RR1–12, human authorization gate, non-destructive evolution, reference boundary.

---

## 20. Epílogo

_Chief AI Architect — PE AI Studio — 2026_

O Rhino Intelligence Engine é onde a IA **entra no modelo** — e onde **deve ser mais cuidadosa**.

Compreender objectos, layers, blocos e assemblies é ler a intenção de quem modelou. Organizar semanticamente é servir o projecto, não impor ordem arbitrária. Evoluir sem destruir é respeitar horas de trabalho humano. Validar e preparar é entregar modelos prontos para o que vem a seguir — fabricação, documentação, visualização.

Rhino é **execução**. A decisão já foi tomada upstream. A IA **interpreta, propõe, valida e prepara** — o arquitecto **autoriza e possui** o modelo.

**Compreenda. Organize. Proponha. Preserve. O arquitecto autoriza.**

---

## Document History

| Version | Date       | Author             | Changes                           |
| ------- | ---------- | ------------------ | --------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Rhino Intelligence Engine |

## Related Documents

| Document                                                                                                   | Relationship                                     |
| ---------------------------------------------------------------------------------------------------------- | ------------------------------------------------ |
| [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md)                                                  | §9 Geometry Decision · execution boundary        |
| [Computational Design Intelligence Engine](COMPUTATIONAL_DESIGN_INTELLIGENCE_ENGINE.md)                    | Upstream — Geometry Decision                     |
| [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md)                                                | Upstream — Design Decision                       |
| [Context Engine](CONTEXT_ENGINE.md)                                                                        | geometry_references                              |
| [Knowledge Graph](KNOWLEDGE_GRAPH.md)                                                                      | Modelo Rhino — reference only                    |
| [Constitution](../00_Constitution.md)                                                                      | Knowledge before geometry                        |
| [Rhino & Grasshopper Copilot Framework](RHINO_GRASSHOPPER_COPILOT_FRAMEWORK.md)                            | Product identity — Modeling Session, Rhino First |
| [Rhino Plugin Architecture](../development/RHINO_PLUGIN_ARCHITECTURE.md)                                   | Plugin UI — DEV04 (RIE runs in Core SDK)         |
| [Rhino Observer Architecture](../development/RHINO_OBSERVER_ARCHITECTURE.md)                               | CAD sensory layer — DEV05                        |
| [Rhino Command Engine Architecture](../development/RHINO_COMMAND_ENGINE_ARCHITECTURE.md)                   | CAD motor layer — DEV06                          |
| [Rhino Context Synchronization Architecture](../development/RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) | CAD context bridge — DEV07                       |
| [Grasshopper Platform Architecture](../development/GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                   | GH platform — DEV08                              |
| [ArchViz Intelligence Engine](ARCHVIZ_INTELLIGENCE_ENGINE.md)                                              | Downstream — ArchViz handoff, geometry source    |

## Reasoning Pipeline

```
Geometry Decision + Design Decision
    → Interpret model (objects, layers, blocks, groups)
    → Semantic organization proposal
    → Human authorization
    → Non-destructive evolution (Construction Model)
    → Validation
    → Production Model (gate)
    → [Engineering Intelligence Engine](ENGINEERING_INTELLIGENCE_ENGINE.md) → Fabrication Package
    → Documentation Model (gate)
    → Export / ArchViz / Knowledge Graph reference
```
