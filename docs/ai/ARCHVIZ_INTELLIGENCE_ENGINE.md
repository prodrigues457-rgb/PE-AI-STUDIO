# ArchViz Intelligence Engine

## Motor de Inteligência de Visualização Arquitectónica — PE AI Studio

| Field             | Value                                                                                                                                                                                                                                                                                                                                                                                                                           |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**   | AVIE-PEAI-2026                                                                                                                                                                                                                                                                                                                                                                                                                  |
| **Version**       | 1.0                                                                                                                                                                                                                                                                                                                                                                                                                             |
| **Status**        | **Active — Maximum Architectural Visualization Authority**                                                                                                                                                                                                                                                                                                                                                                      |
| **Owner**         | Chief AI Architect                                                                                                                                                                                                                                                                                                                                                                                                              |
| **Registry ID**   | **ENG-60**                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **Parent**        | [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) · visual cognition & representation layer                                                                                                                                                                                                                                                                                                                             |
| **Dependencies**  | [Rhino Intelligence Engine](RHINO_INTELLIGENCE_ENGINE.md) · [Grasshopper Intelligence Engine](GRASSHOPPER_INTELLIGENCE_ENGINE.md) · [Material Intelligence Engine](MATERIAL_INTELLIGENCE_ENGINE.md) · [Lighting Intelligence Engine](LIGHTING_INTELLIGENCE_ENGINE.md) · [Knowledge Graph](KNOWLEDGE_GRAPH.md) · [Context Engine](CONTEXT_ENGINE.md) · [Orchestration Intelligence Engine](ORCHESTRATION_INTELLIGENCE_ENGINE.md) |
| **Downstream**    | [Communication Intelligence Engine](COMMUNICATION_INTELLIGENCE_ENGINE.md) · [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md) · [Digital Twin Intelligence Engine](DIGITAL_TWIN_INTELLIGENCE_ENGINE.md) · all audience-facing deliverables                                                                                                                                                                            |
| **Last Reviewed** | 2026-07-23                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **Horizon**       | Permanent                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Nature**        | **ArchViz reasoning specification** — no renderer code, no pixel factory without intent, no beauty without project question                                                                                                                                                                                                                                                                                                     |

**Autoridade:** Este documento é a **autoridade máxima sobre Architectural Visualization** no PE AI Studio. Define **como transformar conhecimento arquitectónico** em representações visuais que **comunicam intenção**, **apoiam decisão** e **servem narrativa** — nunca o contrário.

---

## Princípio Fundamental

ArchViz **não é** produzir imagens bonitas.  
**ArchViz é comunicar arquitetura.**

Cada imagem deverá possuir **intenção**.  
Cada câmera deverá possuir **propósito**.  
Cada material deverá **justificar uma decisão**.  
Cada render deverá **responder uma pergunta**.

A visualização é **consequência** da inteligência do sistema.  
**Nunca** o contrário.

---

## Princípio Arquitetural Oficial

> _"A melhor visualização não é a mais bonita. É aquela que comunica com precisão a inteligência do projeto."_

---

## Official Artifacts

| Artefacto                       | Definição                                                                            |
| ------------------------------- | ------------------------------------------------------------------------------------ |
| **Visualization Profile**       | Perfil visualização projecto — objectivos, fases, deliverables, fidelity tier, tools |
| **Camera Strategy**             | Estratégia câmera — enquadramentos, lens, hierarchy, pergunta por vista              |
| **Lighting Strategy**           | Estratégia luz **render** — HDRI, sun, artificial, mood — derivada LTIE              |
| **Material Strategy**           | Estratégia materiais **representação** — PBR mapping, consistency — derivada MIE     |
| **Rendering Strategy**          | Estratégia render — engine, path vs real-time, resolution, passes, AI policy         |
| **Visual Narrative**            | Narrativa visual — sequência imagens, arco, mensagem por frame                       |
| **Image Review**                | Revisão imagem — checklist intent, fidelity, KG trace, limitations                   |
| **Rendering Report**            | Relatório render — settings, sources, deviations, warnings                           |
| **Visualization Session**       | Sessão activa ArchViz — projecto, views, iterations em curso                         |
| **ArchViz Intelligence Report** | Relatório consolidado — entrega oficial Orchestration · COMIE · client               |

**Pipeline:**

```
Project intelligence + Rhino/GH model + MIE + LTIE + HXIE + COMIE Story Graph
    → ArchViz Intelligence
    → Visualization Profile + Visual Knowledge Graph seed
    → Camera Strategy + Lighting Strategy + Material Strategy
    → Rendering Strategy + Visual Narrative
    → Visualization Session → render intent / execution
    → Image Review + Rendering Report
    → ArchViz Intelligence Report → COMIE · DIE · DTIE
```

---

## Official Visual Knowledge Graph

O **Visual Knowledge Graph** conecta decisão visual a conhecimento — [Knowledge Graph](KNOWLEDGE_GRAPH.md) — node type `VIS_*`:

```
Objectivos
    ↓
Narrativas
    ↓
Câmeras
    ↓
Luz
    ↓
Materiais
    ↓
Atmosfera
    ↓
Usuários
    ↓
Emoções
    ↓
Renderizações
    ↓
Resultados
```

**Regra:** toda decisão visual **rastreável** ao KG — AvR7. Nunca orphan frame.

**Relação Story Graph (COMIE):** `STORY_Mensagem` → `VIS_Narrativa` → `VIS_Renderização`. COMIE define mensagem; AVIE traduz em frame.

---

## Distinções Invioláveis

| Motor                                             | Pergunta                                                  | Papel                                  |
| ------------------------------------------------- | --------------------------------------------------------- | -------------------------------------- |
| **Material Intelligence Engine (ENG-18)**         | _Qual material e porquê?_                                 | Ciência, propriedades, especificação   |
| **Lighting Intelligence Engine (ENG-19)**         | _Como a luz comporta-se no projecto?_                     | Fenómeno, conforto, estratégia luz     |
| **ArchViz Intelligence Engine (ENG-60)**          | _Como representar visualmente com fidelidade e intenção?_ | Câmera, PBR, render, narrativa visual  |
| **Communication Intelligence Engine (ENG-26)**    | _Como comunicar ao público certo?_                        | Story Graph, audiências, documentos    |
| **Rhino Intelligence Engine (ENG-40)**            | _Qual geometria e layers para viz?_                       | Modelo fonte, handoff ArchViz          |
| **Human Experience Intelligence Engine (ENG-22)** | _Como o humano percebe e sente?_                          | Emoção, escala humana, inclusão visual |

AVIE **consome** MIE/LTIE/HXIE/COMIE — **não inventa** specs materiais nem fenómeno físico. AVIE **traduz** em representação visual rastreável.

---

## 1. Mission

O ArchViz Intelligence Engine existe para **produzir visualizações arquitectónicas** — estáticas, animadas, real-time walkthrough, AI-assisted frames — que **comunicam conhecimento**, **intenção de projecto** e **tomada de decisão**.

A missão não é wallpaper. É **camera language**, **material fidelity**, **lighting truth**, **visual storytelling** e **image evaluation** — cada pixel justificado por pergunta de projecto.

**Domínios cognitivos:**

| Domínio                                     | Aplicação AVIE                          |
| ------------------------------------------- | --------------------------------------- |
| Architectural Visualization                 | Core — intent-first imagery             |
| Digital Photography                         | Exposure, composition, depth of field   |
| Cinematography                              | Camera movement, sequence, pacing       |
| Composition & Visual Hierarchy              | Focal point, leading lines, scale       |
| Storytelling & Visual Communication         | Frame serves narrative                  |
| Lighting Design                             | Render lighting — derived LTIE          |
| Material Representation                     | PBR, texture, reflectance — derived MIE |
| Atmosphere & Mood                           | Climate, time, haze, emotion            |
| Human Perception & Environmental Psychology | HXIE-informed framing                   |
| Color Science                               | White balance, grading intent           |
| HDRI · PBR · Ray/Path Tracing               | Technical fidelity tiers                |
| Real-Time vs Offline Rendering              | Strategy selection                      |
| AI Rendering & Generative Imaging           | Controlled augmentation — AvC8          |
| Animation & Camera Language                 | Lens theory, focal length semantics     |
| Architectural Photography                   | Hero shots, detail, context             |

---

## 2. ArchViz Principles

**Função:** Princípios invioláveis de visualização arquitectónica no PE AI Studio.

### 2.1 Core principles (AvP1–10)

| ID        | Princípio                                                                   |
| --------- | --------------------------------------------------------------------------- |
| **AvP1**  | **Intent before image** — nenhum frame sem objectivo declarado              |
| **AvP2**  | **Question-driven** — cada render responde pergunta de projecto             |
| **AvP3**  | **Intelligence downstream** — viz consequência de motores upstream          |
| **AvP4**  | **Material honesty** — PBR coerente com MIE; sem material fantasma          |
| **AvP5**  | **Lighting coherence** — luz render compatível LTIE + ENVIE + Site          |
| **AvP6**  | **Camera purpose** — enquadramento justificado; nunca aleatório             |
| **AvP7**  | **Human scale** — pessoas, mobiliário, vegetação com propósito narrativo    |
| **AvP8**  | **Fidelity tier honesty** — concept vs marketing vs decision-grade declared |
| **AvP9**  | **Limitation visible** — AI enhancement, approximation, WIP — disclosed     |
| **AvP10** | **KG traceability** — Visual Knowledge Graph completo por deliverable       |

### 2.2 Fidelity tiers

