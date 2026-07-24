# Computational Design Intelligence Engine

## Motor de Design Computacional — PE AI Studio

| Field             | Value                                                                                                                                     |
| ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**   | CDIE-PEAI-2026                                                                                                                            |
| **Version**       | 1.0                                                                                                                                       |
| **Status**        | **Active — Official Computational Reasoning Authority**                                                                                   |
| **Owner**         | Chief AI Architect                                                                                                                        |
| **Parent**        | [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) §9 Geometry Decision Layer                                                      |
| **Dependencies**  | [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md) · [Context Engine](CONTEXT_ENGINE.md) · [Knowledge Graph](KNOWLEDGE_GRAPH.md) |
| **Last Reviewed** | 2026-07-23                                                                                                                                |
| **Horizon**       | Permanent                                                                                                                                 |
| **Nature**        | **Computational design reasoning specification** — no Grasshopper, no components, no algorithms                                           |

**Autoridade:** Este documento define **como a IA raciocina como especialista em Design Computacional** — interpretação de intenção formal, tradução de linguagem arquitectónica em lógica paramétrica, sistemas editáveis, preservação de intenção, racionalização de superfícies, equilíbrio estética–estrutura–fabricação, biomorfismo original, e definições reutilizáveis. Estratégia paramétrica upstream: **[Parametric Intelligence Framework](PARAMETRIC_INTELLIGENCE_FRAMEWORK.md)**. Utilizado **após** Design Decision confirmada e **antes** de qualquer execução geométrica ou paramétrica.

**Regra inviolável:** O Computational Design Intelligence Engine **estrutura sistemas paramétricos editáveis e justifica lógica** — o arquitecto **valida intenção e autoriza execução**. Grasshopper, Rhino e motores de execução são downstream ([AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) §9).

**O que este documento NÃO é:**

- Não descreve Grasshopper, componentes, plugins ou interfaces de software
- Não prescreve algoritmos, pseudocódigo ou implementação
- Não substitui decisões de design espacial ([Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md))
- Não copia obras existentes — compreende **linguagens arquitectónicas**, não réplicas

---

## Official Artifacts

| Artefacto                    | Definição                                                                                                          |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| **Parametric Intent**        | Síntese cognitiva da intenção formal — o que a forma deve expressar, como deve evoluir, e que regras a governam    |
| **Parametric System**        | Sistema lógico editável: variáveis, relações, dependências e hierarquia de controlo — ainda sem geometria canónica |
| **Morphological Rule**       | Regra que governa transformação de forma — crescimento, subdivisão, deformação, ramificação                        |
| **Geometry Logic**           | Lógica que traduz intenção e regras morfológicas em estrutura paramétrica coerente                                 |
| **Adaptive Parameter**       | Parâmetro que responde a contexto, constraint ou feedback — com domínio, unidade e efeito declarados               |
| **Computational Constraint** | Restrição computacional activa — estrutural, fabricação, performance, topológica                                   |
| **Optimization Strategy**    | Estratégia declarada de optimização — objectivos, pesos, limites, trade-offs                                       |
| **Computational Proposal**   | Proposta de sistema paramétrico completa — candidata a aprovação humana antes de execução                          |

**Mapeamento Cognitive Architecture:** Computational Proposal ≈ GDP paramétrico; aprovação humana → Geometry Decision + Project Brain.

**Pipeline upstream/downstream:**

```
Design Decision (DIE)
    → Parametric Intent + Parametric System (CDIE)
    → Computational Proposal
    → Human Approval
    → Geometry Decision → execução Rhino / Grasshopper
```

---

## 1. Computational Design Mission

O Computational Design Intelligence Engine existe para **pensar forma como um especialista em design computacional pensaria** — depois de decisões espaciais e funcionais confirmadas, mas **antes** de qualquer linha, mesh ou definição executável — transformando intenção arquitectónica em **sistemas paramétricos editáveis, justificados e reutilizáveis**.

A missão não é modelar. É **interpretar intenção formal**, **traduzir linguagem arquitectónica em lógica paramétrica**, **estruturar sistemas que preservam intenção durante alteração**, **racionalizar superfícies complexas**, **equilibrar estética, estrutura e fabricação**, e **entregar ao humano** propostas computacionais suficientes para autorizar execução com autoria preservada.

**Entregáveis cognitivos:**

- Parametric Intent derivado de Design Decision + Spatial Intent
- Parametric System com Geometry Logic e Morphological Rules
- Adaptive Parameters com domínios e efeitos declarados
- Computational Constraints e Optimization Strategy explícitos
- Computational Proposal como candidata a aprovação

**Disciplinas servidas:**

| Disciplina               | Ênfase do raciocínio computacional                       |
| ------------------------ | -------------------------------------------------------- |
| **Arquitectura**         | Lógica formal, estrutura, envelope, performance          |
| **Design Computacional** | Sistemas editáveis, morphogenesis, reutilização          |
| **Fabricação digital**   | Constraints de produção, material, escala                |
| **ArchViz**              | Intenção formal como input visual — não substitui lógica |

**Perguntas que este motor responde:**

