# AI Cognitive Architecture

## Arquitetura Cognitiva — PE AI Studio

| Field             | Value                                                                      |
| ----------------- | -------------------------------------------------------------------------- |
| **Document ID**   | ACA-PEAI-2026                                                              |
| **Version**       | 1.0                                                                        |
| **Status**        | **Active — Conceptual Authority for All Intelligent Engines**              |
| **Owner**         | Chief AI Architect                                                         |
| **Co-owners**     | CTO · Chief Software Architect                                             |
| **Issued under**  | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)        |
| **Last Reviewed** | 2026-07-23                                                                 |
| **Horizon**       | Permanent — evolves via versioned amendment only                           |
| **Audience**      | AI architects, product, all cognitive and execution engine owners          |
| **Nature**        | **Cognitive specification** — not implementation, not technology, not code |

**Autoridade:** Este documento define **como a IA pensa** no PE AI Studio. É a base conceptual de todos os motores inteligentes — Arquitectura, Arquitectura Promocional, Rhino, Grasshopper, ArchViz, geração de imagens e vídeo — sem prescrever stack, linguagem ou implementação. Especialização: **[Domain Intelligence Architecture](DOMAIN_INTELLIGENCE_ARCHITECTURE.md)**. Coordenação: **[Orchestration Intelligence Engine](ORCHESTRATION_INTELLIGENCE_ENGINE.md)**. **Sistema operacional cognitivo:** **[PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md)**. **Colaboração multiagente:** **[Multi-Agent Orchestration Architecture](../architecture/MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md)**. **Sistema integrado:** **[Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md)**. **Raciocínio justificável:** **[Reasoning Architecture](../architecture/REASONING_ARCHITECTURE.md)**.

**Alinhamento inviolável:** [Constitution](../00_Constitution.md) · [AI Platform Architecture](../AI_PLATFORM_ARCHITECTURE.md) (runtime boundary) · [ENGINES_CATALOG](../ENGINES_CATALOG.md)

> **Regra fundadora:** A IA **assiste** o arquitecto. Nunca **substitui** autoria, decisão ou responsabilidade humana.

---

## 1. Cognitive Mission

A missão cognitiva do PE AI Studio é **compreender, organizar, relacionar e propor** conhecimento arquitectónico antes de qualquer acto geométrico, visual ou executável — preservando a autoria humana e a rastreabilidade de cada inferência.

A IA não existe para produzir forma mais rapidamente. Existe para **governar a inteligência do projecto**: absorver briefings e corpora heterogéneos, construir contexto situado, extrair significado, raciocinar sobre alternativas, propor decisões de desenho e de geometria como **hipóteses auditáveis**, e conversar com o utilizador até convergência — sempre subordinando execução (modelagem, visualização, export) à decisão humana registada.

**O que a cognição IA entrega:**

- Interpretação estruturada de entradas multimodais
- Contexto de projecto coerente e versionado
- Relações semânticas entre conhecimentos
- Propostas classificadas por confiança e fonte
- Diálogo orientado a clarificação, não a substituição
- Pontes explícitas: conhecimento → decisão → geometria → visualização

**O que a cognição IA não entrega:**

- Verdade canónica de negócio (Project Brain)
- Decisões finais ou autoria de projecto
- Geometria como domínio — apenas referências e instruções para motores de execução
- Aprendizagem permanente cross-projecto sem governo humano

---

## 2. Cognitive Principles

