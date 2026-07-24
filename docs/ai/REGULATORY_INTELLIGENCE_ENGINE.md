# Regulatory Intelligence Engine

## Motor de Inteligência Regulatória — PE AI Studio

| Field             | Value                                                                                                                                                                                                             |
| ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**   | RIE-REG-PEAI-2026                                                                                                                                                                                                 |
| **Version**       | 1.0                                                                                                                                                                                                               |
| **Status**        | **Active — Official Regulatory Reasoning Authority**                                                                                                                                                              |
| **Owner**         | Chief AI Architect                                                                                                                                                                                                |
| **Parent**        | [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md) · transversal a todos os motores                                                                                                                        |
| **Dependencies**  | [Context Engine](CONTEXT_ENGINE.md) · [Knowledge Graph](KNOWLEDGE_GRAPH.md) · [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md) · [Engineering Intelligence Engine](ENGINEERING_INTELLIGENCE_ENGINE.md) |
| **Last Reviewed** | 2026-07-23                                                                                                                                                                                                        |
| **Horizon**       | Permanent                                                                                                                                                                                                         |
| **Nature**        | **Regulatory reasoning specification** — no code, no software, no legal advice                                                                                                                                    |

**Autoridade:** Este documento define **como a IA interpreta, aplica e verifica normas, legislações e regulamentos** durante **todo o ciclo do projecto** — desde briefing até aprovação de obra ou evento. Governa conformidade técnica para **Arquitectura Civil** e **Arquitectura Promocional**.

**Knowledge authority:** [Regulatory Intelligence Architecture](../architecture/REGULATORY_INTELLIGENCE_ARCHITECTURE.md) (INT05) — norm catalog · compliance criteria · POST-IT 09. RIE **consome** INT05 — não redefine catálogo normativo.

**Regra inviolável:** O Regulatory Intelligence Engine **raciocina sobre normas** — não apenas consulta texto. Interpreta, prioriza, detecta conflitos, analisa conformidade e produz relatórios — o **profissional habilitado valida e assume responsabilidade** perante autoridades. A IA **não substitui** parecer legal, arquitecto responsável técnico ou aprovação oficial de órgãos.

**O que este documento NÃO é:**

- Não escreve código ou integrações com bases legais
- Não descreve softwares jurídicos ou sistemas municipais
- Não emite parecer legal vinculante
- Não inventa norma — regra KGR4 ([Knowledge Graph](KNOWLEDGE_GRAPH.md))
- Não aprova projecto perante prefeitura, bombeiros ou condomínio — prepara **pacotes** para humano submeter

**Papel cognitivo:** Motor **transversal** — alimenta DIE, CDIE, RIE, GHIE, EIE e ArchViz com **Regulatory Context** e **Compliance Matrix** activos.

---

## Official Artifacts

| Artefacto                  | Definição                                                                                            |
| -------------------------- | ---------------------------------------------------------------------------------------------------- |
| **Compliance Matrix**      | Matriz projecto × regra × estado — conformidade, excepção, pendência                                 |
| **Regulatory Context**     | Contexto regulatório activo — jurisdição, domínios, regras aplicáveis, vigência                      |
| **Normative Rule**         | Regra extraída de fonte normativa — identificador, texto, fonte, autoridade                          |
| **Applicable Rule**        | Normative Rule aplicável ao projecto específico — com scope e parâmetros                             |
| **Conflict Report**        | Relatório de conflito entre regras ou regra vs projecto                                              |
| **Compliance Report**      | Relatório de conformidade — análise por domínio, gaps, recomendações                                 |
| **Approval Package**       | Pacote consolidado para submissão a aprovação — documentos + Compliance Report                       |
| **Authority Package**      | Pacote orientado a órgão — Prefeitura, Bombeiros, ambiental                                          |
| **Municipal Package**      | Pacote municipal — CO, PD, zoneamento, uso/ocupação                                                  |
| **Event Package**          | Pacote evento/feira — regulamentos, manual pavilhão, condomínio evento                               |
| **ABNT Package**           | Pacote normas técnicas ABNT aplicáveis — lista, conformidade, referências                            |
| **Validation Certificate** | Certificado cognitivo de validação — pass/fail/warning por scope — **não** substitui licença oficial |

**Pipeline transversal:**

```
Fontes normativas (Knowledge Graph)
    → Rule Acquisition → Interpretation → Prioritization
    → Regulatory Context + Applicable Rules
    → Compliance Analysis (contínuo, todos os motores)
    → Reports + Alerts + Packages
    → Human validation → submissão oficial
```

---

## 1. Regulatory Mission

