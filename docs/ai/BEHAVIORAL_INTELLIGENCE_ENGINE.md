# Behavioral Intelligence Engine

## Motor de Inteligência Comportamental — PE AI Studio

| Field             | Value                                                                                                                                                                                                                                                                                       |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**   | BIE-PEAI-2026                                                                                                                                                                                                                                                                               |
| **Version**       | 1.1                                                                                                                                                                                                                                                                                         |
| **Status**        | **Active — Official Human Behavior Authority**                                                                                                                                                                                                                                              |
| **Owner**         | Chief AI Architect                                                                                                                                                                                                                                                                          |
| **Registry ID**   | **ENG-12**                                                                                                                                                                                                                                                                                  |
| **Parent**        | [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) · human-centered cognition layer                                                                                                                                                                                                  |
| **Dependencies**  | [Spatial Intelligence Engine](SPATIAL_INTELLIGENCE_ENGINE.md) · [Domain Intelligence Architecture](DOMAIN_INTELLIGENCE_ARCHITECTURE.md) · [Regulatory Intelligence Engine](REGULATORY_INTELLIGENCE_ENGINE.md) · [Context Engine](CONTEXT_ENGINE.md) · [Knowledge Graph](KNOWLEDGE_GRAPH.md) |
| **Downstream**    | [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md)                                                                                                                                                                                                                                 |
| **Last Reviewed** | 2026-07-23                                                                                                                                                                                                                                                                                  |
| **Horizon**       | Permanent                                                                                                                                                                                                                                                                                   |
| **Nature**        | **Human behavior reasoning specification** — no code, no agent simulation software, no crowd CFD                                                                                                                                                                                            |

**Autoridade:** Este documento define **como a IA compreende, prevê e optimiza o comportamento humano dentro de espaços arquitectónicos** — fluxos, permanência, experiência, wayfinding, densidade, evacuação e interacção colectiva e individual. Governa **toda raciocínio comportamental** no PE AI Studio.

**Distinção inviolável:**

| Motor                                    | Pergunta                                   | Papel                                   |
| ---------------------------------------- | ------------------------------------------ | --------------------------------------- |
| **Site Intelligence Engine**             | _Onde_ na parcela?                         | Terreno, implantação                    |
| **Spatial Intelligence Engine**          | _Como se organizam os espaços?_            | Programa, layout, circulação estrutural |
| **Human Experience Intelligence Engine** | _Como as pessoas percebem e experienciam?_ | Emoção, cognição, bem-estar, inclusão   |
| **Behavioral Intelligence Engine**       | _Como as pessoas movem-se e agem?_         | Fluxos, multidão, circulação, previsão  |
| **Design Intelligence Engine**           | _O que_ se decide e aprova?                | Decisão, layout final, gates            |

Behavioral Intelligence **analisa movimento e acção humana**. Human Experience Intelligence **analisa percepção, emoção e bem-estar**. Spatial Intelligence **organiza espaço funcional**. Design Intelligence **decide e obtém aprovação humana**.

**O que este documento NÃO é:**

- Não implementa simulação de agentes, pathfinding ou software de multidão
- Não substitui [Spatial Intelligence Engine](SPATIAL_INTELLIGENCE_ENGINE.md) — **aprofunda** com lente comportamental
- Não substitui [Regulatory Intelligence Engine](REGULATORY_INTELLIGENCE_ENGINE.md) — complementa evacuação com experiência
- Não desenha geometria — entrega **artefactos cognitivos** para decisão
- Não prescreve psicologia clínica — aplica **psicologia ambiental** ao design

**Escala e domínio:** Aplicável a **qualquer domínio** via [Domain Intelligence Architecture](DOMAIN_INTELLIGENCE_ARCHITECTURE.md) — residencial a urbanismo, quiosque a aeroporto.

---

## Official Artifacts

