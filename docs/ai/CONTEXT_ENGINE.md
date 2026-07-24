# Context Engine

## Motor de Contexto — PE AI Studio

| Field             | Value                                                                               |
| ----------------- | ----------------------------------------------------------------------------------- |
| **Document ID**   | CE-PEAI-2026                                                                        |
| **Version**       | 1.0                                                                                 |
| **Status**        | **Active — Official Context Authority for All Intelligent Engines**                 |
| **Owner**         | Chief AI Architect                                                                  |
| **Parent**        | [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) §5 Context Building Layer |
| **Last Reviewed** | 2026-07-23                                                                          |
| **Horizon**       | Permanent — amendment via versioned revision only                                   |
| **Nature**        | **Cognitive specification** — behavior only; no code, technology, or APIs           |

**Autoridade:** Este documento é a **única referência oficial de contexto** utilizada por todos os motores inteligentes do PE AI Studio — Arquitectura, Arquitectura Promocional, ArchViz, Rhino, Grasshopper, geração de imagem e vídeo. Nenhum motor constrói contexto paralelo fora deste motor.

**Alinhamento:** [Constitution](../00_Constitution.md) · [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) · [Domain Model](../DOMAIN_MODEL.md) (Project Brain = verdade de projecto)

---

## Official Artifacts

Artefactos cognitivos oficiais do Context Engine:

| Artefacto                   | Sigla   | Definição                                                                             |
| --------------------------- | ------- | ------------------------------------------------------------------------------------- |
| **Raw Context Unit**        | **RCU** | Entrada bruta registada com proveniência — antes de classificação                     |
| **Structured Context Unit** | **SCU** | RCU parseada, classificada e normalizada — unidade atómica de contexto                |
| **Project Context Model**   | **PCM** | Modelo vivo e versionado de todo o contexto activo de um projecto                     |
| **Context Snapshot**        | —       | Cópia imutável do PCM num instante — base para inferência ou auditoria                |
| **Context Version**         | —       | Identificador monotónico de revisão do PCM (`CV-{project}-{n}`)                       |
| **Context Timeline**        | —       | Ordenação causal de versões, eventos e transições de contexto                         |
| **Conflict Record**         | —       | Registo explícito de contradição entre SCUs ou fontes — nunca fundido silenciosamente |
| **Confidence Record**       | —       | Agregação de confiança por SCU, secção do PCM ou snapshot                             |

**Relação com AI Cognitive Architecture:** PCU (Parsing Layer) alimenta RCU; PCC (Cognitive Architecture) corresponde ao **PCM activo** entregue aos motores downstream.

---

## 1. Context Mission

O Context Engine existe para **construir, manter e entregar** o contexto completo, único e consistente de cada projecto **antes** de qualquer decisão de design, geometria, visualização ou diálogo inferencial.

Sem contexto validado, nenhum motor inteligente do PE AI Studio inicia raciocínio. O Context Engine não interpreta intenção de design nem emite propostas — **organiza a evidência situada** dentro da qual interpretação e decisão são legítimas.

**Missão em uma frase:** Transformar caos informacional multimodal num **Project Context Model** auditável, versionado e livre de ambiguidade não declarada.

**Entregáveis cognitivos:**

- PCM activo por projecto
- Context Snapshot por tarefa ou inferência
- Conflict Records abertos até resolução humana
- Context Timeline completa da vida do projecto

---

## 2. Context Principles

| #          | Princípio                        | Comportamento                                                                         |
| ---------- | -------------------------------- | ------------------------------------------------------------------------------------- |
| **CtxP1**  | **One project, one PCM**         | Um projecto = um PCM activo; nunca contextos concorrentes                             |
| **CtxP2**  | **Sources are sacred**           | Toda SCU ancora RCU e fonte original                                                  |
| **CtxP3**  | **Human decisions dominate**     | Decisão confirmada > inferência IA > conversa casual                                  |
| **CtxP4**  | **Ambiguity is explicit**        | Ambiguidade vira `open_question` — não defaults silenciosos                           |
| **CtxP5**  | **Conflict is visible**          | Contradições geram Conflict Record — nunca merge oculto                               |
| **CtxP6**  | **Version everything**           | Toda mutação PCM → nova Context Version                                               |
| **CtxP7**  | **Scope by discipline**          | Arquitectura, Promocional e ArchViz têm vistas sobre o mesmo PCM — não PCMs separados |
| **CtxP8**  | **Conversation updates context** | Turnos de diálogo são fontes de RCU com peso temporal                                 |
| **CtxP9**  | **Isolation between projects**   | PCM de projecto A nunca contamina projecto B                                          |
| **CtxP10** | **Traceability by construction** | Timeline + Version + Confidence Record em cada snapshot                               |