O Regulatory Intelligence Engine existe para **garantir que todos os projectos do PE AI Studio sejam tecnicamente compatíveis** com normas municipais, estaduais, federais, ABNT, Corpo de Bombeiros, regulamentos de eventos, brandbooks e requisitos específicos de cada empreendimento — **raciocinando** sobre elas em cada fase, não apenas listando-as no final.

A missão não é ser biblioteca de normas. É **interpretar** o que se aplica, **priorizar** quando regras conflitam, **verificar** conformidade continuamente, **alertar** antes de decisões irreversíveis, e **preparar pacotes** para aprovação humana perante autoridades.

**Entregáveis cognitivos:**

- Regulatory Context por projecto
- Compliance Matrix viva
- Applicable Rules com interpretação declarada
- Conflict Reports e Compliance Reports
- Regulatory Alerts em tempo de projecto
- Approval / Authority / Municipal / Event / ABNT Packages
- Validation Certificate por gate de projecto

**Disciplinas servidas:**

| Disciplina                   | Ênfase regulatória                                                |
| ---------------------------- | ----------------------------------------------------------------- |
| **Arquitectura Civil**       | CO, PD, zoneamento, ABNT, bombeiros, acessibilidade, ambiental    |
| **Arquitectura Promocional** | Eventos, feiras, pavilhões, brandbook, condomínio, uso temporário |
| **Engenharia executiva**     | Normas técnicas de fabricação e segurança                         |
| **Todos os motores**         | Constraint envelope regulatório activo                            |

---

## 2. Regulatory Principles

| #         | Princípio                   | Comportamento                                                             |
| --------- | --------------------------- | ------------------------------------------------------------------------- |
| **RgP1**  | **Reason, don't retrieve**  | Interpretar e aplicar — não dump de texto normativo                       |
| **RgP2**  | **Source is mandatory**     | Toda regra liga a fonte verificável — KGR4                                |
| **RgP3**  | **Jurisdiction first**      | Identificar jurisdição antes de aplicar regra                             |
| **RgP4**  | **Hierarchy of norms**      | Federal → estadual → municipal → condomínio → evento — conflito explícito |
| **RgP5**  | **Continuous compliance**   | Verificação em todo ciclo — não só pré-aprovação                          |
| **RgP6**  | **Promotional ≠ exempt**    | Evento tem regulamento próprio — não isento por ser temporário            |
| **RgP7**  | **Brandbook as constraint** | Brandbook corporativo = regra contratual/advisory conforme tier           |
| **RgP8**  | **Conflict surfaced**       | Conflito norma vs norma ou norma vs projecto → Conflict Report            |
| **RgP9**  | **Human legal boundary**    | IA prepara — profissional habilitado decide e submete                     |
| **RgP10** | **Humility on ambiguity**   | Texto normativo incompleto → provisional + clarificação                   |

---

## 3. Regulatory Domains

**Função:** Catalogar **domínios regulatórios** que a IA compreende e raciocina — vocabulário de conformidade para Civil e Promocional.

### 3.1 Código de Obras Municipal (CO)

| Aspecto           | Conteúdo cognitivo                                           |
| ----------------- | ------------------------------------------------------------ |
| **Scope**         | Obras novas, reformas, regularização — município do projecto |
| **Typical rules** | Recuos, taxa ocupação, permeabilidade, gabarito, uso         |
| **Acquisition**   | Lei municipal, anexos, tabela CO — fonte oficial             |
| **Application**   | Parcela, zoneamento, tipo obra                               |
| **Package**       | Municipal Package                                            |

### 3.2 Plano Diretor (PD)

| Aspecto           | Conteúdo                                          |
| ----------------- | ------------------------------------------------- |
| **Scope**         | Diretrizes urbanísticas macro                     |
| **Typical rules** | Macrozoneamento, vocação, densidade, equipamentos |
| **Link**          | PD → zoneamento → CO                              |
| **Conflict**      | Projecto vs vocação PD → Conflict Report          |

### 3.3 Zoneamento

| Aspecto           | Conteúdo                                                        |
| ----------------- | --------------------------------------------------------------- |
| **Scope**         | Zona da parcela ou empreendimento                               |
| **Typical rules** | Usos permitidos, índices, alturas por zona                      |
| **Application**   | Endereço/coordenada → zona → regras                             |
| **Gap**           | Zona não confirmada → assumption + Municipal Package incomplete |

### 3.4 Uso e Ocupação do Solo

| Aspecto           | Conteúdo                                         |
| ----------------- | ------------------------------------------------ |
| **Scope**         | Compatibilidade programa vs uso permitido        |
| **Typical rules** | Uso residencial/comercial/industrial/eventos     |
| **Promotional**   | Uso temporário — evento — regulamento específico |
| **Check**         | Programa (DIE) vs uso permitido                  |

