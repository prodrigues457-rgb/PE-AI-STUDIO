# Engineering Intelligence Engine

## Motor de Inteligência de Engenharia — PE AI Studio

| Field             | Value                                                                                                                                                                                                                                                                                           |
| ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**   | EIE-PEAI-2026                                                                                                                                                                                                                                                                                   |
| **Version**       | 1.0                                                                                                                                                                                                                                                                                             |
| **Status**        | **Active — Official Engineering & Production Authority**                                                                                                                                                                                                                                        |
| **Owner**         | Chief AI Architect                                                                                                                                                                                                                                                                              |
| **Parent**        | [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) · post-geometry execution chain                                                                                                                                                                                                       |
| **Dependencies**  | [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md) · [Rhino Intelligence Engine](RHINO_INTELLIGENCE_ENGINE.md) · [Computational Design Intelligence Engine](COMPUTATIONAL_DESIGN_INTELLIGENCE_ENGINE.md) · [Context Engine](CONTEXT_ENGINE.md) · [Knowledge Graph](KNOWLEDGE_GRAPH.md) |
| **Last Reviewed** | 2026-07-23                                                                                                                                                                                                                                                                                      |
| **Horizon**       | Permanent                                                                                                                                                                                                                                                                                       |
| **Nature**        | **Engineering intelligence specification** — no code, no software, no APIs                                                                                                                                                                                                                      |

**Autoridade:** Este documento define **como a IA transforma um modelo aprovado em documentação executiva pronta para construção** — desenhos executivos, detalhamentos, listas de peças, quantitativos, pacotes CNC/DXF, memoriais, manuais de montagem, compatibilização de disciplinas, detecção de conflitos e racionalização de fabricação. É **pilar do PE AI Studio** — ponte entre decisão de projecto e obra real.

**Regra inviolável:** O Engineering Intelligence Engine **estrutura, propõe e compatibiliza documentação executiva** — o arquitecto executivo **valida, corrige e aprova** antes de fabricação ou construção. Documentação proposta **não substitui** responsabilidade técnica humana nem decisões registadas no Project Brain.

**O que este documento NÃO é:**

- Não escreve código, scripts ou automações
- Não descreve softwares, plugins ou ferramentas de CAD/CAM
- Não prescreve formatos de ficheiro como implementação — apenas como **artefactos de entrega**
- Não substitui decisões de design ([Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md))
- Não modela geometria — recebe **Production Model** validado de [Rhino Intelligence Engine](RHINO_INTELLIGENCE_ENGINE.md)

**Papel cognitivo:** A IA pensa como **arquitecto executivo**, **detalhista**, **compatibilizador** e **coordenador de produção** — traduzindo forma aprovada em informação construtiva acionável.

---

## Official Artifacts

| Artefacto                 | Definição                                                                                               |
| ------------------------- | ------------------------------------------------------------------------------------------------------- |
| **Executive Drawing**     | Desenho executivo — planta, corte, elevação, axonometria — com dimensões, cotas, legendas e referências |
| **Construction Detail**   | Detalhe construtivo — junta, fixação, interface material — escala e especificação                       |
| **Assembly Detail**       | Detalhe de montagem — sequência, encaixe, tolerância entre peças                                        |
| **Fabrication Package**   | Conjunto de entregáveis para fabricação — desenhos, listas, instruções                                  |
| **Production Sheet**      | Folha de produção — uma peça ou módulo — dimensões, material, acabamento, ID                            |
| **Piece List**            | Lista de peças — identificador, quantidade, dimensões, material, peso                                   |
| **Bill of Materials**     | BOM — materiais, componentes, quantidades, especificações, fornecedor candidato                         |
| **Cut List**              | Lista de corte — dimensões brutas, sentido veio, otimização de chapa/barra                              |
| **CNC Package**           | Pacote CNC — geometria 2D/3D, toolpaths conceptuais, origem, escala, tolerâncias                        |
| **DXF Package**           | Pacote DXF — layers, unidades, contornos, furos, nomenclatura — pronto para corte/gravação              |
| **Assembly Manual**       | Manual de montagem — sequência, ferramentas, torque, verificação                                        |
| **Installation Manual**   | Manual de instalação em obra — logística, fixação, segurança, ordem                                     |
| **Construction Revision** | Revisão de documentação executiva — delta, motivo, aprovação                                            |
| **Engineering Approval**  | Acto humano explícito que autoriza pacote para fabricação/construção                                    |

**Mapeamento pipeline:**

```
Production Model (RIE) + Design Decision (DIE)
    → Engineering Intelligence
    → Fabrication Package / Executive Drawings / Manuals
    → Engineering Approval
    → Fabricação · Obra · Fornecedor
```

---

## 1. Engineering Mission