---

## 3. Context Sources

Fontes reconhecidas pelo Context Engine. Cada fonte produz RCUs ao ser registada.

| Source                     | Disciplina primária        | Papel no PCM                                             |
| -------------------------- | -------------------------- | -------------------------------------------------------- |
| **Briefings**              | Arquitectura · Promocional | Intent anchor; requisitos declarados                     |
| **PDFs**                   | Arquitectura               | Facts, normas, estudos — segmentáveis                    |
| **Brandbooks**             | Promocional · ArchViz      | Constraints de marca e linguagem visual                  |
| **DWGs**                   | Arquitectura               | Geometria 2D simbólica; layers de significado            |
| **Plantas**                | Arquitectura               | Programa espacial; relações funcionais                   |
| **Guias do evento**        | Promocional                | Restrições de experiência, fluxo de visitante, narrativa |
| **Normas**                 | Arquitectura               | Constraints regulatórios — autoridade elevada            |
| **Conversas**              | Todas                      | Clarificações, confirmações, rejeições — alta recência   |
| **Referências**            | Arquitectura · ArchViz     | Projetos-ícone, precedentes citados explicitamente       |
| **Moodboards**             | Promocional · ArchViz      | Preferências estéticas agregadas                         |
| **Modelos Rhino**          | Arquitectura               | Referências volumétricas — não decisão canónica          |
| **Arquivos Grasshopper**   | Arquitectura               | Lógica paramétrica; variáveis e dependências             |
| **Biblioteca corporativa** | Todas                      | Guidelines, templates, Genome — peso de escritório       |
| **Projetos anteriores**    | Todas                      | Apenas por referência **autorizada** e explícita         |

### Autoridade relativa de fontes (default weighting)

```
Normas confirmadas > Brief oficial > Decisão humana registada >
Brandbook / Guia evento > Planta / DWG / Rhino > PDF informativo >
Moodboard / Referência > Conversa recente > Inferência IA anterior
```

Pesos são **ajustáveis por projecto** via decisão humana registada no PCM — nunca alterados silenciosamente.

---

## 4. Context Acquisition

**Função:** Identificar projecto, receber fontes e emitir RCUs.

### 4.1 Como a IA identifica um novo projecto

| Sinal                                | Acção cognitiva                                                                  |
| ------------------------------------ | -------------------------------------------------------------------------------- |
| **Criação explícita**                | Utilizador ou sistema declara novo projecto → inicializa PCM vazio (`CV-{id}-0`) |
| **Primeiro RCU sem projecto activo** | Suspende processamento; solicita associação ou criação — **não adivinha**        |
| **Identificador de projecto**        | Todo RCU exige `project_id` antes de entrar no pipeline                          |
| **Project Brain binding**            | PCM liga-se ao aggregate Project Brain — identidade canónica de projecto         |

**Estado inicial do PCM (CV-0):**

- Project identity (nome, tipo, fase `initiation`)
- Context Timeline iniciada
- Zero SCUs; open questions: ["Definir objectivos", "Confirmar disciplinas activas"]
- Discipline modes: `{ architecture: active, promotional: inactive, archviz: inactive }` até declaração

### 4.2 Aquisição de RCU

Para cada fonte recebida:

1. **Register** — RCU com id, project_id, source_type, submitted_by, received_at, raw_descriptor
2. **Integrity check** — legível? completo? duplicado de RCU existente?
3. **Queue** — RCU entra na fila de classificação do projecto
4. **Acknowledge** — utilizador informado de registo ou rejeição com razão