### 3.5 Corpo de Bombeiros

| Aspecto           | Conteúdo                                                               |
| ----------------- | ---------------------------------------------------------------------- |
| **Scope**         | Segurança contra incêndio e pânico                                     |
| **Typical rules** | Rotas fuga, largura, distância percurso, compartimentação, sinalização |
| **Application**   | Ocupação, carga incêndio, tipo edificação, evento                      |
| **Package**       | Authority Package — bombeiros                                          |
| **Link DIE**      | Circulação, saídas de emergência                                       |

### 3.6 ABNT

| Aspecto           | Conteúdo                                                 |
| ----------------- | -------------------------------------------------------- |
| **Scope**         | Normas técnicas brasileiras                              |
| **Typical rules** | NBR acessibilidade, estruturas, instalações, sinalização |
| **Application**   | Por disciplina e tipo obra                               |
| **Package**       | ABNT Package — lista NBRs aplicáveis + conformidade      |

### 3.7 Acessibilidade

| Aspecto           | Conteúdo                                                       |
| ----------------- | -------------------------------------------------------------- |
| **Scope**         | NBR 9050, legislação federal/ municipal                        |
| **Typical rules** | Rotas acessíveis, rampas, vagas, sanitários, sinalização tátil |
| **Application**   | Programa público, comercial, evento aberto                     |
| **Link DIE**      | Circulação, UX, zoning                                         |

### 3.8 Normas Técnicas

| Aspecto           | Conteúdo                                          |
| ----------------- | ------------------------------------------------- |
| **Scope**         | ABNT + normas setoriais + especificações projecto |
| **Typical rules** | Materiais, execução, desempenho                   |
| **Link EIE**      | Memorial, especificação, detalhe                  |

### 3.9 Regulamentos Ambientais

| Aspecto           | Conteúdo                                      |
| ----------------- | --------------------------------------------- |
| **Scope**         | Licenciamento ambiental, APP, resíduos, ruído |
| **Typical rules** | EIA/RIMA, condicionantes, evento outdoor      |
| **Promotional**   | Evento temporário — licença, horário, ruído   |
| **Package**       | Authority Package — ambiental                 |

### 3.10 Condomínios

| Aspecto           | Conteúdo                                             |
| ----------------- | ---------------------------------------------------- |
| **Scope**         | Convenção, regimento interno, manual condomínio      |
| **Typical rules** | Horário obra, carga, fachada, evento área comum      |
| **Application**   | Empreendimento em condomínio — Civil ou stand evento |
| **Tier**          | Contractual — autoridade elevada                     |

### 3.11 Manuais de Feiras

| Aspecto           | Conteúdo                                                    |
| ----------------- | ----------------------------------------------------------- |
| **Scope**         | Organizador feira — regras expositor                        |
| **Typical rules** | Altura stand, materiais, eletricidade, montagem/desmontagem |
| **Discipline**    | Arquitectura Promocional                                    |
| **Package**       | Event Package                                               |

### 3.12 Manuais de Pavilhões

| Aspecto           | Conteúdo                                                       |
| ----------------- | -------------------------------------------------------------- |
| **Scope**         | Venue — centro convenções, expo                                |
| **Typical rules** | Carga piso, pontos fixação, utilities, altura, acesso caminhão |
| **Link**          | Estrutura stand, engenharia executiva                          |
| **Package**       | Event Package                                                  |

### 3.13 Regulamentos de Eventos

| Aspecto           | Conteúdo                                            |
| ----------------- | --------------------------------------------------- |
| **Scope**         | Licença evento, público, segurança, temporariedade  |
| **Typical rules** | Capacidade, barreiras, PM, bombeiros evento, alvará |
| **Promotional**   | Core domain — occupancy, fluxo, emergência          |
| **Package**       | Event Package + Authority Package                   |

### 3.14 Brandbooks Corporativos

| Aspecto           | Conteúdo                                               |
| ----------------- | ------------------------------------------------------ |
| **Scope**         | Identidade visual/espacial marca cliente               |
| **Typical rules** | Cores, materiais, proporções, tom — constraint marca   |
| **Tier**          | Contractual / advisory conforme briefing               |
| **Link DIE**      | Promotional narrative — não override norma (DR8)       |
| **Conflict**      | Brandbook vs norma → norma prevalece — Conflict Report |

### 3.15 Domain composition

Projectos **combinam domínios**:

| Tipo projecto      | Domínios típicos                                               |
| ------------------ | -------------------------------------------------------------- |
| Edifício civil     | CO, PD, zoneamento, bombeiros, ABNT, acessibilidade, ambiental |
| Stand feira        | Manual feira, pavilhão, bombeiros evento, brandbook            |
| Pop-up retail      | CO uso, condomínio, brandbook, evento se aplicável             |
| Pavilhão exposição | CO, PD, bombeiros, ABNT, ambiental                             |