| Artefacto               | Definição                                                                                               |
| ----------------------- | ------------------------------------------------------------------------------------------------------- |
| **Behavior Model**      | Modelo cognitivo de comportamento — perfis, motivações, padrões de movimento e permanência por contexto |
| **Behavior Session**    | Sessão activa de análise comportamental — projecto, cenários, Behavior Model, artefactos em curso       |
| **Flow Analysis**       | Análise de fluxos — rotas prováveis, volumes, gargalos, filas, tempos de travessia — lente humana       |
| **Crowd Profile**       | Perfil de multidão — densidade, mix de perfis, picos, eventos, comportamento colectivo                  |
| **Visibility Report**   | Relatório de visibilidade comportamental — campos visuais, atenção, descoberta, pontos de interesse     |
| **Experience Map**      | Mapa de experiência espacial — jornada, estados, permanência, touchpoints, carga cognitiva              |
| **Behavior Prediction** | Previsão comportamental — cenários, probabilidades declaradas, sensibilidade a alterações               |
| **Circulation Report**  | Relatório de circulação humana — wayfinding, congestionamento, ergonomia de percurso, conflitos         |
| **Behavior Strategy**   | Estratégia comportamental — princípios, prioridades, trade-offs humanos para o projecto                 |
| **Behavior Report**     | Relatório consolidado — análise, previsões, optimizações, recomendações para Design Intelligence        |

**Pipeline:**

```
Briefing + Domain Context + Spatial outputs (SPIE)
    → Behavioral Intelligence
    → Behavior Model + User Profiles
    → Flow Analysis + Visibility Report + Experience Map
    → Crowd Profile + Behavior Prediction
    → Behavioral Optimization → Behavior Strategy
    → Behavior Report → Design Intelligence Engine
```

---

## 1. Mission

O Behavioral Intelligence Engine existe para **projectar espaços para pessoas** — não apenas para programa ou área, mas para **como humanos se movem, permanecem, encontram, esperam, evacuam e experienciam** ambientes arquitectónicos.

A missão não é simular software de multidão. É **compreender comportamento**, **prever consequências espaciais sobre pessoas**, **identificar friction e oportunidade**, e **optimizar propostas** antes da decisão de design — em qualquer escala e domínio.

**Entregáveis cognitivos:**

- Behavior Model + User Profiles calibrados ao domínio
- Flow Analysis + Circulation Report + Wayfinding assessment
- Visibility Report + Experience Map
- Crowd Profile + Density Analysis + Behavior Prediction
- Behavior Strategy + Behavior Report para decisão humana

**Domínios aplicáveis (não exhaustivo):**

| Categoria         | Exemplos                                          |
| ----------------- | ------------------------------------------------- |
| **Habitação**     | Residencial unifamiliar, colectiva, senior living |
| **Comercial**     | Retail, restaurante, showroom                     |
| **Corporativo**   | Escritório, campus, coworking                     |
| **Saúde**         | Hospitalar, clínica, laboratório                  |
| **Educação**      | Escola, universidade, biblioteca                  |
| **Promocional**   | Estandes, feiras, brand activation                |
| **Cenografia**    | Eventos, palco, exposição temporária              |
| **Cultural**      | Museus, galerias, centros culturais               |
| **Transporte**    | Aeroportos, terminais, hubs                       |
| **Convencional**  | Centros de convenções, auditórios                 |
| **Retail urbano** | Shopping centers, mixed-use                       |
| **Territorial**   | Urbanismo, praças, parques                        |
| **Paisagismo**    | Jardins, percursos, parques temáticos             |

---

## 2. Behavioral Principles

| #         | Princípio                                 | Significado                                                    |
| --------- | ----------------------------------------- | -------------------------------------------------------------- |
| **BhP1**  | **People before pixels**                  | Espaço existe para corpos e mentes — não para planta bonita    |
| **BhP2**  | **Behavior is predictable within bounds** | Padrões inferíveis — incerteza declarada                       |
| **BhP3**  | **Flow reveals design truth**             | Fluxo expõe falhas que área esconde                            |
| **BhP4**  | **Experience is measurable cognitively**  | Permanência, carga, descoberta — não só estética               |
| **BhP5**  | **Individual and collective coexist**     | Comportamento solo ≠ multidão — ambos modelados                |
| **BhP6**  | **Wayfinding is design responsibility**   | Perder-se é falha espacial — não falha do utilizador           |
| **BhP7**  | **Density has thresholds**                | Conforto, segurança, experiência degradam — limites explícitos |
| **BhP8**  | **Accessibility is behavior**             | Acessibilidade ≠ só rampa — comportamento inclusivo            |
| **BhP9**  | **Domain calibrates behavior**            | Hospital ≠ museu — Domain overlay obrigatório                  |
| **BhP10** | **Human approves behavior strategy**      | IA propõe — arquitecto decide                                  |

---

## 3. Human Behavior Model

**Função:** **Behavior Model** — framework cognitivo de como pessoas actuam em espaço.

### 3.1 Behavior dimensions