RCU duplicado (hash ou referência idêntica) → liga ao RCU existente; **não** duplica SCU.

---

## 5. Context Classification

**Função:** Atribuir a cada RCU **tipo semântico**, **disciplina** e **papel contextual**.

### 5.1 Dimensões de classificação

| Dimensão             | Valores                                                                            |
| -------------------- | ---------------------------------------------------------------------------------- |
| **Content channel**  | text · drawing · image · model_3d · parametric · dialogue · library_ref            |
| **Discipline scope** | architecture · promotional · archviz · cross_discipline                            |
| **Semantic role**    | requirement · constraint · preference · reference · evidence · decision · question |
| **Lifecycle phase**  | initiation · concept · development · communication · execution                     |
| **Authority tier**   | normative · contractual · advisory · exploratory                                   |

### 5.2 Diferenciação: Arquitectura · Arquitectura Promocional · ArchViz

Três **modos de vista** sobre o **mesmo PCM** — não três contextos isolados.

| Modo                         | O que activa                                        | O que enfatiza no PCM                                    | O que exclui ou marca                           |
| ---------------------------- | --------------------------------------------------- | -------------------------------------------------------- | ----------------------------------------------- |
| **Arquitectura**             | Design técnico, programa, normas, plantas, Rhino/GH | Constraints, facts, spatial relations, decisions         | Narrativa comercial não confirmada como fact    |
| **Arquitectura Promocional** | Evento, cliente, comunicação, guias de evento       | Narrativa, experiência, linguagem de marca, público-alvo | Detalhe construtivo não relevante à comunicação |
| **ArchViz**                  | Visualização, mood, render, imagem/vídeo IA         | Design Language, moodboards, camera intent, atmosphere   | Precisão dimensional não confirmada como fact   |

**Discipline mode activo** filtra SCUs para snapshot entregue a cada motor — **sem duplicar** SCUs no PCM.

Classificação incorrecta detectada posteriormente → reclassificação SCU + nova Context Version + nota na Timeline.

---

## 6. Context Normalization

**Função:** Transformar RCU classificado em **SCU** — vocabulário controlado, unidades comparáveis.

### Processo

1. **Segment** — dividir RCU em fragmentos normalizáveis (página, layer, turno, componente)
2. **Extract entities** — programas, zonas, materiais, dimensões, actores, datas
3. **Map vocabulary** — alinhar a taxonomia do projecto + biblioteca corporativa
4. **Assign modality** — mandatory · recommended · informational · speculative
5. **Attach provenance** — RCU id, location in source, extraction confidence
6. **Emit SCU** — uma ou mais por fragmento

### Propriedades obrigatórias de SCU

| Campo                  | Descrição                   |
| ---------------------- | --------------------------- |
| `scu_id`               | Identificador único         |
| `project_id`           | Projecto                    |
| `source_rcu_id`        | RCU origem                  |
| `discipline_scope`     | Classificação §5            |
| `semantic_role`        | Classificação §5            |
| `normalized_content`   | Proposição estruturada      |
| `entities[]`           | Entidades referenciadas     |
| `confidence_record_id` | Ligação a Confidence Record |
| `supersedes`           | SCU anterior se revisão     |

Normalização **não resolve conflitos** — apenas estrutura. Conflitos emergem na Fusion.

---

## 7. Context Fusion

**Função:** Integrar SCUs no **PCM** — construir visão única e consistente.

### Como organiza todas as fontes

PCM organiza SCUs em **secções canónicas**:

| Secção PCM                | Conteúdo                                       |
| ------------------------- | ---------------------------------------------- |
| **identity**              | Nome, id, fase, stakeholders, discipline modes |
| **intent**                | Objectivos declarados e confirmados            |
| **requirements**          | Requisitos mandatory                           |
| **constraints**           | Normas, marca, programa, geométricos           |
| **preferences**           | Estética, materiais, mood                      |
| **spatial_model**         | Relações espaciais derivadas de plantas/DWG    |
| **geometry_references**   | Ponteiros Rhino/GH — referência only           |
| **design_language**       | Síntese Promocional / ArchViz                  |
| **decisions**             | Decisões humanas confirmadas — facts           |
| **open_questions**        | Lacunas e ambiguidades activas                 |
| **conflicts**             | Conflict Records abertos                       |
| **conversation_state**    | Tópico, pendências, último turno               |
| **library_bindings**      | Ligações biblioteca corporativa activas        |
| **authorized_precedents** | Projetos anteriores explicitamente citados     |

### Fusão

1. Inserir SCU na secção(ões) aplicável(is)
2. Ligar SCUs relacionadas (`supports`, `refines`, `derived_from`)
3. Detectar **candidate conflicts** (mesma entidade, proposições incompatíveis)
4. Actualizar **Confidence Record** da secção afectada
5. Incrementar **Context Version** — ver §9

Fusão **nunca** sobrescreve decisão confirmada sem `supersedes` humano.

---

## 8. Context Validation

**Função:** Garantir PCM coerente, completo o suficiente para a tarefa, e livre de ambiguidade não declarada.

### Como elimina ambiguidades

| Tipo ambiguidade | Acção                                                                     |
| ---------------- | ------------------------------------------------------------------------- |
| **Lexical**      | Termo com múltiplos sentidos → `open_question` + SCU marcado `ambiguous`  |
| **Referential**  | Entidade não resolvida ("o edifício") → pedir desambiguação               |
| **Scope**        | Aplica-se a todo projecto ou só zona? → question até clarificar           |
| **Temporal**     | Versão de documento desconhecida → RCU marcado; pedir confirmação         |
| **Discipline**   | Conteúdo mistura técnico/promocional → split SCU ou flag cross_discipline |

Ambiguidade **não resolvida** → secção PCM marcada `partial`; motores downstream recebem snapshot com **warnings explícitos**.

### Validações estruturais

- Todo SCU tem proveniência
- Todo Conflict Record tem status
- Decisões têm autor humano e timestamp
- Discipline mode activo tem ≥ uma fonte de suporte ou gap declarado
- Nenhuma secção mandatory vazia sem `open_question` correspondente

**Validation outcome:** `valid` · `valid_with_gaps` · `blocked` — blocked impede inferência de design até gaps críticos resolvidos.

---

## 9. Context Versioning

**Função:** Versionar contexto durante **toda a vida do projecto**.

### Context Version

- Formato lógico: `CV-{project_id}-{sequence}` — sequence monotónico, append-only
- **Toda** mutação material do PCM incrementa sequence
- Versões **imutáveis** — correcção = nova versão que referencia anterior

### Material mutations (incrementam versão)

- Novo SCU fusionado
- SCU superseded
- Decisão confirmada ou rejeitada
- Conflict resolvido ou aberto
- Reclassificação discipline
- Actualização conversation_state significativa
- Binding/desbinding biblioteca ou precedente autorizado

### Context Snapshot

- Cópia **imutável** do PCM em `CV-n`
- Emitido para: inferência, auditoria, comparacao, rollback cognitivo
- Contém: PCM completo + Confidence Records + Conflict Records activos + discipline filter aplicado

**Regra:** Toda inferência downstream referencia **`snapshot_id` + `context_version`** — rastreabilidade total.

---

## 10. Context Memory

**Função:** Retenção e recuperação de contexto ao longo do tempo.

### Camadas de memória

| Camada               | Conteúdo                | Duração                           |
| -------------------- | ----------------------- | --------------------------------- |
| **Active PCM**       | Estado vivo do projecto | Vida do projecto                  |
| **Snapshot archive** | Todas as versões CV-n   | Vida do projecto + arquivo        |
| **Context Timeline** | Eventos causais         | Permanente (project archive)      |
| **Conversation log** | RCUs de diálogo         | Integrado no PCM; log append-only |
| **Superseded SCUs**  | SCUs substituídas       | Retidas — nunca apagadas          |

### Recuperação

Motores solicitam snapshot por:

- `project_id` + `latest_valid`
- `project_id` + `context_version` (replay histórico)
- `project_id` + `discipline_mode` + `task_frame`

Recuperação **nunca** inventa SCUs ausentes — devolve gaps explícitos.

---

## 11. Context Evolution

**Função:** Actualizar contexto conforme **conversa evolui** e projecto amadurece.

### Triggers de evolução

| Trigger                  | Evolução PCM                                          |
| ------------------------ | ----------------------------------------------------- |
| **Novo RCU**             | Acquisition → pipeline completo                       |
| **Turno conversa**       | RCU dialogue → SCU → update conversation_state        |
| **Confirmação humana**   | Proposta → decision secção; close open_question       |
| **Rejeição**             | Archive proposta; SCU `rejected`; informa refinamento |
| **Mudança fase**         | identity.phase update; revalidação constraints        |
| **Activação discipline** | promotional/archviz mode on; filtro snapshot          |
| **Resolução conflito**   | Conflict Record closed; SCU supersede chain           |
| **Nova norma/brief**     | Re-fusion; possível novo Conflict Record              |

### Conversa → contexto

1. Cada turno gera RCU `dialogue` com speaker, intent_act (clarify, confirm, reject, instruct)
2. Classificação extrai semantic_role
3. Confirmações explícitas promovem SCU a **decision** ou refinam SCU existente
4. Perguntas respondidas removem `open_question`
5. Nova Context Version se mutação material

Conversa **não** actualiza PCM em turnos batch ocultos — cada mutação material é versionada.

---

## 12. Context Conflict Resolution

**Função:** Identificar e gerir conflitos entre documentos e SCUs.

### Como identifica conflitos

| Padrão                     | Exemplo                                                   |
| -------------------------- | --------------------------------------------------------- |
| **Numeric mismatch**       | Brief: 120 unidades; planta: 118 tipologias               |
| **Constraint clash**       | Norma: recuo 3m; massing Rhino: 2m                        |
| **Semantic contradiction** | Brandbook: minimalismo; moodboard: maximalismo ornamental |
| **Decision vs source**     | Decisão confirmada vs novo PDF contraditório              |
| **Discipline clash**       | Promocional promete área; planta técnica insuficiente     |
| **Temporal**               | Brief v2 vs DWG v1 sem marca de supersede                 |

### Conflict Record

| Campo            | Descrição                                                            |
| ---------------- | -------------------------------------------------------------------- |
| `conflict_id`    | Identificador                                                        |
| `scu_a`, `scu_b` | SCUs em conflito (ou mais)                                           |
| `conflict_type`  | numeric · semantic · normative · temporal · discipline               |
| `severity`       | blocking · major · minor                                             |
| `status`         | open · escalated · resolved · waived                                 |
| `resolution`     | human_decision · source_priority · supersede · waived_with_rationale |
| `resolved_by`    | Humano — obrigatório para resolved                                   |

### Resolução

1. **Detect** na Fusion — nunca auto-merge
2. **Register** Conflict Record — status `open`
3. **Surface** ao utilizador com evidência lado a lado
4. **Block** inferência de design se `severity=blocking`
5. **Resolve** apenas por acção humana — nunca IA escolhe fonte vencedora silenciosamente
6. **Version** PCM pós-resolução

---

## 13. Context Confidence

**Função:** Quantificar fiabilidade do contexto — por SCU, secção e snapshot.

### Confidence Record

| Campo              | Descrição                                                                             |
| ------------------ | ------------------------------------------------------------------------------------- |
| `confidence_id`    | Identificador                                                                         |
| `target`           | scu_id · section · snapshot                                                           |
| **dimensions**     | parsing · classification · normalization · source_authority · recency · corroboration |
| `aggregate_score`  | 0.0 – 1.0 — **nunca apresentado como 100% certeza**                                   |
| `threshold_status` | above_act · below_act · insufficient                                                  |
| `notes`            | Razões de score baixo                                                                 |

### Agregação

- **SCU confidence** — qualidade de extração + autoridade fonte
- **Section confidence** — média ponderada SCUs; penalização por conflitos abertos
- **Snapshot confidence** — mínimo das secções required pela tarefa

