# Lighting Intelligence Engine

## Motor de Inteligência de Iluminação — PE AI Studio

| Field             | Value                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**   | LTIE-PEAI-2026                                                                                                                                                                                                                                                                                                                                                                                                                |
| **Version**       | 1.0                                                                                                                                                                                                                                                                                                                                                                                                                           |
| **Status**        | **Active — Official Lighting Reasoning Authority**                                                                                                                                                                                                                                                                                                                                                                            |
| **Owner**         | Chief AI Architect                                                                                                                                                                                                                                                                                                                                                                                                            |
| **Registry ID**   | **ENG-19**                                                                                                                                                                                                                                                                                                                                                                                                                    |
| **Parent**        | [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) · perceptual-environmental cognition layer                                                                                                                                                                                                                                                                                                                          |
| **Dependencies**  | [Environmental Intelligence Engine](ENVIRONMENTAL_INTELLIGENCE_ENGINE.md) · [Site Intelligence Engine](SITE_INTELLIGENCE_ENGINE.md) · [Spatial Intelligence Engine](SPATIAL_INTELLIGENCE_ENGINE.md) · [Material Intelligence Engine](MATERIAL_INTELLIGENCE_ENGINE.md) · [Domain Intelligence Architecture](DOMAIN_INTELLIGENCE_ARCHITECTURE.md) · [Context Engine](CONTEXT_ENGINE.md) · [Knowledge Graph](KNOWLEDGE_GRAPH.md) |
| **Downstream**    | [Sustainability Intelligence Engine](SUSTAINABILITY_INTELLIGENCE_ENGINE.md) · [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md) · [Design Language Intelligence Engine](DESIGN_LANGUAGE_INTELLIGENCE_ENGINE.md) · [Engineering Intelligence Engine](ENGINEERING_INTELLIGENCE_ENGINE.md) · [Behavioral Intelligence Engine](BEHAVIORAL_INTELLIGENCE_ENGINE.md)                                                       |
| **Last Reviewed** | 2026-07-23                                                                                                                                                                                                                                                                                                                                                                                                                    |
| **Horizon**       | Permanent                                                                                                                                                                                                                                                                                                                                                                                                                     |
| **Nature**        | **Lighting reasoning specification** — no code, no luminaire catalog, no photometric file export                                                                                                                                                                                                                                                                                                                              |

**Autoridade:** Este documento define **como o PE AI Studio compreende a luz** — fenómeno físico, arquitectónico, ambiental, funcional, emocional e computacional — para apoiar **decisões inteligentes de projecto**. Governa **todo raciocínio sobre iluminação natural e artificial** do PE AI Studio.

**Filosofia central:**

> **Luz como fenómeno, não fixture.**  
> Compreender sol, céu, reflexão, conforto e narrativa — luminárias são **instâncias**.  
> Render e simulação são **inteligência semântica** — não substituem software.

**Distinção inviolável:**

| Motor                                   | Pergunta                                     | Papel                                               |
| --------------------------------------- | -------------------------------------------- | --------------------------------------------------- |
| **Environmental Intelligence Engine**   | _Qual o clima e céu regional?_               | Climatologia, solar regional, daylight availability |
| **Site Intelligence Engine**            | _Como o sol incide no terreno?_              | Solar path parcela, orientação, sombreamento site   |
| **Lighting Intelligence Engine**        | _Como a luz comporta-se e serve o projecto?_ | Natural + artificial, conforto, estratégia, render  |
| **Spatial Intelligence Engine**         | _Como zonas organizam conforto?_             | Comfort Profile espacial — consome LTIE             |
| **Sustainability Intelligence Engine**  | _Qual performance energética da luz?_        | Consumo, WELL Light — consome LTIE                  |
| **Design Language Intelligence Engine** | _Como luz expressa linguagem?_               | Spatial DNA — luz dramática vs difusa               |
| **Engineering Intelligence Engine**     | _Como especificar luminotécnica?_            | Lighting Specification executiva                    |

