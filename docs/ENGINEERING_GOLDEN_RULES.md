# ENGINEERING GOLDEN RULES

## Carta de Princípios — PE AI Studio

| Field           | Value                                 |
| --------------- | ------------------------------------- |
| **Document ID** | EGR-PEAI-2026                         |
| **Version**     | 1.0                                   |
| **Status**      | **Permanent — Charter of Principles** |
| **Owner**       | CTO                                   |
| **Effective**   | 2026-07-23                            |
| **Horizon**     | 10+ years                             |
| **Nature**      | Carta — **não é manual**              |

**Autoridade:** Este documento orienta o julgamento diário de todo engenheiro. Subordina-se à [Constitution](00_Constitution.md) e às [Executive Directives](directives/README.md). Não substitui [ENGINEERING_OS](ENGINEERING_OS.md) ou processos — **precede-os no espírito**. Quando tiveres dúvida e não houver tempo para abrir um manual, abre isto.

**Documentos de execução:** [ENGINEERING_OS](ENGINEERING_OS.md) · [ENGINEERING_MANUAL](ENGINEERING_MANUAL.md) · [ADRs](../adr/README.md) · [EDRs](../edr/README.md)

---

# Engineering Manifesto

PE AI Studio existe porque a arquitectura perdeu a memória do projecto. Briefings enteram em pastas. Decisões evaporam em e-mails. Geometria nasce antes do entendimento. A plataforma inverte essa ordem: **conhecimento antes da geometria**, autoria humana intacta, cada decisão rastreável.

A engenharia deste produto não é suporte à feature list. É a **guarda da integridade do sistema de pensamento** que o produto promete ao mercado. Construímos software onde o domínio fala a verdade, os eventos não mentem, a API não expõe o que não foi decidido, e a IA permanece na periferia — assistindo, nunca substituindo.

O padrão esperado não é velocidade com atalhos. É **disciplina com clareza**: camadas respeitadas, ports no domínio, testes que provam comportamento, reviews que recusam o conveniente, releases que podem ser explicadas linha a linha. Esperamos engenheiros que preferem dizer _não_ a entregar dívida invisível.

O legado que deixamos não é um repositório com mil ficheiros. É uma **referência de engenharia de plataforma cognitiva**: o Project Brain como prova de que Clean Architecture escala; ADRs e EDRs como prova de que decisões sobrevivem às equipas; um sistema operável em produção com SLA, observabilidade e rollback — construído por pessoas que trataram cada merge como entrada no histórico permanente do produto.

**Knowledge first. Boundaries sacred. Ship truth.**

---

# The Ten Golden Rules

## Rule 1 — Architecture Before Convenience

**Objetivo:** Preservar a integridade estrutural do sistema em cada alteração.

**Justificativa:** Atalhos de camada corrompem testabilidade, acoplam domínio a vendors e destroem o legado de referência que o PE AI Studio representa. Architecture v1.2 é congelada — conveniência não a altera; ADR altera.

| ✓ Correcto                                              | ✗ Incorrecto                                            |
| ------------------------------------------------------- | ------------------------------------------------------- |
| RFC → ADR Accepted → implementação de outbox na infra   | SQLAlchemy importado no domain porque "é mais rápido"   |
| Port `DomainEventPublisher` no domain; adapter na infra | Use case chama `requests.post` directamente para OpenAI |

**Checklist:**

- [ ] Esta mudança altera estrutura? → ADR primeiro
- [ ] Dependências apontam para dentro?
- [ ] Domain ignora framework, ORM e SDK de IA?

---

## Rule 2 — Domain Speaks Truth

**Objetivo:** Manter regras de negócio, invariantes e linguagem ubíqua no domínio.

**Justificativa:** Lógica na API ou na infraestrutura duplica-se, não se testa isoladamente e diverge silenciosamente. O domínio é o contrato com o produto.

| ✓ Correcto                                                | ✗ Incorrecto                                    |
| --------------------------------------------------------- | ----------------------------------------------- |
| `BrandProfile` valida immutability na construção do VO    | Router FastAPI valida regra de negócio com `if` |
| Evento `ProjectBrainCreated` — past tense, payload mínimo | Evento `CreatingProjectBrain` — present tense   |

**Checklist:**

- [ ] Nova regra de negócio está num entity, VO ou domain service?
- [ ] VOs são frozen onde aplicável?
- [ ] Evento registado no catálogo de domínio?

---

## Rule 3 — Clean Code Is Respect for the Next Engineer

**Objetivo:** Código legível, coeso, sem surpresas — hoje e daqui a cinco anos.

**Justificativa:** O próximo engenheiro pode ser tu às 2h num incidente. Código obscuro é dívida com juros morais.