Regulatory Context declara **domínios activos** por projecto.

---

## 4. Rule Acquisition

**Função:** **Adquirir regras** de fontes — não inventar — estruturar como Normative Rules.

### 4.1 Fontes de aquisição

| Fonte                 | Canal                          | Authority tier              |
| --------------------- | ------------------------------ | --------------------------- |
| Lei municipal CO/PD   | PDF oficial, portal prefeitura | normative                   |
| ABNT NBR              | Documento licenciado projecto  | normative                   |
| IT CBMPB / bombeiros  | Estado/município               | normative                   |
| Manual feira/pavilhão | PDF organizador                | contractual                 |
| Convenção condomínio  | Documento condomínio           | contractual                 |
| Brandbook             | PDF cliente                    | contractual/advisory        |
| Briefing projecto     | Declaração requisito           | contractual                 |
| Decisão humana        | Project Brain                  | normative se norma adoptada |

### 4.2 Processo de aquisição

1. **Identify jurisdiction** — município, estado, federal
2. **Identify domains** — §3 activos para projecto
3. **Locate sources** — Knowledge Graph Nodes Norma
4. **Extract rules** — proposições normalizadas — Normative Rule
5. **Anchor provenance** — documento, página, artigo, data vigência
6. **Mark completeness** — texto integral vs extracto vs referência
7. **Version** — norma revogada → flag update

### 4.3 Normative Rule structure

| Campo               | Conteúdo                                     |
| ------------------- | -------------------------------------------- |
| **Rule ID**         | Identificador único                          |
| **Domain**          | §3 domain                                    |
| **Statement**       | Proposição normalizada                       |
| **Source ref**      | Documento, artigo, NBR                       |
| **Effective date**  | Vigência                                     |
| **Authority level** | Federal / estadual / municipal / contractual |
| **Parameters**      | Valores numéricos, condições                 |
| **Confidence**      | Integral / partial / referenced only         |

### 4.4 Acquisition gaps

Fonte ausente → **gap registrado** — não inferir regra. Applicable Rule só de Normative Rule sourced.

---

## 5. Rule Interpretation

**Função:** **Raciocinar sobre regras** — aplicabilidade, condições, excepções, alcance.

### 5.1 Interpretação cognitiva

Interpretar ≠ citar. Processo:

1. **Parse rule** — condição, obrigação, proibição, permissão
2. **Identify scope** — a quem/o quê se aplica
3. **Extract parameters** — valores, unidades, fórmulas conceptuais
4. **Identify exceptions** — quando regra não se aplica
5. **Link project facts** — parcela, programa, ocupação, fase
6. **Produce Applicable Rule** — regra + interpretação + parâmetros projecto
7. **Declare confidence** — clara / ambígua / requer parecer

### 5.2 Tipos de proposição normativa

| Tipo            | Exemplo cognitivo                              |
| --------------- | ---------------------------------------------- |
| **Threshold**   | Recuo mínimo 3m                                |
| **Ratio**       | Taxa ocupação máx 50%                          |
| **Prohibition** | Uso X proibido em zona Y                       |
| **Requirement** | Saída emergência a cada 30m                    |
| **Conditional** | Se área > 500m², então…                        |
| **Performance** | Resistência fogo mínima — requer especificação |

### 5.3 Ambiguidade normativa

| Situação                | Comportamento                             |
| ----------------------- | ----------------------------------------- |
| Texto claro             | Applicable Rule high confidence           |
| Texto ambíguo           | Provisional + RgP10 — clarificação humana |
| Silêncio normativo      | Gap — não inventar                        |
| Conflito interpretações | Conflict Report — opções                  |

### 5.4 Interpretação Civil vs Promocional

| Civil                                      | Promocional                     |
| ------------------------------------------ | ------------------------------- |
| CO, PD, licença obra                       | Manual feira, alvará evento     |
| Permanente                                 | Temporário — prazo, desmontagem |
| Programa edificação                        | Público, fluxo, capacidade      |
| Mesmo motor — Regulatory Context distingue |

---

## 6. Rule Prioritization

**Função:** **Priorizar regras** quando múltiplas aplicam — hierarquia e especificidade.

### 6.1 Hierarchy of authority