Lighting Intelligence **raciocina luz**. Não é motor luminotécnico de catálogo. Não substitui lighting designer certificado.

**O que este documento NÃO é:**

- Não é catálogo de luminárias ou fabricantes
- Não executa Radiance, Dialux, Relux ou simulação física real
- Não exporta IES, LDT ou ficheiros HDR — **semântica cognitiva**
- Não duplica [Environmental Intelligence Engine](ENVIRONMENTAL_INTELLIGENCE_ENGINE.md) — clima regional
- Não duplica [Site Intelligence Engine](SITE_INTELLIGENCE_ENGINE.md) — implantação parcela
- Não implementa shaders — **Rendering Intelligence** = intent PBR/lighting setup

**Expansibilidade:** Novos contextos (e.g. metaverso, AR) → **Lighting Context registry** — LTX-XX amendment.

---

## Official Artifacts

| Artefacto                        | Definição                                                                     |
| -------------------------------- | ----------------------------------------------------------------------------- |
| **Lighting Profile**             | Perfil luz projecto — natural, artificial, métricas, constraints por zona     |
| **Lighting Strategy**            | Estratégia iluminação — prioridades, day/night, circadian, cenográfica        |
| **Lighting Simulation**          | Simulação cognitiva — cenários lux, sol, sombra, reflexão — intent simulação  |
| **Lighting Session**             | Sessão activa iluminação — projecto, análises, cenários em curso              |
| **Lighting Analysis**            | Análise consolidada — natural, artificial, mix, riscos glare                  |
| **Visual Comfort Report**        | Relatório conforto visual — UGR, uniformity, daylight, circadian              |
| **Lighting Specification**       | Especificação cognitiva — tipo, CCT, CRI, fluxo, controlo — EIE input         |
| **Lighting Optimization**        | Optimização — energia, conforto, custo, narrativa — trade-offs                |
| **Lighting Scenario**            | Cenário luz — dia/noite/evento/museografia — mood + métricas                  |
| **Lighting Intelligence Report** | Relatório consolidado — entrega oficial Design · Engineering · Sustainability |

**Pipeline:**

```
Briefing + Domain + Environmental + Site context
    → Lighting Intelligence
    → Lighting Strategy + Lighting Profile
    → Lighting Analysis + Lighting Simulation
    → Visual Comfort Report + Lighting Scenario(s)
    → Lighting Optimization + Lighting Specification
    → Lighting Intelligence Report
    → Sustainability · Spatial · DLIE · Engineering
```

---

## 1. Mission

O Lighting Intelligence Engine existe para **raciocinar sobre luz em qualquer contexto arquitectónico** — residencial a urbano, hospitalar a promocional, museografia a paisagismo, fotografia a renderização — integrando **física óptica**, **experiência humana** e **decisão de projecto**.

A missão não é dimensionar luminárias com precisão de software. É **modelar fenómenos luminosos**, **avaliar conforto e narrativa**, **optimizar estratégia** e **entregar** recomendações rastreáveis para decisão humana e especificação downstream.

**Entregáveis cognitivos:**

- Lighting Strategy + Lighting Profile
- Lighting Analysis + Lighting Simulation
- Visual Comfort Report + Lighting Scenario(s)
- Lighting Optimization + Lighting Specification
- Lighting Intelligence Report

**Domínios compreendidos:**

Sol · céu · luz natural · luz artificial · circadian lighting · HDRI · reflexão · refração · difusão · temperatura de cor · CRI · CCT · lux · lúmens · candela · UGR · eficiência energética · LED · OLED · fibra óptica · DALI · DMX · cenografia · museografia · promocional · hospitalar · comercial · corporativo · residencial · urbano · paisagístico · fotografia · cinematografia · renderização · Rhino Render · Enscape · V-Ray · Corona · Unreal Engine

---

## 2. Lighting Principles