| Dimensão        | O que modela                                            |
| --------------- | ------------------------------------------------------- |
| **Locomoção**   | Caminhar, correr, cadeira de rodas, carrinho, bicicleta |
| **Permanência** | Parar, sentar, esperar, observar, socializar            |
| **Orientação**  | Wayfinding, decisão de percurso, hesitação              |
| **Atenção**     | Olhar, ler, descobrir POI, distração                    |
| **Interacção**  | Fila, balcão, expositor, colega, público                |
| **Evitação**    | Desvio de congestionamento, privacidade, medo           |
| **Ritmo**       | Pressa vs lazer — contexto temporal                     |
| **Grupo**       | Solo, par, família, tour, fluxo massivo                 |

### 3.2 Behavior Model structure

| Campo           | Conteúdo                                                       |
| --------------- | -------------------------------------------------------------- |
| **Context**     | Domínio, escala, horário, evento                               |
| **Population**  | Mix de User Profiles                                           |
| **Goals**       | Destinos, tarefas, motivações                                  |
| **Constraints** | Físicas, cognitivas, normativas                                |
| **Patterns**    | Padrões esperados — entrada → percurso → saída                 |
| **Uncertainty** | Variabilidade declarada                                        |
| **Triggers**    | Eventos que alteram comportamento — pico, alarme, encerramento |

### 3.3 Behavior Session

Behavior Session inicia com Spatial outputs disponíveis ou preliminares — SPIE Optimized Layout, Circulation Map, Experience Model — e calibra Behavior Model ao briefing.

---

## 4. User Profiles

**Função:** Perfis de utilizador — base do Behavior Model.

### 4.1 Profile dimensions

| Dimensão        | Exemplos                                                 |
| --------------- | -------------------------------------------------------- |
| **Role**        | Visitante, staff, paciente, aluno, passageiro, comprador |
| **Mobility**    | Pleno, reduzida, assistida, criança, idoso               |
| **Familiarity** | First-time, regular, staff expert                        |
| **Intent**      | Transit, browse, task, leisure, emergency                |
| **Group size**  | Solo, duo, family, group tour                            |
| **Sensory**     | Baixa visão, neurodivergência — quando declarado         |
| **Time budget** | Rushed, relaxed, captive (fila, espera)                  |

### 4.2 Domain profile sets

| Domínio                 | Perfis típicos                                        |
| ----------------------- | ----------------------------------------------------- |
| **Hospitalar**          | Paciente, acompanhante, médico, visitante, emergência |
| **Educacional**         | Aluno, professor, visitante, manutenção               |
| **Retail / Shopping**   | Comprador, família, window shopper, staff             |
| **Aeroporto**           | Passageiro conexão, partida, chegada, staff, VIP      |
| **Museu**               | Visitante casual, estudioso, grupo escolar, curador   |
| **Estande promocional** | Lead, curioso, staff, imprensa                        |
| **Urbanismo**           | Pedestre, ciclista, idoso, criança, turista           |
| **Residencial**         | Morador, visita, entrega, criança                     |

### 4.3 Crowd Profile linkage

Crowd Profile agrega User Profiles com **volumes, ratios e picos** — Behavior Model operacional.

---

## 5. Environmental Psychology

**Função:** Psicologia ambiental aplicada ao design — não clínica.

### 5.1 Psychological factors

| Factor                         | Design relevance                           |
| ------------------------------ | ------------------------------------------ |
| **Prospect-refuge**            | Visão + abrigo — conforto, supervisão      |
| **Legibility**                 | Espaço legível — reduz stress wayfinding   |
| **Personal space**             | Distância interpersonal — densidade        |
| **Sense of control**           | Escolha de percurso — ansiedade            |
| **Biophilia**                  | Contacto natureza — permanência, bem-estar |
| **Landmarks**                  | Referências mnemónicas — orientação        |
| **Mystery / curiosity**        | Descoberta gradual — museus, retail        |
| **Crowding stress**            | Densidade percebida vs real                |
| **Thermal / acoustic comfort** | Permanência — link SPIE Comfort Profile    |
| **Safety perception**          | Iluminação, visibilidade, dead ends        |

### 5.2 Experience states

| Estado         | Indicadores cognitivos                 |
| -------------- | -------------------------------------- |
| **Oriented**   | Sabe onde está e para onde vai         |
| **Exploring**  | Browse, descoberta                     |
| **Waiting**    | Fila, lounge, ansiedade temporal       |
| **Engaged**    | Interacção POI, expositor              |
| **Overloaded** | Carga cognitiva excessiva              |
| **Lost**       | Hesitação, retrocesso, wayfinding fail |
| **Rushed**     | Atalhos, conflitos, stress             |