| ✓ Correcto                                           | ✗ Incorrecto                                         |
| ---------------------------------------------------- | ---------------------------------------------------- |
| Um use case = uma acção de negócio; nomes do domínio | God class de 800 linhas "temporária" há três sprints |
| Erros de domínio semânticos traduzidos na API        | `except Exception: pass`                             |

**Checklist:**

- [ ] Função/classe tem uma responsabilidade clara?
- [ ] Nomes reflectem linguagem ubíqua?
- [ ] Zero `# type: ignore` / `# noqa` novos sem justificação?

---

## Rule 4 — Test Behavior, Not Implementation

**Objetivo:** Provar que o sistema faz o que promete — especialmente no domínio.

**Justificativa:** Coverage sem asserção de comportamento é teatro. Mutation score expõe testes fracos antes do cliente.

| ✓ Correcto                                                      | ✗ Incorrecto                                   |
| --------------------------------------------------------------- | ---------------------------------------------- |
| Teste de invariante: update com perfil inválido → `DomainError` | Teste que mocka metade do SUT e asserta `True` |
| Contract test por adapter de port                               | Skip silencioso `@pytest.mark.skip` sem issue  |

**Checklist:**

- [ ] Comportamento novo tem teste novo?
- [ ] Happy path + error path cobertos?
- [ ] Domain tests sem imports de ORM/FastAPI?

---

## Rule 5 — Observe Before You Operate

**Objetivo:** Tudo o que corre em produção deve ser mensurável, correlacionável e diagnósticável.

**Justificativa:** Sistemas invisíveis falham invisivelmente. Sem logs estruturados, traces e métricas, operação é adivinhação.

| ✓ Correcto                                          | ✗ Incorrecto                                |
| --------------------------------------------------- | ------------------------------------------- |
| `correlation_id` propagado request → use case → log | `print()` debug deixado em produção         |
| Span por use case; métrica `pe_ai_studio_*`         | Incidente investigado só com SSH e intuição |

**Checklist:**

- [ ] Request path tem correlation ID?
- [ ] Erros logados nível ERROR com contexto?
- [ ] Caminho crítico é traceável?

---

## Rule 6 — Security Is Not a Phase

**Objetivo:** Tratar auth, secrets, input e dados como requisitos permanentes — não backlog de "depois".

**Justificativa:** Security score 27 não é estatística — é risco real. AuthorshipGuard e fail-fast prod existem porque falhas aqui destroem confiança do produto.

| ✓ Correcto                                            | ✗ Incorrecto                    |
| ----------------------------------------------------- | ------------------------------- |
| Secrets em env/secret manager; auth tests 401/403/200 | API key no commit; `.env` no PR |
| AuthorshipGuard rejeita autor IA no domínio           | Bypass guard "só para demo"     |

**Checklist:**

- [ ] Zero secrets no diff?
- [ ] Input validado na borda + invariantes no domain?
- [ ] PR auth/security tem Security Reviewer?

---

## Rule 7 — Every Pull Request Is Audited

**Objetivo:** Nenhum código entra no histórico permanente sem revisão humana e CI verde.

**Justificativa:** Merge sem review é aposta. O histórico Git sobrevive às equipas; erros mergeados tornam-se folklore caro.

| ✓ Correcto                                           | ✗ Incorrecto                             |
| ---------------------------------------------------- | ---------------------------------------- |
| Self-review + checklist + reviewer + `make ci` verde | Self-approval excepto hotfix documentado |
| PR ≤ 400 linhas ou split justificado                 | PR de 2000 linhas "para ser mais rápido" |

**Checklist:**

- [ ] Template PR 100% preenchido?
- [ ] Reviewer correcto (BC owner / Arch / Security)?
- [ ] CI verde no HEAD?

---

## Rule 8 — Technical Debt Must Be Visible

**Objetivo:** Dívida explícita, priorizada e paga — nunca enterrada.

**Justificativa:** Dívida oculta compõe juros até o sistema para. TODO silencioso é mentira ao futuro.

| ✓ Correcto                                               | ✗ Incorrecto                                    |
| -------------------------------------------------------- | ----------------------------------------------- |
| `# TODO(issue-123): ...` linkado; dívida no sprint retro | `FIXME` sem issue; hack "temporário" permanente |
| Refactor PR separado quando >50% do diff                 | Drive-by refactor unrelated misturado sem aviso |

**Checklist:**

- [ ] TODOs têm issue linkada?
- [ ] Dívida nova discutida no review?
- [ ] Waive de quality gate documentado?

---

## Rule 9 — Document Decisions, Not Just Code