| #         | Princípio               | Significado                                    |
| --------- | ----------------------- | ---------------------------------------------- |
| **LtP1**  | **Light as phenomenon** | Luz antes de fixture — sol, céu, superfície    |
| **LtP2**  | **Natural first**       | Daylight strategy antes de artificial overload |
| **LtP3**  | **Human centric**       | Conforto visual, circadiano, emocional         |
| **LtP4**  | **Context calibrates**  | Hospital ≠ estande ≠ museu — Domain weights    |
| **LtP5**  | **Material interacts**  | Reflexão, absorção — MIE surfaces              |
| **LtP6**  | **Scenario thinking**   | Dia, noite, evento, manutenção                 |
| **LtP7**  | **Energy honest**       | Eficiência declarada — SUSIE rollup            |
| **LtP8**  | **Render = intent**     | Digital light reflecte decisão física          |
| **LtP9**  | **No fixture catalog**  | Classe luminária — instância opcional          |
| **LtP10** | **Human specifies**     | IA recomenda — lighting designer assina        |

---

## 3. Natural Lighting

**Função:** Luz natural — sol, céu, geometria, materiais.

### 3.1 Natural light sources

| Fonte                | MIE/ENVIE link                                 |
| -------------------- | ---------------------------------------------- |
| **Sun**              | Posição, altitude, azimuth — Site Solar Report |
| **Sky**              | Céu claro, nublado, overcast — ENVIE climate   |
| **Diffuse sky**      | Difusão hemisférica                            |
| **Reflected light**  | Ground, water, adjacent buildings              |
| **Inter-reflection** | Interior bounce — Material reflectance MIE     |

### 3.2 Daylight metrics (cognitive)

| Métrica               | Uso                       |
| --------------------- | ------------------------- |
| **Daylight factor**   | Conceptual adequacy       |
| **Lux levels**        | Zona por uso — norma hint |
| **Uniformity**        | Visual comfort            |
| **Glare risk**        | Direct sun, specular      |
| **Depth of daylight** | Penetração interior       |
| **View out**          | WELL / qualidade espacial |

### 3.3 Orientation & geometry

Site orientation + Spatial zoning → Lighting Analysis natural component. CDIE parametric shading fields — intent link.

### 3.4 HDRI semantics

HDRI = **environment light representation** — cognitive mapping: sun position, sky dome, exposure intent — não ficheiro .hdr export.

---

## 4. Artificial Lighting

**Função:** Luz artificial — tecnologia, controlo, distribuição.

### 4.1 Artificial light classes

| Classe                 | Aplicação                              |
| ---------------------- | -------------------------------------- |
| **LED**                | General, accent, linear, tunable white |
| **OLED**               | Thin, display, premium accent          |
| **Fiber optic**        | Remote source, museum, wet locations   |
| **Fluorescent legacy** | Retrofit context — decline             |
| **Halogen legacy**     | Accent legacy — efficiency flag        |

### 4.2 Photometric concepts

| Conceito         | Definição cognitiva                        |
| ---------------- | ------------------------------------------ |
| **Lumen (lm)**   | Fluxo luminoso total                       |
| **Candela (cd)** | Intensidade direccional                    |
| **Lux (lx)**     | Iluminância incidente — lm/m²              |
| **CCT**          | Correlated color temperature — K           |
| **CRI / Ra**     | Color rendering index                      |
| **TM-30**        | Advanced color fidelity — quando relevante |
| **UGR**          | Unified Glare Rating — discomfort          |
| **Efficacy**     | lm/W — energy                              |

### 4.3 Control systems

| Sistema                 | Uso                           |
| ----------------------- | ----------------------------- |
| **DALI**                | Dimming, addressing, building |
| **DMX**                 | Cenografia, evento, fachada   |
| **0-10V / PWM**         | Simple dimming                |
| **Wireless**            | Retrofit, residential         |
| **Daylight harvesting** | Sensor + dim — SUSIE link     |
| **Circadian tuning**    | CCT schedule — §5             |

### 4.4 Fixture as instance