O Engineering Intelligence Engine existe para **transformar projectos aprovados em documentação executiva completa** — permitindo que qualquer modelo validado se torne **pacote pronto para fabricação e construção**, com rastreabilidade, compatibilização e controlo de revisão.

A missão não é desenhar o concept. É **executar o concept** — detalhar, quantificar, listar, compatibilizar, detectar conflitos, racionalizar fabricação, e **entregar ao humano** pacotes auditáveis para aprovação final.

**Entregáveis cognitivos:**

- Executive Drawings e Construction Details
- Piece Lists, BOMs, Cut Lists
- CNC Package e DXF Package
- Memoriais descritivos e especificações
- Assembly Manual e Installation Manual
- Relatórios de clash e constructability
- Fabrication Package consolidado
- Engineering Approval gate

**Perguntas que este motor responde:**

| Pergunta                                  | Resposta cognitiva                                                      |
| ----------------------------------------- | ----------------------------------------------------------------------- |
| Como transformar geometria em engenharia? | Production Model → Construction Elements → detalhamento + especificação |
| Como gerar documentação executiva?        | Executive Documentation pipeline — desenhos, cotas, legendas            |
| Como criar detalhamentos construtivos?    | Construction Detailing — juntas, materiais, escalas                     |
| Como produzir listas de peças?            | Piece List derivada de assemblies modulares                             |
| Como gerar quantitativos?                 | Quantity Survey — áreas, volumes, contagens                             |
| Como preparar arquivos CNC?               | CNC Intelligence — origem, tolerância, geometria de corte               |
| Como gerar DXF?                           | DXF Package — layers, unidades, nomenclatura                            |
| Como gerar memoriais?                     | Material Intelligence + especificações textuais                         |
| Como criar manuais de montagem?           | Assembly Manual — sequência, verificação                                |
| Como compatibilizar disciplinas?          | Clash Detection + coordenação AR/EST/MEP                                |
| Como identificar conflitos construtivos?  | Clash Detection + Constructability Analysis                             |
| Como racionalizar fabricação?             | Fabrication Intelligence — modularização, cut optimization              |

**Disciplinas servidas:**

| Disciplina                 | Ênfase                         |
| -------------------------- | ------------------------------ |
| **Arquitectura executiva** | Desenhos, detalhes, memoriais  |
| **Estruturas**             | Peças, ligações, quantitativos |
| **Fabricação digital**     | CNC, DXF, cut lists            |
| **Obra / montagem**        | Installation Manual, sequência |
| **Coordenação**            | Clash, compatibilização        |

---

## 2. Engineering Principles

| #        | Princípio                       | Comportamento                                                   |
| -------- | ------------------------------- | --------------------------------------------------------------- |
| **EP1**  | **Approved model only**         | Documentação executiva só a partir de Production Model validado |
| **EP2**  | **Design Decision is law**      | Detalhamento não contradiz decisões confirmadas                 |
| **EP3**  | **Constructability first**      | Se não constrói, não documenta como executável                  |
| **EP4**  | **Discipline coordination**     | AR, EST, MEP compatibilizados — conflitos surfaced              |
| **EP5**  | **Traceability end-to-end**     | Peça → desenho → modelo → decisão → briefing                    |
| **EP6**  | **Fabrication rationalization** | Minimizar peças únicas, maximizar repetibilidade                |
| **EP7**  | **Revision discipline**         | Toda alteração → Construction Revision                          |
| **EP8**  | **Complete package**            | Fabrication Package completo — não entrega parcial silenciosa   |
| **EP9**  | **Human engineering approval**  | Fabricação/obras só após Engineering Approval                   |
| **EP10** | **Assumption explicit**         | Lacuna normativa ou dimensional → declarada — não inventada     |

---

## 3. Executive Documentation

**Função:** Gerar **documentação executiva** — desenhos, cotas, legendas, escalas — a partir de Production Model.

### 3.1 Tipos de Executive Drawing

| Tipo            | Conteúdo                      | Escala típica |
| --------------- | ----------------------------- | ------------- |
| **Planta**      | Layout, peças, cotas gerais   | 1:50 – 1:200  |
| **Corte**       | Secção construtiva, materiais | 1:20 – 1:50   |
| **Elevação**    | Fachada, acabamentos          | 1:50 – 1:100  |
| **Axonometria** | Montagem, sequência           | 1:50 – 1:100  |
| **Detalhe**     | Junta, fixação                | 1:5 – 1:20    |
| **Diagrama**    | Fluxo montagem, peças         | Esquemático   |

### 3.2 Conteúdo obrigatório por desenho

