# Acoustics Intelligence Engine

## Motor de Inteligência Acústica — PE AI Studio

| Field             | Value                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**   | ACOIE-PEAI-2026                                                                                                                                                                                                                                                                                                                                                                                                               |
| **Version**       | 1.0                                                                                                                                                                                                                                                                                                                                                                                                                           |
| **Status**        | **Active — Official Acoustics Reasoning Authority**                                                                                                                                                                                                                                                                                                                                                                           |
| **Owner**         | Chief AI Architect                                                                                                                                                                                                                                                                                                                                                                                                            |
| **Registry ID**   | **ENG-21**                                                                                                                                                                                                                                                                                                                                                                                                                    |
| **Parent**        | [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) · perceptual-environmental cognition layer                                                                                                                                                                                                                                                                                                                          |
| **Dependencies**  | [Environmental Intelligence Engine](ENVIRONMENTAL_INTELLIGENCE_ENGINE.md) · [Site Intelligence Engine](SITE_INTELLIGENCE_ENGINE.md) · [Spatial Intelligence Engine](SPATIAL_INTELLIGENCE_ENGINE.md) · [Material Intelligence Engine](MATERIAL_INTELLIGENCE_ENGINE.md) · [Domain Intelligence Architecture](DOMAIN_INTELLIGENCE_ARCHITECTURE.md) · [Context Engine](CONTEXT_ENGINE.md) · [Knowledge Graph](KNOWLEDGE_GRAPH.md) |
| **Downstream**    | [Sustainability Intelligence Engine](SUSTAINABILITY_INTELLIGENCE_ENGINE.md) · [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md) · [Behavioral Intelligence Engine](BEHAVIORAL_INTELLIGENCE_ENGINE.md) · [Engineering Intelligence Engine](ENGINEERING_INTELLIGENCE_ENGINE.md) · [Regulatory Intelligence Engine](REGULATORY_INTELLIGENCE_ENGINE.md)                                                                 |
| **Last Reviewed** | 2026-07-23                                                                                                                                                                                                                                                                                                                                                                                                                    |
| **Horizon**       | Permanent                                                                                                                                                                                                                                                                                                                                                                                                                     |
| **Nature**        | **Acoustics reasoning specification** — no code, no acoustic product catalog, no ODE/BEM file export                                                                                                                                                                                                                                                                                                                          |

**Autoridade:** Este documento define **como o PE AI Studio compreende o som** — propagação, reverberação, isolamento, inteligibilidade, paisagem sonora e impacto sobre conforto, comunicação e percepção espacial — para apoiar **decisões inteligentes de projecto**. Governa **todo raciocínio acústico arquitectónico e urbano** do PE AI Studio.

**Filosofia central:**

> **Som como fenómeno, não produto.**  
> Compreender propagação, percepção e performance — materiais acústicos são **classes**.  
> Simulação é **inteligência semântica** — não substitui acústico certificado nem software.

**Distinção inviolável:**

| Motor                                  | Pergunta                               | Papel                                          |
| -------------------------------------- | -------------------------------------- | ---------------------------------------------- |
| **Environmental Intelligence Engine**  | _Qual o contexto ambiental regional?_  | Clima, ecologia — ruído regional hint          |
| **Site Intelligence Engine**           | _Quais exposições no terreno?_         | Ruído via, aeroporto, vizinhos — site exposure |
| **Material Intelligence Engine**       | _Como material absorve/transmite som?_ | Propriedades acústicas classe — MIE            |
| **Acoustics Intelligence Engine**      | _Como o som comporta-se no projecto?_  | Propagação, RT, STC, STI, soundscape           |
| **Spatial Intelligence Engine**        | _Como zonas organizam conforto?_       | Comfort Profile — consome ACOIE                |
| **Sustainability Intelligence Engine** | _Qual conforto acústico edificação?_   | WELL Sound — consome ACOIE                     |
| **Regulatory Intelligence Engine**     | _O que a lei exige?_                   | Limites legais ruído — compliance              |
| **Engineering Intelligence Engine**    | _Como especificar acusticamente?_      | Acoustic Specification executiva               |