Lighting Specification declara **class + performance** — marca = instância overlay opcional — LtP9.

---

## 5. Human Lighting

**Função:** Luz e **ser humano** — conforto, saúde, emoção, comportamento.

### 5.1 Human dimensions

| Dimensão               | Análise                                  |
| ---------------------- | ---------------------------------------- |
| **Visual task**        | Leitura, cirurgia, retail, circulação    |
| **Circadian lighting** | Melanopic, CCT schedule, WELL L03        |
| **Emotional response** | Intimidade, grandiosidade, tensão — DLIE |
| **Age & vision**       | Hospital elderly, escola — Domain        |
| **Behavioral**         | Permanência, fluxo — BIE link            |
| **Accessibility**      | Contraste, wayfinding                    |

### 5.2 Circadian strategy

Lighting Strategy declara quando circadian é **critical** (hospital, escritório WELL) vs **optional** (estande evento).

### 5.3 Visual Comfort Report

Visual Comfort Report consolida UGR, glare, uniformity, flicker risk, circadian adequacy.

---

## 6. Architectural Lighting

**Função:** Luz como **projecto arquitectónico** — interior, fachada, tecto, narrativa.

### 6.1 Architectural lighting layers

| Camada                        | Função                         |
| ----------------------------- | ------------------------------ |
| **Ambient**                   | Base illuminance               |
| **Task**                      | Trabalho, bancada, consultório |
| **Accent**                    | Destaque, arte, produto        |
| **Decorative**                | Fixture as object              |
| **Architectural integration** | Slot, cove, uplight, wash      |

### 6.2 Domain typologies

| Domínio                | Prioridade luz                              |
| ---------------------- | ------------------------------------------- |
| **Hospitalar**         | Task, circadian, UGR strict, night corridor |
| **Museografia**        | Accent, UV control, fiber, narrative        |
| **Promocional**        | Drama, DMX, brand color, Instagram moment   |
| **Comercial / retail** | Merchandising, CRI high, flexibility        |
| **Corporativo**        | Daylight + task, video call glare           |
| **Residencial**        | Intimacy, layers, dimming                   |
| **Educacional**        | Daylight, glare control, board lux          |
| **Industrial**         | Safety lux, uniformity                      |

### 6.3 Integration with Spatial DNA

DLIE Spatial DNA **Light** dimension — dramático vs difuso — LTIE quantifica e valida.

### 6.4 Material-light interaction

MIE optical properties — reflectance, transparency, gloss — Lighting Analysis bounce and glare.

---

## 7. Urban Lighting

**Função:** Iluminação **urbana e paisagística** — exterior, fachada, via, parque.

### 7.1 Urban lighting scope

| Escopo               | Análise                                |
| -------------------- | -------------------------------------- |
| **Street & pathway** | Safety, spacing, pole height           |
| **Facade lighting**  | Graffiti vs heritage — Regulatory hint |
| **Landscape**        | Tree uplight, path, water feature      |
| **Light pollution**  | Upward light, dark sky — ENVIE         |
| **Public realm**     | Plazas, wayfinding                     |
| **Event urban**      | Temporary DMX fachada                  |

### 7.2 Dark sky & ecology

Environmental + Regulatory context — upward flux minimization — Lighting Strategy flag.

### 7.3 Safety vs ambiance

Urban Lighting Scenario — night safety lux vs residential annoyance trade-off.

---

## 8. Lighting Simulation

**Função:** **Lighting Simulation** — raciocínio simulado, não software execution.

**Coordenação meta:** Domain slice → [Simulation Intelligence Engine](SIMULATION_INTELLIGENCE_ENGINE.md) (ENG-23) — tier policy unificada, conflitos daylight/energy.

### 8.1 Simulation types (cognitive)

