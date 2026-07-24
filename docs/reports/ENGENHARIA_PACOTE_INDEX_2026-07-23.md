# PE AI Studio — Pacote de Engenharia (6 Entregas)

**Data:** 2026-07-23  
**Versão do pacote:** 1.0  
**Audiência:** CTO, VP Engineering, Tech Leads, Arquitetos  
**Formato:** ZIP `PE_AI_STUDIO_ENGENHARIA_PACOTE_2026-07-23.zip`

---

## Sumário executivo

Este pacote consolida as **6 entregas oficiais** de engenharia produzidas na sessão de 2026-07-23, prontas para partilha, onboarding e execução do Sprint 1 (Core Event Framework / v1.2.0 foundation).

| #   | Entrega                                | Ficheiros | Estado   |
| --- | -------------------------------------- | --------- | -------- |
| 1   | Prompts Cursor — Sprint 1 (32 tarefas) | 34        | Complete |
| 2   | Processo oficial de Code Review        | 7         | Complete |
| 3   | Estratégia de Testes (18 tipos)        | 2         | Complete |
| 4   | Manual Oficial de Engenharia           | 1         | Complete |
| 5   | Sprint 1 Backlog (Core Framework Plan) | 1         | Complete |
| 6   | Integração governança + índices        | 4         | Complete |

**Total de ficheiros no pacote:** 49 (+ este índice)

---

## 1. Prompts Cursor — Sprint 1 (32 tarefas)

**Objectivo:** Preparar implementação sem código — um prompt pack por tarefa do backlog Sprint 1.

**Localização no pacote:** `01-sprint1-prompts/`

| Artefacto                   | Descrição                                                                               |
| --------------------------- | --------------------------------------------------------------------------------------- |
| `_SHARED_CONTEXT.md`        | Regras globais (Clean Architecture, ADR-0027, sem InProcessEventBus em S1)              |
| `README.md`                 | Índice das 32 tarefas                                                                   |
| `S1-T001.md` … `S1-T032.md` | Objetivo, contexto, arquivos, regras, restrições, critérios, checklists, 5 prompts cada |

**Épicos cobertos:** ADR · Ports · Outbox · UoW · Serialization · CI · Docs · Sprint Close

**Como usar:** Copiar **Prompt — Implementação** para Cursor Agent; após merge usar prompts de Revisão/Testes/Docs.

---

## 2. Processo oficial de Code Review

**Objectivo:** Todo Pull Request auditado — DDD, SOLID, Clean Architecture, segurança, testes, observabilidade.

**Localização no pacote:** `02-code-review/`

| Artefacto                               | Descrição                                              |
| --------------------------------------- | ------------------------------------------------------ |
| `CODE_REVIEW_PROCESS.md`                | Fluxo, 18 dimensões, merge/reject criteria (R-01–R-24) |
| `templates/CODE_REVIEW_CHECKLIST.md`    | Checklist obrigatório (100+ itens)                     |
| `templates/REVIEW_TEMPLATE.md`          | Template de review                                     |
| `templates/APPROVAL_TEMPLATE.md`        | Template de aprovação                                  |
| `templates/REQUEST_CHANGES_TEMPLATE.md` | Template solicitação de mudanças                       |
| `pull_request_template.md`              | Template GitHub PR (`.github/`)                        |
| `README.md`                             | Índice governance                                      |

**Critérios merge:** CI verde · checklist completo · aprovações mínimas · ADR se arch · zero blockers R-01–R-24.

---

## 3. Estratégia de Testes (18 tipos)

**Objectivo:** Estratégia completa como Test Architect — pirâmide, pipeline, cobertura, DoD.

**Localização no pacote:** `03-testing-strategy/`

| Tipo                                     | Pipeline PR       | Estado            |
| ---------------------------------------- | ----------------- | ----------------- |
| Unit, Integration, API, Contract         | Blocking          | Active            |
| Architecture, Property, Snapshot         | PR / nightly      | Planned           |
| Mutation, Load, Stress, RAG              | Nightly / release | Planned           |
| E2E, Security, AI, Prompt, Observability | Staging / PR      | Partial / Planned |