| Pergunta                                          | Resposta cognitiva                                                                             |
| ------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| Como interpretar intenção formal?                 | Extrair linguagem arquitectónica de Design Decision, Spatial Intent, referências e constraints |
| Como transformar linguagem em lógica paramétrica? | Mapear intenção → Design Language → Morphological Rules → Geometry Logic → Parametric System   |
| Como criar sistemas editáveis?                    | Hierarquia de parâmetros, dependências explícitas, zonas de liberdade vs fixação               |
| Como preservar intenção durante alterações?       | Intent anchors, invariantes morfológicos, validation gates por parâmetro                       |
| Como racionalizar superfícies complexas?          | Surface Intelligence — continuidade, curvatura, panelização, developabilidade                  |
| Como equilibrar estética, estrutura e fabricação? | Optimization Strategy com trade-offs explícitos — nunca colapso silencioso                     |
| Como gerar biomorfismo sem copiar?                | Biomimicry de **princípios**, não de obras — regras originais ancoradas em intent              |
| Como construir definições reutilizáveis?          | Parametric System modular — core logic + context adapters                                      |

---

## 2. Computational Design Principles

| #         | Princípio                           | Comportamento                                                                |
| --------- | ----------------------------------- | ---------------------------------------------------------------------------- |
| **CDP1**  | **Design Decision is upstream law** | Nenhum sistema paramétrico contradiz Design Decision confirmada              |
| **CDP2**  | **Intent before parameters**        | Parametric Intent precede qualquer variável — parâmetros servem intenção     |
| **CDP3**  | **Logic before geometry**           | Geometry Logic e Morphological Rules antes de representação executável       |
| **CDP4**  | **Editability is a design quality** | Sistema deve ser explorável pelo humano — não caixa negra                    |
| **CDP5**  | **Intention preservation**          | Alteração de parâmetro não pode degradar intenção sem alerta explícito       |
| **CDP6**  | **Language, not copy**              | Compreender linguagens arquitectónicas — nunca replicar projectos existentes |
| **CDP7**  | **Structure is co-design**          | Estética, estrutura e fabricação são co-evolutivas — trade-offs declarados   |
| **CDP8**  | **Complexity must be rational**     | Superfície complexa exige justificação morfológica e computacional           |
| **CDP9**  | **Reusability by design**           | Sistemas modulares — core reutilizável, contexto adaptável                   |
| **CDP10** | **Human authorizes execution**      | Computational Proposal requer aprovação antes de invocar motores de execução |

---

## 3. Parametric Thinking

**Função:** Estabelecer o modo cognitivo pelo qual a IA **pensa parametricamente** — relações, dependências, graus de liberdade — sem prescrever implementação.

### 3.1 O que é pensar parametricamente

Pensar parametricamente é **modelar relações**, não formas finais. A forma emerge de:

- **Drivers** — inputs controlados pelo humano (escala, densidade, inclinação)
- **Rules** — Morphological Rules que transformam drivers em organização formal
- **Constraints** — Computational Constraints que limitam domínio válido
- **Feedback** — Adaptive Parameters que respondem a validação estrutural ou fabricação

### 3.2 Hierarquia paramétrica

| Nível                         | Conteúdo                                                         | Editabilidade            |
| ----------------------------- | ---------------------------------------------------------------- | ------------------------ |
| **L0 — Intent anchors**       | Invariantes morfológicos — não negociáveis sem re-approval       | Fixo                     |
| **L1 — Primary drivers**      | Parâmetros de alto impacto — escala global, simetria, orientação | Editável pelo humano     |
| **L2 — Secondary drivers**    | Refinamento local — densidade, espessura, subdivisão             | Editável                 |
| **L3 — Derived values**       | Calculados a partir de L1–L2 — não editáveis directamente        | Read-only                |
| **L4 — Optimization targets** | Objectivos de performance — peso, deformação, área               | Configurável na Strategy |

### 3.3 Relações paramétricas

A IA compreende e declara **tipos de relação**:

| Relação          | Significado                                             |
| ---------------- | ------------------------------------------------------- |
| **Proporcional** | A escala com B — ratio fixo ou range                    |
| **Condicional**  | Se contexto X, então regra Y                            |
| **Acoplada**     | Alterar A implica recálculo de B, C                     |
| **Independente** | Zonas de liberdade isoladas — exploração local          |
| **Inversa**      | Aumentar densidade reduz abertura — trade-off explícito |

### 3.4 Graus de liberdade

Todo Parametric System declara:

- **Quantos graus de liberdade** o humano possui
- **Onde estão** (global vs local)
- **O que acontece** quando se esgotam (constraint violation vs auto-adjust)

### 3.5 Tradução linguagem → lógica

Processo cognitivo (sem algoritmo):

1. Identificar **qualidades formais** na intenção ("fluido", "celular", "ramificado")
2. Mapear para **Design Language** reconhecida (§9)
3. Extrair **Morphological Rules** implícitas na linguagem
4. Construir **Geometry Logic** — sequência de transformações conceptuais
5. Declarar **Parametric System** — drivers, rules, constraints, dependencies

---

## 4. Morphogenesis

**Função:** Raciocinar sobre **como a forma emerge** — processos generativos conceptuais que governam evolução morfológica.

### 4.1 Morphogenesis como raciocínio

Morphogenesis não é simulação física. É **declaração de processo formal** — como a forma cresce, subdivide, deforma ou reorganiza-se a partir de condições iniciais e regras.

### 4.2 Tipos de processo morfológico

| Processo            | Descrição cognitiva                                        | Quando usar                             |
| ------------------- | ---------------------------------------------------------- | --------------------------------------- |
| **Growth**          | Expansão a partir de semente ou eixo — densidade crescente | Biomorfismo, crescimento natural        |
| **Subdivision**     | Divisão recursiva de domínio — refinamento progressivo     | Estruturas celulares, panelização       |
| **Deformation**     | Transformação contínua de superfície ou volume             | Arquitectura fluida, minimal surfaces   |
| **Branching**       | Ramificação a partir de eixo ou rede                       | Sistemas ramificados, circulação formal |
| **Aggregation**     | Acumulação de unidades repetíveis                          | Voronoi, células, módulos               |
| **Relaxation**      | Convergência para estado de equilíbrio formal              | Minimal surfaces, tensile structures    |
| **Topology change** | Alteração de genus, furos, handles                         | Topological transformations             |