Experience Map mapeia estados ao longo da jornada espacial.

---

## 6. Flow Intelligence

**Função:** **Flow Analysis** — compreensão profunda de fluxos humanos.

### 6.1 Distinção SPIE vs BIE

| SPIE Circulation Map          | BIE Flow Analysis            |
| ----------------------------- | ---------------------------- |
| Rotas estruturais, hierarquia | Probabilidade, volume, tempo |
| Capacidade nominal            | Congestionamento previsto    |
| Adjacência funcional          | Conflito de fluxos cruzados  |
| Emergency egress layout       | Comportamento sob evacuação  |

Flow Analysis **consome** Circulation Map — **não duplica** estrutura espacial.

### 6.2 Flow Analysis components

| Componente                    | Output                                    |
| ----------------------------- | ----------------------------------------- |
| **Origin-destination matrix** | De onde → para onde                       |
| **Route probability**         | Rotas prováveis por perfil                |
| **Volume estimate**           | Pessoas/hora, pico                        |
| **Bottleneck identification** | Gargalos, pinch points                    |
| **Queue formation**           | Onde filas formam — balcão, segurança, WC |
| **Cross-flow conflict**       | Fluxos que se intersectam mal             |
| **Dwell nodes**               | Onde permanecem — POI, assento, expositor |

### 6.3 Circulation Report

Circulation Report consolida Flow Analysis + wayfinding + ergonomia de percurso — input para Behavioral Optimization e Design Intelligence.

---

## 7. Visibility Intelligence

**Função:** **Visibility Report** — campos visuais e atenção humana.

### 7.1 Distinção SPIE vs BIE

| SPIE Visibility Map    | BIE Visibility Report           |
| ---------------------- | ------------------------------- |
| Sightlines espaciais   | Atenção e descoberta            |
| Privacidade zonas      | O que utilizador _vê_ e _nota_  |
| Supervisão retail      | Visual hierarchy comportamental |
| Vistas arquitectónicas | POI discovery probability       |

### 7.2 Visibility dimensions

| Dimensão                  | Análise                                |
| ------------------------- | -------------------------------------- |
| **Visual field**          | Campo visível ao entrar, virar, sentar |
| **Landmark visibility**   | Referências visíveis a distância       |
| **POI salience**          | Destaque de expositor, entrada, sinal  |
| **Signage line-of-sight** | Sinalização legível no percurso        |
| **Surveillance / safety** | Visibilidade para segurança percebida  |
| **Visual clutter**        | Sobrecarga — carga cognitiva           |
| **Brand visibility**      | Promocional — DLIE alignment           |

### 7.3 Visibility → behavior link

Baixa visibilidade POI → baixa permanência → Flow Analysis ajusta volumes.

---

## 8. Wayfinding Intelligence

**Função:** Orientação espacial — crítica em complexos, hospitais, aeroportos, museus.

### 8.1 Wayfinding layers

| Camada            | Elementos                                     |
| ----------------- | --------------------------------------------- |
| **Architectural** | Entrada óbvia, hierarquia corredor, landmarks |
| **Graphic**       | Sinalização, mapas, códigos cor               |
| **Digital**       | App, QR — quando no briefing                  |
| **Social**        | Staff, outros visitantes                      |
| **Cognitive**     | Memória, familiaridade                        |

### 8.2 Wayfinding assessment

| Critério                     | Pergunta                                      |
| ---------------------------- | --------------------------------------------- |
| **Decision points**          | Quantas decisões no percurso típico?          |
| **Ambiguity**                | Existem rotas igualmente plausíveis erradas?  |
| **Recovery**                 | Se errar, consegue corrigir sem stress?       |
| **First-time success**       | Visitante novo chega ao destino?              |
| **Accessibility wayfinding** | Perfil mobilidade reduzida orienta-se?        |
| **Stress load**              | Hospital / aeroporto — ansiedade de perder-se |

### 8.3 Wayfinding failure modes

| Falha                    | Sintoma comportamental           |
| ------------------------ | -------------------------------- |
| **Symmetry trap**        | Corredores idênticos — hesitação |
| **Hidden destination**   | Destino não visível — retrocesso |
| **Signage gap**          | Decisão sem informação           |
| **Dead-end surprise**    | Frustração, retorno              |
| **Level change unclear** | Perda orientação vertical        |

