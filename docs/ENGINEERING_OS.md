# PE AI Studio — Engineering Operating System

## Constituição da Engenharia

## Document Control

| Field                       | Value                                                                                    |
| --------------------------- | ---------------------------------------------------------------------------------------- |
| **Document ID**             | EOS-PEAI-2026                                                                            |
| **Version**                 | 1.0                                                                                      |
| **Status**                  | **Active — Official Engineering Constitution**                                           |
| **Architecture Baseline**   | v1.2 (frozen)                                                                            |
| **Implementation Baseline** | v1.1.0 (Sprint 2)                                                                        |
| **Owner**                   | **CTO**                                                                                  |
| **Co-owners**               | VP Engineering · Chief Software Architect                                                |
| **Last Reviewed**           | 2026-07-23                                                                               |
| **Audience**                | Toda a organização de engenharia — developers, leads, architects, QA, SRE, TPM, security |
| **Classification**          | Internal — Engineering Authority                                                         |

**Autoridade:** Este documento é a **Constituição da Engenharia** do PE AI Studio — o _Operating System_ oficial que governa valores, processos, gates, ownership, métricas e operação. Todo engenheiro, reviewer e líder técnico opera dentro deste sistema. Em conflito de processo de engenharia, prevalecem:

```
Product Constitution → Executive Directives → Engineering Golden Rules → Engineering OS → GOVERNANCE → Manuals & Registries
```

**Directiva executiva:** [directives/EXECUTIVE_DIRECTIVE_001.md](directives/EXECUTIVE_DIRECTIVE_001.md) — **Fase de Implementação autorizada (2026-07-23).**

**Carta de princípios:** [ENGINEERING_GOLDEN_RULES.md](ENGINEERING_GOLDEN_RULES.md) — orientação diária, regras de ouro, juramento. **Não é manual.**

**Documentos filhos (detalhe operacional — não duplicar, referenciar):**

| Tema                        | Documento                                                                                                     |
| --------------------------- | ------------------------------------------------------------------------------------------------------------- |
| Carta de princípios         | [ENGINEERING_GOLDEN_RULES.md](ENGINEERING_GOLDEN_RULES.md)                                                    |
| Manual operacional          | [ENGINEERING_MANUAL.md](ENGINEERING_MANUAL.md)                                                                |
| Programa de execução        | [MASTER_PROGRAM.md](MASTER_PROGRAM.md)                                                                        |
| Governança arquitectural    | [GOVERNANCE.md](GOVERNANCE.md)                                                                                |
| Quality Gates (25)          | [governance/QUALITY_GATES_REGISTRY.md](governance/QUALITY_GATES_REGISTRY.md)                                  |
| EDR (Engineering Decisions) | [governance/EDR_STANDARD.md](governance/EDR_STANDARD.md) · [edr/README.md](../edr/README.md)                  |
| Code Review                 | [governance/CODE_REVIEW_PROCESS.md](governance/CODE_REVIEW_PROCESS.md)                                        |
| Testes                      | [testing/TESTING_STRATEGY.md](testing/TESTING_STRATEGY.md) · [testing/TEST_MATRIX.md](testing/TEST_MATRIX.md) |
| Kanban                      | [sprints/factory/KANBAN_ENTERPRISE.md](sprints/factory/KANBAN_ENTERPRISE.md)                                  |
| Releases Git                | [REPOSITORY_RELEASE_GUIDE.md](../REPOSITORY_RELEASE_GUIDE.md)                                                 |
| Product Constitution        | [00_Constitution.md](00_Constitution.md)                                                                      |

---

# Part I — Fundamentos

## 1. Valores de Engenharia

Os valores derivam da [Constituição de Produto](00_Constitution.md) e definem **como** a engenharia opera:

| #      | Valor                     | Significado                              | Comportamento esperado                                            |
| ------ | ------------------------- | ---------------------------------------- | ----------------------------------------------------------------- |
| **V1** | **Truth over speed**      | O código e os docs reflectem a realidade | Não declarar "done" sem testes; validation reports honestos       |
| **V2** | **Traceability**          | Toda decisão tem origem                  | ADR, commits convencionais, eventos, correlation IDs              |
| **V3** | **Boundaries are sacred** | Camadas e BCs são contratos              | import-linter blocking; ports no domain                           |
| **V4** | **Audit everything**      | Nada entra sem revisão                   | Todo PR auditado; CI verde; checklists completos                  |
| **V5** | **Safe by default**       | Segurança e authorship não são opcionais | AuthorshipGuard inviolável; fail-fast prod; secrets nunca no repo |
| **V6** | **Ship releasable**       | `main` e `develop` sempre deployáveis    | Release train; hotfix disciplinado; rollback forward              |
| **V7** | **Measure to improve**    | O que não se mede não se gere            | KPIs, SLOs, scorecard, dashboards                                 |
| **V8** | **Human in the loop**     | AI assiste; humanos decidem              | Gateway isolado; prompts versionados; review obrigatório          |

---

## 2. Princípios de Engenharia

Princípios invioláveis — violação exige ADR + aprovação CTO:

| #       | Princípio                         | Fonte            | Implicação                                 |
| ------- | --------------------------------- | ---------------- | ------------------------------------------ |
| **P1**  | Knowledge before geometry         | Constitution §1  | Domain e eventos antes de engines/UI       |
| **P2**  | Human authorship preserved        | Constitution §2  | AuthorshipGuard nunca enfraquecido         |
| **P3**  | Every decision traceable          | Constitution §3  | ADRs, eventos, audit trail                 |
| **P4**  | Execution engines are outer layer | Constitution §4  | Rhino/GH via adapters only                 |
| **P5**  | AI assists, never replaces        | Constitution §5  | Sem AI no domain; async gateway            |
| **P6**  | Architecture before code          | GOVERNANCE §6    | ADR Accepted antes de código estrutural    |
| **P7**  | Dependencies point inward         | ADR-0001         | Clean Architecture enforced                |
| **P8**  | Ports in domain                   | ADR-0027         | `domain/ports/` — não `application/ports/` |
| **P9**  | No shared/contracts               | ADR-0026         | BC-owned ports e ACL                       |
| **P10** | Outbox before dispatch            | ADR-0030         | Eventos na mesma transacção do aggregate   |
| **P11** | Every PR audited                  | EOS §13          | Merge proibido sem review                  |
| **P12** | Test the behavior                 | TESTING_STRATEGY | Domain ≥95% coverage target                |
| **P13** | Extend, do not invade             | Bible v1.0       | Inner layers estáveis; outer evoluem       |

**North Star operacional:**

```
Correct domain → Reliable events → Secure API → Observable AI → Production SLA
```

---

# Part II — Fluxo de Desenvolvimento

## 3. Fluxo Git

PE AI Studio adopta **GitFlow adaptado** para releases + **GitHub Flow** no ciclo diário.