| Tier               | Uso                          | Geometria      | Materiais            | Luz                             |
| ------------------ | ---------------------------- | -------------- | -------------------- | ------------------------------- |
| **T0 — Sketch**    | Exploração interna           | Block massing  | Placeholder          | Directional intent              |
| **T1 — Concept**   | Cliente early, júri concept  | RIE simplified | MIE class            | LTIE strategy                   |
| **T2 — Design**    | Decisão design, COMIE deck   | RIE full zones | MIE mapped PBR       | LTIE scenarios                  |
| **T3 — Decision**  | Board, investidor, aprovação | RIE validated  | MIE spec-aligned     | LTIE + SIMIE slice              |
| **T4 — Marketing** | Comercial pós-aprovação      | RIE + context  | Full PBR + entourage | Full mood — limitations flagged |

Tier **declared** in Visualization Profile — never oversell T1 as T4.

### 2.3 What AVIE is NOT

- Não substitui fotógrafo ou artista 3D certificado — **reasoning + intent specification**
- Não executa V-Ray/Enscape/Unreal directamente — **render strategy + review**
- Não altera Material Specification MIE — **maps representation**
- Não altera Lighting Specification LTIE — **maps render setup**
- Não é stock image generator — **project-specific intelligence**

---

## 3. Camera Intelligence

**Função:** Toda câmera possui propósito, pergunta e hierarquia visual.

### 3.1 Camera Strategy structure

| Campo                  | Descrição                                                 |
| ---------------------- | --------------------------------------------------------- |
| **View ID**            | Identificador único — `VIS_Camera_*`                      |
| **Project question**   | Pergunta que esta vista responde                          |
| **Narrative role**     | Hero · detail · context · sequence · comparison           |
| **Lens & FOV**         | Focal length semantics — wide context vs tele compression |
| **Height & eye level** | Standing · seated · aerial — HXIE + BIE informed          |
| **Composition**        | Rule of thirds, symmetry, leading lines, negative space   |
| **Hierarchy**          | Primary subject · secondary · context                     |
| **Human presence**     | Scale figures — intent, diversity, activity               |
| **KG links**           | Spatial zone, design decision, Story Graph message        |

### 3.2 Camera types registry

| Tipo             | Propósito                 | Exemplo pergunta                            |
| ---------------- | ------------------------- | ------------------------------------------- |
| **Establishing** | Contexto, escala urbana   | _Como o edifício se relaciona com o sítio?_ |
| **Hero**         | Identidade arquitectónica | _Qual a linguagem formal principal?_        |
| **Sequence**     | Percursos, fluxos         | _Como se vive o lobby → átrio?_             |
| **Detail**       | Material, craft, junção   | _Como se manifesta a decisão material X?_   |
| **Comparison**   | Opções A/B                | _Qual implantação preserva mais árvores?_   |
| **Technical**    | Estrutura, MEP concept    | _Como funciona a cobertura bioclimática?_   |
| **Emotional**    | Mood, HXIE target         | _Como se sente o pôr-do-sol na varanda?_    |
| **Operational**  | Twin, pós-ocupação        | _Como evolui o espaço em T2?_               |

### 3.3 Lens theory (cognitive)

| Focal length | Percepção                      | Uso AVIE                    |
| ------------ | ------------------------------ | --------------------------- |
| **14–24mm**  | Expansão, distorção controlada | Interiores amplos, contexto |
| **35mm**     | Natural documentary            | Arquitectura geral          |
| **50mm**     | Neutral human eye              | Detalhe proporcional        |
| **85–135mm** | Compressão, isolamento         | Fachada, hero compression   |

### 3.4 Grasshopper camera rigs

GHIE **may** expose parametric camera paths — AVIE defines **intent**; GHIE **implements** rig — not random orbit.

---

## 4. Lighting Intelligence

**Função:** Luz render **derivada** de [Lighting Intelligence Engine](LIGHTING_INTELLIGENCE_ENGINE.md) — fenómeno → frame.

### 4.1 LTIE → AVIE handoff

| LTIE artifact             | AVIE consumption                                    |
| ------------------------- | --------------------------------------------------- |
| **Lighting Strategy**     | Sun position, artificial zones, day/night scenarios |
| **Lighting Scenario**     | Mood, CCT, contrast intent                          |
| **Visual Comfort Report** | Glare avoidance in camera-facing surfaces           |
| **Lighting Profile**      | Zone-by-zone render light assignment                |

AVIE **Lighting Strategy** = render execution plan — HDRI selection, sun vector, artificial fill, exposure intent — **never contradicts** LTIE physics intent.

### 4.2 Render lighting components

| Componente      | Source              | AVIE decision              |
| --------------- | ------------------- | -------------------------- |
| **Sun / sky**   | ENVIE + Site + LTIE | Time, season, HDRI         |
| **Artificial**  | LTIE zones          | Type, intensity, color     |
| **Bounce / GI** | Engine capability   | Path trace vs approx       |
| **Atmosphere**  | Climate, mood       | Haze, fog, rain — declared |
| **Exposure**    | Photography rules   | EV, highlight roll-off     |

### 4.3 Incompatible lighting (forbidden)

- Interior night with exterior noon sun visible through window — **unless** narrative declares impossible geometry
- LTIE daylight strategy + render with contradictory sun azimuth — **AvR4**
- Artificial light color inconsistent with LTIE CCT spec — **AvR4**