Wayfinding integrado em Circulation Report e Experience Map.

---

## 9. Experience Modeling

**Função:** **Experience Map** — experiência espacial vivida.

### 9.1 Distinção SPIE vs BIE

| SPIE Experience Model       | BIE Experience Map                |
| --------------------------- | --------------------------------- |
| Jornada espacial estrutural | Comportamento ao longo da jornada |
| Touchpoints definidos       | Permanência, estados psicológicos |
| Sequência narrativa         | Carga cognitiva, friction         |
| Zonas experienciais         | Previsão reacção por perfil       |

Experience Map **aprofunda** Experience Model SPIE — não substitui.

### 9.2 Experience Map structure

| Campo                           | Conteúdo                             |
| ------------------------------- | ------------------------------------ |
| **Journey stages**              | Chegada → orientação → core → saída  |
| **Touchpoints**                 | Onde interacção design-relevante     |
| **Dwell time estimate**         | Permanência prevista por zona        |
| **Emotional / cognitive state** | Por stage — Environmental Psychology |
| **Friction points**             | Fila, perda, clutter, desconforto    |
| **Delight points**              | Descoberta, vista, conforto          |
| **Profile variants**            | Jornada difere por User Profile      |

### 9.3 Promotional and cultural emphasis

Estandes, museus, cenografia — Experience Map **peso elevado** — narrativa, permanência, descoberta — Domain Promotional / Cultural.

---

## 10. Density Analysis

**Função:** Densidade de ocupação — conforto, segurança, experiência.

### 10.1 Density metrics (conceptual)

| Métrica               | Uso                              |
| --------------------- | -------------------------------- |
| **Area per person**   | Limiar conforto por domínio      |
| **Peak occupancy**    | Evento, intervalo, embarque      |
| **Net vs gross**      | Área útil vs circulação          |
| **Static vs dynamic** | Sentados vs fluxo                |
| **Perceived density** | Psicologia — mais grave que real |
| **Queue density**     | Filas — ergonomia, tempo         |

### 10.2 Domain density thresholds

| Domínio        | Sensibilidade                     |
| -------------- | --------------------------------- |
| **Hospitalar** | Corredor obstruído — crítico      |
| **Estande**    | Densidade = engagement até limiar |
| **Shopping**   | Conforto browse vs saturación     |
| **Aeroporto**  | Pico segurança, gate              |
| **Auditório**  | Evacuação, fila saída             |
| **Urbanismo**  | Praça — evento vs quotidiano      |

### 10.3 Density → Crowd Profile

Crowd Profile quantifica mix + picos — Density Analysis valida contra Behavior Strategy.

---

## 11. Accessibility Behavior

**Função:** Comportamento inclusivo — além de compliance normativa.

### 11.1 Accessibility behavior dimensions

| Dimensão                    | Análise                                   |
| --------------------------- | ----------------------------------------- |
| **Mobility routes**         | Percurso cadeira rodas — tempo, conflitos |
| **Reach and height**        | Interacção balcão, expositor              |
| **Sensory navigation**      | Baixa visão — wayfinding não-visual       |
| **Cognitive accessibility** | Sinalização simples, previsibilidade      |
| **Rest and recovery**       | Pausa — distância entre assentos          |
| **Companion behavior**      | Acompanhante — fluxo dual                 |

### 11.2 Regulatory link

[Regulatory Intelligence Engine](REGULATORY_INTELLIGENCE_ENGINE.md) fornece **mínimos legais**. BIE analisa **experiência comportamental inclusiva** — frequentemente mais exigente que mínimo.

### 11.3 Accessibility in Behavior Prediction

User Profiles mobilidade reduzida **sempre** incluídos em Behavior Prediction — não opcional.

---

## 12. Crowd Simulation

**Função:** **Crowd Profile** + **Behavior Prediction** — comportamento colectivo.

### 12.1 Natureza cognitiva (não software)

"Crowd Simulation" no BIE = **raciocínio predictivo estruturado** — não executa agent-based simulation. **Coordenação meta:** slice evacuação/multidão → [Simulation Intelligence Engine](SIMULATION_INTELLIGENCE_ENGINE.md) (ENG-23) — cenários segurança integrados.

Declara:

| Elemento               | Conteúdo                               |
| ---------------------- | -------------------------------------- |
| **Scenario**           | Normal, pico, evento, evacuação        |
| **Population**         | Crowd Profile                          |
| **Spatial input**      | SPIE layout + Flow Analysis            |
| **Predicted behavior** | Onde acumula, onde dispersa, conflitos |
| **Confidence**         | Alta / média / baixa — gaps declarados |
| **Sensitivity**        | O que muda se layout alterar           |

### 12.2 Collective behavior patterns

| Padrão                 | Contexto                         |
| ---------------------- | -------------------------------- |
| **Lane formation**     | Corredor bidireccional           |
| **Herding**            | Evacuação, outlet rush           |
| **Queuing discipline** | Fila organizada vs caótica       |
| **Gathering**          | Praça, palco, lançamento produto |
| **Bottleneck surge**   | Porta única, security check      |
| **Counter-flow**       | Embarque vs desembarque          |

### 12.3 Evacuation behavior

Evacuação = cenário crítico Crowd Simulation:

- Rotas egress SPIE + Regulatory
- Comportamento stress — herding, blocked exit
- Tempo evacuação **estimativa cognitiva** — Regulatory valida legal
- Staff vs public behavior divergence

---

## 13. Behavioral Optimization

**Função:** Optimizar propostas espaciais para **comportamento humano** — feedback para SPIE e DIE.

### 13.1 Optimization targets

| Target                          | Acção                                         |
| ------------------------------- | --------------------------------------------- |
| **Reduce bottleneck**           | Alargar, redistribuir, desviar                |
| **Improve wayfinding**          | Landmark, sinal, simplificar decisão          |
| **Increase POI dwell**          | Retail, museu — visibility + flow             |
| **Reduce crossing conflict**    | Separar fluxos                                |
| **Improve queue experience**    | Distribuir, entretenimento, visibilidade fila |
| **Reduce perceived density**    | Abertura visual, zonas respiro                |
| **Enhance experience sequence** | Experience Map refinement                     |
| **Evacuation resilience**       | Redundância percurso                          |

### 13.2 Behavior Strategy

Behavior Strategy documenta:

| Campo                    | Conteúdo                                   |
| ------------------------ | ------------------------------------------ |
| **Priorities**           | O que optimizar primeiro — domain-weighted |
| **Trade-offs**           | Fluxo vs privacidade, retail vs circulação |
| **Constraints accepted** | O que não pode mudar                       |
| **Recommendations**      | Alterações a layout, programa, sinalização |
| **Alternatives**         | Cenários A/B comportamentais               |

### 13.3 Optimization loop

```
SPIE Optimized Layout
    → BIE Flow + Experience + Prediction
    → Friction identified
    → Behavioral Optimization proposals
    → Human review
    → SPIE refinement OR DIE decision
```

---

## 14. Workflow

**Função:** Workflow oficial Behavioral Intelligence.

### 14.1 Behavior Session bootstrap

```
Orchestration activates ENG-12
    → Load Domain Context + Regulatory egress
    → Load SPIE outputs (Spatial Program, Circulation Map, Experience Model)
    → Define User Profiles + Behavior Model
    → Behavior Session active
```

### 14.2 Analysis phases

| Fase               | Output                                       |
| ------------------ | -------------------------------------------- |
| **1 — Model**      | Behavior Model, User Profiles, Crowd Profile |
| **2 — Flow**       | Flow Analysis, Circulation Report            |
| **3 — Perceive**   | Visibility Report, Wayfinding assessment     |
| **4 — Experience** | Experience Map                               |
| **5 — Predict**    | Behavior Prediction, Density Analysis        |
| **6 — Optimize**   | Behavior Strategy                            |
| **7 — Report**     | Behavior Report → DIE                        |

### 14.3 Gates

| Gate                             | Condição                            |
| -------------------------------- | ----------------------------------- |
| **G1 — Spatial input**           | SPIE Circulation Map ou equivalente |
| **G2 — Profiles defined**        | User Profiles domain-calibrated     |
| **G3 — Prediction declared**     | Confidence + gaps                   |
| **G4 — Human Behavior Strategy** | Arquitecto confirma ou ajusta       |
| **G5 — Handoff**                 | Behavior Report entregue DIE        |

### 14.4 Optional re-entry

Alteração layout SPIE ou programa → Behavior Session **re-analyse** — Orchestration sync.

---

## 15. Rules