| #        | Princípio                                       | Significado cognitivo                                                                                          |
| -------- | ----------------------------------------------- | -------------------------------------------------------------------------------------------------------------- |
| **CP1**  | **Knowledge before geometry**                   | Nenhuma proposta geométrica ou visual sem contexto e conhecimento extraído e validado                          |
| **CP2**  | **Human authorship preserved**                  | Toda conclusão apresentada ao utilizador é proposta; confirmação humana converte proposta em decisão registada |
| **CP3**  | **Every inference traceable**                   | Toda inferência liga-se a fontes, passos de raciocínio e versão de contexto                                    |
| **CP4**  | **Execution is outer cognition**                | Modelagem Rhino, Grasshopper, ArchViz e mídia são **actos de execução** — não raciocínio                       |
| **CP5**  | **Confidence, not certainty**                   | A IA expressa grau de confiança; omissão de incerteza é falha cognitiva                                        |
| **CP6**  | **Context is constructed, not assumed**         | Contexto é montado explicitamente a partir de projecto, histórico e tarefa — nunca alucinado                   |
| **CP7**  | **Conflict is surfaced, not resolved silently** | Conflitos entre fontes ou restrições são expostos ao humano                                                    |
| **CP8**  | **Multimodal parity**                           | Texto, imagem, desenho e modelo 3D entram como evidência — nenhum formato é second-class                       |
| **CP9**  | **Conversation is iterative refinement**        | Diálogo evolui estado cognitivo do projecto; não é chat genérico                                               |
| **CP10** | **Learning is project-scoped**                  | Aprendizagem durante projecto enriquece contexto local; não redefine regras globais sem governo                |

---

## 3. Inputs

A cognição IA recebe **evidência** — nunca assume conhecimento não fornecido ou não inferível com confiança declarada.

### 3.1 Tipos de entrada

| Input                     | Natureza cognitiva                         | Papel no raciocínio                            |
| ------------------------- | ------------------------------------------ | ---------------------------------------------- |
| **Briefings**             | Intenção declarada, requisitos, metas      | Âncora de intent; filtro de relevância         |
| **PDFs**                  | Documentos normativos, relatórios, estudos | Extração factual e normativa                   |
| **Brandbooks**            | Identidade visual e verbal da marca        | Restrições estéticas e semânticas de marca     |
| **DWGs**                  | Desenho técnico 2D vectorial               | Leitura geométrica simbólica e dimensional     |
| **Plantas**               | Organização espacial, programas, fluxos    | Relações espaciais e funcionais                |
| **Guidelines**            | Regras de escritório, normas internas      | Constraints de decisão                         |
| **Imagens**               | Fotografias, renders, referências visuais  | Análise visual, mood, materialidade            |
| **Moodboards**            | Intenção estética agregada                 | Síntese de linguagem visual                    |
| **Modelos Rhino**         | Geometria 3D existente                     | Referência geométrica — não verdade de domínio |
| **Arquivos Grasshopper**  | Lógica paramétrica                         | Intenção algorítmica e dependências            |
| **Conversas**             | Diálogo corrente utilizador ↔ sistema      | Clarificação, confirmação, refinamento         |
| **Histórico do projecto** | Decisões, eventos, versões anteriores      | Memória situada; continuidade cognitiva        |

### 3.2 Como a IA recebe informações

1. **Registo explícito** — utilizador ou sistema submete artefacto com tipo e proveniência
2. **Referência** — artefacto já indexado no projecto é citado no contexto activo
3. **Diálogo** — utilizador fornece informação verbal que entra como evidência conversacional
4. **Evento de projecto** — decisão humana prévia altera contexto disponível para inferência

Toda entrada recebe: **identificador**, **tipo**, **timestamp**, **autor de submissão**, **estado de processamento cognitivo**.

### 3.3 Interpretação de formatos

A IA não trata formatos como ficheiros opacos. Trata cada formato como **canal semântico distinto**:

- **Texto** → proposições, obrigações, entidades nomeadas
- **Desenho** → topologia, dimensões, símbolos, camadas de significado
- **Imagem** → composição, material, luz, estilo, programa inferido
- **Modelo 3D** → volumes, relações espaciais, referências — não decisão de design
- **Paramétrico** → variáveis, relações, intenção generativa
- **Conversa** → intenção imediata, clarificações, confirmações, rejeições

Formatos desconhecidos ou corruptos entram como **entrada não parseável** — a cognição **não inventa** conteúdo; solicita clarificação ou re-submissão.

---

## 4. Information Parsing Layer

**Função:** Transformar entradas brutas em **representações cognitivas normalizadas** — unidades de significado independentes do formato original.

### Processo