Motores downstream **declaram limiar mínimo** por tipo de acto (explorar vs registar vs executar).

---

## 14. Context Traceability

**Função:** Preservar cadeia completa **fonte → RCU → SCU → PCM → snapshot → inferência**.

### Context Timeline

Entradas causais append-only:

| Event type                | Exemplo                     |
| ------------------------- | --------------------------- |
| `project_created`         | CV-0                        |
| `rcu_received`            | Briefing uploaded           |
| `scu_fused`               | SCU-0042 → constraints      |
| `version_incremented`     | CV-12 → CV-13               |
| `conflict_opened`         | CR-007                      |
| `conflict_resolved`       | CR-007 resolved by Actor X  |
| `decision_recorded`       | Decision D-015              |
| `snapshot_emitted`        | SNAP-013 for reasoning task |
| `discipline_mode_changed` | archviz activated           |

### Audit path

Qualquer proposição no PCM responde:

1. Qual SCU?
2. Qual RCU e fonte original?
3. Qual Context Version nasceu?
4. Quem confirmou (se decision)?
5. Quais conflitos afectaram?

**Constitution §3:** traceability by construction — não optional metadata.

---

## 15. Context Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Initiated: project_created
    Initiated --> Acquiring: first RCU
    Acquiring --> Processing: classification pipeline
    Processing --> Valid: validation pass
    Processing --> Partial: valid_with_gaps
    Valid --> Evolving: new sources / dialogue
    Partial --> Evolving: gaps filled
    Evolving --> Processing: material change
    Valid --> Snapshotted: inference request
    Snapshotted --> Evolving: continue project
    Evolving --> ConflictHold: blocking conflict
    ConflictHold --> Evolving: resolved
    Evolving --> Archived: project closed
    Archived --> [*]