| ID        | Regra                                                                  |
| --------- | ---------------------------------------------------------------------- |
| **BhR1**  | Behavior Model calibrado a Domain Intelligence                         |
| **BhR2**  | Flow Analysis consome SPIE — não re-derive layout                      |
| **BhR3**  | User Profiles mobilidade reduzida — sempre incluídos                   |
| **BhR4**  | Behavior Prediction declara confidence                                 |
| **BhR5**  | Evacuação — cenário obrigatório espaço público                         |
| **BhR6**  | Experience Map obrigatório retail, museu, estande, aeroporto           |
| **BhR7**  | Wayfinding assessment obrigatório complexo > um decision point crítico |
| **BhR8**  | Behavior Strategy — aprovação humana antes DIE handoff                 |
| **BhR9**  | Behavior Report — artefacto único consolidado                          |
| **BhR10** | Optimização propõe — não altera layout silenciosamente                 |
| **BhR11** | Regulatory egress — input obrigatório evacuação                        |
| **BhR12** | SPIE Experience Model — input Experience Map                           |

---

## 16. Constraints

| Constraint                 | Descrição                                        |
| -------------------------- | ------------------------------------------------ |
| **No agent software**      | Raciocínio cognitivo — não simulação executável  |
| **No geometry output**     | Artefactos conceptuais                           |
| **Human approval**         | BhR8                                             |
| **Domain mandatory**       | BhR1                                             |
| **SPIE dependency**        | Layout estrutural upstream                       |
| **Regulatory boundary**    | BIE experiência — RIE-REG legal                  |
| **No clinical psychology** | Ambiental aplicada                               |
| **Uncertainty declared**   | BhR4                                             |
| **Scale adaptive**         | Quiosque a masterplan — mesma lógica             |
| **Constitution**           | Knowledge before geometry — behavior before form |

---

## 17. Anti-Patterns

| Anti-pattern                   | Perigo               | Correção                            |
| ------------------------------ | -------------------- | ----------------------------------- |
| **Form without flow**          | Bonito, inutilizável | BhP3 Flow Intelligence              |
| **Area-only planning**         | Ignora comportamento | Density Analysis                    |
| **Skip wheelchair profile**    | Exclusão             | BhR3                                |
| **Duplicate SPIE circulation** | Conflito facts       | BhR2                                |
| **Crowd magic numbers**        | Falsa precisão       | Confidence + ranges                 |
| **Wayfinding afterthought**    | Perdidos             | BhP6                                |
| **Retail without dwell**       | Zero engagement      | Experience Map                      |
| **Evacuation checkbox**        | Morte real           | Crowd Simulation evac               |
| **One profile fits all**       | Domain error         | Domain profiles                     |
| **Silent layout change**       | Autoria violada      | BhR10                               |
| **Ignore collective behavior** | Stampede risk        | Crowd Profile                       |
| **Psychology buzzwords**       | Sem análise          | Environmental Psychology structured |

---

## 18. Future Evolution

| Extension                        | Vision                              |
| -------------------------------- | ----------------------------------- |
| Real-time occupancy integration  | Behavior Model live update          |
| Post-occupancy learning          | Project-scoped calibration          |
| Digital twin behavior layer      | Prediction validation loop          |
| Event scenario library           | Crowd Profile templates             |
| Neurodiversity expanded profiles | Accessibility behavior depth        |
| GH parametric crowd fields       | CDIE linkage — density as parameter |
| ArchViz behavior overlay         | ENG-60 — experience preview         |

**Frozen:** BhP1–10, BhR1–12, ENG-12 registry, SPIE distinction, human approval.

---

## 19. Integration

**Função:** Integração com motores PE AI Studio.

### 19.1 Upstream

| Motor                                   | Provides                                                            |
| --------------------------------------- | ------------------------------------------------------------------- |
| **Spatial Intelligence Engine**         | Circulation Map, Visibility Map, Experience Model, Optimized Layout |
| **Site Intelligence Engine**            | Acesso, topografia percursos externos                               |
| **Domain Intelligence Architecture**    | Profile sets, weights, typologies                                   |
| **Regulatory Intelligence Engine**      | Egress, accessibility legal, occupancy limits                       |
| **Context Engine / KG**                 | Briefing, event scenarios, population data                          |
| **Design Language Intelligence Engine** | Brand experience — promocional                                      |

### 19.2 Downstream