**Objetivo:** ADR para arquitectura; EDR para engenharia; docs no mesmo PR que structure change.

**Justificativa:** Código sem decisão documentada recomeça debate a cada onboarding. Anti-drift é feature.

| ✓ Correcto                                                | ✗ Incorrecto                                |
| --------------------------------------------------------- | ------------------------------------------- |
| ADR Accepted antes de outbox; EDR Approved antes de Redis | "A gente lembra porque escolhemos Pinecone" |
| C4/layer docs actualizados no PR estrutural               | Docs "no PR seguinte" que nunca chega       |

**Checklist:**

- [ ] Mudança arch → ADR linkado?
- [ ] Mudança eng material → EDR linkado?
- [ ] Tier-1 metadata actualizado?

---

## Rule 10 — You Own What You Ship

**Objetivo:** Cada engenheiro responde pelo comportamento, operação e qualidade do que entrega.

**Justificativa:** Ownership difuso é ownership nulo. On-call, postmortem e rollback começam no author — não num colega anónimo.

| ✓ Correcto                                                       | ✗ Incorrecto                        |
| ---------------------------------------------------------------- | ----------------------------------- |
| Author responde review <24h; runbook actualizado pós-feature ops | "Não foi meu PR" num incidente S2   |
| Rollback plan antes de release                                   | Deploy e ir embora sem health check |

**Checklist:**

- [ ] Sei operar o que mergeei?
- [ ] Runbook/alerts actualizados se path crítico?
- [ ] Blocker escalado em <4h?

---

# The Seven Engineering Promises

## Promise 1 — We Will Not Deliberately Break Architecture

**Compromisso:** Não violaremos camadas, boundaries ou ADRs Accepted por conveniência de sprint.

**Explicação:** A arquitectura é o contrato entre produto e runtime. Quebrá-la por deadline cria custo composto que nenhuma sprint recupera. Se a arquitectura estiver errada, mudamo-la por ADR — não por import proibido às escondidas.

---

## Promise 2 — We Will Not Publish Code Without Compatible Tests

**Compromisso:** Comportamento novo chega com teste novo. CI verde não é negociável.

**Explicação:** Código sem teste é opinião executável. No PE AI Studio, domain ≥95% coverage não é vanity — é prova de que invariantes de autoria e rastreabilidade sobrevivem a refactors.

---

## Promise 3 — We Will Not Accept Hidden Technical Debt

**Compromisso:** Dívida é registada, estimada e visível — nunca enterrada em merge silencioso.

**Explicação:** Débito oculto é falta de respeito pela equipa futura. Prometemos issues linkadas, retro actions tracked, e honestidade no sprint review.

---

## Promise 4 — We Will Not Merge Without Review

**Compromisso:** Todo PR auditado. Excepção: hotfix produção com documentação e aprovação retrospectiva em 24h.

**Explicação:** Review não é burocracia — é distribuição de responsabilidade cognitiva. Dois olhos veem o que um olho cansado ignora.

---

## Promise 5 — We Will Not Let AI Into the Domain

**Compromisso:** LLM, embeddings e prompts ficam no AI Gateway e infraestrutura — nunca em entities, VOs ou regras de negócio.

**Explicação:** Constitution §5. IA no domain torna regras de negócio não-determinísticas e destrói AuthorshipGuard. Assistimos; não delegamos julgamento arquitectónico à máquina.

---

## Promise 6 — We Will Make Production Diagnosable

**Compromisso:** Todo caminho crítico terá logs, métricas ou traces antes de ser exposto externamente.

**Explicação:** Operar às cegas é operar irresponsavelmente. Observabilidade não é Sprint 15 nice-to-have — é condição de existência em produção.

---

## Promise 7 — We Will Leave the Codebase Better Than We Found It

**Compromisso:** Boy Scout Rule dentro do scope do PR — sem drive-by não relacionado, com melhoria contínua dentro da story.

**Explicação:** Legado não se constrói em hackathons de refactor. Constrói-se em centenas de merges pequenos, honestos, reversíveis.

---

# The Seven Engineering Sins

## Sin 1 — The Layer Violation

**Proibido:** Importar infra, ORM, FastAPI ou SDK de IA no domain/application.

**Perigo:** Domínio deixa de ser testável; vendors infiltram regras de negócio; import-linter perde significado.

**Evitar:** Ports no domain; adapters na infra; composition root único.

**Corrigir:** Extract port; move adapter; rerun `make import-lint`; ADR se boundary mudou.

---

## Sin 2 — The Silent Event Loss

**Proibido:** Publicar evento antes de persistir aggregate; descartar eventos após save.