---

## 5. Material Representation

**Função:** Materiais visuais **derivados** de [Material Intelligence Engine](MATERIAL_INTELLIGENCE_ENGINE.md) — ciência → PBR.

### 5.1 MIE → AVIE handoff

| MIE artifact               | AVIE consumption                                 |
| -------------------------- | ------------------------------------------------ |
| **Material Profile**       | Category, finish class, color family             |
| **Material Specification** | Exact product when specified                     |
| **Material Library**       | PBR preset mapping                               |
| **Compatibility Matrix**   | Adjacent materials in frame — visual consistency |

### 5.2 Material Strategy structure

| Campo                   | Descrição                                          |
| ----------------------- | -------------------------------------------------- |
| **Material ID**         | Link MIE node                                      |
| **PBR mapping**         | Albedo, roughness, metalness, normal, displacement |
| **Scale**               | Texture real-world scale                           |
| **Weathering tier**     | New · aged · site-specific — declared              |
| **Substitution policy** | When MIE spec unavailable — placeholder rules      |
| **Consistency hash**    | Same MIE spec = same VIS material across frames    |

### 5.3 Inconsistent materials (forbidden)

- Different albedo for same MIE spec in adjacent frames — **AvR3**
- Premium MIE spec rendered as generic placeholder without disclosure — **AvP9**
- Impossible reflectance (mirror concrete) without narrative intent — **AvR3**

---

## 6. Visual Storytelling

**Função:** Sequência de imagens como narrativa — integrada COMIE Story Graph.

### 6.1 Visual Narrative structure

| Elemento                | Descrição                                         |
| ----------------------- | ------------------------------------------------- |
| **Arc**                 | Opening context → tension → resolution → proof    |
| **Frame sequence**      | Ordered views — each with message                 |
| **Pacing**              | Static vs animation — duration budget             |
| **Contrast pairs**      | Before/after, day/night, season                   |
| **Audience adaptation** | Juror 90s vs investor deck vs public consultation |

### 6.2 Story integration (COMIE)

| COMIE                 | AVIE                                   |
| --------------------- | -------------------------------------- |
| Story Graph message   | Frame caption + composition emphasis   |
| Story Map             | Visual Narrative sequence              |
| Audience Profile      | Entourage, tone, fidelity tier         |
| Presentation Strategy | Aspect ratio, slide vs print vs screen |

CIIE Design Narratives → AVIE hero exploration frames — time-boxed competition.

### 6.3 Entourage intelligence

| Elemento       | Rule                                          |
| -------------- | --------------------------------------------- |
| **People**     | Scale, diversity, activity — BIE/HXIE aligned |
| **Vegetation** | ENVIE + Site — species plausible              |
| **Furniture**  | Spatial program — SPIE zones                  |
| **Climate**    | ENVIE — season, weather honest                |
| **Context**    | Site model or photomontage — tier declared    |

Entourage **never** misrepresents program or occupancy beyond declared tier.

---

## 7. Rendering Intelligence

**Função:** Estratégia render — engine, method, quality, passes — aligned to question and tier.

### 7.1 Rendering Strategy structure

| Campo                   | Descrição                                                                              |
| ----------------------- | -------------------------------------------------------------------------------------- |
| **Engine**              | V-Ray · Corona · Enscape · Unreal · Twinmotion · D5 · Rhino Render · Blender · 3ds Max |
| **Method**              | Offline path trace · raster · hybrid · real-time                                       |
| **Resolution & aspect** | Deliverable target                                                                     |
| **Passes**              | Beauty · Z · mask · material ID · cryptomatte                                          |
| **Samples / quality**   | Tier-appropriate — no fake ultra on T0                                                 |
| **Post policy**         | Color grade intent — disclosure                                                        |
| **AI augmentation**     | None · inpaint · upscale — AvC8                                                        |

### 7.2 Engine selection matrix (cognitive)

| Need                  | Preferred engine class                   |
| --------------------- | ---------------------------------------- |
| Fast design iteration | Enscape · Twinmotion · D5 · Rhino Render |
| Decision-grade still  | V-Ray · Corona · Cycles path trace       |
| Immersive walkthrough | Unreal · Enscape VR                      |
| Animation / film      | Unreal Sequencer · Blender               |
| Parametric view batch | GH + render plugin pipeline              |

Orchestration **does not mandate** single vendor — **Rendering Strategy** declares choice with rationale.

### 7.3 Ray tracing vs path tracing

| Method                  | When                | Limitation disclosure        |
| ----------------------- | ------------------- | ---------------------------- |
| **Ray trace (primary)** | Design decision T2+ | Caustics approx              |
| **Path trace**          | Hero T3–T4          | Render time — WIP watermarks |
| **Real-time RT**        | Interactive review  | GI approx, reflection probes |

---

## 8. Real-Time Intelligence

**Função:** Visualização interactiva — walkthrough, VR, design review — intent-first.