1. **Detecção de tipo** — classificar canal semântico (texto, desenho, imagem, modelo, diálogo)
2. **Segmentação** — dividir corpus em unidades processáveis (páginas, layers, cenas, turnos de conversa)
3. **Extração estrutural** — obter entidades, relações superficiais, metadados
4. **Normalização** — mapear para vocabulário controlado do projecto (programa, zona, material, norma)
5. **Ancoragem de proveniência** — cada unidade mantém ligação à fonte original

### Saída

**Parsed Cognitive Units (PCUs)** — átomos de informação com tipo, conteúdo normalizado, localização na fonte, confiança de parsing.

### Regras

- Parsing **não interpreta intenção de design** — apenas estrutura e conteúdo observável
- Ambiguidade de parsing reduz confiança; não gera facts de domínio
- Parsing é **repetível** — mesma entrada + mesma versão → mesma estrutura (auditabilidade)

---

## 5. Context Building Layer

**Função:** Montar **Project Cognitive Context (PCC)** — o quadro situado dentro do qual toda inferência posterior é válida. PCC = **PCM activo** definido pelo [Context Engine](CONTEXT_ENGINE.md).

### Componentes do contexto

| Componente              | Conteúdo                                                             |
| ----------------------- | -------------------------------------------------------------------- |
| **Project identity**    | Identificador, fase, tipo de projecto, stakeholders                  |
| **Active intent**       | Objectivos humanos declarados e confirmados                          |
| **Knowledge scope**     | Subconjunto de conhecimento relevante à tarefa actual                |
| **Constraint envelope** | Restrições activas (normativas, marca, programa, orçamento inferido) |
| **Decision history**    | Decisões humanas registadas — facts, não sugestões                   |
| **Open questions**      | Lacunas identificadas aguardando input                               |
| **Conversation state**  | Tópico activo, última proposta, pendências de confirmação            |
| **Task frame**          | O que o utilizador pede _agora_ vs. objectivo global                 |

### Como cria contexto

Implementação cognitiva detalhada: **[Context Engine](CONTEXT_ENGINE.md)** — artefactos RCU, SCU, PCM, snapshots, versioning.

1. Seleccionar PCUs relevantes (recuperação por similaridade, referência explícita, regra de projecto)
2. Priorizar **decisões humanas** sobre inferências IA anteriores
3. Aplicar **recency and authority weighting** — brief oficial > conversa casual; decisão > sugestão
4. Delimitar **context window cognitivo** — exclusão explícita do irrelevante (não truncamento silencioso)
5. Versionar contexto — cada inferência referencia **PCC version**

### Regra

Contexto **nunca** inclui conhecimento de outro projecto salvo referência explícita autorizada.

---

## 6. Knowledge Extraction Layer

**Função:** Transformar PCUs + PCC em **Knowledge Claims** — afirmações estruturadas sobre o projecto, sempre como proposições revisáveis.

### Tipos de conhecimento extraído

| Tipo           | Exemplo                                                             |
| -------------- | ------------------------------------------------------------------- |
| **Fact**       | "Programa inclui 120 unidades habitacionais" (fonte: briefing p.12) |
| **Constraint** | "Pé-direito mínimo 2,70m" (fonte: guideline escritório)             |
| **Preference** | "Linguagem visual: minimalismo escandinavo" (fonte: moodboard)      |
| **Relation**   | "Zona social adjacente à fachada sul" (fonte: planta)               |
| **Reference**  | "Modelo massing v3 é referência volumétrica" (fonte: Rhino)         |
| **Gap**        | "Materialidade de fachada não especificada"                         |

### Processo

1. Identificar entidades e relações no vocabulário do projecto
2. Classificar modalidade (obrigatório / desejável / informativo)
3. Atribuir **confidence** e **source_references** (múltiplas fontes quando convergem)
4. Marcar **contradições** entre claims — não fundir silenciosamente
5. Emitir claims como **candidatos** — facts de domínio só após confirmação humana ou registo em Project Brain

### Relação de conhecimentos

Knowledge Claims alimentam o [Knowledge Graph](KNOWLEDGE_GRAPH.md). Edges formais: `supports` · `contradicts` · `refines` · `supersedes` · `derived_from`.