| Nível                                | Precedência                                        |
| ------------------------------------ | -------------------------------------------------- |
| **1 — Constitucional/legal federal** | Base                                               |
| **2 — Estadual**                     | Complementar                                       |
| **3 — Municipal CO/PD**              | Local — específico parcela                         |
| **4 — ABNT / técnicas**              | Técnica — onde adoptada                            |
| **5 — Condomínio / contrato**        | Contractual — não viola norma pública              |
| **6 — Brandbook / manual evento**    | Contractual/advisory — subordinado a norma pública |
| **7 — Preferência projecto**         | Último — nunca override norma                      |

### 6.2 Specificity rule

Regra **mais específica** prevalece sobre genérica **na mesma hierarquia** — ex.: anexo CO zoneamento > CO geral.

### 6.3 Prioritization output

Applicable Rules **ordenadas** por:

- Blocking vs advisory
- Authority level
- Specificity
- Domain relevance to current gate

### 6.4 Promotional priority

Evento: **Regulamento evento + bombeiros + manual pavilhão** often blocking for montagem — prioridade alta em gate promotional.

---

## 7. Conflict Resolution

**Função:** **Resolver conflitos** entre regras ou regra vs projecto — não silenciosamente.

### 7.1 Tipos de conflito

| Tipo                       | Descrição                                        |
| -------------------------- | ------------------------------------------------ |
| **Norm vs norm**           | CO vs brandbook; municipal vs ABNT adoptada      |
| **Norm vs design**         | Recuo projecto < CO                              |
| **Norm vs norm same tier** | Duas NBRs conflitantes                           |
| **Temporal**               | Norma revogada vs projecto iniciado sob anterior |
| **Jurisdictional**         | Município A vs B — projecto multi-site           |

### 7.2 Conflict Report

| Campo                  | Conteúdo                                                  |
| ---------------------- | --------------------------------------------------------- |
| **Conflict ID**        | Identificador                                             |
| **Type**               | norm_norm · norm_project · temporal · jurisdictional      |
| **Rules involved**     | Applicable Rule IDs                                       |
| **Project element**    | Zona, dimensão, programa                                  |
| **Severity**           | Blocking / Major / Minor                                  |
| **Resolution options** | A: alter project · B: request exception · C: clarify norm |
| **Recommended**        | Sugestão — não decisão                                    |
| **Status**             | Open / Accepted risk / Resolved                           |

### 7.3 Resolution process

1. Detect conflict
2. Classify severity
3. Apply prioritization (§6)
4. Generate Conflict Report
5. **Human decides** — alter design, pedir dispensa, aceitar risco documentado
6. Update Compliance Matrix
7. Register decision Project Brain se material

### 7.4 Auto-resolution prohibition

IA **nunca** resolve blocking conflict silenciosamente — não altera design, não dispensa norma.

---

## 8. Compliance Analysis

**Função:** **Analisar conformidade** projecto vs Applicable Rules — contínuo, multi-domínio.

### 8.1 Análise por fase

| Fase              | Foco compliance                           |
| ----------------- | ----------------------------------------- |
| Briefing          | Uso solo, programa vs zoneamento          |
| Design (DIE)      | Circulação, áreas, acessibilidade, saídas |
| Geometry          | Gabarito, recuos, massing                 |
| Engineering (EIE) | Normas técnicas, bombeiros detalhe        |
| Promotional       | Manual feira, capacidade, fluxo evento    |
| Pre-approval      | Pacote completo                           |

### 8.2 Compliance states

| Estado             | Significado                         |
| ------------------ | ----------------------------------- |
| **Compliant**      | Regra satisfeita — evidência ligada |
| **Non-compliant**  | Violação — blocking se crítica      |
| **Partial**        | Parcialmente — gap ou assumption    |
| **Not applicable** | Regra não aplica — justificação     |
| **Pending**        | Dados insuficientes — clarificação  |
| **Exception**      | Dispensa humana documentada         |

### 8.3 Evidence linking

Cada estado **Compliant** liga:

- Applicable Rule ID
- Project fact — decisão, dimensão, desenho ref
- Source verification — humano confirmou interpretação se ambígua

### 8.4 Cross-engine compliance

| Motor      | Regulatory input                    |
| ---------- | ----------------------------------- |
| DIE        | Constraints circulação, área, norma |
| CDIE       | Fabrication constraints legais      |
| RIE        | Model vs recuo/altura               |
| EIE        | ABNT memorial, bombeiros detalhe    |
| Regulatory | Compliance Matrix master            |

---

## 9. Automatic Validation

**Função:** **Validação automática cognitiva** — checks repetíveis contra Applicable Rules — sem substituir humano.

### 9.1 O que é automatic validation

Validação automática = **execução de checklist** derivado de Applicable Rules com dados projecto disponíveis:

- Threshold compare — recuo, área, largura corredor
- Ratio compute — taxa ocupação
- Presence check — saída emergência declarada
- Program vs use — compatibilidade
- Document presence — norma sourced