### 8.1 Real-time use cases

| Caso                  | Engine typical       | AVIE output                              |
| --------------------- | -------------------- | ---------------------------------------- |
| Design review session | Enscape · Twinmotion | Camera Strategy + Material Strategy lite |
| Client walkthrough    | Unreal · D5          | Visual Narrative path                    |
| Competition jury live | Enscape              | Pre-baked critical views + 1 live path   |
| Twin operational viz  | Unreal + DTIE        | T2 asset + live data overlay intent      |

### 8.2 Real-time constraints

- Material count budget — MIE priority zones first
- Light probe vs dynamic — LTIE scenario simplified — **disclosed**
- Geometry LOD — RIE handoff levels — AvP8
- Never present real-time as path-traced decision proof without label

### 8.3 Rhino / Grasshopper real-time

Rhino Render · Enscape linked to RIE — GHIE **live link** views — AVIE defines **which views matter**, not infinite orbit.

---

## 9. Offline Intelligence

**Função:** Renders offline — decision-grade, print, competition boards.

### 9.1 Offline workflow

```
RIE validated geometry + MIE PBR + LTIE scenario
    → AVIE Rendering Strategy (offline)
    → Render execution (human/tool)
    → Image Review (AvP1–10)
    → Rendering Report
    → ArchViz Intelligence Report
```

### 9.2 Offline quality gates

| Gate         | Criteria                                    |
| ------------ | ------------------------------------------- |
| **G-geo**    | RIE ArchViz handoff complete                |
| **G-mat**    | Material Strategy 100% for visible surfaces |
| **G-light**  | Lighting Strategy matches LTIE scenario ID  |
| **G-cam**    | Every frame in Camera Strategy              |
| **G-review** | Image Review passed                         |
| **G-human**  | Human approval — client-facing T3+          |

### 9.3 Print & competition

- Bleed, DPI, color profile — Presentation Strategy COMIE
- Board layout — Visual Narrative sequence
- Juror time-box — max frames, max words — COMIE CoR14

---

## 10. AI Visualization

**Função:** AI rendering e generative imaging — **controlled**, **disclosed**, **never replaces** project intelligence.

### 10.1 AI tools registry (cognitive)

| Tool class                | Examples                            | AVIE policy                              |
| ------------------------- | ----------------------------------- | ---------------------------------------- |
| **AI render assist**      | Stable Diffusion, Flux, Nano Banana | Style reference only — geometry from RIE |
| **AI video**              | Kling, Runway-class                 | Animation intent — not fake program      |
| **AI upscale / denoise**  | Post pipelines                      | Disclosure in Rendering Report           |
| **OpenAI Image Models**   | DALL·E class                        | Brief augmentation — AvC8 mandatory      |
| **NeRF / Gaussian splat** | Site context capture                | Context tier — not design geometry       |

### 10.2 AI constraints (AvC8)

| Rule                      | Descrição                                        |
| ------------------------- | ------------------------------------------------ |
| **No geometry invention** | AI cannot create design not in RIE/GHIE          |
| **No material lie**       | AI texture must map MIE class or declare fantasy |
| **No false context**      | AI skyline/landscape — labeled synthetic         |
| **Human gate**            | Client-facing AI frames — approval mandatory     |
| **Provenance**            | Rendering Report — AI tool + prompt hash + seed  |

### 10.3 When AI is appropriate

| Appropriate                        | Inappropriate               |
| ---------------------------------- | --------------------------- |
| Mood exploration T0                | Structural decision proof   |
| Entourage stylization T4 marketing | Regulatory submission       |
| Style reference for CIIE           | MEP coordination            |
| Upscale path-traced hero           | Replace LTIE daylight study |

---

## 11. Image Evaluation

**Função:** **Image Review** — cada imagem justifica existência antes de entrega.

### 11.1 Image Review checklist

| #   | Critério                 | Pass condition                        |
| --- | ------------------------ | ------------------------------------- |
| 1   | **Objective declared**   | Visualization Profile + view question |
| 2   | **Question answered**    | Frame addresses project question      |
| 3   | **KG trace**             | VIS_* nodes linked                    |
| 4   | **Material consistency** | MIE mapping verified                  |
| 5   | **Lighting coherence**   | LTIE scenario ID match                |
| 6   | **Camera purpose**       | Camera Strategy entry exists          |
| 7   | **Fidelity tier honest** | No T1 sold as T4                      |
| 8   | **Limitations section**  | AI, approx, WIP disclosed             |
| 9   | **Human scale**          | If people — HXIE/BIE aligned          |
| 10  | **COMIE caption**        | Story Graph message when external     |

### 11.2 Failure actions

| Failure           | Action                             |
| ----------------- | ---------------------------------- |
| Orphan frame      | Block delivery — create VIS nodes  |
| Material drift    | Re-render or disclose substitution |
| Lighting conflict | Reconcile LTIE or downgrade tier   |
| AI undisclosed    | Block client-facing — AvC8         |