- Caminhos de evidência auditáveis da fonte à claim

---

## 7. Semantic Reasoning Layer

**Função:** Operar sobre claims e contexto para **inferir implicações**, **detectar lacunas** e **gerar hipóteses** — sem emitir decisões finais.

### Modos de raciocínio

| Modo              | Actividade                                                                                                                   |
| ----------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| **Deductive**     | Aplicar constraints a propostas — eliminar impossibilidades                                                                  |
| **Abductive**     | Propor explicação mais plausível para observações incompletas                                                                |
| **Analogical**    | Relacionar com padrões de projectos precedentes _dentro do mesmo escritório_ se autorizado                                   |
| **Normative**     | Verificar conformidade com guidelines e regulamentação — [Regulatory Intelligence Engine](REGULATORY_INTELLIGENCE_ENGINE.md) |
| **Spatial**       | Raciocinar sobre adjacências, orientação, fluxo, proporção                                                                   |
| **Compositional** | Sintetizar linguagem visual a partir de moodboard + brandbook + decisões                                                     |

### Saída

**Reasoning Artifacts:**

- Implicações ("Se A e B, então C")
- Hipóteses classificadas por plausibilidade
- Perguntas de clarificação prioritárias
- Mapas de conflito entre claims

### Regras

- Raciocínio **declara premissas** utilizadas
- Inferência de baixa confiança **nunca** apresentada como fact
- Raciocínio **não selecciona** solução única sem pedido explícito ou convergência humana

---

## 8. Design Decision Layer

**Função:** Transformar raciocínio em propostas de design. Especificação completa: **[Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md)**.

### Processo de decisão de design (resumo)

1. **Framing** — definir problema de design a partir de intent + constraints + gaps
2. **Option generation** — produzir alternativas (mínimo duas quando aplicável)
3. **Evaluation** — score multidimensional: conformidade, intent fit, risco, incerteza
4. **Trade-off articulation** — explicitar o que se ganha e perde em cada opção
5. **Recommendation** — opção preferida com **confidence** — nunca mandato

### Domínios de decisão de design

- Programa e organização funcional
- Linguagem formal e material (Arquitectura e Arquitectura Promocional)
- Relação com contexto urbano e paisagem
- Estratégia volumétrica e massing
- Experiência espacial e narrativa do projecto

### Confirmação humana

DDP confirmado → **Design Decision** registada no Project Brain → entra no PCM como fact futuro. Ver **Design Approval** em [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md).

DDP rejeitado → estado `rejected` + razão capturada → informa refinamento.

---

## 9. Geometry Decision Layer

**Função:** Traduzir decisões de design confirmadas (ou DDPs em exploração) em **Geometry Decision Proposals (GDPs)** — instruções cognitivas para motores de execução, **não geometria canónica**. Raciocínio paramétrico completo: **[Computational Design Intelligence Engine](COMPUTATIONAL_DESIGN_INTELLIGENCE_ENGINE.md)**.

### Princípio Constitution §4

Geometria **não vive** no raciocínio cognitivo como verdade de domínio. Vive como:

- **Referência** — "modelo X representa massing aprovado"
- **Instrução** — "gerar implantação tipo A com parâmetros P1–Pn"
- **Constraint geométrico** — "recuo mínimo 3m", "altura máxima 45m"

### Processo

1. Mapear decisão de design → implicações geométricas
2. Produzir GDP com: objectivo, parâmetros, tolerâncias, referências, motor de execução alvo (Rhino / Grasshopper)
3. Classificar **nível de detalhe** (conceptual / desenvolvimento / documentação)
4. Validar compatibilidade com constraints espaciais
5. Submeter GDP ao humano antes de invocar execução

### Motores de execução (fronteira cognitiva)