**Cobertura target:** domain ≥95% · application ≥90% · global ≥85% (production).

**Documento principal:** `TESTING_STRATEGY.md` (~500 linhas)

---

## 4. Manual Oficial de Engenharia

**Objectivo:** Padrão oficial VP Engineering — fluxo Git completo, DoR/DoD, 6 checklists operacionais.

**Localização no pacote:** `04-engineering-manual/`

**Secções chave:**

- GitFlow adaptado + GitHub Flow diário
- Conventional Commits + SemVer (`v*` + `arch-v*`)
- Feature · PR · Merge · Release · Hotfix flows
- Quality Gates · CI · CD (policy)
- Observabilidade · Documentação · Testes · Refactor · ADR · Arquitetura · Review · Segurança
- RACI da equipa
- **6 checklists:** diário · pre-commit · pre-push · pre-merge · pre-release · pre-produção
- Boas práticas · Anti-patterns

**Documento principal:** `ENGINEERING_MANUAL.md`

---

## 5. Sprint 1 Backlog — Core Framework Plan

**Objectivo:** Fonte de verdade do Sprint 1 — 32 tarefas, épicos, Kanban, DoR/DoD sprint, 79 SP.

**Localização no pacote:** `05-sprint1-plan/`

**Documento:** `SPRINT_1_CORE_FRAMEWORK_PLAN.md`

**Sprint goal:** Core Event Framework — ADR 0029–0030, outbox, DomainEventPublisher, UoW hook, CI PostgreSQL — **sem bus dispatch** (Sprint 2).

---

## 6. Integração e referências cruzadas

**Localização no pacote:** `06-integracao/`

| Ficheiro                                | Alteração                                  |
| --------------------------------------- | ------------------------------------------ |
| `GOVERNANCE_v2.3_excerpt.md`            | Links Engineering Manual + Code Review     |
| `DEVELOPMENT_excerpt.md`                | Link Engineering Manual + Testing          |
| `README_excerpt.md`                     | Links pacote engenharia                    |
| `ARCHITECTURE_QUALITY_GATES_excerpt.md` | Link TESTING_STRATEGY + ENGINEERING_MANUAL |

**Hierarquia documental:**

```
Constitution → Bible → ADRs → GOVERNANCE → ENGINEERING_MANUAL
                                    ├── CODE_REVIEW_PROCESS
                                    ├── TESTING_STRATEGY
                                    └── REPOSITORY_RELEASE_GUIDE (repo root, referência)
```

---

## Mapa de dependências entre entregas

```mermaid
flowchart LR
    PLAN[Sprint 1 Plan]
    PROMPTS[32 Cursor Prompts]
    ENG[Engineering Manual]
    CR[Code Review]
    TEST[Testing Strategy]

    PLAN --> PROMPTS
    ENG --> CR
    ENG --> TEST
    CR --> PROMPTS
    TEST --> PROMPTS
    ENG --> PLAN
```

---

## Próximos passos recomendados

| Prioridade | Acção                                                                   | Owner     |
| ---------- | ----------------------------------------------------------------------- | --------- |
| P0         | Activar branch protection `main`/`develop` + required CI                | Platform  |
| P0         | Iniciar Sprint 1 Day-1 tasks (T001, T003, T006, T023, T024, T025, T027) | Tech Lead |
| P1         | Promover `make docs-check` blocking em CI                               | Platform  |
| P1         | PostgreSQL service em CI (`pytest -m postgres`)                         | Platform  |
| P2         | `tests/architecture/` per ADR-0023                                      | Architect |
| P2         | Branch protection rules documentadas em ADR                             | Architect |

---

## Histórico do pacote

| Versão | Data       | Conteúdo                |
| ------ | ---------- | ----------------------- |
| 1.0    | 2026-07-23 | 6 entregas consolidadas |

---

**Gerado por:** PE AI Studio Engineering Session · 2026-07-23