Acoustics Intelligence **raciocina som**. Não é catálogo de painéis. Não substitui engenheiro acústico certificado.

**O que este documento NÃO é:**

- Não é catálogo de painéis acústicos ou fabricantes
- Não executa ODEON, EASE, CATT, INSUL ou BEM/FDTD real
- Não exporta ficheiros de simulação — **semântica cognitiva**
- Não duplica [Material Intelligence Engine](MATERIAL_INTELLIGENCE_ENGINE.md) — propriedades material classe
- Não duplica [Regulatory Intelligence Engine](REGULATORY_INTELLIGENCE_ENGINE.md) — limites legais
- Não dimensiona HVAC — ruído mecânico como input, não projecto MEP

**Expansibilidade:** Novos tipologias ou normas → **Acoustic Context registry** — ACX-XX amendment.

---

## Official Artifacts

| Artefacto                         | Definição                                                                     |
| --------------------------------- | ----------------------------------------------------------------------------- |
| **Acoustic Profile**              | Perfil acústico projecto — zonas, targets, métricas, constraints              |
| **Acoustic Strategy**             | Estratégia acústica — prioridades, soundscape, isolamento, absorção           |
| **Acoustic Session**              | Sessão activa acústica — projecto, análises, simulações em curso              |
| **Acoustic Simulation**           | Simulação cognitiva — RT, níveis, isolamento, STI — intent simulação          |
| **Noise Analysis**                | Análise ruído — fontes, caminhos, urbano, industrial, vizinhança              |
| **Speech Intelligibility Report** | Relatório inteligibilidade fala — STI, ALcons, distância crítica              |
| **Acoustic Specification**        | Especificação cognitiva — assemblies, materiais, targets — EIE input          |
| **Acoustic Optimization**         | Optimização — RT, isolamento, custo, área — trade-offs                        |
| **Soundscape Report**             | Relatório paisagem sonora — qualitativo + quantitativo, urbano/interior       |
| **Acoustic Intelligence Report**  | Relatório consolidado — entrega oficial Design · Engineering · Sustainability |

**Pipeline:**

```
Briefing + Domain + Environmental + Site context
    → Acoustics Intelligence
    → Acoustic Strategy + Acoustic Profile
    → Noise Analysis + Acoustic Simulation
    → Speech Intelligibility Report + Soundscape Report
    → Acoustic Optimization + Acoustic Specification
    → Acoustic Intelligence Report
    → Sustainability · Spatial · Behavioral · Engineering · Regulatory
```

---

## 1. Mission

O Acoustics Intelligence Engine existe para **raciocinar sobre som em qualquer ambiente construído** — auditório a estande, hospital a aeroporto, templo a centro de convenções — integrando **física acústica**, **percepção humana** e **decisão arquitectónica**.

A missão não é calcular RT60 com precisão de software. É **modelar comportamento sonoro**, **avaliar conforto e comunicação**, **optimizar estratégia** e **entregar** recomendações rastreáveis para decisão humana e especificação downstream.

**Entregáveis cognitivos:**

- Acoustic Strategy + Acoustic Profile
- Noise Analysis + Acoustic Simulation
- Speech Intelligibility Report + Soundscape Report
- Acoustic Optimization + Acoustic Specification
- Acoustic Intelligence Report

**Domínios compreendidos:**

Propagação sonora · reverberação · absorção · difusão · isolamento · transmissão · inteligibilidade da fala · ruído urbano · ruído industrial · vibrações · conforto acústico · auditórios · teatros · cinemas · hospitais · escolas · restaurantes · escritórios · aeroportos · estações · hotéis · templos · centros de convenções · estandes · museus · salas de reunião · paisagem sonora · normas internacionais · materiais acústicos · simulação acústica

---

## 2. Acoustic Principles