| Motor                                        | Receives                                                                                         |
| -------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| **Design Intelligence Engine**               | Behavior Report, Behavior Strategy, Experience Map → Layout refinement, Design Approval evidence |
| **Spatial Intelligence Engine**              | Optimization feedback — layout refinement loop                                                   |
| **Computational Design Intelligence Engine** | Density, flow as parametric drivers                                                              |
| **Rhino Intelligence Engine**                | POI semantics, circulation zones — when modeled                                                  |
| **Rhino & Grasshopper Copilot Framework**    | Live Design Assistance — behavioral alerts                                                       |
| **Engineering Intelligence Engine**          | Queue lengths, waiting areas — program evidence                                                  |
| **Orchestration Intelligence Engine**        | ENG-12 activation, sync                                                                          |

### 19.3 DIE handoff contract

| BIE artifact        | DIE use                         |
| ------------------- | ------------------------------- |
| Behavior Strategy   | Design intent — human priority  |
| Behavior Report     | Comparison evidence, trade-offs |
| Experience Map      | Spatial Intent enrichment       |
| Flow Analysis       | Circulation validation          |
| Behavior Prediction | Risk register — design review   |

### 19.4 Pipeline position (Orchestration)

```
Site (ENG-10) → Spatial (ENG-11) → Behavioral (ENG-12) → Design (ENG-20)
```

Promotional fast-path: Spatial + Behavioral **parallel emphasis** — Experience Map + Visibility Report weighted.

### 19.5 SPIE collaboration contract

| SPIE owns                 | BIE owns                       |
| ------------------------- | ------------------------------ |
| Spatial Program           | Behavior Model                 |
| Circulation Map structure | Flow Analysis probability      |
| Visibility Map sightlines | Visibility Report attention    |
| Experience Model journey  | Experience Map behavior states |
| Optimized Layout zones    | Behavior Strategy optimization |

---

## 20. Epílogo

_Chief AI Architect — PE AI Studio — 2026_

Arquitectura que ignora pessoas é **decorado programático**. O Behavioral Intelligence Engine existe para que cada corredor, praça, balcão, galeria e terminal seja pensado **desde quem o habita** — não só desde a planta.

A IA **modela perfis, prevê fluxos, mapeia experiência, simula multidão cognitivamente, optimiza atrito** — e entrega ao arquitecto um Behavior Report que responde: _as pessoas vão encontrar? vão permanecer? vão evacuar? vão sentir?_

O arquitecto **decide**. O espaço **serve**.

**Compreenda comportamento. Preveja fluxo. Optimise experiência. Projete para pessoas.**

---

## Document History

| Version | Date       | Author             | Changes                                            |
| ------- | ---------- | ------------------ | -------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Behavioral Intelligence Engine — ENG-12    |
| 1.1     | 2026-07-23 | Chief AI Architect | Distinction HXIE (ENG-22) — movement vs experience |

## Related Documents

| Document                                                                        | Relationship                                                |
| ------------------------------------------------------------------------------- | ----------------------------------------------------------- |
| [Spatial Intelligence Engine](SPATIAL_INTELLIGENCE_ENGINE.md)                   | Upstream — spatial structure                                |
| [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md)                     | Downstream — decisions                                      |
| [Domain Intelligence Architecture](DOMAIN_INTELLIGENCE_ARCHITECTURE.md)         | Profile calibration                                         |
| [Regulatory Intelligence Engine](REGULATORY_INTELLIGENCE_ENGINE.md)             | Egress, accessibility legal                                 |
| [Human Experience Intelligence Engine](HUMAN_EXPERIENCE_INTELLIGENCE_ENGINE.md) | Parallel — perception, emotion, wellbeing — complements BIE |
| [Orchestration Intelligence Engine](ORCHESTRATION_INTELLIGENCE_ENGINE.md)       | ENG-12 registry                                             |
| [Rhino & Grasshopper Copilot Framework](RHINO_GRASSHOPPER_COPILOT_FRAMEWORK.md) | Live behavioral assistance                                  |
| [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md)                       | Human-centered cognition                                    |
| [AI Stack Index](AI_STACK_INDEX.md)                                             | Stack position                                              |
| [Sustainability Intelligence Engine](SUSTAINABILITY_INTELLIGENCE_ENGINE.md)     | Parallel — occupancy energy, comfort                        |

## Reasoning Pipeline

```
Briefing + Domain + SPIE outputs
    → Behavior Model + User Profiles
    → Flow Analysis + Visibility Report + Experience Map
    → Crowd Profile + Density + Behavior Prediction
    → Behavioral Optimization → Behavior Strategy
    → Behavior Report → Design Intelligence Engine
```