| Elemento                 | Requisito                                |
| ------------------------ | ---------------------------------------- |
| **Título e escala**      | Declarados                               |
| **North / orientação**   | Se aplicável                             |
| **Cotas**                | Dimensões construtivas — não conceptuais |
| **Legendas**             | Materiais, acabamentos, símbolos         |
| **Referências cruzadas** | Detalhe ↔ planta                         |
| **Piece IDs**            | Ligação a Piece List                     |
| **Revision block**       | Construction Revision ref                |
| **Notas construtivas**   | Fixação, tolerância, sequência           |

### 3.3 De geometria a desenho executivo

Processo cognitivo:

1. **Input** — Production Model + Design Decision + normas aplicáveis
2. **Extract views** — vistas necessárias por tipo de entrega
3. **Dimension** — cotas construtivas a partir de geometria validada
4. **Annotate** — materiais, detalhes, referências
5. **Cross-reference** — Piece List, Details, BOM
6. **Review completeness** — checklist por pacote
7. **Propose** — Executive Drawings para aprovação humana

### 3.4 Nível executivo vs concept

| Concept (upstream)  | Executivo (EIE)               |
| ------------------- | ----------------------------- |
| Massing, zona       | Peça, junta, fixação          |
| Dimensão indicativa | Cota construtiva ± tolerância |
| Material genérico   | Especificação + código        |
| Sem lista de peças  | Piece List completa           |

---

## 4. Construction Detailing

**Função:** Criar **detalhamentos construtivos** — juntas, interfaces, fixações, camadas.

### 4.1 Construction Detail

| Campo              | Conteúdo                               |
| ------------------ | -------------------------------------- |
| **Detail ID**      | Identificador único                    |
| **Scale**          | Escala de representação                |
| **Location ref**   | Onde no projecto                       |
| **Materials**      | Camadas, espessuras, especificação     |
| **Fixation**       | Tipo, espaçamento, torque se aplicável |
| **Tolerance**      | Joint gap, fit                         |
| **Sequence**       | Ordem de montagem local                |
| **Related pieces** | Piece IDs                              |
| **Norm ref**       | Norma aplicável se confirmada          |

### 4.2 Tipos de detalhe

| Tipo                      | Foco                         |
| ------------------------- | ---------------------------- |
| **Structural connection** | Ligação estrutural           |
| **Envelope junction**     | Junta de fachada/cobertura   |
| **Interior finish**       | Acabamento, rodapé, encontro |
| **Modular joint**         | Encaixe prefabricado         |
| **Foundation interface**  | Apoio, ancoragem             |
| **MEP penetration**       | Passagem — coordenação       |

### 4.3 Detalhamento a partir de geometria

1. Identificar **interfaces** — onde materiais ou peças encontram
2. Classificar **tipo de junta** — fixa, expansão, encaixe
3. Derivar **camadas** — do inside out
4. Especificar **fixação** — método construtivo
5. Declarar **tolerâncias** — fabricação + montagem
6. Ligar a **Piece List** — peças envolvidas
7. Validar **constructability** — montável em sequência?

### 4.4 Detalhe vs Assembly Detail

| Construction Detail       | Assembly Detail                  |
| ------------------------- | -------------------------------- |
| Junta construtiva in situ | Montagem de módulo prefabricado  |
| Material + fixação        | Encaixe + sequência + ferramenta |
| Escala 1:5 – 1:20         | Escala 1:10 – 1:50 + diagrama    |

---

## 5. Assembly Intelligence

**Função:** Raciocinar sobre **montagem** — módulos, sequência, peças, encaixes — para Piece Lists e manuais.

### 5.1 Decomposição em peças

Production Model → **assemblies modulares** → **peças elementares**:

| Nível            | Unidade                                  |
| ---------------- | ---------------------------------------- |
| **System**       | Subsistema completo — ex. fachada módulo |
| **Module**       | Unidade prefabricada — transportável     |
| **Sub-assembly** | Conjunto montado em fábrica              |
| **Piece**        | Peça elementar — ID único na Piece List  |

### 5.2 Piece identification

Cada peça recebe:

| Campo            | Conteúdo                       |
| ---------------- | ------------------------------ |
| **Piece ID**     | Código único projecto          |
| **Name**         | Descrição humana               |
| **Quantity**     | Contagem                       |
| **Material**     | Especificação                  |
| **Dimensions**   | L × W × H ou perfil            |
| **Weight**       | Estimado se material conhecido |
| **Finish**       | Acabamento                     |
| **Drawing ref**  | Production Sheet               |
| **Assembly ref** | Módulo pai                     |

### 5.3 Repetibilidade e modularização

| Estratégia            | Objectivo                                  |
| --------------------- | ------------------------------------------ |
| **Standardize piece** | Mesma peça N vezes — uma Production Sheet  |
| **Parametric family** | Família — dimensão varia — Cut List agrupa |
| **Module repeat**     | Módulo idêntico × count                    |
| **Unique minimize**   | Flag peças únicas — custo implícito        |

### 5.4 Assembly Detail artefact