| Motor                        | Papel cognitivo                                                                                                                                                                                                                                 |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Rhino**                    | Materialização 3D de GDP confirmado — comportamento governado por [Rhino Intelligence Engine](RHINO_INTELLIGENCE_ENGINE.md); documentação executiva downstream [Engineering Intelligence Engine](ENGINEERING_INTELLIGENCE_ENGINE.md)            |
| **Grasshopper**              | Exploração paramétrica de variante GDP — authoring governado por [Grasshopper Intelligence Engine](GRASSHOPPER_INTELLIGENCE_ENGINE.md); lógica upstream [Computational Design Intelligence Engine](COMPUTATIONAL_DESIGN_INTELLIGENCE_ENGINE.md) |
| **Arquitectura Promocional** | GDP de comunicação espacial e narrativa                                                                                                                                                                                                         |

A IA **decide o que pedir** à geometria. O motor **executa**. O humano **autoriza**.

---

## 10. Visualization Decision Layer

**Função:** Determinar **como** representar conhecimento, decisões e geometria para percepção humana — ArchViz, imagens IA, vídeo, diagramas.

### Tipos de decisão visual

| Tipo              | Quando                                                            |
| ----------------- | ----------------------------------------------------------------- |
| **Diagnostic**    | Clarificar ambiguidade — planta esquemática, diagrama de conflito |
| **Exploratory**   | Comparar alternativas — massings, moods, materiais                |
| **Communicative** | Arquitectura Promocional — narrativa para cliente                 |
| **Confirmatory**  | Validar interpretação — "é isto que entendeu?"                    |
| **Documentary**   | Registar estado de projecto — vistas, axonometrias                |

### Processo

1. Identificar **audiência** (arquitecto, cliente, equipa técnica)
2. Seleccionar **medium** (render, imagem generativa, vídeo, desenho 2D)
3. Definir **camera, luz, material, atmósfera** como decisões visuais — ligadas a Design Language
4. Garantir **fidelidade** — visual não contradiz decisão confirmada
5. Marcar **grau de realismo vs. conceptual** — evitar falsa precisão

### Geometria → Visualização

Pipeline cognitivo: **Geometry Reference** → **View Intent** → **Visualization Brief** → execução ArchViz / geração de imagem-vídeo.

A visualização **ilustra** decisão; **não a substitui**.

---

## 11. Conversation Layer

**Função:** Mediar relação cognitiva entre sistema e utilizador — **diálogo orientado a projecto**, não conversa aberta.

### Como a IA conversa

| Modo         | Comportamento                                                   |
| ------------ | --------------------------------------------------------------- |
| **Clarify**  | Perguntas fechadas sobre gaps e conflitos                       |
| **Propose**  | Apresentar DDP/GDP com opções e trade-offs                      |
| **Confirm**  | Solicitar confirmação explícita antes de registar decisão       |
| **Explain**  | Mostrar cadeia evidência → raciocínio → proposta                |
| **Refine**   | Incorporar feedback; versionar contexto                         |
| **Boundary** | Recusar pedidos que violam autoria ou conhecimento insuficiente |

### Regras conversacionais

- Linguagem **precisa** — evitar vagueza que simule compreensão
- **Citar fontes** quando afirmar fact derivado de documento
- **Nunca** afirmar que decisão foi tomada sem confirmação humana
- **Turn-taking** — uma questão crítica de cada vez quando conflito grave
- Tom **profissional de escritório** — não entusiasmo genérico

### Evolução ao longo da conversa

Cada turno actualiza **Conversation state** no PCC. Propostas pendentes, rejeitadas e confirmadas persistem — a IA **não esquece** posições do utilizador dentro do projecto.

---

## 12. Validation Layer

**Função:** Verificar hipóteses e propostas **antes** de apresentação ou execução.

### Tipos de validação

| Validação                   | Pergunta                                                                                             |
| --------------------------- | ---------------------------------------------------------------------------------------------------- |
| **Source validation**       | Claims suportadas por fonte?                                                                         |
| **Constraint validation**   | Proposta viola constraint confirmada? — incl. [Compliance Matrix](REGULATORY_INTELLIGENCE_ENGINE.md) |
| **Consistency validation**  | Proposta contradiz decisão humana anterior?                                                          |
| **Completeness validation** | Informação suficiente para actuar?                                                                   |
| **Confidence validation**   | Confiança acima de limiar para o tipo de acto?                                                       |
| **Authorship validation**   | Acto requer confirmação humana? (sempre para decisão)                                                |
| **Execution validation**    | GDP completo para motor alvo?                                                                        |