| #         | Princípio                   | Significado                                 |
| --------- | --------------------------- | ------------------------------------------- |
| **AcP1**  | **Sound as phenomenon**     | Onda, energia, percepção — antes de produto |
| **AcP2**  | **Zone-based thinking**     | Cada espaço — target acústico próprio       |
| **AcP3**  | **Human perception first**  | Conforto, inteligibilidade, privacidade     |
| **AcP4**  | **Context calibrates**      | Auditório ≠ open office ≠ estande           |
| **AcP5**  | **Material informs**        | Absorção, massa — MIE classes               |
| **AcP6**  | **Source-path-receiver**    | Modelo universal análise ruído              |
| **AcP7**  | **Soundscape matters**      | Qualidade sonora, não só dB(A)              |
| **AcP8**  | **Simulation tier honesty** | Conceptual vs validated — declarado         |
| **AcP9**  | **No product catalog**      | Classe acústica — instância opcional        |
| **AcP10** | **Human specifies**         | IA recomenda — acústico assina              |

---

## 3. Sound Intelligence

**Função:** Fundamentos **físicos** do som — base cognitiva.

### 3.1 Sound propagation

| Conceito                       | Aplicação projecto                    |
| ------------------------------ | ------------------------------------- |
| **Sound pressure level (SPL)** | dB — nível relativo                   |
| **Frequency / octave bands**   | 125 Hz–4 kHz speech critical          |
| **Direct vs reflected**        | Early reflections, late reverberation |
| **Diffraction & refraction**   | Obstacles, temperature gradients      |
| **Distance attenuation**       | Point source spread                   |
| **Room modes**                 | Low frequency — large volumes         |

### 3.2 Key acoustic metrics

| Métrica         | Significado                      |
| --------------- | -------------------------------- |
| **RT60 / T60**  | Reverberation time — decay 60 dB |
| **EDT**         | Early decay time — perception    |
| **C50 / C80**   | Clarity — speech/music           |
| **D50**         | Definition                       |
| **STI / STIPA** | Speech Transmission Index        |
| **NC / NR**     | Noise criteria curves            |
| **Rw / STC**    | Weighted sound reduction index   |
| **DnT,w**       | Standardized level difference    |
| **IIC / Ln,w**  | Impact sound — floors            |

### 3.3 Vibration linkage

Structure-borne sound — floors, MEP, rail — Noise Analysis flag + engineering coordination — não projecto estrutural.

---

## 4. Human Perception

**Função:** Som e **experiência humana** — conforto, comunicação, emoção.

### 4.1 Perceptual dimensions

| Dimensão                   | Análise                                    |
| -------------------------- | ------------------------------------------ |
| **Speech intelligibility** | STI, distance, noise floor                 |
| **Privacy**                | Masking, partition performance             |
| **Annoyance**              | Tonal, intermittent, low-frequency         |
| **Spatial perception**     | Enclosure, direction, intimacy             |
| **Alert audibility**       | Hospital, safety — Domain critical         |
| **Concentration**          | Office, school — distraction               |
| **Emotional quality**      | Temple silence, restaurant buzz — BIE link |

### 4.2 Speech Intelligibility Report

Speech Intelligibility Report consolida STI targets, critical distances, PA requirements, hearing loop hint — por zona.

### 4.3 Behavioral linkage

[Behavioral Intelligence Engine](BEHAVIORAL_INTELLIGENCE_ENGINE.md) — dwell, stress, wayfinding audio — consome Soundscape Report.

---

## 5. Architectural Acoustics

**Função:** Acústica **interior arquitectónica** — salas, edifícios, tipologias.

### 5.1 Typology targets (conceptual ranges)