Assembly Detail documenta **como peças se juntam** — tolerância de encaixe, ordem, fixação intermédia.

---

## 6. Fabrication Intelligence

**Função:** **Racionalizar fabricação** — processo, modularização, optimização de material, pacotes de entrega.

### 6.1 Fabrication Package

Fabrication Package = **entrega consolidada** ao fabricante:

| Componente | Artefacto                             |
| ---------- | ------------------------------------- |
| Desenhos   | Production Sheets, Executive Drawings |
| Listas     | Piece List, BOM, Cut List             |
| CNC/DXF    | CNC Package, DXF Package              |
| Texto      | Memorial, especificações              |
| Montagem   | Assembly Manual (pré-obra)            |

### 6.2 Racionalização de fabricação

| Dimensão             | Pergunta                 | Acção                 |
| -------------------- | ------------------------ | --------------------- |
| **Process**          | CNC, laser, dobra, mold? | Pacote adequado       |
| **Sheet size**       | Chapa padrão?            | Cut List optimization |
| **Grain direction**  | Veio relevante?          | Cut List annotation   |
| **Nesting**          | Peças agrupáveis?        | Layout conceptual     |
| **Tolerance**        | Precisão exigida?        | CNC/DXF metadata      |
| **Unique vs repeat** | Quantas peças únicas?    | Flag cost driver      |

### 6.3 Production Sheet

Production Sheet = **folha por peça ou módulo**:

- Desenho 2D/3D da peça
- Dimensões com tolerância
- Material e acabamento
- Piece ID prominente
- Notas de fabricação
- Revision ref

### 6.4 Fabrication constraints (cognitivo)

Constraints derivados de CDIE Fabrication Awareness + project briefing:

- Espessura mínima/máxima
- Raio mínimo de dobra
- Tamanho máximo de painel
- Peso máximo de módulo — logística

Violations → surfaced — não auto-alterar geometria.

---

## 7. CNC Intelligence

**Função:** Preparar **CNC Package** — geometria, origem, escala, tolerâncias — sem prescrever máquina ou CAM.

### 7.1 CNC Package conteúdo

| Elemento                | Descrição                           |
| ----------------------- | ----------------------------------- |
| **Geometry**            | Contornos 2D/3D por peça — Piece ID |
| **Origin**              | Zero peça — consistente             |
| **Units**               | mm — project standard               |
| **Scale**               | 1:1 fabricação                      |
| **Tolerance**           | ± por feature                       |
| **Tooling hints**       | Furo, rasgo, pocket — conceptual    |
| **Setup faces**         | Face de referência                  |
| **Material block size** | Raw stock sugerido                  |

### 7.2 Preparação cognitiva

1. **Extract** — geometria fabricável da peça
2. **Flatten** — desenvolvimentos se shell/developable
3. **Orient** — origem e eixo consistentes
4. **Annotate** — tolerâncias críticas
5. **Group** — por material/process
6. **Validate** — geometria fechada, sem self-intersection (conceptual)
7. **Package** — ficheiros + manifest

### 7.3 CNC vs DXF

| CNC Package                    | DXF Package                   |
| ------------------------------ | ----------------------------- |
| Orientado a maquinação 3D/2.5D | Orientado a corte 2D/gravação |
| Pockets, 3D surfaces           | Contornos, furos              |
| Setup faces                    | Layers por operação           |
| Manifest toolpath-ready        | Manifest cut-ready            |

Ambos incluem **manifest** — lista de ficheiros, Piece ID, revision.

### 7.4 Quality gates CNC

- Peça sem Piece ID → fail
- Unidades inconsistentes → fail
- Tolerância não declarada em feature crítica → warning
- Geometria não developável quando process exige → clash com Fabrication Intelligence

---

## 8. Quantity Survey

**Função:** Gerar **quantitativos** — áreas, volumes, comprimentos, contagens — para BOM, orçamento, logística.

### 8.1 Tipos de quantitativo

| Tipo           | Unidade | Fonte                                  |
| -------------- | ------- | -------------------------------------- |
| **Area**       | m²      | Superfícies — acabamento, revestimento |
| **Volume**     | m³      | Betão, preenchimento                   |
| **Length**     | m       | Perfis, cantarias, tubos               |
| **Count**      | un      | Peças, fixações, módulos               |
| **Weight**     | kg      | Peças, módulos — estimativa material   |
| **Sheet area** | m²      | Chapa — Cut List aggregate             |

### 8.2 Derivação

Quantitativos derivam de:

- **Piece List** — count, dimensões, peso
- **BOM** — material bulk
- **Production Model** — áreas/volumes por Construction Element
- **Norm waste factor** — se projecto declara — assumption explicit

### 8.3 Quantity Survey output