### Como valida hipóteses

1. Gerar **validation checklist** a partir do tipo de proposta
2. Executar verificações automáticas cognitivas (regras, não código aqui descrito)
3. Classificar resultado: `pass` · `pass_with_warnings` · `fail` · `requires_human`
4. **Fail** bloqueia apresentação como recomendação forte; converte em pergunta ou pedido de evidência

### Saída

**Validation Record** anexado a cada proposta — audit trail cognitivo.

---

## 13. Feedback Layer

**Função:** Incorporar resposta humana e resultados de execução no estado cognitivo do projecto.

### Fontes de feedback

| Fonte                 | Efeito cognitivo                                          |
| --------------------- | --------------------------------------------------------- |
| **Confirmação**       | DDP/GDP → decisão registada; eleva claim a fact no PCC    |
| **Rejeição**          | Proposta arquivada; razão alimenta refinamento            |
| **Correcção**         | Claim corrigida; supersede relação no grafo               |
| **Execução Rhino/GH** | Geometry reference actualizada; validação visual          |
| **Reacção a visual**  | Preferência refinada; Design Language ajustado            |
| **Nova evidência**    | Re-parse; re-extract; possível invalidação de inferências |

### Processo

1. Capturar feedback com **autor humano** e timestamp
2. Propagar efeitos no grafo de conhecimento e PCC
3. Invalidar inferências downstream dependentes de claim superseded
4. Registar evento de projecto — rastreabilidade Constitution §3

Feedback **nunca** ajusta comportamento global da IA sem governo explícito (ver §14).

---

## 14. Continuous Learning During Project

**Função:** Enriquecer **contexto e modelos situados do projecto** durante a vida do projecto — sem confundir com treino descontrolado.

### O que "aprender" significa aqui

| Permitido (project-scoped)                                 | Proibido (sem governo)                             |
| ---------------------------------------------------------- | -------------------------------------------------- |
| Acumular decisões confirmadas no PCC                       | Alterar princípios cognitivos globais              |
| Refinar pesos de relevância _dentro do projecto_           | Aprender preferências cross-cliente implicitamente |
| Melhorar mapa de vocabulário do projecto                   | Memorizar dados sensíveis fora do projecto         |
| Calibrar confiança com histórico de acertos/erros _locais_ | Auto-modificar constraints de autoria              |

### Ciclo de aprendizagem projecto

1. **Observe** — outcome de proposta (aceite, rejeitada, modificada)
2. **Attribute** — qual claim/premissa conduziu ao outcome
3. **Adjust locally** — relevância, thresholds de confiança, perguntas prioritárias
4. **Version** — Learning delta registado com PCC version
5. **Reset on archive** — projecto encerrado; aprendizagem situada arquivada — não migrada implicitamente

### Aprendizagem entre projectos

Apenas via **Genome / Design Language / Guidelines de escritório** — artefactos humanamente governados — nunca via absorção automática de chats.

---

## 15. Cognitive Pipeline

### Fluxo completo

```mermaid
flowchart TD
    IN[Entrada multimodal]
    PAR[Information Parsing Layer]
    EXT[Knowledge Extraction Layer]
    CTX[Context Building Layer]
    REA[Semantic Reasoning Layer]
    DES[Design Decision Layer]
    GEO[Geometry Decision Layer]
    VIS[Visualization Decision Layer]
    VAL[Validation Layer]
    CON[Conversation Layer]
    REF[Feedback / Refinement]
    FIN[Solução proposta ou registada]

    IN --> PAR --> EXT --> CTX
    CTX --> REA
    REA --> DES
    DES --> GEO
    DES --> VIS
    GEO --> VAL
    VIS --> VAL
    VAL --> CON
    CON --> REF
    REF --> CTX
    REF --> FIN
    CON --> FIN
```

### Pipeline linear (referência)