| Tipo                  | Output                             |
| --------------------- | ---------------------------------- |
| **Solar study**       | Shadow, penetration, seasons       |
| **Daylight map**      | Zone lux conceptual                |
| **Artificial layout** | Fixture zones, uniformity estimate |
| **Mixed mode**        | Day + artificial supplement        |
| **Glare study**       | Risk zones, mitigation             |
| **Energy load**       | W/m² lighting — SUSIE input        |

### 8.2 Simulation honesty

Lighting Simulation declara **method tier**:

| Tier                  | Significado                       |
| --------------------- | --------------------------------- |
| **Conceptual**        | Rules of thumb, orientation       |
| **Analytical intent** | Requires external tool validation |
| **Validated**         | Human attached software results   |

LtR10 — never claim precision without tier.

### 8.3 Parametric link

CDIE/GH — sun vector fields, shading optimization — Lighting Simulation intent.

---

## 9. Rendering Intelligence

**Função:** Luz **digital** — Rhino Render, Enscape, V-Ray, Corona, Unreal — semântica.

### 9.1 Rendering light semantics

| Elemento                     | Physical link               |
| ---------------------------- | --------------------------- |
| **Sun / directional**        | Solar study                 |
| **HDRI environment**         | Sky + bounce                |
| **Area / panel light**       | Window, softbox             |
| **Spot / IES intent**        | Accent fixture class        |
| **Emissive material**        | OLED, screen, signage — MIE |
| **Exposure / EV**            | Mood — not lie physics      |
| **Color temperature render** | CCT match                   |

### 9.2 Platform awareness

| Engine             | LTIE role                           |
| ------------------ | ----------------------------------- |
| **Rhino Render**   | Sun, environment, material emission |
| **Enscape**        | Real-time sun, artificial fill      |
| **V-Ray / Corona** | HDRI, light mix, IES intent         |
| **Unreal Engine**  | Lumen, baked, cinematic             |

LTIE **não exporta** scene files — **Lighting Scenario** + render brief for human/visualization.

### 9.3 Photography & cinematography

Lighting Scenario — key, fill, rim — narrative for ArchViz and promotional stand documentation.

---

## 10. Lighting Optimization

**Função:** **Lighting Optimization** — balance targets.

### 10.1 Optimization targets

| Target                   | Lever                          |
| ------------------------ | ------------------------------ |
| **Reduce energy**        | Daylight, efficacy, controls   |
| **Improve comfort**      | UGR, uniformity                |
| **Enhance narrative**    | Accent redistribution          |
| **Reduce fixture count** | Integrated architectural light |
| **Circadian compliance** | Tunable schedule               |
| **Cost**                 | Cost IE — fixture class swap   |
| **Maintenance**          | LED life, access               |

### 10.2 Trade-off structure

Lighting Optimization documenta **A vs B** — e.g. more daylight vs more HVAC load — cross-engine honesty.

### 10.3 Lighting Scenario variants

Optimization produces alternative **Lighting Scenarios** — human selects — LtP10.

---

## 11. Energy Performance

**Função:** Performance energética iluminação — input SUSIE.

### 11.1 Energy metrics

| Métrica                    | Fonte               |
| -------------------------- | ------------------- |
| **Lighting power density** | W/m² por zona       |
| **LPD vs code**            | Regulatory hint     |
| **Controls savings**       | Occupancy, daylight |
| **Operating hours**        | Domain schedule     |
| **Renewable offset**       | SUSIE Energy Report |

### 11.2 Distinção LTIE vs SUSIE

| LTIE                                | SUSIE                      |
| ----------------------------------- | -------------------------- |
| Lighting strategy, loads conceptual | Building energy rollup     |
| Visual Comfort Report               | Comfort Report aggregate   |
| Efficacy by class                   | Carbon / kWh project total |

SUSIE **consome** LTIE energy inputs — não duplica glare analysis.

---

## 12. Visual Comfort

**Função:** **Visual Comfort Report** — conforto visual oficial.

### 12.1 Comfort dimensions