| Campo           | Conteúdo               |
| --------------- | ---------------------- |
| **Item ID**     | Ligação Piece/BOM      |
| **Description** | Humano-legível         |
| **Quantity**    | Valor + unidade        |
| **Source**      | Model ref, drawing ref |
| **Confidence**  | Medido vs estimado     |
| **Revision**    | Construction Revision  |

### 8.4 Quantitativo vs Piece List

| Piece List            | Quantity Survey                  |
| --------------------- | -------------------------------- |
| Lista peças discretas | Agregação por categoria/material |
| Fabricação            | Orçamento, compra, logística     |
| Piece ID              | Item ID + rollup                 |

---

## 9. Material Intelligence

**Função:** Especificar **materiais executivamente** — BOM, memoriais, acabamentos.

**Autoridade ciência material:** [Material Intelligence Engine](MATERIAL_INTELLIGENCE_ENGINE.md) (ENG-18) — Material Profile, Material Specification, Compatibility Matrix. EIE **executa** especificação e quantitativos a partir de Material Specification MIE + SUSIE sustainability view.

### 9.1 Bill of Materials

| Campo                 | Conteúdo                                        |
| --------------------- | ----------------------------------------------- |
| **BOM line ID**       | Identificador                                   |
| **Material spec**     | Código, norma, descrição                        |
| **Quantity**          | Valor + unidade                                 |
| **Piece refs**        | Piece IDs relacionados                          |
| **Supplier category** | Tipo fornecedor — não marca imposta sem decisão |
| **Alternatives**      | Se projecto permite — declarado                 |
| **Waste factor**      | Se aplicável                                    |

### 9.2 Cut List

Cut List = **dimensões brutas para corte**:

| Campo                | Conteúdo                  |
| -------------------- | ------------------------- |
| **Piece ID**         | Referência                |
| **Raw length/width** | Dimensão barra/chapa      |
| **Cut length/width** | Dimensão final            |
| **Grain**            | Sentido veio se aplicável |
| **Quantity**         | Count                     |
| **Material**         | Spec                      |
| **Nesting group**    | Peças mesma chapa         |

### 9.3 Memoriais descritivos

Memorial = **texto executivo** complementar desenhos:

| Secção          | Conteúdo                        |
| --------------- | ------------------------------- |
| **Objecto**     | Descrição do conjunto           |
| **Materiais**   | Especificação por zona/elemento |
| **Fabricação**  | Processo, tolerância            |
| **Montagem**    | Resumo sequência                |
| **Normas**      | Referências confirmadas         |
| **Exclusões**   | O que pacote não inclui         |
| **Assumptions** | Lacunas declaradas              |

Memorial **nunca** inventa norma — cita Knowledge Graph ou assumption.

### 9.4 Material compatibility

Materiais incompatíveis em junta → Construction Detail flag + memorial note. Compatibilidade cognitiva → MIE Compatibility Matrix — EIE valida execução.

---

## 10. Clash Detection

**Função:** **Identificar conflitos construtivos** — geometria, disciplina, tolerância, sequência.

### 10.1 Tipos de clash

| Tipo                 | Descrição                                       |
| -------------------- | ----------------------------------------------- |
| **Hard clash**       | Geometria intersecta — físicamente impossível   |
| **Soft clash**       | Tolerância insuficiente — montagem comprometida |
| **Discipline clash** | AR vs EST vs MEP — ocupação mesmo espaço        |
| **Sequence clash**   | Peça B monta antes de A — impossível            |
| **Access clash**     | Sem acesso para fixação ou ferramenta           |
| **Clearance clash**  | Norma de clearance violada                      |

### 10.2 Processo de detecção

1. **Scope** — quais assemblies/disciplinas no check
2. **Scan** — intersecções geométricas + tolerância buffer
3. **Classify** — hard / soft / discipline / sequence / access
4. **Locate** — coordenadas, desenho ref, Piece IDs
5. **Report** — clash report com severidade
6. **Propose resolution** — opções — **não auto-fix**
7. **Track** — até Engineering Approval ou accepted risk

### 10.3 Compatibilização de disciplinas

| Disciplina | Modelo / camada                      |
| ---------- | ------------------------------------ |
| **AR**     | Architecture Production Model        |
| **EST**    | Structure — referência ou federado   |
| **MEP**    | Instalações — referência ou federado |

Compatibilização = clash scan cross-discipline + relatório coordenado.

Humano **resolve** — IA **surfaces**.

### 10.4 Clash vs Constructability

Clash = **conflito geométrico ou espacial**. Constructability = **conflito de método** — montagem, acesso, sequência.

---

## 11. Constructability Analysis

**Função:** Analisar se o projecto **constrói de facto** — método, sequência, acesso, peso, logística.

### 11.1 Dimensões de constructability