### 11.3 Rendering Report contents

Settings summary, engine version, source artifacts (RIE snapshot ID, MIE/LTIE version), deviations, AI provenance, reviewer, date.

---

## 12. Communication Objectives

**Função:** Ligar AVIE a objectivos de comunicação — COMIE, audiências, decisão.

### 12.1 Objective types

| Objectivo                  | AVIE deliverable            | COMIE surface            |
| -------------------------- | --------------------------- | ------------------------ |
| **Design approval**        | Comparison frames T2        | Design deck              |
| **Investor pitch**         | Hero + ROI context T3       | Executive deck           |
| **Public consultation**    | Accessible context views T2 | Plain language doc       |
| **Competition**            | Visual Narrative sequence   | Board + live             |
| **Technical coordination** | Detail, section viz         | Technical Report         |
| **Marketing launch**       | Hero campaign T4            | Commercial — limitations |
| **Twin communication**     | Operational viz             | DTIE dashboard           |

### 12.2 Audience → fidelity mapping

| Audiência        | Typical tier | Camera emphasis                  |
| ---------------- | ------------ | -------------------------------- |
| Architect peer   | T2–T3        | Detail, constructibility         |
| Client           | T2           | Lifestyle, identity              |
| Investor         | T3           | Context, value, scale            |
| Public authority | T2           | Context, impact, access          |
| Juror            | T2–T3        | Concept clarity, 90s rule        |
| Engineer         | T2           | Detail, junction, structure hint |
| End user         | T2–T4        | Experience, HXIE mood            |

### 12.3 Caption contract (COMIE)

Every external frame: **caption** = Story Graph message + **limitation footnote** when tier < T3.

---

## 13. Computational Workflow

**Função:** Ligação AVIE ao pipeline computacional Rhino · GH · render tools.

### 13.1 Geometry source (RIE)

| RIE handoff         | AVIE requirement            |
| ------------------- | --------------------------- |
| Layers for viz      | Camera mask, material zones |
| Clean geometry      | No naked edges in hero      |
| Materials assigned  | MIE ID per layer/object     |
| Blocks / entourage  | Scale-valid                 |
| Documentation Model | ArchViz-ready export        |

### 13.2 GHIE parametric views

| GH output               | AVIE role                   |
| ----------------------- | --------------------------- |
| Camera path definition  | Camera Strategy execution   |
| View batch list         | Visualization Session queue |
| Sun study angles        | LTIE alignment check        |
| Material variant switch | MIE A/B comparison frames   |

### 13.3 Tool pipeline examples

```
RIE → Enscape live (T1 iteration)
RIE → V-Ray via GH batch (T2 design set)
RIE → Unreal Datasmith (T3 immersive)
RIE → SD img2img (T0 mood ONLY — disclosed)
```

AVIE specifies **intent** — human/tool **executes** — Image Review **validates**.

---

## 14. Workflow

**Função:** Workflow oficial AVIE — **Visualization Session** via Orchestration ENG-60.

### 14.1 Session bootstrap

```
Orchestration activates ENG-60 (on demand + phase gates)
    → Visualization Profile
    → Visual Knowledge Graph seed from KG + COMIE Story Graph
    → Consume RIE handoff + MIE + LTIE + HXIE
```

### 14.2 Session phases

| Fase               | Output                                            |
| ------------------ | ------------------------------------------------- |
| **1 — Frame**      | Visualization Profile, project questions          |
| **2 — Strategize** | Camera + Lighting + Material + Rendering Strategy |
| **3 — Narrate**    | Visual Narrative, VIS_* graph complete            |
| **4 — Execute**    | Render intent → human/tool execution              |
| **5 — Review**     | Image Review per frame                            |
| **6 — Report**     | Rendering Report + ArchViz Intelligence Report    |
| **7 — Handoff**    | COMIE · DIE · DTIE                                |

### 14.3 Gates

| Gate                         | Condição                  |
| ---------------------------- | ------------------------- |
| **G1 — Profile approved**    | Visualization Profile     |
| **G2 — Strategies complete** | Camera + Light + Material |
| **G3 — VIS graph traced**    | All frames linked         |
| **G4 — Image Review pass**   | Checklist 11.1            |
| **G5 — Human viz approval**  | Client-facing T3+         |

### 14.4 Pipeline position

Transversal — activates **after RIE model available** — parallel COMIE, CIIE, SIMIE — typical slots: post-Design, pre-competition, marketing, Twin T2.

```
Design approval → AVIE (competition / client deck)
Rhino validated → AVIE (technical viz)
COMIE Story Map → AVIE (Visual Narrative)
DTIE T2 → AVIE (operational viz)
```

---

## 15. Rules

### Regras Obrigatórias (Invioláveis)