| Dimensão                 | Métrica / critério               |
| ------------------------ | -------------------------------- |
| **Illuminance adequacy** | Lux vs task                      |
| **Uniformity**           | Min/avg ratio                    |
| **Glare**                | UGR, direct sun                  |
| **Flicker**              | LED driver quality flag          |
| **Color quality**        | CRI, CCT appropriateness         |
| **Daylight access**      | WELL, LEED daylight credits hint |
| **View & contrast**      | Wayfinding, accessibility        |
| **Circadian**            | Melanopic equivalent hint        |

### 12.2 Certification linkage

Visual Comfort Report → CERTIE WELL Light, LEED EQ daylight — evidence structure — não certifica.

### 12.3 Spatial handoff

Comfort Profile (SPIE) **consome** Visual Comfort Report por zona.

---

## 13. Lighting Strategy

**Função:** **Lighting Strategy** — decisão estratégica projecto.

### 13.1 Strategy components

| Componente                | Conteúdo                                    |
| ------------------------- | ------------------------------------------- |
| **Philosophy**            | Natural-first, dramatic, neutral, circadian |
| **Day / night**           | Priority modes                              |
| **Domain drivers**        | Museu vs hospital                           |
| **Control approach**      | DALI, manual, scene                         |
| **Budget tier**           | Cost IE alignment                           |
| **Sustainability target** | LPD, dark sky                               |
| **Render deliverables**   | Scenarios for client                        |
| **Exclusions**            | What LTIE does not size                     |

### 13.2 Lighting Profile

Lighting Profile instancia Strategy por **zona** — natural, artificial, target lux, CCT, notes.

### 13.3 Design Language alignment

Strategy valida contra DLIE Spatial DNA Light — conflict → Orchestration flag.

---

## 14. Workflow

**Função:** Workflow oficial Lighting Intelligence.

### 14.1 Lighting Session bootstrap

```
Orchestration activates ENG-19
    → Load ENVIE + Site + Domain + briefing
    → Lighting Strategy draft
    → Lighting Session active
```

### 14.2 Session phases

| Fase               | Output                             |
| ------------------ | ---------------------------------- |
| **1 — Strategy**   | Lighting Strategy                  |
| **2 — Natural**    | Solar/daylight — Lighting Analysis |
| **3 — Zoning**     | Lighting Profile per zone          |
| **4 — Artificial** | Layout intent, classes             |
| **5 — Simulation** | Lighting Simulation                |
| **6 — Comfort**    | Visual Comfort Report              |
| **7 — Scenarios**  | Lighting Scenario(s)               |
| **8 — Optimize**   | Lighting Optimization              |
| **9 — Specify**    | Lighting Specification             |
| **10 — Report**    | Lighting Intelligence Report       |

### 14.3 Gates

| Gate                             | Condição                                   |
| -------------------------------- | ------------------------------------------ |
| **G1 — Strategy declared**       | Lighting Strategy approved                 |
| **G2 — Major zones profiled**    | Lighting Profile complete                  |
| **G3 — Comfort reviewed**        | Visual Comfort Report — no red unmitigated |
| **G4 — Human lighting approval** | Designer / architect sign-off              |
| **G5 — Handoff**                 | EIE · SUSIE · SPIE receive                 |

### 14.4 Re-entry

Geometry change, material change, program change → partial or full re-analysis.

---

## 15. Rules

| ID        | Regra                                            |
| --------- | ------------------------------------------------ |
| **LtR1**  | Luz fenómeno — LtP1 — antes de fixture           |
| **LtR2**  | Natural lighting — sempre considerada — LtP2     |
| **LtR3**  | Visual Comfort Report — projectos ocupados       |
| **LtR4**  | Material reflectance — MIE source                |
| **LtR5**  | Domain typology — weights obrigatórios           |
| **LtR6**  | Lighting Simulation tier — declarado — LtR10     |
| **LtR7**  | Energy loads — SUSIE consumidor                  |
| **LtR8**  | Render intent — linked physical strategy         |
| **LtR9**  | Circadian — quando Domain critical               |
| **LtR10** | No false precision — simulation tier             |
| **LtR11** | UGR / glare — red flag mitigado ou waiver        |
| **LtR12** | Lighting Intelligence Report — consolidado único |
| **LtR13** | Fixture class — não marca — LtP9                 |
| **LtR14** | Urban — light pollution considered               |