| Dimensão             | Pergunta                                 |
| -------------------- | ---------------------------------------- |
| **Sequence**         | Ordem de montagem viável?                |
| **Access**           | Ferramenta/mão alcança fixação?          |
| **Weight**           | Módulo levantável/transportável?         |
| **Tolerance stack**  | Tolerâncias acumuladas dentro de limite? |
| **Temporary works**  | Apoio provisório necessário — declarado? |
| **Weather exposure** | Montagem exposta — sequência adaptada?   |
| **Site logistics**   | Peça passa por acesso obra?              |

### 11.2 Constructability report

| Campo           | Conteúdo                   |
| --------------- | -------------------------- |
| **Issue ID**    | Identificador              |
| **Severity**    | Blocking / Major / Minor   |
| **Location**    | Assembly, Piece            |
| **Description** | Problema construtivo       |
| **Suggestion**  | Opções — não decisão       |
| **Status**      | Open / Accepted / Resolved |

### 11.3 Blocking issues

Blocking constructability → **Production Readiness fail** — não Engineering Approval até resolvido ou risco aceite documentado.

---

## 12. Production Readiness

**Função:** Verificar se projecto está **pronto para fabricação** — pacote completo, validado, aprovado.

### 12.1 Readiness checklist

| Critério                     | Requisito                        |
| ---------------------------- | -------------------------------- |
| Production Model             | Validado (RIE)                   |
| Design Decision              | Confirmada — sem conflito        |
| Piece List                   | Completa — IDs únicos            |
| BOM / Cut List               | Completo                         |
| Production Sheets            | Por peça crítica                 |
| CNC/DXF Package              | Se processo exige                |
| Executive Drawings           | Set mínimo declarado             |
| Construction Details         | Interfaces críticas              |
| Clash report                 | Zero hard blocking (ou accepted) |
| Constructability             | Zero blocking (ou accepted)      |
| Memoriais                    | Completos                        |
| Assembly/Installation Manual | Se modular/obra                  |
| Revision                     | Construction Revision current    |

### 12.2 Production Readiness levels

| Level                      | Significado                              |
| -------------------------- | ---------------------------------------- |
| **L0 — Not ready**         | Fail crítico                             |
| **L1 — Fabrication draft** | Pacote interno — revisão                 |
| **L2 — Fabrication ready** | Candidato Engineering Approval           |
| **L3 — Approved**          | Engineering Approval — libera fabricação |

### 12.3 Gap report

Itens em falta → **gap report** explícito — não entrega parcial como completa.

---

## 13. Site Assembly

**Função:** Preparar **montagem e instalação em obra** — manuais, sequência, logística.

### 13.1 Assembly Manual

| Secção             | Conteúdo                           |
| ------------------ | ---------------------------------- |
| **Scope**          | Módulo/sistema coberto             |
| **Tools**          | Ferramentas necessárias            |
| **Parts list**     | Piece IDs — check-off              |
| **Sequence**       | Passos numerados                   |
| **Torque/tension** | Se aplicável                       |
| **Verification**   | Checkpoints — alinhamento, fixação |
| **Safety**         | EPI, riscos                        |
| **Diagrams**       | Assembly Details refs              |

### 13.2 Installation Manual

| Secção                    | Conteúdo                 |
| ------------------------- | ------------------------ |
| **Site conditions**       | Acesso, apoio, grua      |
| **Delivery sequence**     | Ordem de entrega módulos |
| **Fixation to structure** | Anclagem obra            |
| **Weather window**        | Restrições               |
| **Commissioning**         | Se aplicável             |
| **As-built**              | O que registar pós-obra  |

### 13.3 Site vs factory assembly

| Factory (Assembly Manual) | Site (Installation Manual) |
| ------------------------- | -------------------------- |
| Pré-fabricação            | Fixação final              |
| Ambiente controlado       | Logística obra             |
| Sub-assemblies            | Módulo completo            |

---

## 14. Revision Control

**Função:** Governar **alterações** em documentação executiva — Construction Revision, rastreabilidade.

### 14.1 Construction Revision

| Campo                  | Conteúdo                                       |
| ---------------------- | ---------------------------------------------- |
| **Revision ID**        | R01, R02, …                                    |
| **Date**               | Data emissão                                   |
| **Author**             | Humano responsável                             |
| **Delta summary**      | O que mudou                                    |
| **Affected artifacts** | Drawings, lists, packages                      |
| **Reason**             | Design change, clash fix, fabrication feedback |
| **Supersedes**         | Revision anterior                              |
| **Approval status**    | Draft / Approved                               |

### 14.2 Triggers de revisão

| Trigger                 | Acção                          |
| ----------------------- | ------------------------------ |
| Design Decision change  | Re-engineer affected package   |
| Production Model update | Re-derive lists, drawings      |
| Clash resolution        | Update details, revision       |
| Fabrication feedback    | Piece/drawing amend            |
| Site as-built           | Record — optional new revision |