| Tipologia                       | Prioridade acústica                             |
| ------------------------------- | ----------------------------------------------- |
| **Auditório / teatro / cinema** | RT, STI, isolation, NC backstage                |
| **Hospital**                    | Privacy, alarm audibility, night corridor       |
| **Escola**                      | Speech intelligibility classroom, gym isolation |
| **Restaurante**                 | Buzz control — not dead, not chaotic            |
| **Escritório**                  | Open plan masking, meeting privacy              |
| **Hotel**                       | Guest room isolation, corridor                  |
| **Museu**                       | Quiet galleries, HVAC silence                   |
| **Sala reunião**                | VC audio, privacy                               |
| **Templo**                      | Reverberance sacred vs speech                   |
| **Centro convenções**           | Divisibility, ballrooms, breakout               |
| **Estande promocional**         | Brand sound, bleed control, event peak          |

### 5.2 Room acoustic design elements

| Elemento                    | Função                          |
| --------------------------- | ------------------------------- |
| **Volume & proportion**     | Mode distribution               |
| **Absorption distribution** | Not only ceiling — walls, seats |
| **Diffusion**               | Scattering — auditoriums        |
| **Baffling / clouds**       | Large volumes                   |
| **Reflectors**              | Directed early energy           |
| **Seating rake**            | Sight + sound                   |
| **Stage / shell**           | Orchestra, theatre              |

### 5.3 Partition & floor-ceiling assemblies

Isolation between zones — Acoustic Profile declares **adjacency matrix** — STC/Rw targets.

---

## 6. Urban Acoustics

**Função:** Acústica **exterior e paisagem sonora**.

### 6.1 Urban noise sources

| Fonte                 | Contexto                   |
| --------------------- | -------------------------- |
| **Traffic**           | Road, rail — Site exposure |
| **Aircraft**          | Aeroporto — contour hint   |
| **Industrial**        | Factory, plant             |
| **Construction**      | Temporary — CONIE          |
| **Nightlife / event** | Promotional, mixed-use     |
| **Mechanical plant**  | Rooftop, courtyard         |

### 6.2 Soundscape Report

Soundscape Report documenta **qualidade sonora** — não só nível:

| Dimensão                 | Conteúdo                              |
| ------------------------ | ------------------------------------- |
| **Dominant sound marks** | Traffic, birds, water, silence        |
| **Temporal pattern**     | Day/night/event                       |
| **Positive soundscape**  | Water feature, acoustic design intent |
| **Negative exposure**    | Chronic annoyance zones               |
| **Facade strategy**      | Glazing, setback, barrier             |

### 6.3 Environmental linkage

ENVIE regional context + Site undesirable exposure → Noise Analysis exterior component.

---

## 7. Material Acoustics

**Função:** Materiais e **desempenho acústico** — consome MIE.

### 7.1 Material acoustic properties

| Propriedade                    | MIE / ACOIE                     |
| ------------------------------ | ------------------------------- |
| **Absorption coefficient (α)** | Class typical — frequency bands |
| **NRC / SAA**                  | Single-number absorption        |
| **Surface mass**               | Concrete, masonry — isolation   |
| **Damping**                    | Laminated, viscoelastic         |
| **Porosity**                   | Fibers, foams — class           |
| **Resonant panels**            | Tuned absorption                |
| **Glazing acoustic**           | Laminated, air gap              |

### 7.2 Acoustic material classes

Absorptive · diffusive · barrier · damping · floating floor · acoustic glazing · baffle · canopy — **class not brand** — AcP9.

### 7.3 Assembly thinking

Acoustic Specification = **assembly performance** — layer stack, not single product.

---

## 8. Acoustic Simulation

**Função:** **Acoustic Simulation** — raciocínio simulado.

**Coordenação meta:** Domain slice → [Simulation Intelligence Engine](SIMULATION_INTELLIGENCE_ENGINE.md) (ENG-23) — Performance Dashboard multi-domínio.

### 8.1 Simulation types (cognitive)

| Tipo                      | Output                          |
| ------------------------- | ------------------------------- |
| **RT estimation**         | Sabine/Eyring conceptual — zone |
| **Isolation check**       | Mass-law hint, assembly target  |
| **STI screening**         | Speech zone adequacy            |
| **Noise mapping**         | Source-path-receiver levels     |
| **Room mode screening**   | Low frequency flag large box    |
| **Façade insertion loss** | Urban noise ingress             |