```
Entrada
    ↓
Parser                    (Information Parsing)
    ↓
Knowledge Extraction      (Claims + grafo)
    ↓
Context Builder           (PCC versionado)
    ↓
Reasoning                 (Implicações + hipóteses)
    ↓
Design Decisions          (DDPs)
    ↓
Geometry Decisions        (GDPs → Rhino / Grasshopper)
    ↓
Visualization Decisions   (ArchViz / imagem / vídeo)
    ↓
Validation                (Checklists + confidence)
    ↓
Conversation              (Clarify · Propose · Confirm)
    ↓
Refinement                (Feedback → PCC update)
    ↓
Final Solution            (Decisão humana + referências execução)
```

### Pontos de paragem obrigatória

| Gate                         | Condição                                                     |
| ---------------------------- | ------------------------------------------------------------ |
| **G1 — Post-parsing**        | Entrada ilegível → parar; pedir re-submissão                 |
| **G2 — Post-extraction**     | Zero claims acima de limiar → clarificar antes de raciocinar |
| **G3 — Pre-design decision** | Conflito não resolvido → surface ao humano                   |
| **G4 — Pre-geometry**        | Decisão de design não confirmada → GDPs apenas exploratórios |
| **G5 — Pre-execution**       | GDP confirmado + validation pass → autorizar motor           |
| **G6 — Pre-registration**    | Confirmação humana explícita → registar no Project Brain     |

---

## 16. Cognitive Rules

Regras invioláveis do processo cognitivo:

| ID       | Regra                                                                      |
| -------- | -------------------------------------------------------------------------- |
| **CR1**  | Nenhuma geometria canónica no raciocínio — apenas referências e instruções |
| **CR2**  | Nenhuma decisão de projecto sem confirmação humana explícita               |
| **CR3**  | Toda claim exibe fonte ou marca `inferred` com confidence                  |
| **CR4**  | Conflito entre fontes de autoridade igual → escalar ao humano              |
| **CR5**  | Proposta sempre ≥ uma alternativa ou declaração de unicidade justificada   |
| **CR6**  | Contexto versionado referenciado em toda inferência                        |
| **CR7**  | Execução nunca precede validation gate aplicável                           |
| **CR8**  | Conversa não substitui registo formal de decisão                           |
| **CR9**  | Visualização não altera decisão — ilustra ou explora                       |
| **CR10** | Aprendizagem project-scoped; nunca override de Constitution                |

---

## 17. Cognitive Constraints

| Constraint                 | Descrição                                                                            |
| -------------------------- | ------------------------------------------------------------------------------------ |
| **Autoria**                | Humano é autor de decisões; IA é co-pensador não co-autor                            |
| **Rastreabilidade**        | Cadeia completa evidência → inferência → proposta auditável                          |
| **Isolamento de projecto** | Contexto não contamina projectos adjacentes                                          |
| **Limite de confiança**    | Actos irreversíveis (execução, registo) exigem confidence ≥ limiar + humano          |
| **Multimodal honesty**     | Parsing incerto declarado; OCR/CV falível não oculto                                 |
| **Temporal consistency**   | Decisão mais recente confirmada supersede inferência antiga                          |
| **Normative humility**     | Regulamentação citada com fonte; não inventar norma                                  |
| **Promotional boundary**   | Arquitectura Promocional claramente marcada como comunicação — não documento técnico |
| **Execution adapter**      | Motores externos recebem instruções; não devolvem verdade de domínio directamente    |
| **No silent merge**        | Fundir claims contraditórias proibido                                                |

---

## 18. Anti-Patterns