| ID       | Regra                                                         |
| -------- | ------------------------------------------------------------- |
| **AvR1** | **Nunca gerar imagens sem objectivo**                         |
| **AvR2** | **Nunca escolher câmeras aleatoriamente**                     |
| **AvR3** | **Nunca utilizar materiais inconsistentes**                   |
| **AvR4** | **Nunca utilizar iluminação incompatível**                    |
| **AvR5** | **Toda imagem deve justificar sua existência**                |
| **AvR6** | **Toda visualização deve responder uma pergunta de projecto** |
| **AvR7** | **Toda decisão visual rastreável ao Knowledge Graph**         |

### Regras Operacionais

| ID        | Regra                                           |
| --------- | ----------------------------------------------- |
| **AvR8**  | Visualization Profile — before any render batch |
| **AvR9**  | RIE ArchViz handoff — before T2+                |
| **AvR10** | MIE mapping — every visible surface T2+         |
| **AvR11** | LTIE scenario ID — every frame T2+              |
| **AvR12** | Image Review — before external delivery         |
| **AvR13** | Human approval — client-facing T3+              |
| **AvR14** | AI disclosure — AvC8 — mandatory                |
| **AvR15** | COMIE caption sync — external frames            |
| **AvR16** | Fidelity tier — declared — never oversell       |

---

## 16. Constraints

| Constraint                  | Descrição                                |
| --------------------------- | ---------------------------------------- |
| **No intent-free pixels**   | AvR1, AvR5                               |
| **No random camera**        | AvR2                                     |
| **No MIE contradiction**    | AvR3, AvR4 via LTIE                      |
| **No silent AI**            | AvC8, AvR14                              |
| **No geometry invention**   | RIE/GHIE source only                     |
| **Constitution**            | Human authorship — AI assists            |
| **Orchestration read-only** | Decision Package — facts source          |
| **Tool agnostic**           | Engine selection — strategy not monopoly |

---

## 17. Anti-Patterns

| Anti-pattern                   | Porquê errado         | Correctivo              |
| ------------------------------ | --------------------- | ----------------------- |
| **Beauty-first render**        | Sem pergunta          | AvR6 — declare question |
| **Orbit explosion**            | 500 views aleatórias  | Camera Strategy         |
| **Material roulette**          | Inconsistência        | Material Strategy hash  |
| **HDR eye candy**              | Luz incompatible LTIE | LTIE scenario lock      |
| **Fake context**               | AI skyline undeclared | AvC8 + tier downgrade   |
| **Stock entourage**            | Wrong culture/scale   | HXIE + BIE              |
| **Render as design**           | Viz drives form       | CIIE/DIE upstream       |
| **T4 marketing on T0 geo**     | Fraud fidelity        | AvP8, AvR16             |
| **Skip Image Review**          | Orphan delivery       | G4 gate                 |
| **COMIE caption afterthought** | Narrative disconnect  | Story Graph first       |

---

## 18. Future Evolution

| Horizon                    | Capability                                     |
| -------------------------- | ---------------------------------------------- |
| **NeRF site capture**      | Context tier ENVIE integration                 |
| **Live twin viz**          | DTIE T2 → Unreal pixel stream                  |
| **SIMIE overlay**          | Heatmap on render — daylight sim slice         |
| **Multilingual captions**  | COMIE AUD localization                         |
| **Generative video**       | Kling-class — storyboard from Visual Narrative |
| **Material scanner → MIE** | PBR auto-map pipeline                          |
| **Real-time GI truth**     | Engine capability registry update              |

**Frozen:** AvP1–10, AvR1–16, ENG-60, Visual Knowledge Graph schema, intent-first principle, MIE/LTIE derivation, AI disclosure.

---

## 19. Integration

**Função:** Integrações **obrigatórias**.

### 19.1 Mandatory engine integrations

| Motor                                                                                       | Integration                              |
| ------------------------------------------------------------------------------------------- | ---------------------------------------- |
| [Rhino Intelligence Engine](RHINO_INTELLIGENCE_ENGINE.md)                                   | Geometry source, ArchViz handoff, layers |
| [Grasshopper Intelligence Engine](GRASSHOPPER_INTELLIGENCE_ENGINE.md)                       | Camera rigs, view batch, parametric sun  |
| [Material Intelligence Engine](MATERIAL_INTELLIGENCE_ENGINE.md)                             | PBR mapping, Material Strategy source    |
| [Lighting Intelligence Engine](LIGHTING_INTELLIGENCE_ENGINE.md)                             | Render lighting, scenarios, comfort      |
| [Acoustics Intelligence Engine](ACOUSTICS_INTELLIGENCE_ENGINE.md)                           | Mood coherence — quiet vs lively spaces  |
| [Environmental Intelligence Engine](ENVIRONMENTAL_INTELLIGENCE_ENGINE.md)                   | Climate, season, vegetation, sky         |
| [Human Experience Intelligence Engine](HUMAN_EXPERIENCE_INTELLIGENCE_ENGINE.md)             | Emotion, scale, inclusão visual          |
| [Behavioral Intelligence Engine](BEHAVIORAL_INTELLIGENCE_ENGINE.md)                         | Flow, occupancy, entourage activity      |
| [Creativity & Innovation Intelligence Engine](CREATIVITY_INNOVATION_INTELLIGENCE_ENGINE.md) | Concept exploration frames               |
| [Communication Intelligence Engine](COMMUNICATION_INTELLIGENCE_ENGINE.md)                   | Story Graph, captions, deliverables      |
| [Digital Twin Intelligence Engine](DIGITAL_TWIN_INTELLIGENCE_ENGINE.md)                     | T2 operational viz, asset truth          |
| [Simulation Intelligence Engine](SIMULATION_INTELLIGENCE_ENGINE.md)                         | Daylight/energy overlay intent           |
| [Construction Intelligence Engine](CONSTRUCTION_INTELLIGENCE_ENGINE.md)                     | Site phase, logistics viz                |
| [Knowledge Graph](KNOWLEDGE_GRAPH.md)                                                       | Visual Knowledge Graph storage           |
| [Orchestration Intelligence Engine](ORCHESTRATION_INTELLIGENCE_ENGINE.md)                   | ENG-60 registry, Visualization Session   |