**Perigo:** Rastreabilidade — promessa central do produto — torna-se mentira operacional.

**Evitar:** Outbox pattern (ADR-0030); testes de integração dispatch.

**Corrigir:** Transactional outbox; replay; incident postmortem se prod.

---

## Sin 3 — The Unreviewed Merge

**Proibido:** Merge com CI vermelho, self-approval habitual, ou bypass de hooks.

**Perigo:** Regressões em `develop`; histórico Git como depositório de erros evitáveis.

**Evitar:** Checklist merge; peer review; branch protection.

**Corrigir:** Revert forward; postmortem; reforço gates se recorrente.

---

## Sin 4 — The Secret in the Repository

**Proibido:** API keys, tokens, passwords, `.env` com secrets no Git.

**Perigo:** Compromisso total; rotação de emergência; perda de confiança cliente.

**Evitar:** Secret manager; `.env.example` only; pre-commit secret scan.

**Corrigir:** Rotate imediato; purge history se necessário; incident S1.

---

## Sin 5 — The Fiction Test

**Proibido:** Testes que não assertam comportamento; coverage gaming; skip eterno.

**Perigo:** Falsa confiança; production descobre bugs que CI "passou".

**Evitar:** Test behavior; mutation testing domain; issue por skip.

**Corrigir:** Rewrite tests; mutmut baseline; QG-07 enforcement.

---

## Sin 6 — The Architecture Afterthought

**Proibido:** Implementar mudança estrutural e "escrever ADR depois".

**Perigo:** Decisões untraceable; onboarding re-debate; drift da v1.2.

**Evitar:** ADR Accepted before code; arch reviewer em PR estrutural.

**Corrigir:** Stop merge; retroactive ADR só documenta — não legitima código já wrong.

---

## Sin 7 — The Abandoned Ownership

**Proibido:** Merge feature ops-critical e desaparecer; ignorar review comments; não escalar blockers.

**Perigo:** Bus factor 1; incidentes sem resposta; moral da equipa erodida.

**Evitar:** Owner no Kanban; SLA review 24h; on-call rotation v2.0.

**Corrigir:** Reassign owner; tech lead pairing; retro action item.

---

# The Engineering Mindset

| Princípio                | Significado no PE AI Studio                                                                 |
| ------------------------ | ------------------------------------------------------------------------------------------- |
| **Qualidade**            | Correctness before speed. Um bug em AuthorshipGuard vale mais que dez features.             |
| **Simplicidade**         | A solução mais simples que cumpre ADR e testes vence. YAGNI no domain; rigor na boundary.   |
| **Escalabilidade**       | Escalar equipas e BCs — não prematuramente requests/segundo. Outbox antes de Kafka heroics. |
| **Performance**          | Medir antes de optimizar. p95 <250ms é SLO — não opinião.                                   |
| **Segurança**            | Fail-closed. Default deny. Human authorship inviolável.                                     |
| **Manutenibilidade**     | Código que outro lê em 10 minutos. ADR/EDR explicam o _porquê_.                             |
| **Clareza**              | Nomes do domínio. PRs pequenos. Decisões numa frase.                                        |
| **Ownership**            | Tu merges, tu responds. Runbooks são parte da feature.                                      |
| **Responsabilidade**     | Escalar cedo. Dizer não quando dívida é o preço. Postmortem blameless.                      |
| **Aprendizado contínuo** | Retro actions viram tasks. Audit reports alimentam próximo sprint — não gaveta.             |

**Mantra interno:** _Simples, testável, traceável, reversível._

---

# Daily Decision Framework

Antes de implementar — ou a meio se surgir dúvida — responde:

| #   | Pergunta                                                   | Se **Não** →                                                                         |
| --- | ---------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| 1   | **Esta mudança melhora o sistema** (correctness, ops, DX)? | Para. Reformule ou descarte. Opção "só porque PM pediu" sem valor técnico → escalar. |
| 2   | **Respeita a arquitectura** (camadas, ADR, v1.2 frozen)?   | Para. ADR primeiro se structural. Nunca "depois arranjamos".                         |
| 3   | **Existe alternativa mais simples** com mesmo outcome?     | Para. Spike ≤4h ou pair review. Complexidade exige justificação escrita.             |
| 4   | **Aumenta dívida técnica** de forma não registada?         | Para. Issue + estimativa ou refactor no scope.                                       |
| 5   | **É testável** sem rede/prod?                              | Para. Redesign boundary até mockable.                                                |
| 6   | **É observável** se path crítico?                          | Para em prod-bound features. Logs/traces no mesmo PR ou issue blocking release.      |
| 7   | **É segura** (auth, input, secrets, AI isolation)?         | Para. Security Reviewer antes de merge.                                              |
| 8   | **É reversível** (rollback plan, feature flag)?            | Para em prod/deploy. Document rollback antes de merge release.                       |