```mermaid
flowchart TB
    subgraph plan [Planear]
        RFC[RFC / Story]
        ADR[ADR Accepted]
        DOR[Definition of Ready]
    end
    subgraph build [Construir]
        BR[feature/* branch]
        CODE[Implement + Test]
        COMMIT[Conventional Commits]
    end
    subgraph verify [Verificar]
        PRE[Checklists]
        CI[make ci]
        PR[Pull Request]
        REV[Reviews]
    end
    subgraph integrate [Integrar]
        MERGE[Squash → develop]
        REL[release/* stabilize]
        TAG[Tag SemVer → main]
    end
    subgraph operate [Operar]
        CD[CD staging/prod]
        OBS[Observabilidade]
        HOT[hotfix/*]
    end
    RFC --> ADR --> DOR --> BR --> CODE --> COMMIT
    COMMIT --> PRE --> CI --> PR --> REV --> MERGE
    MERGE --> REL --> TAG --> CD --> OBS
    TAG --> HOT --> TAG
```

| Fase          | Entrada        | Saída                     | Gate                  |
| ------------- | -------------- | ------------------------- | --------------------- |
| **Plan**      | Story / RFC    | ADR Accepted, task Ready  | DoR                   |
| **Build**     | feature branch | Código + testes + docs    | Self-review           |
| **Verify**    | PR aberto      | Review aprovado, CI verde | QG Registry + Reviews |
| **Integrate** | Merge develop  | release branch estável    | Sprint DoD            |
| **Release**   | release/*      | Tag em `main`             | Release Review        |
| **Operate**   | Deploy         | SLOs cumpridos            | Production Checklist  |

**Regras invioláveis:**

- Proibido force push em `main` ou `develop`
- Proibido rebase de branches partilhadas
- Proibido merge com CI vermelho
- Proibido commit directo em `main` / `develop` (excepto release engineer documentado)
- Branch feature: delete após merge

Detalhe: [ENGINEERING_MANUAL §3](ENGINEERING_MANUAL.md) · [REPOSITORY_RELEASE_GUIDE](../REPOSITORY_RELEASE_GUIDE.md)

---

## 4. Branches

| Branch         | Propósito                               | Proteção             | Merge de                         |
| -------------- | --------------------------------------- | -------------------- | -------------------------------- |
| `main`         | Histórico production-ready, tags SemVer | PR only; CI required | `release/*`, `hotfix/*`          |
| `develop`      | Integração próxima release              | PR only; CI required | `feature/*`, back-merge releases |
| `feature/*`    | Story / task coesa                      | —                    | → `develop`                      |
| `release/*`    | Estabilização pré-tag                   | Bugfix only          | → `main` + `develop`             |
| `hotfix/*`     | Correção urgente em prod                | CI required          | → `main` + `develop`             |
| `experiment/*` | Spike / POC                             | Opcional CI          | → `develop` se promovido via ADR |

**Naming:**

```
feature/{scope}-{short-slug}     # preferido
feature/sprint-3-outbox-adapter
release/v{major}.{minor}.{patch}
release/arch-v{major}.{minor}.{patch}
hotfix/{short-slug}
experiment/{topic}
```

**Merge methods:**

| Origem → Destino                | Método           |
| ------------------------------- | ---------------- |
| `feature/*` → `develop`         | **Squash merge** |
| `release/*` → `main`            | **Merge commit** |
| `release/*` → `develop`         | Merge commit     |
| `hotfix/*` → `main` + `develop` | Merge commit     |

---

## 5. Versionamento

### 5.1 Três dimensões independentes

| Dimensão                   | Autoridade | Exemplo              | Trigger                 |
| -------------------------- | ---------- | -------------------- | ----------------------- |
| **Architecture Version**   | CTO        | **1.2 (frozen)**     | ADR + CTO approval only |
| **Implementation Version** | Tech Lead  | Sprint 2 → Sprint 15 | Sprint close            |
| **Documentation Version**  | Doc owner  | Per Tier-1 metadata  | Substantive doc edit    |

Registry: [IMPLEMENTATION_VERSION.md](IMPLEMENTATION_VERSION.md)

### 5.2 Duas linhas de tags

| Linha              | Formato                   | O que marca                       |
| ------------------ | ------------------------- | --------------------------------- |
| **Architecture**   | `arch-vMAJOR.MINOR.PATCH` | Corpus docs, ADRs, C4, governança |
| **Implementation** | `vMAJOR.MINOR.PATCH`      | Código executável                 |

### 5.3 SemVer — Implementation

| Bump      | Quando                                     | Exemplo          |
| --------- | ------------------------------------------ | ---------------- |
| **MAJOR** | Breaking contract domain/API; Constitution | `v2.0.0`         |
| **MINOR** | Phase/sprint delivery                      | `v1.2.0` (Pulse) |
| **PATCH** | Bugfix, hotfix                             | `v1.1.1`         |

Breaking changes exigem **ADR Accepted** + secção `BREAKING CHANGE:` no commit.

---

## 6. Conventional Commits

Formato **obrigatório**:

```
{type}({scope}): {description}

[optional body]

[optional footer]
```

| Type       | Uso                          |
| ---------- | ---------------------------- |
| `feat`     | Nova funcionalidade          |
| `fix`      | Bug fix                      |
| `docs`     | Só documentação              |
| `test`     | Só testes                    |
| `refactor` | Sem mudança de comportamento |
| `chore`    | Tooling, CI, deps            |
| `style`    | Formatação                   |
| `perf`     | Performance                  |

**Scopes:** `domain`, `application`, `infrastructure`, `api`, `shared`, `adr`, `docs`, `ci`, `release`, `{bc}` (ex. `project-brain`)

**Exemplo:**

```
feat(infrastructure): add OutboxEventPublisher adapter
fix(domain): enforce BrandProfile immutability on update
docs(adr): accept ADR-0030 transactional outbox
```

---

## 7. Release Train

Modelo **release train** — 5 minor releases + 1 major, cada uma fecha um capability gate:

```mermaid
flowchart LR
    V11[v1.1.0 Persistence ✅]
    V12[v1.2.0 Pulse]
    V13[v1.3.0 Identity]
    V14[v1.4.0 Cognition]
    V15[v1.5.0 Insight]
    V20[v2.0.0 Production]

    V11 --> V12 --> V13 --> V14 --> V15 --> V20
```

| Release    | Codename   | Sprints | Gate Theme            | Exposição externa             |
| ---------- | ---------- | ------- | --------------------- | ----------------------------- |
| **v1.2.0** | Pulse      | 3–4     | Events live post-save | Integrações internas          |
| **v1.3.0** | Identity   | 5–6     | JWT all endpoints     | **Piloto externo autorizado** |
| **v1.4.0** | Cognition  | 7–9     | AI + KM E2E           | Design partner pilot          |
| **v1.5.0** | Insight    | 10–11   | OTel + readiness      | Staging operations            |
| **v2.0.0** | Production | 12–15   | SLA + DR + CD         | **General availability**      |

**Mecânica:**

| Actividade    | Standard                                      |
| ------------- | --------------------------------------------- |
| Branch cut    | `release/vX.Y.Z` from `develop`               |
| Stabilization | Bugfix only; no features                      |
| Merge         | Merge commit → `main`; back-merge → `develop` |
| Tag           | Annotated SemVer `vX.Y.Z`                     |
| Validation    | Sprint validation report + release manifest   |
| Rollback      | Forward fix only — nunca apagar tags públicas |

Autoridade: [MASTER_PROGRAM Part V](MASTER_PROGRAM.md) · [ENGINEERING_MANUAL §10](ENGINEERING_MANUAL.md)

---

## 8. Sprint

| Parâmetro    | Valor                                          |
| ------------ | ---------------------------------------------- |
| **Duração**  | 2 semanas (10 dias úteis)                      |
| **Planning** | Day 1 — stories Ready, capacity, ADRs assigned |
| **Daily**    | Standup — yesterday / today / blockers         |
| **Review**   | Day 10 — demo + validation report              |
| **Retro**    | Day 10 — process improvements                  |

**Artefactos por sprint:**

| Artefacto                              | Owner     |
| -------------------------------------- | --------- |
| Sprint plan / factory pack             | TPM       |
| Task prompts (`docs/sprints/prompts/`) | Tech Lead |
| Validation report                      | Tech Lead |
| IMPLEMENTATION_VERSION bump            | Architect |
| Retro notes                            | TPM       |

**Definition of Ready (DoR):** story Ready quando descrição clara, critérios testáveis, ADR se arch, owner assignado, dependências resolvidas, prompt disponível.

**Definition of Done (DoD):** código merged via PR, testes, `make ci` verde, docs actualizados, review completo, demo-able.

**Sprint Done:** sprint goal atingido, validation report, `make docs-check` zero warnings, retro, release branch se phase complete.

Detalhe: [ENGINEERING_MANUAL §12–14](ENGINEERING_MANUAL.md) · [MASTER_PROGRAM Part XVI](MASTER_PROGRAM.md)

---

## 9. Kanban

Board enterprise para Sprints 3–15 — política oficial:

| Coluna          | WIP Limit | Entrada                | Saída                       |
| --------------- | --------- | ---------------------- | --------------------------- |
| **Backlog**     | ∞         | Story definida         | DoR → Ready                 |
| **Ready**       | 20        | DoR completo           | Dev pick → In Progress      |
| **In Progress** | 8         | Branch criada          | PR → Code Review            |
| **Code Review** | 10        | PR + CI                | Approved → Testing          |
| **Testing**     | 8         | CI green               | DoT → Done                  |
| **Done**        | ∞         | DoD + DoT              | Sprint close                |
| **Blocked**     | —         | Impediment documentado | Resolvido → coluna anterior |

**Definições:**

| Sigla     | Quando verificado                     |
| --------- | ------------------------------------- |
| **DoR**   | Card entra Ready                      |
| **DoD**   | Card entra Done                       |
| **DoT**   | Saída de Testing                      |
| **DoRel** | Release tag sprints (4, 6, 9, 11, 15) |

Autoridade: [KANBAN_ENTERPRISE.md](sprints/factory/KANBAN_ENTERPRISE.md)

---

# Part III — Governança Técnica

## 10. ADR (Architecture Decision Records)

Fluxo obrigatório: **RFC → Discussão → ADR Accepted → Implementação → Review**

| Regra                        | Detalhe                                              |
| ---------------------------- | ---------------------------------------------------- |
| No arch change without ADR   | Mudança estrutural bloqueada sem ADR Accepted        |
| ADRs immutable               | Supersede com novo ADR — nunca editar texto Accepted |
| Frozen Bible / v1.2 boundary | CTO approval obrigatório                             |
| Numbering                    | Append-only em `adr/NNNN-{slug}.md`                  |
| Cycle time target            | ≤ 5 dias úteis (KPI-11)                              |

**Triggers ADR obrigatório:**

- Novo BC, agregado, evento de domínio, port placement
- Outbox, bus, broker, workers
- Auth strategy, AI gateway, observability stack
- Breaking API ou domain contract
- Mudança frozen boundary Architecture v1.2

Index: [adr/README.md](../adr/README.md) · Processo: [GOVERNANCE §6](GOVERNANCE.md)

---

## 11. Architecture Review

**Quando:** PRs com impacto estrutural, ADR, BC novo, eventos, ports, composition root, integração cross-engine.

| Campo           | Definição                                                      |
| --------------- | -------------------------------------------------------------- |
| **Owner**       | Chief Software Architect                                       |
| **Reviewer**    | Architecture Reviewer (designado)                              |
| **Aprovações**  | 2 (incl. Architecture Reviewer)                                |
| **Gate**        | QG-01, QG-04                                                   |
| **Ferramentas** | import-linter · `make architecture` (S14+) · ADR registry      |
| **Critério**    | 0 layer violations; ADR traceable; ports em `domain/ports/`    |
| **Output**      | Checklist arch completo + comentário APPROVE / REQUEST CHANGES |

**Checklist mínimo:**

- [ ] ADR Accepted ou N/A documentado
- [ ] Dependências inward — import-linter pass
- [ ] Ports no domain; adapters na infra
- [ ] Eventos past tense; catálogo actualizado
- [ ] Sem forbidden packages (`shared/contracts/`, etc.)
- [ ] Composition root correcto (ADR-0022)
- [ ] C4/layer docs actualizados se structure change

Referência: [CODE_REVIEW_PROCESS §2](governance/CODE_REVIEW_PROCESS.md) · [ARCHITECTURE_QUALITY_GATES](ARCHITECTURE_QUALITY_GATES.md)

---

## 12. Code Review

> **Todo Pull Request deve ser auditado.** Nenhum merge sem revisão humana + CI verde.

| Tipo PR      | Aprovações | Reviewer especial     |
| ------------ | ---------- | --------------------- |
| Docs-only    | 1          | —                     |
| Bugfix local | 1          | BC owner              |
| Feature      | 1          | BC owner              |
| Architecture | 2          | Architecture Reviewer |
| Security     | 2          | Security Reviewer     |
| Release      | 2          | Tech Lead + Architect |

**18 dimensões de auditoria** — ver [CODE_REVIEW_CHECKLIST](governance/templates/CODE_REVIEW_CHECKLIST.md):

DDD · SOLID · Hexagonal · Clean Code · Complexidade · Testes · Segurança · Performance · Observabilidade · Documentação · ADR · Naming · Debt · AI isolation · Events · Authorship · API contract · Migration safety

**Vereditos:** Approve · Request Changes · Reject (R-01–R-24)

Autoridade: [CODE_REVIEW_PROCESS.md](governance/CODE_REVIEW_PROCESS.md)

---

## 13. Security Review

**Quando:** auth, secrets, input externo, SQL raw, AI prompts, config produção, CORS, upload.

| Campo            | Definição                                              |
| ---------------- | ------------------------------------------------------ |
| **Owner**        | Security Champion                                      |
| **Gate**         | QG-12, QG-13, QG-14 (S7+)                              |
| **Ferramentas**  | pip-audit · bandit · auth test suite · OWASP checklist |
| **Critério**     | 0 secrets no repo; 401/403/200 tests; parametrized SQL |
| **Target score** | ≥60 (v1.3) → ≥75 (v2.0)                                |

**Checklist mínimo:**

- [ ] Sem secrets, tokens, `.env` no diff
- [ ] Input validation na borda + invariantes domain
- [ ] Auth tests: missing token, expired, valid
- [ ] AuthorshipGuard intacto — AI author rejeitado
- [ ] pip-audit clean (blocking S6+)
- [ ] Fail-fast production config guard
- [ ] AI: gateway isolation; prompt injection tests (S7+)

Referência: [SECURITY_AUDIT_REPORT.md](audits/SECURITY_AUDIT_REPORT.md)

---

## 14. Performance Review

**Quando:** endpoints novos, queries, batch jobs, AI calls, event dispatch, release v1.5+.

| Campo           | Definição                                                    |
| --------------- | ------------------------------------------------------------ |
| **Owner**       | Platform / SRE                                               |
| **Gate**        | QG-09, QG-10, QG-11                                          |
| **Ferramentas** | pytest-benchmark · k6 · ATAM scenarios                       |
| **Targets**     | p95 read <250ms (v2.0); load ATAM-LAT-001; 600 req/min (S15) |

**Checklist mínimo:**

- [ ] Baseline medido antes/depois se perf-sensitive
- [ ] N+1 queries identificadas e mitigadas
- [ ] Markers `slow` correctos — não bloquear CI fast path
- [ ] Load test plan para release minor+
- [ ] Memory/leak review em long-running workers (S12+)

Referência: [PERFORMANCE_AUDIT_REPORT.md](audits/PERFORMANCE_AUDIT_REPORT.md) · [ATAM_ARCHITECTURE_SCENARIOS.md](ATAM_ARCHITECTURE_SCENARIOS.md)

---

## 15. Testing Review

**Quando:** todo PR com comportamento novo; release sprints; sprint close.

| Campo           | Definição                                                   |
| --------------- | ----------------------------------------------------------- |
| **Owner**       | Test Architect / QA                                         |
| **Gate**        | QG-07, QG-08                                                |
| **Ferramentas** | pytest · pytest-cov · mutmut · TEST_MATRIX                  |
| **Targets**     | Domain ≥95%; ≥300 tests (v2.0); mutation ≥80% domain (S14+) |

**Checklist mínimo:**

- [ ] Comportamento novo = teste novo
- [ ] Tipos obrigatórios da [TEST_MATRIX](testing/TEST_MATRIX.md) satisfeitos
- [ ] Markers correctos (`postgres`, `slow`, `integration`)
- [ ] Sem skip silencioso — issue linkada
- [ ] Contract tests se novo adapter
- [ ] DoT satisfeito antes de card → Done

Autoridade: [TESTING_STRATEGY.md](testing/TESTING_STRATEGY.md) · [TEST_MATRIX.md](testing/TEST_MATRIX.md)

---

## 16. Release Review

**Quando:** sprint de tag (S4, S6, S9, S11, S15) — antes de merge `release/*` → `main`.

| Campo             | Definição                                       |
| ----------------- | ----------------------------------------------- |
| **Owner**         | Tech Lead                                       |
| **Aprovações**    | Tech Lead + Architect (+ VP Eng v2.0)           |
| **Participantes** | QA, Security, Platform, TPM                     |
| **Output**        | Release manifest + validation report + sign-off |

**Agenda Release Review (60 min):**

1. Sprint goal vs actual — demo
2. Exit criteria matrix ([MASTER_PROGRAM §16](MASTER_PROGRAM.md))
3. CI + regression full suite
4. Security / perf / AI scores vs target
5. Known issues + rollback plan
6. CHANGELOG + release notes
7. Go / No-Go vote

**Go criteria:** todos exit criteria pass; 0 P0 bugs; rollback plan documentado.

---

# Part IV — Operações

## 17. Hotfix

| Step | Acção                                          |
| ---- | ---------------------------------------------- |
| 1    | Identificar tag em `main` afectada (`v1.1.0`)  |
| 2    | `git checkout -b hotfix/{slug} v1.1.0`         |
| 3    | Fix mínimo + testes de regressão               |
| 4    | PR acelerado — Security/Architect se aplicável |
| 5    | Merge → `main` + tag `v1.1.1`                  |
| 6    | Merge → `develop`                              |
| 7    | Incident report se produção                    |

**Excepções:** self-approval permitido com documentação + aprovação retrospectiva em 24h.

**Regra:** fix mínimo — não features; scope creep → feature branch normal.

---

## 18. Rollback

| Cenário             | Acção                                | Proibido                 |
| ------------------- | ------------------------------------ | ------------------------ |
| Deploy defect       | Redeploy tag anterior (`vX.Y.(Z-1)`) | Apagar tag pública       |
| Data migration fail | Forward fix migration `vX.Y.(Z+1)`   | DROP em prod sem DR plan |
| Config error        | Revert config + redeploy             | Secrets no repo          |
| AI incident         | Kill switch / disable gateway route  | Bypass AuthorshipGuard   |

**Princípio:** **forward fix preferred** — rollback de deploy, não de histórico Git.

**Rollback plan obrigatório** em todo Release Review.

---

## 19. Incident Response

### 19.1 Severidades

| Sev               | Definição              | Exemplo                        | Response SLA           |
| ----------------- | ---------------------- | ------------------------------ | ---------------------- |
| **S1 — Critical** | Prod down ou data loss | API 100% 5xx; DB corrupt       | **15 min acknowledge** |
| **S2 — Major**    | Degradação severa      | p95 >2× SLO; auth bypass       | **30 min acknowledge** |
| **S3 — Minor**    | Impacto limitado       | Single endpoint fail; non-prod | **4 h acknowledge**    |
| **S4 — Low**      | Cosmético / dev        | Docs wrong; staging only       | Next business day      |

### 19.2 Fluxo

```mermaid
flowchart TD
    DET[Detect: alert / user / monitor]
    ACK[Acknowledge + assign Incident Commander]
    TRI[Triage severity + comms channel]
    MIT[Mitigate: rollback / hotfix / kill switch]
    RES[Resolve + verify SLO restored]
    PM[Postmortem if S1/S2]
    DET --> ACK --> TRI --> MIT --> RES --> PM
```

| Role                   | Responsabilidade                            |
| ---------------------- | ------------------------------------------- |
| **Incident Commander** | Coordena resposta; decisões rollback/hotfix |
| **On-call Engineer**   | Mitigação técnica                           |
| **Comms Lead**         | Stakeholders + status page                  |
| **Scribe**             | Timeline em tempo real                      |

### 19.3 Runbook mínimo (v2.0)

- Contact tree + escalation (VP Eng → CTO)
- Rollback procedure per service
- DB backup restore steps (RPO/RTO)
- AI gateway kill switch
- Post-incident comms template

---

## 20. Postmortem

**Obrigatório para:** S1, S2, qualquer data loss, security breach, rollback em prod.

| Campo                    | Conteúdo                               |
| ------------------------ | -------------------------------------- |
| **Timeline**             | Detecção → mitigação → resolução (UTC) |
| **Impact**               | Users, duration, SLO breach            |
| **Root cause**           | 5 Whys ou equivalente                  |
| **Contributing factors** | Process, tooling, human                |
| **Action items**         | Owner + due date + tracking issue      |
| **Lessons learned**      | Blameless                              |

**Cadência:** draft em **48h**; review em **5 dias úteis**; actions tracked no sprint seguinte.

**Template location:** `docs/incidents/YYYY-MM-DD-{slug}.md` (criar no Sprint 15)

---

# Part V — Ownership & RACI

## 21. Ownership

| Área                           | Owner                  | Backup                    |
| ------------------------------ | ---------------------- | ------------------------- |
| **Engineering OS** (este doc)  | CTO                    | VP Engineering            |
| **Architecture v1.2 frozen**   | CTO                    | Chief Architect           |
| **ADRs**                       | Chief Architect        | Tech Lead                 |
| **Quality Gates Registry**     | Distinguished Engineer | VP Engineering            |
| **Code Review Process**        | Chief Architect        | Senior Engineers          |
| **Testing Strategy / Matrix**  | Test Architect         | QA Lead                   |
| **Master Engineering Program** | CTO                    | TPM                       |
| **CI/CD Pipelines**            | Platform / SRE         | DevOps                    |
| **Security**                   | Security Champion      | Architect                 |
| **Production Operations**      | Platform / SRE         | VP Engineering            |
| **BC: Project Brain**          | Tech Lead PB           | Backend Lead              |
| **BC: Knowledge Model**        | Tech Lead KM           | AI Lead                   |
| **AI Gateway**                 | AI Lead                | Architect                 |
| **Documentation Tier-1**       | Chief Architect        | Doc owners per GOVERNANCE |

---

## 22. RACI Matrix

| Actividade                     | R                   | A                  | C                   | I            |
| ------------------------------ | ------------------- | ------------------ | ------------------- | ------------ |
| Engineering OS updates         | VP Eng              | **CTO**            | Architect, TPM      | Team         |
| ADR acceptance                 | Architect           | Chief Architect    | Tech Lead           | Team         |
| Architecture Review            | Architect           | Chief Architect    | Tech Lead           | Team         |
| PR merge (feature)             | Developer           | BC Owner           | Reviewer            | TPM          |
| PR merge (architecture)        | Developer           | Chief Architect    | Arch Reviewer       | Team         |
| Security Review sign-off       | Security Champion   | Chief Architect    | Developer           | VP Eng       |
| Testing sign-off (release)     | QA / Test Architect | Tech Lead          | Developer           | TPM          |
| Release tag                    | Tech Lead           | VP Eng             | Architect, QA       | Team         |
| Release Review Go/No-Go        | Tech Lead           | VP Eng             | CTO (v2.0)          | Stakeholders |
| Hotfix prod                    | On-call Dev         | VP Eng             | Security            | Team         |
| Incident response S1           | On-call Dev         | Incident Commander | Platform, Security  | Leadership   |
| Postmortem                     | Scribe              | Incident Commander | Team                | Leadership   |
| Sprint close                   | Tech Lead           | TPM                | Architect           | Stakeholders |
| Production deploy              | Platform            | VP Eng             | Architect, Security | Team         |
| KPI / scorecard review         | TPM                 | VP Eng             | Leads               | CTO          |
| Quality gate activation change | Distinguished Eng   | VP Eng             | Architect           | Team         |

_R = Responsible · A = Accountable · C = Consulted · I = Informed_

---

# Part VI — Quality Gates

## 23. Quality Gates

25 gates registados — **nenhum PR aprovado sem gates aplicáveis verdes.**

| Tier          | Gates                                                                            | Blocking              |
| ------------- | -------------------------------------------------------------------------------- | --------------------- |
| **Structure** | QG-01 Arquitetura · QG-04 Hexagonal                                              | CI + Review           |
| **Domain**    | QG-02 DDD · QG-03 SOLID                                                          | Review                |
| **Code**      | QG-05 Clean Code · QG-06 Complexidade · QG-21 Lint · QG-22 Format · QG-23 Naming | CI + Review           |
| **Test**      | QG-07 Cobertura · QG-08 Mutation                                                 | CI (S14+) + Review    |
| **NFR**       | QG-09 Performance · QG-10 Memory · QG-11 Leaks                                   | Review / Nightly      |
| **Security**  | QG-12 Security · QG-13 OWASP                                                     | CI + Review           |
| **AI**        | QG-14 Prompt Injection · QG-15 RAG · QG-16 AI Safety                             | Review / Nightly      |
| **Ops**       | QG-17 Observabilidade · QG-18 Logs · QG-19 Tracing · QG-20 Métricas              | Review (S10+)         |
| **Process**   | QG-24 Technical Debt · QG-25 Documentação                                        | Review / Sprint close |

**Legenda:** **B** Blocking CI · **R** Blocking Review · **A** Advisory → Blocking em release

**Pipeline PR (actual):**

```bash
make ci   # ruff + mypy + pytest + import-linter
```

**Pipeline target (v2.0):**

```bash
make ci && make docs-check && make architecture && pytest -m postgres
```

Autoridade completa: [QUALITY_GATES_REGISTRY.md](governance/QUALITY_GATES_REGISTRY.md)

---

# Part VII — Checklists Oficiais

## 24. Daily Checklist (Developer)

```markdown
## Daily — PE AI Studio Developer

- [ ] Sync develop: `git pull origin develop`
- [ ] Verificar Kanban: story Ready, blockers, WIP limits
- [ ] Branch correcta: `feature/{scope}-{slug}`
- [ ] ADR lido se task arquitectural
- [ ] Implementação alinhada com prompt/task ID
- [ ] Testes escritos/atualizados durante dev (não só no fim)
- [ ] `make ci` antes de fim do dia se código tocado
- [ ] PR draft aberto se WIP > 1 dia (visibility)
- [ ] Comentários de review respondidos em < 24h
- [ ] Escalar blockers em < 4h
- [ ] Standup: yesterday / today / blockers
```

---

## 25. Commit Checklist

```markdown
## Pre-Commit

- [ ] Código compila/importa sem erro
- [ ] Alteração scoped — sem "drive-by" unrelated
- [ ] Conventional Commit: `type(scope): description`
- [ ] Sem secrets, `.env`, credentials, API keys
- [ ] Sem `# type: ignore` / `# noqa` novos sem justificação
- [ ] Sem `print()` debug — usar logging
- [ ] Domain/application: zero imports proibidos (ORM, FastAPI)
- [ ] Testes locais rápidos passam
- [ ] Ruff format aplicado
- [ ] Se ADR: preferir commit docs separado de code
```

---

## 26. PR Checklist (Author)

```markdown
## Pre-PR / PR Open

- [ ] `make ci` verde local
- [ ] Branch synced com develop
- [ ] PR template 100% preenchido
- [ ] Self-review completo (CODE_REVIEW_CHECKLIST)
- [ ] Test plan descrito — happy + error paths
- [ ] Screenshots/logs se comportamento observável
- [ ] Docs actualizados (structure/API/events/ADR)
- [ ] ADR linkado se arch change
- [ ] Reviewer(s) correctos assignados (BC owner / Arch / Security)
- [ ] PR ≤ 400 linhas net ou split justificado
- [ ] Zero secrets no diff
```

Template: [`.github/pull_request_template.md`](../.github/pull_request_template.md)

---

## 27. Merge Checklist (Approver)

```markdown
## Pre-Merge

- [ ] CI GitHub Actions verde no HEAD do PR
- [ ] 1–2 approvals conforme tipo PR
- [ ] CODE_REVIEW_CHECKLIST completo — secções aplicáveis
- [ ] Quality Gates aplicáveis verdes (QG Registry)
- [ ] ADR Gate satisfeito se arch PR
- [ ] Security Reviewer se auth/secrets/config prod
- [ ] Architecture Reviewer se structural PR
- [ ] Testing Review se release-critical path
- [ ] Todas conversas resolved ou waived documentado
- [ ] Zero blockers R-01–R-24
- [ ] Squash message = Conventional Commit
- [ ] Branch delete após merge planeado
- [ ] Stale approval invalidada se base avançou
```

---

## 28. Release Checklist

```markdown
## Pre-Release (Tech Lead + Architect)

- [ ] Sprint DoD complete
- [ ] `develop` estável — CI verde
- [ ] Sprint validation report publicado
- [ ] `release/vX.Y.Z` criada; só bugfix commits
- [ ] Version bump: pyproject, IMPLEMENTATION_VERSION, CHANGELOG
- [ ] `make ci` + `make docs-check` (0 warnings)
- [ ] Regressão full suite — postgres se aplicável
- [ ] Release Review meeting — Go vote
- [ ] Release manifest / RELEASE_NOTES actualizado
- [ ] Tag message preparada (annotated)
- [ ] Rollback plan documentado
- [ ] Known issues listadas
- [ ] Handoff DevOps staging/prod
```

---

## 29. Production Checklist

```markdown
## Pre-Production (VP Eng + Architect + DevOps)

- [ ] Production Readiness score ≥ Go with Restrictions (target ≥70 v2.0)
- [ ] Tag SemVer em `main` — não deploy de branch
- [ ] CI + release gate passou
- [ ] E2E smoke staging verde
- [ ] Load/stress baseline ATAM pass ou waivers documentados
- [ ] Security: pip-audit clean; auth tests 100%; pen test se major
- [ ] Observabilidade: logs, metrics, traces, alerts configurados
- [ ] Secrets em secret manager — rotation plan
- [ ] DB migrations tested; forward rollback validated
- [ ] Health/readiness probes validados
- [ ] Runbook + incident contact tree definidos
- [ ] AI kill switch / feature flags se AI features
- [ ] Backup + DR testado (RPO/RTO documentados)
- [ ] SLO dashboards activos
- [ ] **CTO / VP Eng sign-off explícito**
```

Referência: [PRODUCTION_READINESS_REPORT.md](audits/PRODUCTION_READINESS_REPORT.md)

---

# Part VIII — Cultura de Engenharia

## 30. Boas Práticas

### Código

- Ports no domínio; adapters na infra; DI no composition root
- Frozen VOs; branded IDs; eventos past tense
- Um use case = uma acção de negócio
- Erros de domínio semânticos — traduzidos na API

### Git & PR

- Commits pequenos e atómicos; squash merge em `develop`
- Self-review antes de assign reviewer
- Responder review comments com commit hash reference
- Blockers escalados em < 4h

### Testes

- Test behavior, not implementation
- Contract tests para multi-adapter ports
- Markers correctos; TEST_MATRIX consulted per component

### Documentação

- Same PR as structural code change
- Tier-1 metadata sempre actualizado
- ADR before arch code — never after

### AI

- Gateway isolation enforced in CI
- Prompts versionados e testados
- Human review de output LLM em flows críticos
- Async jobs only — never sync LLM in request path (v2.0 target)

### Comunicação

- ADR questions early — não no fim do sprint
- Retro actions viram tasks no Kanban
- Blameless postmortems

---

## 31. Anti-patterns

| Anti-pattern               | Porquê proibido           | Alternativa                 |
| -------------------------- | ------------------------- | --------------------------- |
| Commit directo em `main`   | Quebra audit trail        | PR sempre                   |
| Giant PR (1000+ lines)     | Review superficial        | Split PRs                   |
| Arch change sem ADR        | Decisões untraceable      | RFC → ADR first             |
| Domain import SQLAlchemy   | Viola Clean Architecture  | Port + adapter              |
| `shared/contracts/`        | ADR-0026 forbidden        | BC-owned ports              |
| Test skip sem issue        | Hidden debt               | Issue + marker              |
| Self-approval (non-hotfix) | No accountability         | Peer review                 |
| Force push shared branch   | Destroys history          | Revert forward              |
| LLM output unreviewed      | Quality/security risk     | Human review + prompt tests |
| Docs "later" PR            | Drift                     | Same PR rule                |
| God use case               | SRP violation             | Split orchestration         |
| Publish event before save  | Lost events               | Outbox ADR-0030             |
| Secrets in repo            | CVE incident              | Env/secrets manager         |
| Merge CI red               | Regression prod           | Fix first                   |
| Experiment → main direct   | Unreviewed spike          | Promote via develop + ADR   |
| Bypass Quality Gate        | Erosion of bar            | Waive documentado + VP Eng  |
| Skip Release Review        | Untested releases         | Go/No-Go meeting            |
| Deploy branch not tag      | Non-reproducible          | Tag SemVer only             |
| Ignore postmortem actions  | Repeat incidents          | Track in sprint backlog     |
| AI in domain layer         | Constitution §5 violation | Gateway + async             |

---

# Part IX — Métricas & Observabilidade de Engenharia

## 32. Métricas

| Categoria         | Métrica                  | Fonte                   | Cadência              |
| ----------------- | ------------------------ | ----------------------- | --------------------- |
| **Delivery**      | Sprint velocity (SP)     | Kanban                  | Per sprint            |
| **Delivery**      | Carry-over rate          | Sprint report           | Per sprint            |
| **Delivery**      | Sprint predictability    | Planned vs done         | Per sprint            |
| **Quality**       | Tests passing count      | CI / pytest             | Per PR / sprint       |
| **Quality**       | CI pass rate             | GitHub Actions          | Weekly                |
| **Quality**       | Defect escape rate       | Prod bugs / sprint bugs | Per sprint            |
| **Quality**       | PR cycle time            | GitHub                  | Weekly                |
| **Quality**       | Review turnaround        | GitHub                  | Weekly                |
| **Architecture**  | Event Health score       | Audit script            | Per sprint            |
| **Architecture**  | import-linter violations | CI                      | Per PR                |
| **Architecture**  | ADR cycle time           | ADR registry            | Per ADR               |
| **Security**      | Security score           | Audit                   | Per release           |
| **Security**      | CVE count (pip-audit)    | CI                      | Per PR                |
| **Security**      | Auth endpoint coverage   | Test suite              | Per sprint            |
| **AI**            | AI readiness score       | Audit                   | Per release           |
| **AI**            | Gateway latency p95      | OTel                    | Continuous (S10+)     |
| **AI**            | Prompt eval pass rate    | Nightly                 | Daily (S7+)           |
| **Operations**    | Deployment frequency     | CD pipeline             | Weekly (S14+)         |
| **Operations**    | Change fail rate         | Incidents / deploys     | Monthly               |
| **Operations**    | MTTR                     | Incident tracker        | Per incident          |
| **Documentation** | docs-check warnings      | CI                      | Per PR / sprint close |

---

## 33. KPIs

KPIs executivos do programa — reviewed monthly pelo CTO:

| KPI ID     | Métrica               | Baseline | S4      | S6      | S9      | S11      | S15 (v2.0) | Owner     |
| ---------- | --------------------- | -------- | ------- | ------- | ------- | -------- | ---------- | --------- |
| **KPI-01** | Tests passing         | 173      | ≥180    | ≥200    | ≥240    | ≥260     | **≥300**   | Eng Lead  |
| **KPI-02** | CI pass rate          | ~95%     | ≥98%    | ≥99%    | ≥99%    | ≥99%     | **≥99%**   | Platform  |
| **KPI-03** | REST use cases live   | 2        | 2       | 4       | 6       | 6        | **8**      | Backend   |
| **KPI-04** | Event Health score    | 43       | **≥70** | ≥75     | ≥80     | ≥80      | **≥85**    | Architect |
| **KPI-05** | Security score        | 27       | —       | **≥60** | ≥65     | ≥70      | **≥75**    | Security  |
| **KPI-06** | AI readiness score    | 53       | —       | —       | **≥55** | ≥60      | **≥70**    | AI Lead   |
| **KPI-07** | Production readiness  | 22       | —       | —       | —       | 50       | **≥70**    | Platform  |
| **KPI-08** | API p95 read latency  | —        | —       | —       | —       | <300ms   | **<250ms** | Platform  |
| **KPI-09** | Trace coverage        | 0%       | —       | —       | —       | **≥95%** | ≥95%       | SRE       |
| **KPI-10** | Sprint predictability | —        | 70%     | 75%     | 80%     | 80%      | **≥80%**   | TPM       |
| **KPI-11** | ADR cycle time (days) | —        | ≤5      | ≤5      | ≤5      | ≤5       | ≤5         | Architect |
| **KPI-12** | Defect escape rate    | —        | <10%    | <8%     | <5%     | <5%      | **<3%**    | QA        |

**Review cadence:**

| Audiência        | Cadência     | Formato           |
| ---------------- | ------------ | ----------------- |
| Engineering team | Sprint retro | Sprint dashboard  |
| Leadership       | Bi-weekly    | Sprint review     |
| CTO / Steering   | Monthly      | Program scorecard |
| Board            | Quarterly    | Executive summary |

Detalhe: [MASTER_PROGRAM Part XVIII](MASTER_PROGRAM.md)

---

## 34. SLAs (Service Level Agreements)

Compromissos **externos** com clientes e stakeholders — activos a partir de **v2.0 GA**:

| SLA ID     | Serviço                           | Compromisso                | Medição                                    |
| ---------- | --------------------------------- | -------------------------- | ------------------------------------------ |
| **SLA-01** | API availability                  | **≥99.5%** mensal          | Uptime monitor (excl. planned maintenance) |
| **SLA-02** | Planned maintenance window        | ≤ 4h/mês                   | Change calendar                            |
| **SLA-03** | Incident acknowledge S1           | **≤ 15 min**               | PagerDuty / on-call                        |
| **SLA-04** | Incident acknowledge S2           | **≤ 30 min**               | PagerDuty / on-call                        |
| **SLA-05** | Incident resolution S1            | **≤ 4h** (MTTR target)     | Incident tracker                           |
| **SLA-06** | Support response (business hours) | ≤ 8h                       | Ticket system                              |
| **SLA-07** | Data durability                   | Zero committed write loss  | Outbox + DB replication                    |
| **SLA-08** | DR recovery                       | RPO ≤ 5 min · RTO ≤ 30 min | DR drill (S15)                             |

**Planned maintenance:** comunicado ≥ 72h antecedência; não conta para SLA-01.

**Breach process:** incident S1 automático; postmortem obrigatório; report mensal ao CTO.

Fonte: [PRODUCT_VISION KPI-O01/O02](PRODUCT_VISION.md) · [ATAM_ARCHITECTURE_SCENARIOS](ATAM_ARCHITECTURE_SCENARIOS.md)

---

## 35. SLOs (Service Level Objectives)

Objectivos **internos** — mais strict que SLAs; medidos continuous em staging/prod:

| SLO ID     | Objectivo                | Target (v2.0) | Error Budget (30d)     |
| ---------- | ------------------------ | ------------- | ---------------------- |
| **SLO-01** | API availability         | **99.7%**     | 2.16h downtime         |
| **SLO-02** | API p95 read latency     | **< 250ms**   | 5% requests > target   |
| **SLO-03** | API p99 read latency     | **< 500ms**   | 1% requests > target   |
| **SLO-04** | API p95 write latency    | **< 400ms**   | 5% requests > target   |
| **SLO-05** | Error rate (5xx)         | **< 0.1%**    | 0.1% of requests       |
| **SLO-06** | Trace sampling coverage  | **≥ 95%**     | —                      |
| **SLO-07** | Event dispatch success   | **≥ 99.9%**   | 0.1% failed dispatches |
| **SLO-08** | Outbox lag p95           | **< 5s**      | 5% events > 5s         |
| **SLO-09** | AI job completion p95    | **< 60s**     | 5% jobs > 60s          |
| **SLO-10** | CI pipeline duration p95 | **< 8 min**   | Advisory               |

**Error budget policy:**

- Budget > 50% remaining → feature development priority
- Budget 25–50% → balanced; perf hardening in sprint
- Budget < 25% → **feature freeze** on affected service until budget recovers
- Budget exhausted → incident review + postmortem mandatory

---

## 36. Engineering Dashboard

Dashboard oficial de engenharia — **fonte única de verdade** para leadership.

### 36.1 Scorecard (Composite Engineering Score)

| Dimensão             | Peso | Baseline | Target v2.0 | Status |
| -------------------- | ---- | -------- | ----------- | ------ |
| Domain / DDD         | 15%  | 71       | ≥80         | 🟢     |
| Event Architecture   | 15%  | 43       | ≥85         | 🔴     |
| Security             | 15%  | 27       | ≥75         | 🔴     |
| Production Readiness | 15%  | 22       | ≥70         | 🔴     |
| AI Platform          | 10%  | 53       | ≥70         | 🔴     |
| Test Maturity        | 10%  | 62       | ≥85         | 🟡     |
| Documentation        | 10%  | 54       | ≥70         | 🟡     |
| Performance          | 10%  | 35       | ≥65         | 🔴     |
| **Composite**        | 100% | **49**   | **≥72**     | 🔴     |

_Fonte: [CONSOLIDATED_SCORECARD.md](audits/CONSOLIDATED_SCORECARD.md)_

**Color rules:** 🟢 ≥ target · 🟡 target−10 to target · 🔴 < target−10

### 36.2 Dashboard Panels

| Panel                | Conteúdo                                        | Owner     | Refresh           |
| -------------------- | ----------------------------------------------- | --------- | ----------------- |
| **Program Progress** | Sprint N/15, release train position, gate G0–G5 | TPM       | Daily             |
| **KPI Tracker**      | KPI-01–12 vs target                             | TPM       | Sprint            |
| **Quality Gates**    | QG pass/fail trend, blocking count              | Platform  | Per PR            |
| **CI Health**        | Pass rate, duration, flaky tests                | Platform  | Daily             |
| **Test Coverage**    | Lines/branches by layer, test count             | QA        | Per sprint        |
| **Security Posture** | Score, CVEs, auth coverage                      | Security  | Weekly            |
| **SLO Burn Rate**    | Availability, latency, error rate               | SRE       | Continuous (S10+) |
| **Incident Tracker** | Open S1/S2, MTTR trend                          | On-call   | Real-time         |
| **Kanban Flow**      | WIP, cycle time, blocked count                  | TPM       | Daily             |
| **ADR Pipeline**     | Draft / Proposed / Accepted                     | Architect | Weekly            |
| **Release Calendar** | Tags, Release Reviews, deploys                  | Tech Lead | Weekly            |

### 36.3 Monthly Engineering Report (template)

```markdown
# Engineering Report — YYYY-MM

## Executive Summary

- Composite score: X/100 (Δ vs prior month)
- Release: vX.Y.Z shipped / on track
- Top risk: ...
- Top win: ...

## KPI Dashboard

| KPI | Target | Actual | Status |

## SLO / SLA

| SLO | Target | Actual | Budget remaining |

## Incidents

| ID | Sev | MTTR | Status |

## Quality

- CI pass rate: X%
- Tests: N (Δ)
- Defect escape: X%

## Program

- Sprint X complete: Y/N
- Carry-over: N stories
- ADRs accepted: N

## Actions Next Month

1. ...
```

### 36.4 Tooling (target v2.0)

| Tool                              | Purpose                    |
| --------------------------------- | -------------------------- |
| **GitHub**                        | PRs, CI, project board     |
| **Grafana**                       | SLO dashboards, KPI panels |
| **Prometheus**                    | Metrics `pe_ai_studio_*`   |
| **OpenTelemetry**                 | Traces, correlation        |
| **PagerDuty / equivalent**        | On-call, SLA tracking      |
| **Consolidated scorecard script** | Monthly audit refresh      |

---

# Part X — Appendices

## A. Hierarchy of Authority (complete)

```
1. Product Constitution (00_Constitution.md)
2. Engineering OS (this document)
3. GOVERNANCE.md
4. Software Architecture Bible v1.0 + Architecture v1.2 frozen spec
5. ADRs (Accepted)
6. ENGINEERING_MANUAL.md
7. Registries (Quality Gates, Testing, Code Review)
8. Layer docs, C4, Sprint validation
9. DEVELOPMENT.md
10. Historical audits (snapshots only)
```

## B. Quick Reference Commands

```bash
# Daily loop
git checkout develop && git pull
git checkout -b feature/{scope}-{slug}
make ci
git push -u origin feature/{scope}-{slug}

# Release
git checkout -b release/v1.2.0 develop
make ci && make docs-check
# merge to main, tag, back-merge develop

# Hotfix
git checkout -b hotfix/{slug} v1.1.0
make ci
# PR to main + develop, tag v1.1.1
```

## C. Related Checklists Index

| Checklist              | Section                                                                |
| ---------------------- | ---------------------------------------------------------------------- |
| Daily Developer        | §24                                                                    |
| Pre-Commit             | §25                                                                    |
| Pre-PR                 | §26                                                                    |
| Pre-Merge              | §27                                                                    |
| Pre-Release            | §28                                                                    |
| Pre-Production         | §29                                                                    |
| Code Review (reviewer) | [CODE_REVIEW_CHECKLIST](governance/templates/CODE_REVIEW_CHECKLIST.md) |
| DoR / DoD              | [ENGINEERING_MANUAL §13–14](ENGINEERING_MANUAL.md)                     |
| Sprint Close (TPM)     | [KANBAN_ENTERPRISE](sprints/factory/KANBAN_ENTERPRISE.md)              |

## D. Document History

| Version | Date       | Author | Changes                                       |
| ------- | ---------- | ------ | --------------------------------------------- |
| 1.0     | 2026-07-23 | CTO    | Constituição inicial — Engineering OS oficial |

---

**Assinatura de vigência:** Este documento entra em vigor na data de publicação. Toda a engenharia PE AI Studio opera sob este Operating System até supersede formal aprovada pelo CTO com bump de versão.

**Próxima revisão programada:** Sprint 6 close (post v1.3.0 Identity) — ou ad-hoc se mudança de processo material.