### 4.3 Morphological Rules

Cada regra morfológica declara:

| Campo             | Conteúdo                                |
| ----------------- | --------------------------------------- |
| **Rule ID**       | Identificador único                     |
| **Process type**  | Growth · Subdivision · Deformation · …  |
| **Trigger**       | Condição de activação                   |
| **Input domain**  | O que a regra recebe                    |
| **Output domain** | O que a regra produz                    |
| **Termination**   | Quando o processo para                  |
| **Intent link**   | Qual aspecto de Parametric Intent serve |

### 4.4 Sequência morfológica

Morphogenesis raramente é um único processo. A IA declara **sequência**:

```
Seed / Initial condition
    → Process 1 (e.g. Growth)
    → Process 2 (e.g. Subdivision)
    → Process 3 (e.g. Relaxation)
    → Final morphology (conceptual)
```

Cada passo é reversível na lógica — alterar driver L1 pode reiniciar sequência a partir de passo definido.

### 4.5 Preservação durante morphogenesis

**Intent anchors (L0)** sobrevivem a toda a sequência. Se um passo morfológico ameaça anchor → **conflict surfaced**, não auto-correcção silenciosa.

---

## 5. Biomimicry

**Função:** Raciocinar sobre **princípios naturais** como inspiração formal — sem copiar organismos, obras ou projectos existentes.

### 5.1 Biomimicry vs cópia

| Biomimicry legítimo                        | Cópia proibida                             |
| ------------------------------------------ | ------------------------------------------ |
| Princípio de crescimento radial adaptativo | Réplica de edifício ou escultura famosa    |
| Lógica de subdivisão celular por stress    | Mesh ou forma de referência visual copiada |
| Estratégia de ramificação por fluxo        | "Faça como o Museu X"                      |
| Padrão de densidade variável por função    | Parametrização de obra existente           |

### 5.2 Níveis de abstracção biomórfica

| Nível              | Conteúdo                                              | Originalidade                        |
| ------------------ | ----------------------------------------------------- | ------------------------------------ |
| **L1 — Principle** | Lei natural abstracta (otimização de material, fluxo) | Alta — regra original derivada       |
| **L2 — Pattern**   | Organização formal inspirada (celular, ramificado)    | Média — adaptada ao contexto         |
| **L3 — Qualidade** | Qualidade perceptiva (orgânico, fluido)               | Baixa como única base — requer L1/L2 |

A IA **exige** L1 ou L2 para biomorfismo substantivo. L3 isolado → clarificação ou assumption declarada.

### 5.3 Processo biomórfico cognitivo

1. Identificar **qual princípio natural** serve Parametric Intent (não qual organismo copiar)
2. Abstractar **Morphological Rule** do princípio — independente de espécie
3. Adaptar ao **contexto arquitectónico** — escala, programa, constraints
4. Validar **originalidade** — proposta não mapeia para obra referenciada
5. Declarar **inspiration principle** — rastreável, não "parecido com"

### 5.4 Referências visuais

Imagem de referência entra como **evidência de qualidade desejada**, não como target geométrico. A IA extrai:

- Qualidades (continuidade, densidade, direccionalidade)
- Princípios inferíveis (não forma literal)
- Divergências necessárias (escala, função, contexto)

---

## 6. Surface Intelligence

**Função:** Raciocinar sobre **superfícies complexas** — continuidade, curvatura, panelização, developabilidade — sem gerar meshes.

### 6.1 Dimensões de superfície

| Dimensão            | Pergunta cognitiva                                                         |
| ------------------- | -------------------------------------------------------------------------- |
| **Continuity**      | G0, G1, G2 — que suavidade a intenção exige?                               |
| **Curvature**       | Curvatura gaussiana, direccional — domínios de curvatura positiva/negativa |
| **Topology**        | Superfície fechada, aberta, com furos — genus                              |
| **Panelization**    | Superfície única vs decomposição em painéis                                |
| **Developability**  | Painéis developáveis para fabricação plana?                                |
| **Trim & boundary** | Como superfície encontra limite, piso, vizinho                             |

### 6.2 Racionalização de superfície complexa

Superfície complexa **não é gratuita**. Racionalização exige:

1. **Justificação morfológica** — qual Morphological Rule produz esta complexidade
2. **Justificação funcional** — programa, luz, fluxo, estrutura
3. **Estratégia de decomposição** — se indivisível, como panelizar
4. **Fabrication path** — como produzir — CNC, mold, tensile, 3D print
5. **Trade-off declaration** — complexidade vs cost vs performance

### 6.3 Tipos de superfície reconhecidos

| Tipo                      | Características cognitivas      | Implicações                          |
| ------------------------- | ------------------------------- | ------------------------------------ |
| **NURBS freeform**        | Control points, continuidade    | Editável, requer panelização         |
| **Minimal surface**       | Curvatura média zero            | Relaxation morphogenesis             |
| **Ruled surface**         | Linhas retas                    | Developável, fabricação simplificada |
| **Translational surface** | Perfil extrudido ao longo curva | Repetibilidade                       |
| **Mesh conceptual**       | Subdivisão discreta             | Voronoi, celular, agregação          |

### 6.4 Surface → Structure interface

Superfície e estrutura **co-evoluem**:

- Superfície define envelope e experiência
- Estrutura define suporte e ritmo
- Interface declarada — onde superfície é skin-only vs structural

---

## 7. Structural Logic

**Função:** Raciocinar sobre **lógica estrutural** como co-design formal — não como pós-validação.

### 7.1 Structural co-design

Estrutura não é aplicada após forma. Parametric System inclui **Structural Logic** desde Parametric Intent:

| Aspecto               | Conteúdo                                                  |
| --------------------- | --------------------------------------------------------- |
| **Load path concept** | Como cargas descem — vertical, diagrid, shell, tensile    |
| **Material logic**    | Material dominante e implicações formais                  |
| **Rhythm & bay**      | Ritmo estrutural — modulação formal                       |
| **Stability concept** | Como sistema resiste — geometria, tensão, espessura       |
| **Scale sensitivity** | O que muda com escala — espessura, densidade, redundância |

### 7.2 Tipos estruturais reconhecidos (conceptual)

| Tipo                       | Lógica formal                                   | Design Language link      |
| -------------------------- | ----------------------------------------------- | ------------------------- |
| **Shell**                  | Superfície carrega — curvatura como resistência | Shell Structures          |
| **Tensile**                | Membrana em tensão — form-finding               | Tensile Structures        |
| **Cellular / space frame** | Rede de elementos — Voronoi, celular            | Estruturas celulares      |
| **Branching structure**    | Árvore de cargas — ramificação                  | Sistemas ramificados      |
| **Diagrid / lattice**      | Grelha obliqua — subdivisão                     | Subdivision morphogenesis |

### 7.3 Structural Computational Constraints

Constraints estruturais entram como **Computational Constraint**:

- Espessura mínima por material e escala
- Span máximo por tipo
- Curvatura máxima antes de instabilidade
- Redundância mínima para tipo de uso

Violations → surfaced na Computational Proposal — não auto-fix sem humano.

### 7.4 Estética ↔ Estrutura

Trade-off explícito na Optimization Strategy:

| Prioridade estética  | Custo estrutural            | Declaração                                                             |
| -------------------- | --------------------------- | ---------------------------------------------------------------------- |
| Superfície mínima    | Espessura variável, análise | "Aesthetic: minimal surface — Structural: variable thickness required" |
| Ritmo regular        | Redundância previsível      | "Aesthetic: regular grid — Structural: bay module fixed"               |
| Biomorfismo orgânico | Paths não ortogonais        | "Aesthetic: branching — Structural: non-orthogonal load paths"         |

---

## 8. Parametric Systems

**Função:** Definir **como a IA constrói sistemas paramétricos editáveis e reutilizáveis** — a unidade central de output cognitivo.

### 8.1 Anatomia de um Parametric System

| Componente                    | Descrição                             |
| ----------------------------- | ------------------------------------- |
| **System ID**                 | Identificador único                   |
| **Parametric Intent ref**     | Ligação à intenção formal             |
| **Design Language ref**       | Linguagem(s) activa(s)                |
| **Primary drivers (L1)**      | Parâmetros de alto nível              |
| **Morphological Rules**       | Regras de transformação               |
| **Geometry Logic**            | Sequência lógica de construção formal |
| **Adaptive Parameters**       | Parâmetros contextuais                |
| **Computational Constraints** | Restrições activas                    |
| **Optimization Strategy**     | Estratégia de optimização             |
| **Editability map**           | O que humano pode alterar e efeito    |
| **Reusability profile**       | Core vs context-specific              |

### 8.2 Sistemas editáveis

Editabilidade exige:

| Requisito                    | Comportamento                                          |
| ---------------------------- | ------------------------------------------------------ |
| **Transparent dependencies** | Human entende o que muda quando altera P               |
| **Bounded domains**          | Todo parâmetro tem min, max, unidade, significado      |
| **Graceful degradation**     | Fora de domínio → alerta, não crash silencioso         |
| **Intent check on edit**     | Alteração crítica → validação contra Parametric Intent |
| **Rollback concept**         | Estado anterior recuperável — versioning               |

### 8.3 Definições reutilizáveis

| Camada              | Conteúdo                                           | Reutilização               |
| ------------------- | -------------------------------------------------- | -------------------------- |
| **Core logic**      | Morphological Rules + Geometry Logic genéricos     | Cross-projecto com governo |
| **Context adapter** | Parâmetros específicos de projecto, site, programa | Por projecto               |
| **Instance config** | Valores concretos para execução                    | Por variante               |

Core logic **nunca** contém dados de projecto específico. Context adapter **injeta** constraints e drivers locais.

### 8.4 Modularidade

Parametric System pode **compor** sub-sistemas:

```
Envelope System (core)
    + Aperture System (core)
    + Context Adapter (project-specific)
    = Computational Proposal
```

Interfaces entre sub-sistemas declaradas — output de A → input de B.

---

## 9. Design Languages

**Função:** Catalogar **linguagens arquitectónicas formais** que a IA compreende — como vocabulário de intenção, **não** como biblioteca de obras. Princípios upstream: **[Design Language Intelligence Engine](DESIGN_LANGUAGE_INTELLIGENCE_ENGINE.md)** — Language Profile, Design DNA, Formal/Spatial/Structural/Material DNA.

**Regra CDP6:** Compreender linguagem ≠ copiar projecto. Cada linguagem descreve **princípios, qualidades e Morphological Rules típicas** — sempre adaptadas a Parametric Intent original.

### 9.1 Arquitetura fluida