### 19.2 Ownership matrix

| Topic                                     | Owner                |
| ----------------------------------------- | -------------------- |
| Material science & spec                   | MIE                  |
| Lighting phenomenon & comfort             | LTIE                 |
| **Visual representation & render intent** | **AVIE**             |
| Narrative & audience packaging            | COMIE                |
| Geometry & model handoff                  | RIE                  |
| Parametric camera/generation              | GHIE                 |
| Human emotion & perception target         | HXIE                 |
| **Visual Knowledge Graph schema**         | **AVIE** (stored KG) |
| Story Graph schema                        | COMIE                |

### 19.3 Handoff contract

| AVIE artifact                   | Consumer                           |
| ------------------------------- | ---------------------------------- |
| ArchViz Intelligence Report     | COMIE — decks, proposals           |
| Visual Narrative + frames       | COMIE — Presentation Strategy      |
| Image Review + Rendering Report | DIE — design approval evidence     |
| Operational viz intent          | DTIE — T2 dashboard                |
| Hero frames                     | CIIE — concept validation feedback |

---

## 20. Epílogo

O ArchViz Intelligence Engine existe para que **cada imagem do PE AI Studio seja argumento visual** — não decoração.

Quando um investidor vê o hero shot, deve **compreender escala e valor**. Quando um júri vê a sequência, deve **seguir a inteligência do concepto**. Quando um engenheiro vê o detalhe, deve **reconhecer a decisão material**. Quando um utilizador vê o interior, deve **antecipar experiência**.

A visualização **nunca** começa no botão render. Começa na **pergunta**, passa pelo **Knowledge Graph**, atravessa **material e luz com honestidade**, e só então **merece pixels**.

> _"A melhor visualização não é a mais bonita. É aquela que comunica com precisão a inteligência do projeto."_

---

## Document History

| Version | Date       | Author             | Changes                                      |
| ------- | ---------- | ------------------ | -------------------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial ArchViz Intelligence Engine — ENG-60 |

## Related Documents

| Document                                                                                    | Relationship                                     |
| ------------------------------------------------------------------------------------------- | ------------------------------------------------ |
| [Communication Intelligence Engine](COMMUNICATION_INTELLIGENCE_ENGINE.md)                   | Downstream — Story Graph, captions, deliverables |
| [Rhino Intelligence Engine](RHINO_INTELLIGENCE_ENGINE.md)                                   | Upstream — geometry handoff                      |
| [Material Intelligence Engine](MATERIAL_INTELLIGENCE_ENGINE.md)                             | Upstream — material truth                        |
| [Lighting Intelligence Engine](LIGHTING_INTELLIGENCE_ENGINE.md)                             | Upstream — lighting truth                        |
| [Human Experience Intelligence Engine](HUMAN_EXPERIENCE_INTELLIGENCE_ENGINE.md)             | Upstream — emotion, scale                        |
| [Creativity & Innovation Intelligence Engine](CREATIVITY_INNOVATION_INTELLIGENCE_ENGINE.md) | Parallel — concept exploration viz               |
| [Digital Twin Intelligence Engine](DIGITAL_TWIN_INTELLIGENCE_ENGINE.md)                     | Parallel — operational viz T2                    |
| [Knowledge Graph](KNOWLEDGE_GRAPH.md)                                                       | Visual Knowledge Graph storage                   |
| [Orchestration Intelligence Engine](ORCHESTRATION_INTELLIGENCE_ENGINE.md)                   | ENG-60 registry                                  |
| [AI Stack Index](AI_STACK_INDEX.md)                                                         | Stack position                                   |

## Reasoning Pipeline

```
Project question + RIE model + MIE + LTIE + HXIE + COMIE narrative
    → Visualization Profile + Visual Knowledge Graph
    → Camera + Lighting + Material + Rendering Strategy
    → Visual Narrative → render execution → Image Review
    → ArchViz Intelligence Report → COMIE · DIE · DTIE
```