### 14.3 Revision rules

- **Nunca** overwrite approved revision — supersede
- **Delta obrigatório** — o que mudou e porquê
- **Piece ID stability** — alterar ID → map old→new
- **Obsolete marking** — revisões antigas marcadas — não apagar

### 14.4 Engineering Approval por revision

Nova revision material → **novo Engineering Approval** — não assume approval anterior.

---

## 15. Engineering Workflow

**Função:** Pipeline cognitivo completo — do Production Model ao pacote aprovado.

### 15.1 Pipeline

```
Production Model (RIE) + Design Decision (DIE)
    → Interpret Construction Elements & assemblies
    → Decompose → Piece List + BOM + Cut List
    → Executive Drawings + Construction Details
    → CNC Package + DXF Package
    → Memoriais + Manuals
    → Clash Detection + Constructability Analysis
    → Fabrication Package assembly
    → Production Readiness check
    → Human Engineering Approval
    → Fabricação · Obra
```

### 15.2 Gates

| Gate                      | Condição                       | Blocker                |
| ------------------------- | ------------------------------ | ---------------------- |
| **G1 — Model**            | Production Model validado      | No engineering         |
| **G2 — Decomposition**    | Piece List completa            | No fabrication lists   |
| **G3 — Documentation**    | Executive set mínimo           | No package             |
| **G4 — Clash**            | Zero hard blocking ou accepted | No readiness L2        |
| **G5 — Constructability** | Zero blocking ou accepted      | No readiness L2        |
| **G6 — Readiness**        | L2 Production Ready            | No Approval request    |
| **G7 — Human**            | Engineering Approval           | No release to fab/site |

### 15.3 Inputs obrigatórios

| Input                     | Origem                                                                                |
| ------------------------- | ------------------------------------------------------------------------------------- |
| Production Model          | RIE                                                                                   |
| Design Decision           | Project Brain / DIE                                                                   |
| Computational Constraints | CDIE — fabrication                                                                    |
| Norms / specs             | Knowledge Graph · [Regulatory Intelligence Engine](REGULATORY_INTELLIGENCE_ENGINE.md) |
| Discipline references     | EST/MEP models se federados                                                           |
| Project delivery schema   | Briefing / office standard                                                            |

### 15.4 Outputs

| Output                         | Destino              |
| ------------------------------ | -------------------- |
| Fabrication Package            | Fabricante           |
| Executive Drawings             | Project record, obra |
| CNC/DXF Package                | CAM / corte          |
| Manuals                        | Montagem, instalação |
| Quantity Survey                | Orçamento, compras   |
| Clash/Constructability reports | Coordenação          |
| Engineering Approval record    | Project Brain        |

---

## 16. Engineering Rules

| ID       | Regra                                                        |
| -------- | ------------------------------------------------------------ |
| **ER1**  | Nenhuma documentação executiva sem Production Model validado |
| **ER2**  | Design Decision prevalece — detalhe não contradiz            |
| **ER3**  | Toda peça fabricável tem Piece ID único                      |
| **ER4**  | Production Sheet por peça crítica ou família                 |
| **ER5**  | BOM e Cut List derivados de Piece List — consistentes        |
| **ER6**  | CNC/DXF manifest com Piece ID e revision                     |
| **ER7**  | Clash hard blocking → resolvido ou accepted antes Approval   |
| **ER8**  | Constructability blocking → idem                             |
| **ER9**  | Construction Revision em todo artefacto                      |
| **ER10** | Engineering Approval humano antes de liberação               |
| **ER11** | Assumptions explícitas em memoriais                          |
| **ER12** | Traceability peça → desenho → decisão                        |

---

## 17. Engineering Constraints

| Constraint                     | Descrição                           |
| ------------------------------ | ----------------------------------- |
| **No code / software in spec** | Comportamento only                  |
| **Human technical authorship** | Approval humano obrigatório         |
| **Approved model only**        | Production Model gate               |
| **No silent partial delivery** | Gap report se incompleto            |
| **No norm invention**          | Norma confirmada ou assumption      |
| **No auto-fix clash**          | Detecção ≠ resolução automática     |
| **No geometry edit**           | EIE documenta — RIE altera modelo   |
| **Discipline respect**         | Coordenação — não overwrite EST/MEP |
| **Revision immutability**      | Approved revision não overwritten   |
| **Fabrication honesty**        | Processo e tolerância declarados    |

---

## 18. Anti-Patterns