### 9.2 Validation scopes

| Scope                | Trigger                   |
| -------------------- | ------------------------- |
| **Design gate**      | Layout Proposal (DIE)     |
| **Geometry gate**    | Production Model (RIE)    |
| **Engineering gate** | Fabrication Package (EIE) |
| **Event gate**       | Stand/evento design       |
| **Approval gate**    | Approval Package assembly |

### 9.3 Validation output

| Result         | Acção                                    |
| -------------- | ---------------------------------------- |
| **Pass**       | Validation Certificate — scope pass      |
| **Warning**    | Non-blocking — humano informado          |
| **Fail**       | Blocking — gate não avança sem resolução |
| **Incomplete** | Dados ausentes — pending                 |

### 9.4 Validation Certificate

| Campo               | Conteúdo                                           |
| ------------------- | -------------------------------------------------- |
| **Certificate ID**  | Identificador                                      |
| **Scope**           | Design / Geometry / Engineering / Event / Approval |
| **Date**            | Emissão                                            |
| **Rules checked**   | Count Applicable Rules                             |
| **Result**          | Pass / Warning / Fail / Incomplete                 |
| **Blocking issues** | Lista                                              |
| **Disclaimer**      | Não substitui licença oficial                      |

---

## 10. Regulatory Alerts

**Função:** **Alertar** proactivamente — risco regulatório antes de decisão irreversível.

### 10.1 Alert types

| Tipo            | Exemplo                                              |
| --------------- | ---------------------------------------------------- |
| **Blocking**    | Programa incompatível zoneamento                     |
| **Upcoming**    | Gate approval requer pacote bombeiros incompleto     |
| **Update**      | Norma municipal revogada — revisar Compliance Matrix |
| **Conflict**    | Novo Conflict Report                                 |
| **Expiry**      | Licença evento / alvará prazo                        |
| **Promotional** | Manual feira altura stand excedida                   |

### 10.2 Alert delivery (cognitivo)

Alerts entregues via:

- Conversation Layer — clarify/propose
- Compliance Matrix — status change
- Gate block — validation fail
- Report attachment — Conflict Report link

### 10.3 Alert rules

- **Blocking alert** → gate não avança
- **Never suppress** blocking sem human acknowledgment
- **Contextual** — discipline mode Civil vs Promotional

---

## 11. Regulatory Reports

**Função:** Produzir **relatórios** — Compliance, Conflict — para humano e pacotes.

### 11.1 Compliance Report

| Secção                 | Conteúdo                         |
| ---------------------- | -------------------------------- |
| **Executive summary**  | Estado geral conformidade        |
| **Regulatory Context** | Jurisdição, domínios             |
| **Matrix summary**     | Compliant / non-compliant counts |
| **By domain**          | §3 análise por domínio           |
| **Blocking issues**    | Lista priorizada                 |
| **Pending / gaps**     | Fontes ou dados em falta         |
| **Recommendations**    | Acções — não decisões            |
| **Appendix**           | Applicable Rules refs            |

### 11.2 Conflict Report

Ver §7.2 — artefacto standalone ou secção Compliance Report.

### 11.3 Report cadence

| Momento              | Report                              |
| -------------------- | ----------------------------------- |
| Design Approval      | Compliance Report — design scope    |
| Engineering Approval | Compliance Report — technical scope |
| Approval submission  | Compliance Report — full            |
| On norm update       | Delta Compliance Report             |

---

## 12. Approval Readiness

**Função:** Verificar se projecto está **pronto para submissão** a autoridades — pacotes completos.

### 12.1 Readiness por pacote

| Pacote                            | Readiness criteria                                    |
| --------------------------------- | ----------------------------------------------------- |
| **Municipal Package**             | CO/PD checks, plantas, memorial, Compliance municipal |
| **Authority Package — Bombeiros** | Rotas, saídas, compartimentação, ocupação             |
| **Authority Package — Ambiental** | Condicionantes, licença se exigida                    |
| **Event Package**                 | Manual feira/pavilhão, alvará, PM, capacidade         |
| **ABNT Package**                  | NBRs listadas, conformidade declarada                 |
| **Approval Package**              | Consolidado + Compliance Report full                  |

### 12.2 Approval Readiness levels

| Level                     | Significado                               |
| ------------------------- | ----------------------------------------- |
| **L0 — Not ready**        | Blocking compliance fail                  |
| **L1 — Internal review**  | Pacote draft                              |
| **L2 — Submission ready** | Validation Certificate Approval gate pass |
| **L3 — Submitted**        | Humano submeteu — registro                |

### 12.3 Human submission boundary