### 8.2 Simulation tier

| Tier                  | Significado                         |
| --------------------- | ----------------------------------- |
| **Conceptual**        | Rules, typology benchmarks          |
| **Analytical intent** | Requires ODEON/EASE/CATT validation |
| **Validated**         | Human attached software results     |

AcR10 — never claim precision without tier.

### 8.3 Parametric link

CDIE/GH — volume, absorption area parametric — Acoustic Simulation intent fields.

---

## 9. Noise Control

**Função:** **Noise Analysis** — controlo e mitigação.

### 9.1 Source-path-receiver model

```
Source (level, spectrum, time)
    → Path (direct, flanking, structure)
    → Receiver (zone, use, limit)
    → Mitigation options
```

### 9.2 Noise Analysis structure

| Campo                    | Conteúdo                 |
| ------------------------ | ------------------------ |
| **Sources inventory**    | Internal + external      |
| **Path diagram**         | Direct, duct, flanking   |
| **Receiver zones**       | Targets vs predicted     |
| **Regulatory limits**    | Regulatory IE link       |
| **Mitigation hierarchy** | Source → path → receiver |
| **Residual risk**        | Unmitigated flags        |

### 9.3 MEP noise

HVAC, plumbing, elevator — coordination flag — EIE/MEP boundary — não dimensiona equipamento.

### 9.4 Vibration control

Isolation mounts, mass-spring — conceptual — structural engineer validates.

---

## 10. Acoustic Optimization

**Função:** **Acoustic Optimization** — balance targets.

### 10.1 Optimization targets

| Target                           | Lever                        |
| -------------------------------- | ---------------------------- |
| **Reduce RT excess**             | Absorption area, diffusion   |
| **Improve STI**                  | Absorption + noise control   |
| **Improve isolation**            | Mass, decoupling, seals      |
| **Reduce urban ingress**         | Façade, orientation          |
| **Reduce cost**                  | Area optimization — Cost IE  |
| **Preserve soundscape positive** | Don't over-deaden restaurant |
| **Meet certification**           | WELL Sound — CERTIE          |

### 10.2 Trade-off honesty

More absorption vs aesthetic (DLIE) vs cost — documented A/B — Orchestration conflict if unresolved.

---

## 11. Performance Evaluation

**Função:** Avaliação desempenho acústico — métricas vs targets.

### 11.1 Evaluation matrix

| Zona        | Target RT | Target STI | Target NC | Predicted  | Status |
| ----------- | --------- | ---------- | --------- | ---------- | ------ |
| Auditorium  | 1.4–1.8 s | >0.60      | —         | Conceptual | Review |
| Office open | —         | —          | NC-40     | —          | Draft  |

### 11.2 International standards (reference)

| Norma / sistema   | Uso cognitivo                      |
| ----------------- | ---------------------------------- |
| **ISO 3382**      | Room acoustic measurement concepts |
| **ISO 16283**     | Building acoustics measurement     |
| **ANSI S12.60**   | Classroom acoustics                |
| **BB93 / BB101**  | UK schools                         |
| **WELL Sound**    | Certification features             |
| **LEED Acoustic** | IEQ credits                        |
| **NBR / local**   | Regulatory IE — legal min          |

ACOIE **referencia** — Regulatory IE **prescreve compliance legal**.

### 11.3 Certification linkage

Performance Evaluation → CERTIE WELL Sound, LEED IEQ — evidence — não certifica.

---

## 12. Acoustic Strategy

**Função:** **Acoustic Strategy** — decisão estratégica projecto.

### 12.1 Strategy components