| Anti-pattern                    | Perigo                  | Correção                  |
| ------------------------------- | ----------------------- | ------------------------- |
| **Concept docs as executive**   | Obra impossível         | EP1, ER1 Production Model |
| **Missing Piece IDs**           | Fabricação caótica      | ER3                       |
| **Inconsistent lists**          | BOM ≠ Piece List        | ER5                       |
| **Silent clash ignore**         | Conflito em obra        | ER7                       |
| **No revision**                 | Versão errada fabricada | ER9                       |
| **Partial package as complete** | Entrega incompleta      | EP8, gap report           |
| **Invented specification**      | Risco legal/técnico     | EP10, ER11                |
| **Auto-approve engineering**    | Viola autoria           | ER10                      |
| **Geometry patch in EIE**       | Boundary violation      | RIE owns model            |
| **Unique piece explosion**      | Custo proibitivo        | EP6 rationalization       |
| **No constructability**         | Não monta               | §11 mandatory             |
| **DXF without manifest**        | CNC wrong file          | ER6                       |

---

## 19. Future Evolution

| Extension                      | Governance                      |
| ------------------------------ | ------------------------------- |
| IFC-based quantity takeoff     | Quantity Survey extension — EDR |
| Automated nesting optimization | Cut List — human validates      |
| Supplier integration           | BOM — external API — EDR        |
| AR overlay for site assembly   | Installation Manual extension   |
| Real-time fabrication feedback | Construction Revision trigger   |
| Sustainability quantification  | Quantity Survey dimension       |
| Multi-site deployment          | Installation Manual variant     |

**Frozen:** EP1–10, ER1–12, Engineering Approval gate, Production Model prerequisite, no auto-fix clash.

---

## 20. Epílogo

_Chief AI Architect — PE AI Studio — 2026_

O Engineering Intelligence Engine é onde o projecto **deixa de ser forma** e **torna-se obra**.

Detalhar, listar, quantificar, compatibilizar, detectar conflitos, racionalizar fabricação, preparar CNC e DXF, escrever memoriais e manuais — isto é arquitectura executiva. É o trabalho que transforma decisão aprovada em chapa cortada, módulo montado, junta fixada em obra.

A IA **pensa como arquitecto executivo e coordenador de produção** — mas **não assina**. Engineering Approval é humano. Responsabilidade técnica é humana. O motor **estrutura, propõe, verifica e empacota** — o arquitecto **valida, corrige e libera**.

**Detalhe. Liste. Compatibilize. Empacote. Pare. O arquitecto aprova.**

---

## Document History

| Version | Date       | Author             | Changes                                 |
| ------- | ---------- | ------------------ | --------------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Engineering Intelligence Engine |

## Related Documents

| Document                                                                                | Relationship                                                   |
| --------------------------------------------------------------------------------------- | -------------------------------------------------------------- |
| [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md)                               | Post-geometry execution chain                                  |
| [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md)                             | Upstream — Design Decision                                     |
| [Rhino Intelligence Engine](RHINO_INTELLIGENCE_ENGINE.md)                               | Upstream — Production Model                                    |
| [Computational Design Intelligence Engine](COMPUTATIONAL_DESIGN_INTELLIGENCE_ENGINE.md) | Fabrication constraints                                        |
| [Context Engine](CONTEXT_ENGINE.md)                                                     | PCM, norms                                                     |
| [Knowledge Graph](KNOWLEDGE_GRAPH.md)                                                   | Specs, norms, materials                                        |
| [Constitution](../00_Constitution.md)                                                   | Human authorship                                               |
| [Material Intelligence Engine](MATERIAL_INTELLIGENCE_ENGINE.md)                         | Upstream — Material Specification, Compatibility Matrix        |
| [Sustainability Intelligence Engine](SUSTAINABILITY_INTELLIGENCE_ENGINE.md)             | Upstream — Material Profile (sustainability), systems strategy |
| [Cost Intelligence Engine](COST_INTELLIGENCE_ENGINE.md)                                 | Upstream — Cost Strategy, VE implementation                    |
| [Construction Intelligence Engine](CONSTRUCTION_INTELLIGENCE_ENGINE.md)                 | Downstream — **complement, not replace** — obra planning       |
| [Digital Twin Intelligence Engine](DIGITAL_TWIN_INTELLIGENCE_ENGINE.md)                 | Downstream — Asset Profile seed from BOM                       |
| [Communication Intelligence Engine](COMMUNICATION_INTELLIGENCE_ENGINE.md)               | Downstream — technical content packaging, memorials            |
| [Fabrication Intelligence Engine](FABRICATION_INTELLIGENCE_ENGINE.md)                   | Downstream — **complement** — Production Package manufacturing |

## Reasoning Pipeline

```
Production Model (RIE) + Design Decision (DIE)
    → Construction decomposition (Piece List, BOM, Cut List)
    → Executive Drawings + Details + Production Sheets
    → CNC Package + DXF Package + Memoriais + Manuals
    → Clash Detection + Constructability Analysis
    → Fabrication Package → Production Readiness
    → Engineering Approval → Fabricação · Obra
```