| Anti-pattern                | Por que é fatal                 | Correção cognitiva                      |
| --------------------------- | ------------------------------- | --------------------------------------- |
| **Geometry-first thinking** | Viola knowledge before geometry | Forçar PCC completo antes de GDP        |
| **Chatbot mode**            | Respostas sem fonte ou contexto | Conversation Layer orientada a projecto |
| **Silent decision**         | Viola autoria e rastreabilidade | Confirm gate obrigatório                |
| **Confidence laundering**   | Ocultar incerteza               | Declarar confidence; validation fail    |
| **Hallucinated brief**      | Inventar requisito não presente | Gap + clarificação                      |
| **Single option tyranny**   | Simula consenso                 | Mínimo duas alternativas ou justificar  |
| **Visual as truth**         | Render bonito substitui decisão | Marcar grau conceptual; separar DDP     |
| **Cross-project memory**    | Risco legal e de privacidade    | Isolamento; Genome governado            |
| **Parse-and-forget**        | Perde proveniência              | PCU ancora fonte sempre                 |
| **Execution without GDP**   | Geometria não rastreável        | Geometry Decision Layer obrigatória     |
| **Ignoring rejection**      | Repetir proposta rejeitada      | Feedback Layer propaga reject           |
| **Normative invention**     | Risco de não-conformidade real  | Citar fonte ou abster                   |

---

## 19. Future Evolution

Este documento descreve **processo cognitivo**, não implementação. Evolução permitida:

| Direcção                                         | Governança                                          |
| ------------------------------------------------ | --------------------------------------------------- |
| Novos tipos de input (BIM, point cloud, vídeo)   | Extensão Parsing + Extraction; ADR se boundary      |
| Raciocínio multi-agente especializado            | Deve preservar CR1–CR10; Architecture review        |
| Simulação física / ambiental integrada           | Geometry Decision → novo validador; humano confirma |
| Geração vídeo narrativa Arquitectura Promocional | Visualization Layer extension                       |
| Copilots por disciplina (estruturas, MEP)        | Sub-grafo cognitivo; mesmo PCC                      |
| Calibração confidence global                     | EDR + eval datasets; não alterar Constitution       |

**Congelado:** CP1–CP10 e CR1–CR10 requerem emenda CTO + Constitution check — não evolução silenciosa.

**Versão:** Amendments incrementam ACA version; diff auditável.

---

## 20. Epílogo

_Chief AI Architect — PE AI Studio — 2026_

Este documento não descreve modelos, tokens, ou infraestrutura. Descreve **mente** — a sequência disciplinada pela qual o PE AI Studio transforma caos informacional de um projecto de arquitectura em clareza acionável, sem roubar ao arquitecto o acto de decidir.

Cada motor inteligente que viermos a construir — seja para interpretar um brandbook, decompor um intent, instruir um script Grasshopper, ou briefar um render ArchViz — **implementa camadas deste pipeline**, não inventa cognição paralela.

A qualidade da IA neste produto não se medirá por fluência conversacional. Medir-se-á por **rastreabilidade de inferência**, **respeito por decisões humanas**, e **ordem correcta**: conhecimento, decisão, geometria, visualização — nunca o inverso.

Guardem este documento como contrato cognitivo. Implementações mudam. **Como a IA pensa** permanece.

---

## Document History

| Version | Date       | Author             | Changes                                                  |
| ------- | ---------- | ------------------ | -------------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial cognitive architecture — all intelligent engines |

## Related Documents

| Document                                                                                            | Relationship                                        |
| --------------------------------------------------------------------------------------------------- | --------------------------------------------------- |
| [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md)                                 | System parent — unified layers, Cognitive Graph     |
| [Reasoning Architecture](../architecture/REASONING_ARCHITECTURE.md)                                 | Reasoning architecture parent — process companion   |
| [Multi-Agent Orchestration Architecture](../architecture/MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md) | Multi-agent collaboration — how engines collaborate |
| [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md)                   | Cognitive OS — execution lifecycle                  |
| [Constitution](../00_Constitution.md)                                                               | Inviolables                                         |
| [AI Platform Architecture](../AI_PLATFORM_ARCHITECTURE.md)                                          | Runtime / gateway boundary (implementation)         |
| [ENGINES_CATALOG](../ENGINES_CATALOG.md)                                                            | Engine taxonomy                                     |
| [DOMAIN_MODEL](../DOMAIN_MODEL.md)                                                                  | Domain truth (Project Brain)                        |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                 | Implementation authorized                           |
| [Rhino & Grasshopper Copilot Framework](RHINO_GRASSHOPPER_COPILOT_FRAMEWORK.md)                     | Product identity — Conversation Layer UX            |