### Quando interromper a implementação

**Pare imediatamente** se:

- Violas Constitution ou ADR Accepted — mesmo com pressão de sprint
- Não consegues escrever teste de comportamento sem mockar metade do universo
- Descobres que precisas de mudar boundary arquitectural a meio — **stop**, ADR
- Secrets ou PII aparecem no diff
- CI vermelho e consideras merge "só desta vez"

**Pausa e escala** (Tech Lead / Architect <4h) se:

- Duas alternativas válidas com trade-offs significativos → EDR
- Performance ou security impact desconhecido em path crítico
- Blocker externo (infra, key, dependency) sem workaround documentado

**Continua** quando todas as oito perguntas são **Sim** ou têm waiver documentado aprovado.

---

# Definition of Excellence

Excelência no PE AI Studio não é heroísmo individual. É **sistema previsível que entrega verdade ao produto**.

| Dimensão         | Excelência significa…                                                        |
| ---------------- | ---------------------------------------------------------------------------- |
| **Qualidade**    | Zero regressions conhecidas em `main`; defect escape <3% v2.0                |
| **Engenharia**   | CI ≥99%; PR cycle previsível; checklists habituais — não excepção            |
| **Arquitectura** | import-linter 0 violations; Event Health ≥85; ADR/EDR linkage 100%           |
| **Produto**      | 8/8 use cases REST; authorship preserved end-to-end; decisions traceable     |
| **Testes**       | ≥300 tests; domain mutation ≥90%; behavior proven — not coverage theater     |
| **Segurança**    | Score ≥75; 100% endpoints auth; pip-audit clean; zero secrets in repo        |
| **Performance**  | p95 read <250ms; load baseline ATAM pass; error budget respected             |
| **Cultura**      | Reviews honestos; postmortems blameless; blockers escalados; retro com acção |

**Excelência mínima aceitável:** Composite Engineering Score ≥72 (v2.0 target). Abaixo disso, release externa não — independentemente de demo bonita.

---

# Engineering Oath

_Na integração à equipa de engenharia do PE AI Studio — ou perante um release major — declaro:_

Eu comprometo-me a construir software onde **conhecimento precede geometria** e **autoria humana permanece inviolável**.

Comprometo-me a **respeitar camadas e boundaries** — a pedir ADR quando a estrutura muda, e EDR quando a engenharia material muda.

Comprometo-me a **não mergear código** que não eu mesmo revisaria em produção às 3h — testado, observável, seguro, documentado.

Comprometo-me a **recusar atalhos silenciosos**: dívida oculta, testes fictícios, secrets no repo, IA no domain.

Comprometo-me a **proteger o histórico permanente** deste produto — cada commit, cada PR, cada decisão — como entrada num sistema que escritórios de arquitectura confiarão para governar projectos reais.

Comprometo-me a **escalar cedo, revisar com rigor, e corrigir com humildade** quando falhar.

_Assumo responsabilidade pelo que entrego. Assumo ownership pelo que permanece._

---

# Epílogo

_Mensagem do CTO — 2026_

Este documento não pede que acredites em slogans. Pede que **disciplina técnica seja o teu default** quando ninguém estiver a olhar.

O PE AI Studio será mantido por engenheiros que ainda não foram contratados, sobre infra que ainda não existe, para projectos que ainda não foram concebidos. O código que escreves hoje — Project Brain, outbox, gateway, auth — será lido como **texto fundacional**, da mesma forma que lemos bases de sistemas que sobreviveram décadas.

Não construímos para impressionar num demo. Construímos para **perdurar auditável**: cada decisão com ADR ou EDR, cada merge com review, cada release com rollback, cada incidente com postmortem que melhora o sistema.

Daqui a dez anos, alguém abrirá este ficheiro. Se ainda fizer sentido sem reescrita, teremos cumprido a missão. Se precisar de revisão, que seja porque o produto cresceu além do que imaginámos — não porque cortámos atalhos que este documento proíbe.

**Guarda a arquitectura. Prova com testes. Documenta decisões. Entrega com ownership.**

_Knowledge first. Ship truth._

---

## Document History

| Version | Date       | Author | Note                                 |
| ------- | ---------- | ------ | ------------------------------------ |
| 1.0     | 2026-07-23 | CTO    | Charter inicial — horizonte 10+ anos |

**Revisão programada:** 2036 — ou ad-hoc se Constitution amendment only.

**Este documento não expira por sprint. Expira por mudança de era.**