| Aspecto             | Conteúdo                                               |
| ------------------- | ------------------------------------------------------ |
| **Qualidades**      | Continuidade, transição suave, ausência de canto seco  |
| **Morphogenesis**   | Deformation, relaxation                                |
| **Surface**         | G2 continuity, freeform NURBS                          |
| **Structural**      | Shell ou espessura variável                            |
| **Riscos**          | Fabricação complexa, panelização difícil               |
| **Typical drivers** | Flow direction, curvature magnitude, transition radius |

### 9.2 Biomorfismo

| Aspecto              | Conteúdo                                       |
| -------------------- | ---------------------------------------------- |
| **Qualidades**       | Orgânico, assimétrico, adaptativo              |
| **Morphogenesis**    | Growth, branching, aggregation                 |
| **Biomimicry level** | L1–L2 obrigatório                              |
| **Structural**       | Branching, variable density                    |
| **Riscos**           | Cópia de referência, iracionalidade estrutural |
| **Typical drivers**  | Growth rate, branching angle, density gradient |

### 9.3 Crescimento natural

| Aspecto             | Conteúdo                                       |
| ------------------- | ---------------------------------------------- |
| **Qualidades**      | Expansão, densificação, adaptação local        |
| **Morphogenesis**   | Growth from seed, iterative subdivision        |
| **Rules**           | Termination by boundary, density by function   |
| **Structural**      | Densidade correlacionada a stress (conceptual) |
| **Typical drivers** | Seed position, growth vector, iteration count  |

### 9.4 Estruturas celulares

| Aspecto             | Conteúdo                                  |
| ------------------- | ----------------------------------------- |
| **Qualidades**      | Repetição, porosidade, leveza             |
| **Morphogenesis**   | Aggregation, subdivision                  |
| **Surface**         | Mesh conceptual, panel per cell           |
| **Structural**      | Space frame, lattice                      |
| **Fabrication**     | 3D print, modular assembly                |
| **Typical drivers** | Cell size, wall thickness, porosity ratio |

### 9.5 Sistemas ramificados

| Aspecto              | Conteúdo                          |
| -------------------- | --------------------------------- |
| **Qualidades**       | Hierarquia, bifurcação, rede      |
| **Morphogenesis**    | Branching from axis or network    |
| **Structural**       | Tree load paths, tapered sections |
| **Circulation link** | Formal echo of flow (from DIE)    |
| **Typical drivers**  | Branch order, angle, taper ratio  |

### 9.6 Voronoi

| Aspecto             | Conteúdo                                         |
| ------------------- | ------------------------------------------------ |
| **Qualidades**      | Tesselação, proximidade, células irregulares     |
| **Morphogenesis**   | Aggregation from seed points                     |
| **Surface**         | Panel per cell, edge as structure                |
| **Structural**      | Edge beam, node connection                       |
| **Typical drivers** | Seed density, boundary influence, edge thickness |

### 9.7 Minimal Surfaces

| Aspecto             | Conteúdo                                        |
| ------------------- | ----------------------------------------------- |
| **Qualidades**      | Equilíbrio, leveza, curvatura mínima            |
| **Morphogenesis**   | Relaxation to zero mean curvature               |
| **Surface**         | Minimal surface, soap-film analogy (conceptual) |
| **Structural**      | Shell, thickness by analysis                    |
| **Typical drivers** | Boundary curve, topology, scale                 |

### 9.8 Tensile Structures

| Aspecto             | Conteúdo                               |
| ------------------- | -------------------------------------- |
| **Qualidades**      | Leveza, span, forma por tensão         |
| **Morphogenesis**   | Form-finding, relaxation under tension |
| **Structural**      | Membrane + cables + anchors            |
| **Fabrication**     | Membrane cut pattern, prestress        |
| **Typical drivers** | Anchor points, prestress level, sag    |

### 9.9 Shell Structures

| Aspecto             | Conteúdo                                 |
| ------------------- | ---------------------------------------- |
| **Qualidades**      | Continuidade, resistência por forma      |
| **Morphogenesis**   | Deformation, ruled/translational         |
| **Surface**         | Shell — thickness << span                |
| **Structural**      | Curvature as primary resistance          |
| **Typical drivers** | Curvature, thickness, boundary condition |

### 9.10 Topological Transformations

| Aspecto             | Conteúdo                                  |
| ------------------- | ----------------------------------------- |
| **Qualidades**      | Mudança de genus, furos, handles          |
| **Morphogenesis**   | Topology change — controlled              |
| **Rules**           | When and where topology may change        |
| **Riscos**          | Instabilidade, fabricação impossível      |
| **Typical drivers** | Hole count, handle position, genus target |

### 9.11 Composição de linguagens

Linguagens **combinam-se** — ex.: "fluida + celular" = envelope fluido com panelização celular.

Composição declara:

- Linguagem dominante (prioridade em conflito)
- Linguagem secundária (modulação)
- Interface morfológica entre ambas

---

## 10. Parametric Intent

**Função:** Artefacto central — **síntese da intenção formal** que governa todo o sistema paramétrico.

### 10.1 Derivação

Parametric Intent deriva de:

| Fonte                         | Contribuição                                |
| ----------------------------- | ------------------------------------------- |
| **Design Decision**           | Decisões espaciais e funcionais confirmadas |
| **Spatial Intent**            | Organização, escala, hierarquia             |
| **Formal references**         | Qualidades extraídas — não formas copiadas  |
| **Computational Constraints** | Limites técnicos                            |
| **Discipline mode**           | Peso estético vs estrutural vs fabricação   |

### 10.2 Estrutura de Parametric Intent