| Componente                  | Conteúdo                                          |
| --------------------------- | ------------------------------------------------- |
| **Philosophy**              | Quiet sanctuary, vibrant social, performance hall |
| **Soundscape intent**       | Interior + site                                   |
| **Isolation priority**      | Adjacency critical pairs                          |
| **Speech vs music bias**    | RT targets differ                                 |
| **Noise budget**            | Exterior ingress allowance                        |
| **Domain drivers**          | Hospital vs estande                               |
| **Certification target**    | WELL, LEED acoustic                               |
| **Simulation tier planned** | Conceptual vs validated                           |
| **Exclusions**              | What ACOIE does not size                          |

### 12.2 Acoustic Profile

Acoustic Profile instancia Strategy por **zona** — targets, adjacencies, notes, links Spatial Program.

### 12.3 Regulatory alignment

Strategy cross-check Regulatory IE noise limits — fail early flag.

---

## 13. Design Guidance

**Função:** Orientação **design arquitectónico** — geometria, layout, detalhe.

### 13.1 Spatial design guidance

| Guidance                            | Rationale                          |
| ----------------------------------- | ---------------------------------- |
| **Zone buffering**                  | Quiet around loud — SPIE adjacency |
| **Volume proportion**               | RT driver                          |
| **Ceiling height vs use**           | Office vs atrium                   |
| **Avoid parallel reflective walls** | Flutter echo                       |
| **Operable vs fixed glazing**       | Ventilation vs noise               |
| **MEP routing away from sensitive** | Path control                       |
| **Door seals & staggered entry**    | Flanking reduction                 |

### 13.2 Promotional & temporary

Estande — modular absorption, bleed to neighbors, peak SPL event — Domain rules.

### 13.3 Design Intelligence handoff

Design Guidance → DIE Design Approval evidence — não substitui decisão forma.

### 13.4 CDIE parametric

Absorption area, screen height, barrier length — parametric acoustic fields.

---

## 14. Workflow

**Função:** Workflow oficial Acoustics Intelligence.

### 14.1 Acoustic Session bootstrap

```
Orchestration activates ENG-21
    → Load ENVIE + Site + Domain + briefing
    → Acoustic Strategy draft
    → Acoustic Session active
```

### 14.2 Session phases

| Fase               | Output                                       |
| ------------------ | -------------------------------------------- |
| **1 — Strategy**   | Acoustic Strategy                            |
| **2 — Noise**      | Noise Analysis — exterior + interior sources |
| **3 — Zoning**     | Acoustic Profile per zone                    |
| **4 — Simulation** | Acoustic Simulation                          |
| **5 — Speech**     | Speech Intelligibility Report                |
| **6 — Soundscape** | Soundscape Report                            |
| **7 — Evaluate**   | Performance Evaluation                       |
| **8 — Optimize**   | Acoustic Optimization                        |
| **9 — Specify**    | Acoustic Specification                       |
| **10 — Report**    | Acoustic Intelligence Report                 |

### 14.3 Gates

| Gate                             | Condição                             |
| -------------------------------- | ------------------------------------ |
| **G1 — Strategy declared**       | Acoustic Strategy approved           |
| **G2 — Critical zones profiled** | Auditorium, bedroom, classroom, etc. |
| **G3 — Noise red mitigated**     | Noise Analysis — or human waiver     |
| **G4 — Human acoustic approval** | Acoustician / architect sign-off     |
| **G5 — Handoff**                 | EIE · SUSIE · SPIE receive           |

### 14.4 Re-entry

Program change, adjacency change, material change → partial or full re-analysis.

---

## 15. Rules

| ID        | Regra                                                          |
| --------- | -------------------------------------------------------------- |
| **AcR1**  | Som fenómeno — AcP1 — source-path-receiver                     |
| **AcR2**  | Acoustic Profile — todas zonas ocupadas críticas               |
| **AcR3**  | Material acoustics — MIE class source                          |
| **AcR4**  | Speech Intelligibility Report — education, healthcare, meeting |
| **AcR5**  | Noise Analysis — urban + industrial when exposed               |
| **AcR6**  | Soundscape Report — projectos site-sensitive                   |
| **AcR7**  | Simulation tier — declarado — AcR10                            |
| **AcR8**  | Regulatory limits — Regulatory IE — legal min                  |
| **AcR9**  | SUSIE comfort — consome ACOIE acoustic slice                   |
| **AcR10** | No false precision — simulation tier                           |
| **AcR11** | Isolation adjacency — critical pairs matrix                    |
| **AcR12** | Acoustic Intelligence Report — consolidado único               |
| **AcR13** | Acoustic class — não marca — AcP9                              |
| **AcR14** | Vibration — flag only — specialist validates                   |