---

## 16. Constraints

| Constraint                       | Descrição                                     |
| -------------------------------- | --------------------------------------------- |
| **No luminaire catalog**         | LtP9                                          |
| **No IES/LDT export**            | Semantic only                                 |
| **No Radiance/Dialux execution** | Cognitive simulation                          |
| **Human specification**          | LtP10                                         |
| **Engineering boundary**         | Circuit load calc — EIE + electrical engineer |
| **Regulatory minimum**           | Regulatory IE legal lux                       |
| **ENVIE boundary**               | Regional climate — not zone lux               |
| **Constitution**                 | Knowledge before geometry                     |
| **Re-entrant**                   | Design iterations                             |
| **Evidence when claimed**        | Validated tier requires attachment            |

---

## 17. Anti-Patterns

| Anti-pattern                | Perigo                | Correção          |
| --------------------------- | --------------------- | ----------------- |
| **Catalog lighting**        | Vendor lock-in        | LtP9              |
| **Render without strategy** | Pretty lie            | LtR8              |
| **Ignore natural light**    | Energy + comfort fail | LtP2              |
| **False lux precision**     | Liability             | LtR10             |
| **Glare ignored**           | WELL fail, discomfort | LtR11             |
| **Duplicate ENVIE sun**     | Conflict              | Distinction       |
| **Duplicate SUSIE energy**  | Double count          | LtR7              |
| **Fixture before program**  | Wrong layout          | Workflow order    |
| **CCT mismatch circadian**  | Health fail           | LtR9              |
| **Light pollution ignored** | Regulatory/ecology    | LtR14             |
| **Museum UV casual**        | Art damage            | Domain rules      |
| **DMX without scenario**    | Chaos on site         | Lighting Scenario |

---

## 18. Future Evolution

| Extension                    | Vision                      |
| ---------------------------- | --------------------------- |
| IES ingest overlay           | Instance validation         |
| Real-time Digital Twin light | Sensor feedback             |
| GH live sun + lux preview    | Parametric comfort          |
| BIM lighting sync            | Specification bidirectional |
| Metaverse / XR lighting      | LTX-XX registry             |
| AI glare detection on render | Validation assist           |
| Circadian personalization    | Occupant profile            |

**Frozen:** LtP1–10, LtR1–14, ENG-19, phenomenon-not-fixture, simulation tier honesty.

---

## 19. Integration

**Função:** Integração motores PE AI Studio.

### 19.1 Upstream

| Motor                                     | Provides                                       |
| ----------------------------------------- | ---------------------------------------------- |
| **Environmental Intelligence Engine**     | Climate, sky, daylight availability            |
| **Site Intelligence Engine**              | Solar path, orientation, site shadow           |
| **Spatial Intelligence Engine**           | Zoning, openings, Comfort Profile structure    |
| **Material Intelligence Engine**          | Reflectance, transparency, optical             |
| **Domain Intelligence Architecture**      | Typology lighting norms                        |
| **Design Philosophy Intelligence Engine** | Light as tectonic / phenomenological principle |
| **Context Engine / KG**                   | Briefing, brand light guidelines               |

### 19.2 Downstream

| Motor                                        | Receives                             |
| -------------------------------------------- | ------------------------------------ |
| **Sustainability Intelligence Engine**       | LPD, controls, Comfort Report inputs |
| **Spatial Intelligence Engine**              | Visual Comfort Report per zone       |
| **Behavioral Intelligence Engine**           | Emotional lighting, dwell points     |
| **Design Intelligence Engine**               | Lighting Recommendation — decisions  |
| **Design Language Intelligence Engine**      | Light narrative validation           |
| **Engineering Intelligence Engine**          | Lighting Specification               |
| **Certification Intelligence Engine**        | WELL Light, LEED daylight evidence   |
| **Cost Intelligence Engine**                 | Fixture class cost drivers           |
| **Computational Design Intelligence Engine** | Shading, opening optimization        |
| **Rhino Intelligence Engine**                | Render light setup semantics         |