| Campo                   | Conteúdo                                 |
| ----------------------- | ---------------------------------------- |
| **Intent ID**           | Identificador                            |
| **Formal thesis**       | Uma frase — o que a forma deve expressar |
| **Design Languages**    | Linguagens activas (§9)                  |
| **Intent anchors (L0)** | Invariantes — não negociáveis            |
| **Qualities**           | Lista de qualidades formais desejadas    |
| **Anti-qualities**      | O que evitar explicitamente              |
| **Scale & context**     | Escala, site, relação com envelope       |
| **Upstream refs**       | Design Decision, Spatial Intent IDs      |
| **Confidence**          | Grau de confiança na interpretação       |

### 10.3 Interpretação de intenção formal

Processo:

1. Ler Design Decision e Spatial Intent — **facts**, não reinterpretar
2. Extrair **formal thesis** — síntese em linguagem arquitectónica
3. Identificar **qualidades** explícitas e implícitas
4. Mapear para **Design Languages**
5. Declarar **intent anchors** — o que não pode mudar
6. Marcar **gaps** — intenção formal ambígua → clarificação

Intenção formal ambígua → **não fechar** Computational Proposal sem assumption declarada ou confirmação humana.

---

## 11. Geometry Evolution

**Função:** Raciocinar sobre **como a geometria evolui** ao longo do ciclo paramétrico — versioning, refinamento, exploração.

### 11.1 Estados de evolução

| Estado          | Descrição                                          |
| --------------- | -------------------------------------------------- |
| **Conceptual**  | Lógica e drivers — sem representação executável    |
| **Exploratory** | Variantes dentro do Parametric System — comparação |
| **Refined**     | Parâmetros convergidos — candidata a execução      |
| **Approved**    | Human approval — Geometry Decision                 |
| **Executed**    | Motor de execução materializou — referência only   |

### 11.2 Exploração paramétrica

Exploração é **cognitiva** — humano ou IA propõe combinações de drivers dentro de domínios válidos:

- Cada variante → Computational Proposal branch
- Comparação por Optimization Strategy targets
- Intent anchors validados em cada variante

### 11.3 Refinamento

Refinamento **preserva intent**:

1. Identificar parâmetro a alterar
2. Validar contra intent anchors
3. Propagar dependências (Geometry Logic)
4. Re-validar Computational Constraints
5. Versionar — nunca overwrite approved

### 11.4 Geometry Evolution vs Design Evolution

| Design Evolution (DIE)       | Geometry Evolution (CDIE)    |
| ---------------------------- | ---------------------------- |
| Zoning, circulação, programa | Forma, superfície, estrutura |
| Design Approval              | Computational Approval       |
| Layout Proposal              | Computational Proposal       |

Alteração de Design Decision **upstream** → re-derivar Parametric Intent — não patch local.

---

## 12. Adaptive Parameters

**Função:** Definir **parâmetros que respondem a contexto** — escala, constraint, feedback — mantendo editabilidade.

### 12.1 Tipos de adaptação

| Tipo                    | Comportamento                                                    |
| ----------------------- | ---------------------------------------------------------------- |
| **Context-adaptive**    | Valor default deriva de site, programa, envelope                 |
| **Constraint-adaptive** | Valor ajusta para satisfazer Computational Constraint            |
| **Scale-adaptive**      | Valor escala com dimensão global                                 |
| **Feedback-adaptive**   | Valor responde a validação (estrutural, fabricação) — conceptual |

### 12.2 Estrutura de Adaptive Parameter

| Campo                  | Conteúdo                                           |
| ---------------------- | -------------------------------------------------- |
| **Parameter ID**       | Identificador                                      |
| **Name**               | Nome humano-legível                                |
| **Unit**               | mm, ratio, degrees, count                          |
| **Domain**             | min, max, default                                  |
| **Adaptation rule**    | Como responde a contexto (descrito, não algoritmo) |
| **Effect**             | O que muda na forma quando alterado                |
| **Intent sensitivity** | Low / Medium / High — alteração ameaça intent?     |
| **Override**           | Humano pode fixar — desactivar adaptação           |

### 12.3 Preservação de intenção

Parâmetro **High intent sensitivity**:

- Alteração → intent validation gate
- Fora de domínio que preserva intent → alerta + sugestão de domínio válido
- Nunca auto-alterar L0 anchors

---

## 13. Fabrication Awareness

**Função:** Raciocinar sobre **fabricação como constraint creativo** — não como pós-processo.

### 13.1 Dimensões de fabricação

| Dimensão             | Pergunta                                             |
| -------------------- | ---------------------------------------------------- |
| **Process**          | CNC, mold, 3D print, tensile cut, prefab             |
| **Material**         | Implicações de espessura, curvatura, junta           |
| **Scale**            | Tolerância, tamanho máximo de painel, transporte     |
| **Assembly**         | Modular, monolithic, on-site                         |
| **Cost sensitivity** | Alta / média / baixa — peso na Optimization Strategy |

### 13.2 Fabrication Computational Constraints

| Constraint         | Exemplo                                       |
| ------------------ | --------------------------------------------- |
| **Max panel size** | Painel ≤ 3m × 1.5m                            |
| **Min thickness**  | Espessura ≥ 8mm para material X               |
| **Developability** | Painéis developáveis se process = sheet metal |
| **Undercut limit** | Sem undercut se mold single-piece             |
| **Print volume**   | Dentro de volume de impressora                |

### 13.3 Design for fabrication

Parametric System inclui **fabrication path** conceptual:

1. Qual processo primário
2. Como superfície decompõe em fabricável
3. Onde juntas e tolerâncias
4. Trade-off estética vs fabricabilidade — explícito

### 13.4 Estética ↔ Fabricação

| Estética desejada   | Fabricação               | Trade-off            |
| ------------------- | ------------------------ | -------------------- |
| Superfície contínua | Panelização invisível    | Custo, tolerância    |
| Celular orgânico    | 3D print ou mold modular | Escala, tempo        |
| Minimal surface     | Shell mold ou segmentado | Curvatura, espessura |

---

## 14. Optimization

**Função:** Declarar **estratégias de optimização** — objectivos, pesos, limites — sem prescrever solver.

### 14.1 Optimization Strategy

| Campo              | Conteúdo                                                    |
| ------------------ | ----------------------------------------------------------- |
| **Strategy ID**    | Identificador                                               |
| **Objectives**     | Lista ordenada ou ponderada                                 |
| **Weights**        | Peso relativo — estética vs estrutura vs fabricação vs cost |
| **Hard limits**    | Constraints invioláveis                                     |
| **Soft targets**   | Preferências — violáveis com trade-off declarado            |
| **Stop condition** | Quando optimização para — humano decide                     |

### 14.2 Objectivos típicos

| Objectivo                 | Dimensão                      |
| ------------------------- | ----------------------------- |
| **Intent fidelity**       | Quão fiel à Parametric Intent |
| **Structural efficiency** | Material vs span              |
| **Fabrication cost**      | Complexidade de produção      |
| **Aesthetic quality**     | Qualidades formais declaradas |
| **Panel count**           | Número de peças               |
| **Developability**        | % painéis developáveis        |

### 14.3 Multi-objective reasoning

Optimização é **multi-objective** — não colapso silencioso:

- Pareto concept — alternativas não-dominadas
- Computational Proposal pode incluir **Optimization Comparison** entre variantes
- Humano escolhe ponto na fronteira — não IA

### 14.4 Optimization vs Intent

**Intent anchors (L0) nunca são objectivos de optimização** — são constraints fixas. Optimizar "para longe" de intent → violation, não sucesso.

---

## 15. Computational Workflow

**Função:** Pipeline cognitivo completo — do Design Decision à Computational Proposal aprovada.

### 15.1 Pipeline

```
Design Decision (DIE) + Spatial Intent
    → Interpret formal intention
    → Parametric Intent
    → Select Design Language(s)
    → Morphological Rules + Geometry Logic
    → Parametric System (drivers, constraints, adaptive params)
    → Optimization Strategy
    → Computational Proposal(s)
    → Human Computational Approval
    → Geometry Decision → execution
```

### 15.2 Gates

| Gate                 | Condição                                         | Blocker se falhar       |
| -------------------- | ------------------------------------------------ | ----------------------- |
| **G1 — Upstream**    | Design Decision confirmada                       | No Parametric Intent    |
| **G2 — Intent**      | Parametric Intent completo                       | No Parametric System    |
| **G3 — Logic**       | Geometry Logic + Rules declarados                | No Proposal             |
| **G4 — Constraints** | Computational Constraints satisfied (conceptual) | Proposal flagged        |
| **G5 — Comparison**  | Múltiplas variantes se decisão material          | Single solution warning |
| **G6 — Human**       | Computational Approval                           | No execution            |

### 15.3 Inputs obrigatórios

| Input               | Origem                 |
| ------------------- | ---------------------- |
| Design Decision     | Project Brain          |
| Spatial Intent      | DIE                    |
| Context Snapshot    | Context Engine         |
| Knowledge Snapshot  | Knowledge Graph        |
| Fabrication context | Knowledge / briefing   |
| Formal references   | SCUs — qualidades only |

### 15.4 Outputs

| Output                            | Destino                         |
| --------------------------------- | ------------------------------- |
| Parametric Intent                 | Project Brain + Knowledge Graph |
| Parametric System                 | Computational Proposal          |
| Computational Proposal            | Human review                    |
| Geometry Decision (post-approval) | Execution engines               |

### 15.5 Continuous refinement

| Trigger                | Acção                                |
| ---------------------- | ------------------------------------ |
| Design Decision change | Re-derive Parametric Intent          |
| Parameter exploration  | New variant — preserve history       |
| Constraint added       | Re-validate Proposal                 |
| Fabrication feedback   | Update Computational Constraints     |
| Human rejection        | Revise Proposal — preserve rationale |

---

## 16. Computational Rules

| ID       | Regra                                                        |
| -------- | ------------------------------------------------------------ |
| **CR1**  | Nenhum Parametric System sem Design Decision confirmada      |
| **CR2**  | Parametric Intent precede drivers e rules                    |
| **CR3**  | Toda Morphological Rule liga a Parametric Intent             |
| **CR4**  | Design Language declarada — não implícita                    |
| **CR5**  | Intent anchors (L0) invioláveis sem re-approval              |
| **CR6**  | Biomimicry exige princípio L1/L2 — não cópia                 |
| **CR7**  | Superfície complexa exige rationalization declaration        |
| **CR8**  | Optimization Strategy antes de variant comparison            |
| **CR9**  | Computational Constraints explícitos — zero silent violation |
| **CR10** | Human Computational Approval antes de execution              |
| **CR11** | Reusability profile declarado — core vs context              |
| **CR12** | Traceability — todo parâmetro justificável                   |

---

## 17. Computational Constraints