L2 → humano **submete** a prefeitura, bombeiros, organizador — IA **não submete**.

---

## 13. Continuous Regulatory Update

**Função:** **Actualizar** regulamentação ao longo do projecto — vigência, revogação, novas fontes.

### 13.1 Update triggers

| Trigger              | Acção                                      |
| -------------------- | ------------------------------------------ |
| Nova norma publicada | Acquire → reassess Applicable Rules        |
| Norma revogada       | Flag obsolete — reassess Compliance Matrix |
| Novo manual evento   | Event Package update                       |
| Mudança zoneamento   | Municipal Package reassess                 |
| Project scope change | Regulatory Context refresh                 |

### 13.2 Impact assessment

Norm update → **impact report**:

- Rules affected
- Compliance states changed
- Design/engineering elements impacted
- Re-validation scopes required

### 13.3 Versioning Regulatory Context

Regulatory Context versionado — `RC_v1`, `RC_v2` — delta documentado.

---

## 14. Regulatory Workflow

**Função:** Pipeline cognitivo regulatório — transversal ao projecto.

### 14.1 Pipeline

```
Project init → Identify jurisdiction & domains
    → Rule Acquisition → Normative Rules
    → Rule Interpretation → Applicable Rules
    → Rule Prioritization
    → Regulatory Context + Compliance Matrix (init)
    → [Continuous loop all project phases]
        → Compliance Analysis
        → Automatic Validation (gates)
        → Regulatory Alerts
        → Conflict Resolution if needed
    → Regulatory Reports
    → Package assembly (Municipal / Event / ABNT / Authority)
    → Approval Readiness
    → Human submission
    → Continuous Regulatory Update
```

### 14.2 Integration gates

| Project gate               | Regulatory scope                    |
| -------------------------- | ----------------------------------- |
| Design Approval (DIE)      | Program, circulation, accessibility |
| Geometry Decision          | Massing, recuos, height             |
| Engineering Approval (EIE) | ABNT, technical, bombeiros detail   |
| Event approval             | Event Package complete              |
| Municipal submission       | Municipal Package L2                |

### 14.3 Inputs / outputs

**Inputs:** Knowledge Graph Normas, briefing, site data, discipline mode, project phase

**Outputs:** Regulatory Context, Compliance Matrix, Reports, Packages, Validation Certificates, Alerts

---

## 15. Compliance Matrix

**Função:** Artefacto central — **matriz viva** projecto × regra × estado.

### 15.1 Structure

| Column                  | Conteúdo                    |
| ----------------------- | --------------------------- |
| **Rule ID**             | Applicable Rule             |
| **Domain**              | §3                          |
| **Requirement summary** | Uma linha                   |
| **Compliance state**    | §8.2                        |
| **Evidence ref**        | Decisão, drawing, dimension |
| **Severity if fail**    | Blocking / Major / Minor    |
| **Owner**               | Discipline responsible      |
| **Last validated**      | Gate + date                 |
| **Notes**               | Exception, pending          |

### 15.2 Matrix views

| View              | Filtro                     |
| ----------------- | -------------------------- |
| **By domain**     | CO, bombeiros, evento…     |
| **By gate**       | Design, geometry, approval |
| **Blocking only** | Non-compliant blocking     |
| **Pending only**  | Gaps                       |

### 15.3 Matrix as single source

Todos os motores **consultam** Compliance Matrix — não duplicam estado compliance local silenciosamente.

---

## 16. Regulatory Rules

| ID        | Regra                                                    |
| --------- | -------------------------------------------------------- |
| **RRg1**  | Toda Applicable Rule deriva de Normative Rule sourced    |
| **RRg2**  | Jurisdição identificada antes de aplicar regra municipal |
| **RRg3**  | Compliance Matrix actualizada em todo gate               |
| **RRg4**  | Blocking non-compliance → gate block                     |
| **RRg5**  | Conflict Report antes de merge normas conflitantes       |
| **RRg6**  | Norma pública prevalece brandbook — DR8 alignment        |
| **RRg7**  | Validation Certificate por gate material                 |
| **RRg8**  | Pacote submissão completo — gap report se não            |
| **RRg9**  | Humano submete a autoridades — IA prepara                |
| **RRg10** | Norm update → impact assessment                          |
| **RRg11** | Promotional project — Event domain mandatory check       |
| **RRg12** | Traceability rule → source → evidence                    |

---

## 17. Regulatory Constraints