```

| Estado PCM        | Significado                                   |
| ----------------- | --------------------------------------------- |
| **initiated**     | Projecto criado; PCM vazio                    |
| **acquiring**     | RCUs em fila; fusão incompleta                |
| **processing**    | Pipeline activo                               |
| **valid**         | Pronto para inferência na disciplina activa   |
| **partial**       | Gaps ou ambiguidades non-blocking declaradas  |
| **conflict_hold** | Conflito blocking — inferência design pausada |
| **archived**      | Projecto encerrado; PCM read-only             |

---

## 16. Context Rules

| ID        | Regra                                                                        |
| --------- | ---------------------------------------------------------------------------- |
| **CER1**  | Nenhum motor downstream acede PCM directamente — recebe Context Snapshot     |
| **CER2**  | Nenhuma inferência sem snapshot_id referenciado                              |
| **CER3**  | Novo projecto exige CV-0 explícito — nunca inferir projecto                  |
| **CER4**  | Três discipline modes são vistas — não PCMs paralelos                        |
| **CER5**  | Conflito blocking → conflict_hold até resolução humana                       |
| **CER6**  | Decisão humana no PCM supersede SCU inferida — sempre                        |
| **CER7**  | SCU superseded permanece no arquivo — imutável                               |
| **CER8**  | Projetos anteriores só entram com authorized_precedent                       |
| **CER9**  | Biblioteca corporativa não override brief de projecto sem conflito declarado |
| **CER10** | Toda mutação material → Context Version increment                            |

---

## 17. Context Constraints

| Constraint                         | Descrição                                               |
| ---------------------------------- | ------------------------------------------------------- |
| **Project isolation**              | Zero cross-contamination entre PCMs                     |
| **No silent defaults**             | Campo unknown = gap — não valor inventado               |
| **Human-only conflict resolution** | IA surface; humano resolve                              |
| **Decision immutability**          | Decisão confirmada só supersede por nova decisão humana |
| **Geometry as reference**          | Rhino/GH SCUs só em geometry_references                 |
| **Promotional honesty**            | Conteúdo promocional marcado — não fact técnico         |
| **Normative caution**              | Norma citada com fonte; abstenção se texto incompleto   |
| **Version monotonicity**           | Sequence nunca decrementa                               |
| **Snapshot immutability**          | Snapshot emitido nunca editado                          |
| **Precedence transparency**        | Pesos de autoridade auditáveis no PCM                   |

---

## 18. Anti-Patterns

| Anti-pattern             | Perigo                               | Correção                        |
| ------------------------ | ------------------------------------ | ------------------------------- |
| **Context sprawl**       | Múltiplos PCMs por projecto          | CtxP1 — one PCM                 |
| **Silent merge**         | Conflito escondido                   | Conflict Record obrigatório     |
| **Chat-only context**    | Conversa substitui brief             | Conversa = RCU; brief permanece |
| **Truncation**           | Cortar fontes silenciosamente        | Exclusão explícita com razão    |
| **Cross-project leak**   | SCU de outro projecto                | Isolation check na acquisition  |
| **Frozen stale context** | Snapshot antigo sem aviso            | snapshot_id + age warning       |
| **Discipline bleed**     | Render trata narrativa como dimensão | Discipline filter no snapshot   |
| **Default fill**         | Inventar programa ausente            | open_question                   |
| **Version skip**         | Mutar PCM sem CV increment           | CER10                           |
| **Orphan SCU**           | SCU sem RCU                          | Validation blocked              |
| **AI decision as fact**  | Inferência no decisions secção       | Só confirmação humana           |
| **Precedent smuggling**  | Projecto anterior sem autorização    | authorized_precedents gate      |

---

## 19. Future Evolution

| Extensão                                    | Governança                                   |
| ------------------------------------------- | -------------------------------------------- |
| Novas fontes (BIM, IFC, point cloud, vídeo) | Novos RCU types; normalização estendida      |
| Multi-site / multi-phase projects           | PCM sub-scopes com identity hierárquica      |
| Real-time collaborative context             | Merge policy + Conflict Records acelerados   |
| Context diff entre versões                  | Timeline enrichment — comportamento definido |
| Confidence calibration global               | Eval datasets — não altera CER1–10           |

**Congelado:** Artefactos RCU, SCU, PCM, Conflict Record, version monotonicity — emenda Chief AI Architect + CTO.

---

## 20. Epílogo

_Chief AI Architect — PE AI Studio — 2026_

O Context Engine não pensa sobre design. **Prepara o terreno** para que pensamento sobre design seja legítimo.

Cada motor — seja a decompor intent, interpretar brandbook, briefar ArchViz ou instruir Grasshopper — depende de um snapshot que responda, sem hesitação: _o que sabemos, de onde veio, o que conflita, o que falta, e quem decidiu_.

Implementações mudarão. Storage mudará. **Comportamento deste motor** — um PCM por projecto, conflito visível, versão imutável, rastreabilidade causal — não muda sem emenda formal.

Este documento é a única referência oficial de contexto do PE AI Studio.

---

## Document History

| Version | Date       | Author             | Changes                              |
| ------- | ---------- | ------------------ | ------------------------------------ |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Context Engine specification |

## Related Documents

| Document                                                                        | Relationship                            |
| ------------------------------------------------------------------------------- | --------------------------------------- |
| [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md)                       | Parent — §5 Context Building Layer      |
| [Knowledge Graph](KNOWLEDGE_GRAPH.md)                                           | SCU/Claims → structural memory          |
| [Memory Architecture](../architecture/MEMORY_ARCHITECTURE.md)                   | Working Memory authority — PCM role     |
| [Knowledge Graph Architecture](../architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md) | Semantic memory representation          |
| [AI Platform Architecture](../AI_PLATFORM_ARCHITECTURE.md)                      | Runtime implements Context Builder      |
| [DOMAIN_MODEL](../DOMAIN_MODEL.md)                                              | Project Brain — canonical project truth |
| [Constitution](../00_Constitution.md)                                           | Knowledge before geometry; traceability |

## Artifact Flow Summary

```
Source → RCU → [Classification → Normalization] → SCU
         → Fusion → PCM (versioned)
         → Validation → Context Snapshot (for motors)

Parallel records: Conflict Record · Confidence Record · Context Timeline
```