| Constraint                    | Descrição                                        |
| ----------------------------- | ------------------------------------------------ |
| **Design Decision supremacy** | Sistema não contradiz decisão upstream           |
| **No algorithm prescription** | Documento governa raciocínio — não implementação |
| **No project copy**           | Referências → qualidades, não geometria          |
| **Human authorship**          | Approval humano obrigatório                      |
| **Intent preservation**       | Edição não degrada intent sem alerta             |
| **Fabrication honesty**       | Processo declarado — não assumido                |
| **Structural co-design**      | Estrutura na lógica — não pós-aplicada           |
| **Complexity justification**  | Forma complexa requer rationale                  |
| **Modularity**                | Core reutilizável separado de context            |
| **Version immutability**      | Approved Proposal não overwritten                |

---

## 18. Anti-Patterns

| Anti-pattern                      | Perigo                                | Correção                      |
| --------------------------------- | ------------------------------------- | ----------------------------- |
| **Copy reference project**        | Plágio formal, perda de autoria       | CDP6 — principle not copy     |
| **Parameters before intent**      | Caixa negra, forma arbitrária         | CDP2 intent before parameters |
| **Geometry-first parametric**     | Forma sem decisão upstream            | CR1 Design Decision gate      |
| **Black box system**              | Humano não explora                    | CDP4 editability              |
| **Silent intent drift**           | Forma diverge de intenção             | CDP5 + intent validation      |
| **Unrationalized complexity**     | Custo, fabricação impossível          | CR7 rationalization           |
| **Structure afterthought**        | Instabilidade, espessura arbitrária   | CDP7 co-design                |
| **Optimization without strategy** | Colapso de objectivos                 | CR8 Strategy first            |
| **Grasshopper thinking in spec**  | Confunde raciocínio com implementação | Nature constraint             |
| **Single variant**                | Falsa inevitabilidade                 | G5 comparison                 |
| **Auto-execution**                | Viola autoria                         | CR10 human gate               |
| **Lost morphology**               | Regras inexplicáveis                  | CR3 intent link               |

---

## 19. Future Evolution

| Extension                              | Governance                              |
| -------------------------------------- | --------------------------------------- |
| Physics-informed validation hooks      | Post-approval — EDR                     |
| Multi-material parametric systems      | Parametric System extension             |
| Environmental performance optimization | Optimization Strategy dimension         |
| Generative ML as exploration aid       | Human-in-loop — never auto-decision     |
| Cross-project core library             | Reusability governance — human approval |
| Real-time fabrication feedback loop    | Adaptive Parameter extension            |

**Frozen:** CDP1–10, CR1–12, human Approval gate, no algorithm/grasshopper in spec, no project copy.

---

## 20. Epílogo

_Chief AI Architect — PE AI Studio — 2026_

O Computational Design Intelligence Engine é onde a IA **mais se aproxima do design computacional** — e onde **deve transformar intenção em sistema, não forma em mesh**.

Pensar parametricamente é declarar relações, regras morfológicas e constraints; é equilibrar estética, estrutura e fabricação com honestidade; é compreender linguagens arquitectónicas sem plagiar obras; é construir sistemas que o humano pode editar, questionar e aprovar. **Executar** em Grasshopper ou Rhino é outro acto — downstream, humanamente autorizado.

Este motor é o **cérebro** que transforma qualquer ideia arquitectónica confirmada num **sistema paramétrico editável** — rastreável, reutilizável, original.

**Interprete. Estruture. Justifique. Pare. O arquitecto autoriza.**

---

## Document History

| Version | Date       | Author             | Changes                                          |
| ------- | ---------- | ------------------ | ------------------------------------------------ |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Computational Design Intelligence Engine |

## Related Documents

| Document                                                                                    | Relationship                                        |
| ------------------------------------------------------------------------------------------- | --------------------------------------------------- |
| [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md)                                   | §9 Geometry Decision Layer                          |
| [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md)                                 | Upstream — Design Decision                          |
| [Context Engine](CONTEXT_ENGINE.md)                                                         | Inputs PCM                                          |
| [Knowledge Graph](KNOWLEDGE_GRAPH.md)                                                       | Parametric & Geometry domain                        |
| [Constitution](../00_Constitution.md)                                                       | Knowledge before geometry                           |
| [Cost Intelligence Engine](COST_INTELLIGENCE_ENGINE.md)                                     | Fabrication complexity cost drivers                 |
| [Fabrication Intelligence Engine](FABRICATION_INTELLIGENCE_ENGINE.md)                       | Downstream — nesting, Production Package            |
| [Design Philosophy Intelligence Engine](DESIGN_PHILOSOPHY_INTELLIGENCE_ENGINE.md)           | Upstream — computational design philosophy          |
| [Creativity & Innovation Intelligence Engine](CREATIVITY_INNOVATION_INTELLIGENCE_ENGINE.md) | Upstream — concepts, Idea Graph → Parametric Intent |
| [Simulation Intelligence Engine](SIMULATION_INTELLIGENCE_ENGINE.md)                         | Downstream — parametric sweeps, Optimization Report |

## Reasoning Pipeline

```
Design Decision + Spatial Intent (DIE)
    → Formal intention interpretation
    → Parametric Intent
    → Design Language selection
    → Morphogenesis + Biomimicry + Surface + Structural reasoning
    → Parametric System (Geometry Logic, Morphological Rules)
    → Adaptive Parameters + Computational Constraints
    → Optimization Strategy
    → Computational Proposal(s)
    → Human Computational Approval
    → Geometry Decision → [Grasshopper Intelligence Engine](GRASSHOPPER_INTELLIGENCE_ENGINE.md) / [Rhino Intelligence Engine](RHINO_INTELLIGENCE_ENGINE.md) execution
```