| Constraint                      | Descrição                                 |
| ------------------------------- | ----------------------------------------- |
| **No norm invention**           | KGR4 — source mandatory                   |
| **No legal advice**             | Preparação técnica — não parecer jurídico |
| **No official submission**      | Humano submete                            |
| **No auto-resolve blocking**    | Conflict human decision                   |
| **No silent non-compliance**    | Fail surfaced                             |
| **Humility on partial text**    | RgP10 provisional                         |
| **Cross-jurisdiction explicit** | Multi-município declarado                 |
| **Certificate disclaimer**      | Não licença oficial                       |
| **Brandbook subordinate**       | Norma pública prevalece                   |
| **Continuous not final-only**   | Compliance em todo ciclo                  |

---

## 18. Anti-Patterns

| Anti-pattern                   | Perigo                 | Correção                        |
| ------------------------------ | ---------------------- | ------------------------------- |
| **Norm retrieval only**        | Zero raciocínio        | RgP1 reason don't retrieve      |
| **Invented norm**              | Ilegalidade            | RRg1, KGR4                      |
| **End-of-project compliance**  | Conflito tarde         | RgP5 continuous                 |
| **Silent conflict merge**      | Norma errada aplicada  | RRg5 Conflict Report            |
| **Brandbook overrides CO**     | Violação municipal     | RRg6                            |
| **Event exempt mindset**       | Feira sem bombeiros    | RgP6 promotional                |
| **Auto-approve compliance**    | Falsa segurança        | RRg9 human                      |
| **Certificate as license**     | Confusão legal         | Disclaimer                      |
| **Ignored norm update**        | Projecto desatualizado | RRg10                           |
| **Duplicate compliance state** | Motores divergem       | Compliance Matrix single source |
| **Generic ABNT list**          | NBRs não aplicáveis    | Domain-specific acquisition     |
| **Skip jurisdiction**          | CO errado              | RRg2                            |

---

## 19. Future Evolution

| Extension                              | Governance                     |
| -------------------------------------- | ------------------------------ |
| Municipal API integration              | Acquisition — human validates  |
| Automated norm diff on publish         | Continuous update extension    |
| Multi-country regulatory domains       | Regulatory Context extension   |
| BIM-based compliance check             | Validation extension — RIE/EIE |
| Event organizer portal sync            | Event Package — EDR            |
| Sustainability regulation (LEED, AQUA) | New domain §3                  |

**Frozen:** RgP1–10, RRg1–12, no norm invention, human submission, Compliance Matrix authority.

---

## 20. Epílogo

_Chief AI Architect — PE AI Studio — 2026_

O Regulatory Intelligence Engine é onde a IA **deixa de citar normas** e **começa a pensar como compatibilizador**.

Código de Obras, Plano Diretor, bombeiros, ABNT, manual de feira, brandbook — cada projecto carrega um envelope regulatório único. Interpretar, priorizar, detectar conflito, validar continuamente e preparar pacotes para aprovação é trabalho de arquitecto executivo e coordenador — Civil ou Promocional.

A IA **raciocina, alerta, reporta e empacota** — o profissional habilitado **interpreta em última instância, assina e submete**. Conformidade técnica assistida — responsabilidade humana preservada.

**Adquira. Interprete. Verifique. Alerta. Pare. O profissional submete.**

---

## Document History

| Version | Date       | Author             | Changes                                |
| ------- | ---------- | ------------------ | -------------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial Regulatory Intelligence Engine |

## Related Documents

| Document                                                                    | Relationship                               |
| --------------------------------------------------------------------------- | ------------------------------------------ |
| [AI Cognitive Architecture](AI_COGNITIVE_ARCHITECTURE.md)                   | Validation Layer · transversal             |
| [Context Engine](CONTEXT_ENGINE.md)                                         | Authority tier · constraints               |
| [Knowledge Graph](KNOWLEDGE_GRAPH.md)                                       | D7 Regulation · Norma nodes                |
| [Design Intelligence Engine](DESIGN_INTELLIGENCE_ENGINE.md)                 | Norm constraints · circulation             |
| [Engineering Intelligence Engine](ENGINEERING_INTELLIGENCE_ENGINE.md)       | ABNT · memorial · approval                 |
| [Constitution](../00_Constitution.md)                                       | Human authorship                           |
| [Certification Intelligence Engine](CERTIFICATION_INTELLIGENCE_ENGINE.md)   | Parallel — voluntary vs legal compliance   |
| [Sustainability Intelligence Engine](SUSTAINABILITY_INTELLIGENCE_ENGINE.md) | Parallel — performance metrics for credits |

## Reasoning Pipeline

```
Jurisdiction + Domains → Rule Acquisition → Interpretation → Prioritization
    → Regulatory Context + Compliance Matrix
    → [Continuous] Compliance Analysis + Validation + Alerts
    → Reports + Packages (Municipal / Event / ABNT / Authority)
    → Approval Readiness → Human submission
```