### 19.3 Ownership matrix

| Topic                       | Owner                 |
| --------------------------- | --------------------- |
| Regional sun/climate        | ENVIE                 |
| Site solar geometry         | Site IE               |
| Light phenomenon & strategy | LTIE                  |
| Zone comfort rollup         | SPIE (consumes LTIE)  |
| Energy lighting total       | SUSIE (consumes LTIE) |
| Light as design language    | DLIE                  |
| Executive luminaire spec    | EIE                   |
| WELL Light credits map      | CERTIE                |

### 19.4 SUSIE comfort supersession

Visual comfort **science** = LTIE Visual Comfort Report. SUSIE Comfort Report = **building performance aggregate** including thermal, acoustic — consumes LTIE visual slice.

### 19.5 Pipeline

```
Context → Environmental → Site
    → Material + Lighting (ENG-18, ENG-19) parallel
    → Spatial (Comfort consumes LTIE)
    → Design → Engineering (Lighting Specification)
    → Sustainability (energy rollup) → Certification (Light credits)
```

---

## 20. Epílogo

_Chief AI Architect — PE AI Studio — 2026_

Luz não é watt numa ficha técnica. É **sol atravessando cortina**, **reflexo num piso de mármore**, **circadiano num quarto de hospital**, **DMX num estande que precisa de foto**, **HDRI que mente menos porque a estratégia foi honesta**.

O Lighting Intelligence Engine existe para que cada abertura, cada luminária, cada cena renderizada seja **informada pelo fenómeno** — natural e artificial — **sem catálogo morto**, **sem precisão falsa**, **com conforto humano no centro**.

A IA **estratégia, analisa, simula semanticamente, optimiza, especifica cognitivamente**. O lighting designer **dimensiona e assina**. O ocupante **vê e sente**.

**Fenómeno não fixture. Natural antes de artificial. Conforto sempre. Render com honestidade.**

---

## Document History

| Version | Date       | Author             | Changes                                       |
| ------- | ---------- | ------------------ | --------------------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Lighting Intelligence Engine — ENG-19 |

## Related Documents

| Document                                                                    | Relationship                           |
| --------------------------------------------------------------------------- | -------------------------------------- |
| [Environmental Intelligence Engine](ENVIRONMENTAL_INTELLIGENCE_ENGINE.md)   | Upstream — climate, sky                |
| [Site Intelligence Engine](SITE_INTELLIGENCE_ENGINE.md)                     | Upstream — solar site                  |
| [Sustainability Intelligence Engine](SUSTAINABILITY_INTELLIGENCE_ENGINE.md) | Downstream — energy, comfort aggregate |
| [Spatial Intelligence Engine](SPATIAL_INTELLIGENCE_ENGINE.md)               | Bidirectional — zones, comfort         |
| [Material Intelligence Engine](MATERIAL_INTELLIGENCE_ENGINE.md)             | Upstream — optical properties          |
| [Orchestration Intelligence Engine](ORCHESTRATION_INTELLIGENCE_ENGINE.md)   | ENG-19 registry                        |
| [ArchViz Intelligence Engine](ARCHVIZ_INTELLIGENCE_ENGINE.md)               | Downstream — render lighting strategy  |
| [AI Stack Index](AI_STACK_INDEX.md)                                         | Stack position                         |

## Reasoning Pipeline

```
Briefing + Environment + Site + Domain
    → Lighting Strategy + Profile
    → Analysis + Simulation + Visual Comfort
    → Scenarios + Optimization + Specification
    → Lighting Intelligence Report → Sustainability · Spatial · Engineering · DLIE
```