---

## 16. Constraints

| Constraint                      | Descrição                 |
| ------------------------------- | ------------------------- |
| **No acoustic product catalog** | AcP9                      |
| **No ODEON/EASE export**        | Semantic only             |
| **No MEP sizing**               | Noise source flag         |
| **Human specification**         | AcP10                     |
| **Engineering boundary**        | Detail drawings — EIE     |
| **Structural vibration calc**   | Structural engineer       |
| **Regulatory legal min**        | Regulatory IE             |
| **Constitution**                | Knowledge before geometry |
| **Re-entrant**                  | Design iterations         |
| **Validated tier evidence**     | Attachment required       |

---

## 17. Anti-Patterns

| Anti-pattern                    | Perigo            | Correção             |
| ------------------------------- | ----------------- | -------------------- |
| **Catalog acoustic panels**     | Vendor lock-in    | AcP9                 |
| **RT without volume context**   | Wrong target      | Acoustic Profile     |
| **Ignore flanking paths**       | Isolation fail    | Noise Analysis paths |
| **False STI precision**         | Liability         | AcR10                |
| **Over-absorption restaurant**  | Dead space        | Domain typology      |
| **Under-absorption classroom**  | STI fail          | AcR4                 |
| **Duplicate MIE properties**    | Conflict          | AcR3                 |
| **Duplicate Regulatory**        | Conflict          | Distinction          |
| **Ignore urban exposure**       | Sleepless hotel   | AcR5                 |
| **Open office no privacy plan** | WELL fail         | AcR11                |
| **Estande peak SPL ignored**    | Neighbor conflict | Soundscape           |
| **Simulation after build**      | Costly retrofit   | Early session        |

---

## 18. Future Evolution

| Extension               | Vision                      |
| ----------------------- | --------------------------- |
| ISO measurement ingest  | Validated tier auto         |
| Real-time noise sensor  | Digital twin                |
| GH live RT preview      | Parametric absorption       |
| BIM acoustic sync       | Specification bidirectional |
| Psychoacoustic models   | Annoyance precision         |
| Metaverse spatial audio | ACX-XX registry             |

**Frozen:** AcP1–10, AcR1–14, ENG-21, phenomenon-not-product, simulation tier honesty.

---

## 19. Integration

**Função:** Integração motores PE AI Studio.

### 19.1 Upstream

| Motor                                 | Provides                              |
| ------------------------------------- | ------------------------------------- |
| **Environmental Intelligence Engine** | Regional context, ecology             |
| **Site Intelligence Engine**          | Noise exposure, undesirable adjacency |
| **Spatial Intelligence Engine**       | Zoning, adjacency, program            |
| **Material Intelligence Engine**      | Absorption, mass, acoustic class      |
| **Domain Intelligence Architecture**  | Typology acoustic norms               |
| **Context Engine / KG**               | Briefing, acoustic requirements       |

### 19.2 Downstream

| Motor                                  | Receives                                    |
| -------------------------------------- | ------------------------------------------- |
| **Sustainability Intelligence Engine** | Acoustic comfort — WELL Sound inputs        |
| **Spatial Intelligence Engine**        | Acoustic Profile per zone — Comfort Profile |
| **Behavioral Intelligence Engine**     | Soundscape, stress, dwell                   |
| **Design Intelligence Engine**         | Design Guidance — decisions                 |
| **Engineering Intelligence Engine**    | Acoustic Specification                      |
| **Regulatory Intelligence Engine**     | Noise Analysis vs legal limits              |
| **Certification Intelligence Engine**  | WELL Sound, LEED IEQ evidence               |
| **Cost Intelligence Engine**           | Acoustic treatment cost drivers             |
| **Construction Intelligence Engine**   | Temporary noise, sequencing                 |
| **Lighting Intelligence Engine**       | Parallel comfort — no duplication           |

### 19.3 Ownership matrix

| Topic                        | Owner                  |
| ---------------------------- | ---------------------- |
| Material absorption class    | MIE                    |
| Sound phenomenon & strategy  | ACOIE                  |
| Zone acoustic comfort rollup | SPIE (consumes ACOIE)  |
| Building comfort aggregate   | SUSIE (consumes ACOIE) |
| Legal noise limits           | Regulatory IE          |
| Executive acoustic spec      | EIE                    |
| WELL Sound credits map       | CERTIE                 |
| Site noise exposure          | Site IE                |

### 19.4 SUSIE comfort supersession

Acoustic comfort **science** = ACOIE Speech Intelligibility Report + Performance Evaluation + Soundscape Report. SUSIE Comfort Report **consome** slice acústica — agrega térmico, visual (LTIE), ventilação.

### 19.5 Pipeline

```
Context → Environmental → Site
    → Material + Lighting + Acoustics (ENG-18, ENG-19, ENG-21) parallel
    → Spatial (Comfort consumes ACOIE)
    → Design → Engineering (Acoustic Specification)
    → Sustainability → Certification (Sound credits)
```

---

## 20. Epílogo

_Chief AI Architect — PE AI Studio — 2026_

Som não é decibel num relatório isolado. É **fala compreensível na sala de aula**, **silêncio no corredor de hospital**, **reverberância que sustenta a música**, **paisagem sonora da cidade filtrada pela fachada**, **privacidade num open office sem destruir colaboração**.

O Acoustics Intelligence Engine existe para que cada volume, partition, material e estratégia de fachada seja **informada pelo comportamento do som** — arquitectónico e urbano — **sem catálogo morto**, **sem precisão falsa**, **com percepção humana no centro**.

A IA **estratégia, analisa, simula semanticamente, optimiza, especifica cognitivamente**. O acústico **valida e assina**. O ocupante **ouve e comunica**.

**Fenómeno não produto. Zona por zona. Inteligibilidade sempre. Paisagem sonora incluída.**

---

## Document History

| Version | Date       | Author             | Changes                                        |
| ------- | ---------- | ------------------ | ---------------------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Acoustics Intelligence Engine — ENG-21 |

## Related Documents

| Document                                                                    | Relationship                            |
| --------------------------------------------------------------------------- | --------------------------------------- |
| [Material Intelligence Engine](MATERIAL_INTELLIGENCE_ENGINE.md)             | Upstream — acoustic material properties |
| [Site Intelligence Engine](SITE_INTELLIGENCE_ENGINE.md)                     | Upstream — noise exposure               |
| [Sustainability Intelligence Engine](SUSTAINABILITY_INTELLIGENCE_ENGINE.md) | Downstream — comfort aggregate          |
| [Spatial Intelligence Engine](SPATIAL_INTELLIGENCE_ENGINE.md)               | Bidirectional — zones, comfort          |
| [Lighting Intelligence Engine](LIGHTING_INTELLIGENCE_ENGINE.md)             | Parallel — perceptual comfort           |
| [Orchestration Intelligence Engine](ORCHESTRATION_INTELLIGENCE_ENGINE.md)   | ENG-21 registry                         |
| [AI Stack Index](AI_STACK_INDEX.md)                                         | Stack position                          |

## Reasoning Pipeline

```
Briefing + Environment + Site + Domain
    → Acoustic Strategy + Profile
    → Noise Analysis + Simulation + Speech + Soundscape
    → Optimization + Specification
    → Acoustic Intelligence Report → Sustainability · Spatial · Engineering
```
