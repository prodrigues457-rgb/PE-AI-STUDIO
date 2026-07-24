# PE AI Studio — Manual Oficial de Engenharia

## Document Metadata

| Field                      | Value                                                         |
| -------------------------- | ------------------------------------------------------------- |
| **Version**                | 1.0                                                           |
| **Status**                 | Active                                                        |
| **Architecture Version**   | 1.0                                                           |
| **Implementation Version** | Sprint 2                                                      |
| **Related Sprint**         | 2                                                             |
| **Related ADRs**           | ADR-0001, ADR-0022, ADR-0023, ADR-0027                        |
| **Owner**                  | VP of Engineering                                             |
| **Last Reviewed**          | 2026-07-23                                                    |
| **Audience**               | Todos os engenheiros, tech leads, arquitetos, QA, DevOps, TPM |

**Autoridade:** Este documento é o **manual operacional de engenharia** do PE AI Studio — detalhe de execução do [Engineering OS](ENGINEERING_OS.md) (Constituição da Engenharia) e operacionalização da [Engineering Governance Architecture](engineering/ENGINEERING_GOVERNANCE_ARCHITECTURE.md) (ENG01). Em conflito de processo, prevalecem: [Constitution](00_Constitution.md) → [ENGINEERING_OS](ENGINEERING_OS.md) → [GOVERNANCE](GOVERNANCE.md) → [ENG01](engineering/ENGINEERING_GOVERNANCE_ARCHITECTURE.md) → este manual → guias especializados.

**Documentos complementares (não duplicar — referenciar):**

| Tema                                                  | Documento                                                                                                                                          |
| ----------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| Constituição da Engenharia                            | [ENGINEERING_OS.md](ENGINEERING_OS.md)                                                                                                             |
| Git, branches, tags, releases                         | [REPOSITORY_RELEASE_GUIDE.md](../REPOSITORY_RELEASE_GUIDE.md)                                                                                      |
| Code Review                                           | [governance/CODE_REVIEW_PROCESS.md](governance/CODE_REVIEW_PROCESS.md)                                                                             |
| Testes                                                | [testing/TESTING_STRATEGY.md](testing/TESTING_STRATEGY.md)                                                                                         |
| Quality Gates                                         | [ARCHITECTURE_QUALITY_GATES.md](ARCHITECTURE_QUALITY_GATES.md)                                                                                     |
| ADRs                                                  | [adr/README.md](../adr/README.md)                                                                                                                  |
| Documentação                                          | [DOCUMENTATION_GOVERNANCE.md](DOCUMENTATION_GOVERNANCE.md)                                                                                         |
| Setup local                                           | [DEVELOPMENT.md](../DEVELOPMENT.md)                                                                                                                |
| Monorepo / code layout                                | [development/MONOREPO_ARCHITECTURE.md](development/MONOREPO_ARCHITECTURE.md)                                                                       |
| Core SDK                                              | [development/CORE_SDK_ARCHITECTURE.md](development/CORE_SDK_ARCHITECTURE.md)                                                                       |
| Runtime                                               | [development/RUNTIME_ARCHITECTURE.md](development/RUNTIME_ARCHITECTURE.md)                                                                         |
| Rhino Plugin                                          | [development/RHINO_PLUGIN_ARCHITECTURE.md](development/RHINO_PLUGIN_ARCHITECTURE.md)                                                               |
| Rhino Observer                                        | [development/RHINO_OBSERVER_ARCHITECTURE.md](development/RHINO_OBSERVER_ARCHITECTURE.md)                                                           |
| Rhino Command Engine                                  | [development/RHINO_COMMAND_ENGINE_ARCHITECTURE.md](development/RHINO_COMMAND_ENGINE_ARCHITECTURE.md)                                               |
| Context Synchronization                               | [development/RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md](development/RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)                             |
| Grasshopper Platform                                  | [development/GRASSHOPPER_PLATFORM_ARCHITECTURE.md](development/GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                                               |
| Definition Model                                      | [development/GRASSHOPPER_DEFINITION_MODEL.md](development/GRASSHOPPER_DEFINITION_MODEL.md)                                                         |
| Parametric Semantic Graph                             | [development/PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md](development/PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)                                     |
| Definition Lifecycle                                  | [development/GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md](development/GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md)                       |
| Execution Model                                       | [development/GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md](development/GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)                                 |
| Parametric Component Model                            | [development/PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md](development/PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md)                                   |
| Grasshopper Observer                                  | [development/GRASSHOPPER_OBSERVER_ARCHITECTURE.md](development/GRASSHOPPER_OBSERVER_ARCHITECTURE.md)                                               |
| Grasshopper Context Sync                              | [development/GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md](development/GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)                 |
| Grasshopper Command Engine                            | [development/GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md](development/GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)                                   |
| Grasshopper Generation Engine                         | [development/GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md](development/GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md)                             |
| Grasshopper Analysis Engine                           | [development/GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md](development/GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md)                                 |
| Grasshopper Debug Engine                              | [development/GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md](development/GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md)                                       |
| Intent Orchestration                                  | [development/INTENT_ORCHESTRATION_ARCHITECTURE.md](development/INTENT_ORCHESTRATION_ARCHITECTURE.md)                                               |
| Session Architecture                                  | [development/SESSION_ARCHITECTURE.md](development/SESSION_ARCHITECTURE.md)                                                                         |
| Conversation Architecture                             | [development/CONVERSATION_ARCHITECTURE.md](development/CONVERSATION_ARCHITECTURE.md)                                                               |
| Human Interaction Architecture                        | [development/HUMAN_INTERACTION_ARCHITECTURE.md](development/HUMAN_INTERACTION_ARCHITECTURE.md)                                                     |
| Architecture Baseline & Governance                    | [development/ARCHITECTURE_BASELINE_GOVERNANCE.md](development/ARCHITECTURE_BASELINE_GOVERNANCE.md)                                                 |
| Architecture Release 1.0                              | [../releases/v1.0/ARCHITECTURE_RELEASE.md](../releases/v1.0/ARCHITECTURE_RELEASE.md)                                                               |
| Engineering Governance Architecture                   | [engineering/ENGINEERING_GOVERNANCE_ARCHITECTURE.md](engineering/ENGINEERING_GOVERNANCE_ARCHITECTURE.md)                                           |
| Repository Architecture                               | [engineering/REPOSITORY_ARCHITECTURE.md](engineering/REPOSITORY_ARCHITECTURE.md)                                                                   |
| Package Architecture                                  | [engineering/PACKAGE_ARCHITECTURE.md](engineering/PACKAGE_ARCHITECTURE.md)                                                                         |
| Build & Workspace Architecture                        | [engineering/BUILD_WORKSPACE_ARCHITECTURE.md](engineering/BUILD_WORKSPACE_ARCHITECTURE.md)                                                         |
| Dependency Architecture                               | [engineering/DEPENDENCY_ARCHITECTURE.md](engineering/DEPENDENCY_ARCHITECTURE.md)                                                                   |
| Quality Assurance Architecture                        | [engineering/QUALITY_ASSURANCE_ARCHITECTURE.md](engineering/QUALITY_ASSURANCE_ARCHITECTURE.md)                                                     |
| Testing Architecture                                  | [engineering/TESTING_ARCHITECTURE.md](engineering/TESTING_ARCHITECTURE.md)                                                                         |
| Release Engineering Architecture                      | [engineering/RELEASE_ENGINEERING_ARCHITECTURE.md](engineering/RELEASE_ENGINEERING_ARCHITECTURE.md)                                                 |
| Security Architecture                                 | [engineering/SECURITY_ARCHITECTURE.md](engineering/SECURITY_ARCHITECTURE.md)                                                                       |
| Observability Architecture                            | [engineering/OBSERVABILITY_ARCHITECTURE.md](engineering/OBSERVABILITY_ARCHITECTURE.md)                                                             |
| Performance Engineering Architecture                  | [engineering/PERFORMANCE_ENGINEERING_ARCHITECTURE.md](engineering/PERFORMANCE_ENGINEERING_ARCHITECTURE.md)                                         |
| Developer Experience Architecture                     | [engineering/DEVELOPER_EXPERIENCE_ARCHITECTURE.md](engineering/DEVELOPER_EXPERIENCE_ARCHITECTURE.md)                                               |
| Core SDK Implementation Architecture                  | [implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md](implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md)                                   |
| Runtime Implementation Architecture                   | [implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md](implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md)                                     |
| Memory Engine Implementation Architecture             | [implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md](implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                         |
| Knowledge Engine Implementation Architecture          | [implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md](implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                   |
| Intent Engine Implementation Architecture             | [implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md](implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                         |
| Workflow Engine Implementation Architecture           | [implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md](implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                     |
| Planning Engine Implementation Architecture           | [implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md](implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                     |
| Task Execution Engine Implementation Architecture     | [implementation/TASK_EXECUTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md](implementation/TASK_EXECUTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)         |
| Agent Coordination Engine Implementation Architecture | [implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md](implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) |
| Tool Invocation Engine Implementation Architecture    | [implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md](implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)       |
| Session Engine Implementation Architecture            | [implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md](implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                       |
| Conversation Engine Implementation Architecture       | [implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md](implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)             |
| Human Interaction Engine Implementation Architecture  | [implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md](implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)   |
| Workflow Architecture                                 | [development/WORKFLOW_ARCHITECTURE.md](development/WORKFLOW_ARCHITECTURE.md)                                                                       |
| Planning Architecture                                 | [development/PLANNING_ARCHITECTURE.md](development/PLANNING_ARCHITECTURE.md)                                                                       |
| Agent Coordination Architecture                       | [development/AGENT_COORDINATION_ARCHITECTURE.md](development/AGENT_COORDINATION_ARCHITECTURE.md)                                                   |
| Task Execution Architecture                           | [development/TASK_EXECUTION_ARCHITECTURE.md](development/TASK_EXECUTION_ARCHITECTURE.md)                                                           |
| Tool Invocation Architecture                          | [development/TOOL_INVOCATION_ARCHITECTURE.md](development/TOOL_INVOCATION_ARCHITECTURE.md)                                                         |
| Multi-Agent Collaboration Architecture                | [development/MULTI_AGENT_COLLABORATION_ARCHITECTURE.md](development/MULTI_AGENT_COLLABORATION_ARCHITECTURE.md)                                     |
| Sprints / roadmap                                     | [MASTER_IMPLEMENTATION_PLAN.md](MASTER_IMPLEMENTATION_PLAN.md)                                                                                     |

---

## 1. Princípios de Engenharia

1. **Knowledge before geometry** — domínio e rastreabilidade antes de infra ou UI.
2. **Architecture first** — mudança estrutural exige ADR Accepted antes de código.
3. **Clean boundaries** — dependências inward; ports no domínio; adapters na infra.
4. **Every PR audited** — revisão humana + CI verde; sem excepções excepto hotfix documentado.
5. **Test the behavior** — pirâmide de testes; domain ≥ 95% coverage (target).
6. **Document as you ship** — PR com mudança estrutural inclui docs; anti-drift obrigatório.
7. **Safe releases** — `main` sempre releasable; tags anotadas; rollback forward-only.
8. **Observe in production** — logs estruturados, métricas, tracing (Phase 7+).

---

## 2. Fluxo Completo de Desenvolvimento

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
        PRE[Checklists pre-commit/push]
        CI[make ci]
        PR[Pull Request]
        REV[Code Review]
    end
    subgraph integrate [Integrar]
        MERGE[Squash → develop]
        REL[release/* stabilize]
        TAG[Tag SemVer → main]
    end
    subgraph operate [Operar]
        CD[CD staging/prod]
        OBS[Observabilidade]
        HOT[hotfix/* se necessário]
    end
    RFC --> ADR --> DOR --> BR --> CODE --> COMMIT
    COMMIT --> PRE --> CI --> PR --> REV --> MERGE
    MERGE --> REL --> TAG --> CD --> OBS
    TAG --> HOT --> TAG
```

| Fase          | Entrada        | Saída                     | Gate                        |
| ------------- | -------------- | ------------------------- | --------------------------- |
| **Plan**      | Story / RFC    | ADR Accepted, task Ready  | DoR                         |
| **Build**     | feature branch | Código + testes + docs    | Self-review                 |
| **Verify**    | PR aberto      | Review aprovado, CI verde | Code Review + Quality Gates |
| **Integrate** | Merge develop  | release branch estável    | Sprint DoD                  |
| **Release**   | release/*      | Tag em `main`             | Release checklist           |
| **Operate**   | Deploy         | SLOs, logs, métricas      | Production checklist        |

---

## 3. Fluxo Git

### 3.1 Modelo adoptado

PE AI Studio usa **GitFlow adaptado** para integração + releases, com **GitHub Flow** no ciclo diário de feature (branch → PR → merge).

| Modelo          | Onde aplica                                       |
| --------------- | ------------------------------------------------- |
| **GitHub Flow** | Dia-a-dia: `feature/*` → PR → `develop`           |
| **GitFlow**     | Releases: `release/*`, `hotfix/*`, tags em `main` |

Detalhe completo: [REPOSITORY_RELEASE_GUIDE §4](../REPOSITORY_RELEASE_GUIDE.md#4-branch-model).

### 3.2 Branches oficiais

| Branch         | Propósito                               | Proteção             | Merge de                         |
| -------------- | --------------------------------------- | -------------------- | -------------------------------- |
| `main`         | Histórico production-ready, tags SemVer | PR only; CI required | `release/*`, `hotfix/*`          |
| `develop`      | Integração próxima release              | PR only; CI required | `feature/*`, back-merge releases |
| `feature/*`    | Story / task coesa                      | —                    | → `develop`                      |
| `release/*`    | Estabilização pré-tag                   | Bugfix only          | → `main` + `develop`             |
| `hotfix/*`     | Correção urgente em prod                | CI required          | → `main` + `develop`             |
| `experiment/*` | Spike / POC                             | Opcional CI          | → `develop` se promovido via ADR |

### 3.3 Naming conventions

```
feature/{scope}-{short-slug}     # preferido
feature/sprint-3-outbox-adapter
release/v{major}.{minor}.{patch}
release/arch-v{major}.{minor}.{patch}
hotfix/{short-slug}
experiment/{topic}
```

**Legacy (migrar e apagar):** `sprint-1/*`, `sprint-1-approved`

### 3.4 Regras invioláveis

- **Proibido** force push em `main` ou `develop`
- **Proibido** rebase de branches partilhadas
- **Proibido** merge em `main` com CI vermelho
- **Proibido** commit directo em `main` / `develop` (excepto release engineer documentado)
- Branch feature: **delete após merge**

---

## 4. Conventional Commits

Formato obrigatório:

```
{type}({scope}): {description}

[optional body]

[optional footer]
```

### 4.1 Types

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

### 4.2 Scopes

`domain`, `application`, `infrastructure`, `api`, `shared`, `adr`, `docs`, `ci`, `release`, `{bc}` (ex. `project-brain`)

### 4.3 Breaking changes

```
feat(api)!: rename endpoint prefix

BREAKING CHANGE: clients must update base URL.
```

Requer **ADR Accepted** antes do merge.

### 4.4 Exemplos

```
feat(infrastructure): add OutboxEventPublisher adapter
fix(domain): enforce BrandProfile immutability on update
test(application): add EventDispatchService unit tests
docs(adr): accept ADR-0030 transactional outbox
chore(ci): add PostgreSQL service to workflow
```

---

## 5. Versionamento

### 5.1 Duas linhas independentes

| Linha              | Formato tag               | O que marca                       |
| ------------------ | ------------------------- | --------------------------------- |
| **Architecture**   | `arch-vMAJOR.MINOR.PATCH` | Corpus docs, ADRs, C4, governança |
| **Implementation** | `vMAJOR.MINOR.PATCH`      | Código executável                 |

### 5.2 SemVer — Implementation

| Bump      | Quando                                     | Exemplo           |
| --------- | ------------------------------------------ | ----------------- |
| **MAJOR** | Breaking contract domain/API; Constitution | `v2.0.0`          |
| **MINOR** | Phase/sprint delivery                      | `v1.2.0` (events) |
| **PATCH** | Bugfix, hotfix                             | `v1.1.1`          |

Alinhamento roadmap: [ROADMAP_2_0.md](ROADMAP_2_0.md) · registry: [IMPLEMENTATION_VERSION.md](IMPLEMENTATION_VERSION.md)

### 5.3 Version fields em docs

Tier-1 docs: metadata **Implementation Version** sync com registry — validado por `make docs-check`.

---

## 6. GitHub Flow (ciclo diário)

```mermaid
sequenceDiagram
    participant Dev as Developer
    participant FB as feature/*
    participant GH as GitHub PR
    participant CI as CI Pipeline
    participant RV as Reviewer
    participant DV as develop

    Dev->>FB: git checkout -b feature/x
    Dev->>FB: commits (conventional)
    Dev->>GH: open PR → develop
    GH->>CI: trigger workflow
    CI-->>GH: pass/fail
    RV->>GH: code review + checklist
    RV->>GH: Approve
    Dev->>DV: Squash merge
    Dev->>FB: delete branch
```

**Passos:**

1. Sync `develop`: `git checkout develop && git pull`
2. Branch: `git checkout -b feature/{scope}-{slug}`
3. Implementar + testar localmente
4. Push + abrir PR para `develop`
5. CI verde + review aprovado
6. Squash merge
7. Delete branch

---

## 7. Feature Flow

| Step | Acção                        | Responsável          |
| ---- | ---------------------------- | -------------------- |
| 1    | Story Ready (DoR)            | TPM + Architect      |
| 2    | ADR se arquitectural         | Architect            |
| 3    | Task/prompt de implementação | Tech Lead            |
| 4    | `feature/*` branch           | Developer            |
| 5    | Código + testes + docs       | Developer            |
| 6    | PR + review                  | Developer + Reviewer |
| 7    | Merge `develop`              | Approver             |

**Scope:** uma story coesa por branch/PR. PR > 400 linhas net → considerar split ([split-to-prs skill](../.cursor/skills-cursor/split-to-prs/SKILL.md) ou manual).

---

## 8. Pull Request

### 8.1 Obrigatório

- Template preenchido: [`.github/pull_request_template.md`](../.github/pull_request_template.md)
- Processo: [CODE_REVIEW_PROCESS.md](governance/CODE_REVIEW_PROCESS.md)
- `make ci` verde
- Self-review completo antes de assign

### 8.2 Tipos e aprovações

| Tipo PR      | Aprovações | Reviewer especial     |
| ------------ | ---------- | --------------------- |
| Docs-only    | 1          | —                     |
| Bugfix local | 1          | BC owner              |
| Feature      | 1          | BC owner              |
| Architecture | 2          | Architecture Reviewer |
| Security     | 2          | Security Reviewer     |
| Release      | 2          | Tech Lead + Architect |

### 8.3 Templates de review

| Veredito        | Template                                                                        |
| --------------- | ------------------------------------------------------------------------------- |
| Review completo | [REVIEW_TEMPLATE.md](governance/templates/REVIEW_TEMPLATE.md)                   |
| Aprovação       | [APPROVAL_TEMPLATE.md](governance/templates/APPROVAL_TEMPLATE.md)               |
| Mudanças        | [REQUEST_CHANGES_TEMPLATE.md](governance/templates/REQUEST_CHANGES_TEMPLATE.md) |
| Checklist       | [CODE_REVIEW_CHECKLIST.md](governance/templates/CODE_REVIEW_CHECKLIST.md)       |

---

## 9. Merge

| Origem → Destino                | Método           | Mensagem                  |
| ------------------------------- | ---------------- | ------------------------- |
| `feature/*` → `develop`         | **Squash merge** | Conventional Commit       |
| `release/*` → `main`            | **Merge commit** | Preserva boundary release |
| `release/*` → `develop`         | Merge commit     | Back-merge fixes          |
| `hotfix/*` → `main` + `develop` | Merge commit     | Patch lineage             |

**Pré-merge:** [Checklist antes do Merge](#16-checklist-antes-do-merge)

**Proibido:** merge com CI vermelho; self-approval (excepto hotfix CTO); bypass hooks.

---

## 10. Release Flow

```mermaid
flowchart LR
    DEV[develop stable]
    REL[release/vX.Y.Z]
    STAB[Stabilize + bugfix only]
    MAIN[main + annotated tag]
    BACK[back-merge develop]

    DEV --> REL --> STAB --> MAIN --> BACK
```

| Step | Acção                                                         |
| ---- | ------------------------------------------------------------- |
| 1    | Sprint DoD complete em `develop`                              |
| 2    | Criar `release/vX.Y.Z` from `develop`                         |
| 3    | Version bump, release notes, validation report                |
| 4    | `make ci` + `make docs-check` (zero warnings at sprint close) |
| 5    | Merge `release/*` → `main` (merge commit)                     |
| 6    | Tag anotada: `git tag -a vX.Y.Z -m "..."`                     |
| 7    | Merge `release/*` → `develop`                                 |
| 8    | Update [IMPLEMENTATION_VERSION.md](IMPLEMENTATION_VERSION.md) |
| 9    | Delete `release/*` branch                                     |

Detalhe: [REPOSITORY_RELEASE_GUIDE §8](../REPOSITORY_RELEASE_GUIDE.md#8-release-strategy)

---

## 11. Hotfix Flow

| Step | Acção                                                   |
| ---- | ------------------------------------------------------- |
| 1    | Identificar tag em `main` afectada (`v1.1.0`)           |
| 2    | `git checkout -b hotfix/{slug} v1.1.0`                  |
| 3    | Fix mínimo + testes de regressão                        |
| 4    | PR acelerado — Security/Architect se aplicável          |
| 5    | Merge → `main` + tag `v1.1.1`                           |
| 6    | Merge → `develop`                                       |
| 7    | Incident report se produção; follow-up 24h se bypass CI |

**Self-approval hotfix:** permitido com documentação + aprovação retrospectiva em 24h ([CODE_REVIEW §7](governance/CODE_REVIEW_PROCESS.md)).

**Rollback:** nunca apagar tag pública — forward fix `v1.1.2`.

---

## 12. Sprint

### 12.1 Cadência

- **Duração:** 2 semanas (10 dias úteis)
- **Planning:** Day 1 — stories Ready, capacity, ADRs assigned
- **Review:** Day 10 — demo + validation report
- **Retro:** Day 10 — process improvements

Mapping MIP: [MASTER_IMPLEMENTATION_PLAN.md](MASTER_IMPLEMENTATION_PLAN.md) · planos em `docs/sprints/`

### 12.2 Artefactos por sprint

| Artefacto                              | Owner     |
| -------------------------------------- | --------- |
| Sprint plan                            | TPM       |
| Task prompts (`docs/sprints/prompts/`) | Tech Lead |
| Validation report                      | Tech Lead |
| IMPLEMENTATION_VERSION bump            | Architect |
| Retro notes                            | TPM       |

---

## 13. Definition of Ready (DoR)

Story/task está **Ready** quando:

- [ ] Descrição clara com critérios de aceitação testáveis
- [ ] Dependências resolvidas ou explicitadas
- [ ] ADR Accepted se impacto arquitectural
- [ ] Estimativa (SP ou horas) acordada
- [ ] Owner assignado
- [ ] Prompt de implementação disponível (sprints formalizados)
- [ ] Sem blockers externos (API keys, infra)
- [ ] Linked a épico / sprint goal

**Sprint Ready** (planning): DoR em ≥ 80% stories Day 1; team capacity confirmada; sprint goal SMART.

---

## 14. Definition of Done (DoD)

### 14.1 Story / Task Done

- [ ] Código merged em `develop` via PR aprovado
- [ ] Testes aplicáveis ([TESTING_STRATEGY §7](testing/TESTING_STRATEGY.md)) implementados
- [ ] `make ci` verde
- [ ] Documentação actualizada se aplicável
- [ ] ADR/index actualizado se aplicável
- [ ] Code review checklist completo
- [ ] Sem TODOs silenciosos — issues linkadas
- [ ] Demo-able ou verificável por teste

### 14.2 Sprint Done

- [ ] Sprint goal atingido (validation report)
- [ ] Todas stories Done ou carry-over documentado
- [ ] `make docs-check` zero warnings (sprint close)
- [ ] [IMPLEMENTATION_VERSION.md](IMPLEMENTATION_VERSION.md) actualizado
- [ ] Sprint validation report publicado
- [ ] Retro realizada
- [ ] Handoff próximo sprint (se aplicável)
- [ ] Release branch criada se phase complete

---

## 15. Quality Gates

| Gate                   | Comando / Processo                         | Blocking       | Doc                             |
| ---------------------- | ------------------------------------------ | -------------- | ------------------------------- |
| **ADR**                | ADR Accepted antes de código arch          | Review         | GOVERNANCE §6                   |
| **CI**                 | `make ci`                                  | PR             | ARCHITECTURE_QUALITY_GATES §2.7 |
| **Import Linter**      | `make import-lint`                         | PR             | §2.3                            |
| **Dependency Rule**    | MyPy strict                                | PR             | §2.6                            |
| **Coverage**           | pytest-cov (advisory → blocking Sprint 14) | PR review      | §2.5                            |
| **Documentation**      | `make docs-check`                          | Sprint close   | §2.2                            |
| **Architecture Tests** | `make architecture` (planned)              | PR (Sprint 14) | ADR-0023                        |
| **Release**            | Validation + tag checklist                 | Release        | RELEASE_GUIDE §11               |

---

## 16. CI (Continuous Integration)

### 16.1 Pipeline PR (actual)

Ficheiro: [`.github/workflows/ci.yml`](../.github/workflows/ci.yml)

| Step          | Tool                   | Blocking                              |
| ------------- | ---------------------- | ------------------------------------- |
| Ruff lint     | ruff                   | Yes                                   |
| Ruff format   | ruff                   | Yes                                   |
| MyPy          | mypy strict            | Yes                                   |
| Pytest        | pytest                 | Yes                                   |
| Import linter | import-linter          | Yes                                   |
| Docs check    | check_documentation.py | Warn-only (→ blocking Sprint 2 close) |

### 16.2 Local (obrigatório antes push)

```bash
make ci
```

### 16.3 Planned (MIP)

| Job                             | Trigger  |
| ------------------------------- | -------- |
| `pytest -m postgres`            | PR infra |
| `make architecture`             | Every PR |
| `pip-audit`                     | Every PR |
| Nightly: mutation, perf, AI/RAG | cron     |
| Weekly: load k6                 | cron     |

---

## 17. CD (Continuous Deployment)

**Estado actual:** CD produção **não activo** (Production Readiness NO GO). Política target:

| Ambiente       | Branch / Tag        | Gate                               |
| -------------- | ------------------- | ---------------------------------- |
| **Local**      | feature/*           | `make ci`                          |
| **CI**         | PR                  | GitHub Actions                     |
| **Staging**    | `develop` ou RC tag | CI + E2E smoke                     |
| **Production** | `main` + tag `v*`   | Release checklist + manual approve |

**Regras target (Phase 7):**

- Deploy só de tags SemVer em `main`
- Blue/green ou rolling com health check
- Rollback = deploy tag anterior (forward fix preferred)
- Secrets via env/secret manager — nunca repo

---

## 18. Observabilidade

| Pilar        | Standard                                         | Teste                                                                      |
| ------------ | ------------------------------------------------ | -------------------------------------------------------------------------- |
| **Logs**     | Estruturados; `correlation_id`, BC, aggregate_id | [Observability tests](testing/TESTING_STRATEGY.md#618-observability-tests) |
| **Métricas** | Prometheus naming `pe_ai_studio_*`               | Staging dashboards                                                         |
| **Tracing**  | OpenTelemetry; ≥ 95% requests (ATAM)             | Trace propagation tests                                                    |
| **Erros**    | Domain → API mapping; no stack trace cliente     | API + unit tests                                                           |

**Developer rule:** todo request path loga entrada/saída com correlation; errors nível ERROR.

---

## 19. Documentação

| Classe            | Quando actualizar       | Gate                 |
| ----------------- | ----------------------- | -------------------- |
| ADR               | Decisão arquitectural   | Accepted before code |
| Layer docs        | Mudança structure/ports | Same PR              |
| DEVELOPMENT.md    | Setup/tooling change    | Same PR              |
| Sprint validation | Sprint close            | Mandatory            |
| Tier-1 metadata   | Substantive edit        | `make docs-check`    |

Autoridade: [DOCUMENTATION_GOVERNANCE.md](DOCUMENTATION_GOVERNANCE.md) · hierarquia: [GOVERNANCE §1](GOVERNANCE.md#1-documentation-authority-hierarchy)

**Anti-drift:** PR que muda `src/` structure **deve** incluir doc update ou é blocked at review.

---

## 20. Testes

Estratégia completa: [TESTING_STRATEGY.md](testing/TESTING_STRATEGY.md)

| Camada       | Comando                       | Mínimo             |
| ------------ | ----------------------------- | ------------------ |
| Unit         | `pytest tests/unit/`          | Domain ≥ 95%       |
| Integration  | `pytest tests/integration/`   | Adapters cobertos  |
| API          | TestClient                    | 100% endpoints     |
| Postgres     | `pytest -m postgres`          | Outbox, migrations |
| Architecture | `make architecture` (planned) | Forbidden paths    |

**Regra:** comportamento novo = teste novo. Ver matriz PR→testes na estratégia.

---

## 21. Refactoração

### 21.1 Quando

- Duplicação detectada em review
- Violation de camada corrigível sem ADR
- Preparação para feature (refactor PR separado preferido)

### 21.2 Regras

- **Sem mudança de comportamento** — `refactor` commit type
- Testes existentes devem passar sem alteração (excepto rename)
- PR dedicado se > 50% do diff é refactor unrelated
- Refactor arquitectural (ports move) → **ADR** + contract tests

### 21.3 DoD refactor

- [ ] `make ci` verde
- [ ] Zero regression tests
- [ ] import-linter pass
- [ ] Reviewer confirma zero behavior change

---

## 22. ADR (Architecture Decision Records)

Fluxo: **RFC → Discussão → ADR Accepted → Implementação → Review**

| Regra                      | Detalhe                |
| -------------------------- | ---------------------- |
| No arch change without ADR | GOVERNANCE §6          |
| ADRs immutable             | Supersede com novo ADR |
| Frozen Bible boundary      | CTO approval           |
| Numbering                  | Append-only            |

Localização: `adr/NNNN-{slug}.md` · index: [adr/README.md](../adr/README.md)

**EDR (decisões de engenharia):** ver [EDR_STANDARD.md](governance/EDR_STANDARD.md) — implementação dentro dos limites ADR; registry em [edr/README.md](../edr/README.md).

---

## 23. Arquitetura

### 23.1 Camadas (ADR-0001)

```
Presentation (api/) → Application → Domain ← Infrastructure
```

### 23.2 Estrutura BC

```
{bc}/
├── domain/          # entities, VOs, events, ports/
├── application/     # use_cases, commands, queries
├── infrastructure/  # adapters, repositories
└── api/             # HTTP, composition root
```

### 23.3 Regras mandatórias

- Ports em `domain/ports/` (ADR-0027)
- Sem `shared/contracts/`, `shared/utils/` (ADR-0024, 0026)
- Composition root: `api/dependencies.py` (ADR-0022)
- Domain sem SQLAlchemy/FastAPI/AI SDK

Referência: [Architecture Index](architecture/README.md)

---

## 24. Revisão de Código

> **Todo PR auditado.** Ver [CODE_REVIEW_PROCESS.md](governance/CODE_REVIEW_PROCESS.md).

Resumo: checklist 18 dimensões · merge §8 · reject §9 (R-01–R-24).

---

## 25. Segurança

| Área         | Prática                                         |
| ------------ | ----------------------------------------------- |
| Secrets      | Nunca no repo; env/secret manager               |
| Dependencies | `pip-audit` CI (Sprint 3+)                      |
| Auth         | Test 401/403/200; Security Reviewer em PR auth  |
| Input        | Validation borda + invariantes domain           |
| SQL          | Parametrizado sempre                            |
| Prod config  | Fail-fast guard                                 |
| AI           | Gateway isolation ADR-0014; prompts versionados |

Auditoria: [SECURITY_AUDIT_REPORT.md](audits/SECURITY_AUDIT_REPORT.md)

---

## 26. Responsabilidades da Equipa

| Papel                    | Responsabilidades                                      |
| ------------------------ | ------------------------------------------------------ |
| **VP Engineering**       | Manual, quality bar, escalations, release authorize    |
| **Chief Architect**      | ADRs, GOVERNANCE, arch review, frozen boundaries       |
| **Tech Lead / BC Owner** | BC quality, PR approval, sprint validation             |
| **Senior Engineer**      | Review, mentoring, contract tests, CI health           |
| **Developer**            | Feature delivery, tests, self-review, DoD              |
| **QA / Test Architect**  | TESTING_STRATEGY, eval datasets, release test sign-off |
| **Platform / DevOps**    | CI/CD pipelines, observability infra, staging          |
| **TPM**                  | Sprint planning, DoR/DoD tracking, handoffs            |
| **Security Champion**    | Security review, pip-audit, pen test coordination      |

**RACI simplificado:**

| Actividade       | R           | A               | C             | I            |
| ---------------- | ----------- | --------------- | ------------- | ------------ |
| ADR acceptance   | Architect   | Chief Architect | Tech Lead     | Team         |
| PR merge feature | Developer   | BC Owner        | Reviewer      | TPM          |
| Release tag      | Tech Lead   | VP Eng          | Architect, QA | Team         |
| Hotfix prod      | On-call Dev | VP Eng          | Security      | Team         |
| Sprint close     | Tech Lead   | TPM             | Architect     | Stakeholders |

---

## 27. Checklist Diário do Desenvolvedor

```markdown
## Daily — PE AI Studio Developer

- [ ] Sync develop: `git pull origin develop`
- [ ] Verificar board: story Ready, blockers
- [ ] Branch correcta: `feature/{scope}-{slug}`
- [ ] ADR lido se task arquitectural
- [ ] Implementação alinhada com prompt/task ID
- [ ] Testes escritos/atualizados durante dev (não só no fim)
- [ ] `make ci` antes de fim do dia se código tocado
- [ ] PR draft aberto se work-in-progress > 1 dia (visibility)
- [ ] Comentários de review respondidos em < 24h
- [ ] Pair/architect ping se doubt em boundary ou port placement
- [ ] Standup: yesterday / today / blockers
```

---

## 28. Checklist antes do Commit

```markdown
## Pre-Commit

- [ ] Código compila/importa sem erro
- [ ] Alteração scoped — sem "drive-by" unrelated
- [ ] Conventional Commit message preparada: `type(scope): description`
- [ ] Sem secrets, `.env`, credentials, API keys
- [ ] Sem `# type: ignore` / `# noqa` novos sem justificação
- [ ] Sem `print()` debug — usar logging
- [ ] Domain/application: zero imports proibidos (ORM, FastAPI)
- [ ] Testes locais rápidos passam (`pytest` relevante)
- [ ] Ruff format: `make format` ou pre-commit hook
- [ ] Se ADR: só docs neste commit (não mix arch doc + code sem plano)
```

**Recomendado:** `pre-commit install` ([DEVELOPMENT.md](../DEVELOPMENT.md))

---

## 29. Checklist antes do Push

```markdown
## Pre-Push

- [ ] `make ci` verde (lint + mypy + test + import-lint)
- [ ] Branch rebased ou merged com develop recente
- [ ] Commits squash-ready ou histórico limpo
- [ ] Nenhum ficheiro acidental (.env, **pycache**, .coverage)
- [ ] Test plan mental: happy + error path cobertos
- [ ] Docs actualizados se structure/API/eventos
- [ ] `make docs-check` se tocou docs/adr/
- [ ] PR template mentally complete (ready to paste)
- [ ] CI remoto vai passar (não rely só em local skip)
- [ ] Push para feature/* — NUNCA directo develop/main
```

---

## 30. Checklist antes do Merge

```markdown
## Pre-Merge (Approver)

- [ ] CI GitHub Actions verde no HEAD do PR
- [ ] 1–2 approvals conforme tipo ([CODE_REVIEW §7](governance/CODE_REVIEW_PROCESS.md))
- [ ] CODE_REVIEW_CHECKLIST completo — secções aplicáveis
- [ ] ADR Gate satisfeito se arch PR
- [ ] Security Reviewer se auth/secrets/config prod
- [ ] Todas conversas resolved ou waived documentado
- [ ] PR template 100% preenchido
- [ ] Zero blockers R-01–R-24 abertos
- [ ] Testes novos presentes para comportamento novo
- [ ] Squash message = Conventional Commit
- [ ] Branch delete após merge planeado
- [ ] Stale approval invalidada se main avançou — re-review feito
```

---

## 31. Checklist antes do Release

```markdown
## Pre-Release (Tech Lead + Architect)

- [ ] Sprint DoD complete ([§14.2](#142-sprint-done))
- [ ] `develop` estável — CI verde
- [ ] Sprint validation report publicado
- [ ] `release/vX.Y.Z` criada; só bugfix commits
- [ ] Version bump: pyproject.toml, IMPLEMENTATION_VERSION, release notes
- [ ] `make ci` + `make docs-check` (0 warnings sprint close)
- [ ] Regressão full suite — incl. postgres se aplicável
- [ ] CHANGELOG / RELEASE_MANIFEST actualizado
- [ ] Tag message preparada (annotated)
- [ ] Rollback plan documentado
- [ ] Known issues listadas
- [ ] Handoff DevOps se deploy staging/prod
```

Detalhe: [REPOSITORY_RELEASE_GUIDE §11](../REPOSITORY_RELEASE_GUIDE.md)

---

## 32. Checklist antes da Produção

```markdown
## Pre-Production (VP Eng + Architect + DevOps)

- [ ] Production Readiness Review ≥ Go with Restrictions mínimo
- [ ] Tag SemVer em `main` (`vX.Y.Z`) — não deploy de branch
- [ ] CI + release gate passou
- [ ] E2E smoke staging verde
- [ ] Load/stress baseline ATAM (pre-release) pass ou waivers documentados
- [ ] Security: pip-audit clean; auth tests 100%; pen test se major release
- [ ] Observabilidade: logs, metrics, traces, alerts configurados
- [ ] Secrets em secret manager — rotation plan
- [ ] DB migrations tested rollback forward
- [ ] Health/readiness probes validados
- [ ] Runbook + incident contact definidos
- [ ] Feature flags / kill switch se AI features
- [ ] Backup + DR testado (RPO/RTO documentados)
- [ ] CTO/VP Eng sign-off explícito
```

Referência: [PRODUCTION_READINESS_REPORT.md](audits/PRODUCTION_READINESS_REPORT.md)

---

## 33. Boas Práticas

### Código

- Ports no domínio; adapters na infra; DI no composition root
- Frozen VOs; branded IDs; eventos past tense
- Um use case = uma acção de negócio
- Erros de domínio semânticos — traduzidos na API

### Git

- Commits pequenos e atómicos dentro da feature branch
- Squash merge para histórico legível em `develop`
- Rebase feature branch on develop antes de PR (local)

### PR

- Self-review primeiro; template completo
- Screenshots/logs se comportamento observável
- Responder review comments com commit hash reference

### Testes

- Test behavior not implementation
- Contract tests para multi-adapter ports
- Markers correctos (`postgres`, `slow`)

### Docs

- Same PR as structural code change
- Metadata Tier-1 sempre actualizado

### Comunicação

- Blockers escalados em < 4h
- ADR questions early — não no fim do sprint
- Retro actions viram tasks

---

## 34. Anti-patterns

| Anti-pattern                 | Porquê é proibido        | Alternativa                 |
| ---------------------------- | ------------------------ | --------------------------- |
| Commit directo em `main`     | Quebra audit trail       | PR sempre                   |
| Giant PR (1000+ lines)       | Review superficial       | Split PRs                   |
| Arch change sem ADR          | Untraceable decisions    | RFC → ADR first             |
| Domain import SQLAlchemy     | Viola Clean Architecture | Port + adapter              |
| `shared/contracts/`          | ADR-0026 forbidden       | BC-owned ports              |
| Test skip sem issue          | Hidden debt              | Issue + marker              |
| Self-approval                | No accountability        | Peer review                 |
| Force push shared branch     | Destroys team history    | Revert forward              |
| LLM output unreviewed        | Quality/security risk    | Human review + prompt tests |
| Docs "later" PR              | Drift                    | Same PR rule                |
| God use case                 | SRP violation            | Split orchestration         |
| Publish event before save    | Lost events              | Outbox ADR-0030             |
| Secrets in repo              | CVE incident             | Env/secrets manager         |
| Ignore CI red "merge anyway" | Regression prod          | Fix first                   |
| Experiment → main direct     | Unreviewed spike         | Promote via develop + ADR   |

---

## 35. Comandos de Referência Rápida

```bash
# Setup
make install-dev && make pre-commit

# Daily loop
git checkout develop && git pull
git checkout -b feature/my-feature
# ... work ...
make ci
git push -u origin feature/my-feature

# PR merged — cleanup
git checkout develop && git pull
git branch -d feature/my-feature

# Release (release engineer)
git checkout develop
git checkout -b release/v1.2.0
make ci && make docs-check
# merge to main, tag, back-merge develop

# Hotfix
git checkout -b hotfix/fix-name v1.1.0
make ci
# PR to main + develop, tag v1.1.1
```

---

## 36. Document History

| Version | Date       | Changes                                                                |
| ------- | ---------- | ---------------------------------------------------------------------- |
| 1.0     | 2026-07-23 | Manual oficial inicial — fluxo completo, checklists, responsabilidades |

---

## 37. Índice de Checklists

| Checklist               | Secção                                                                 |
| ----------------------- | ---------------------------------------------------------------------- |
| Diário do desenvolvedor | [§27](#27-checklist-diário-do-desenvolvedor)                           |
| Antes do commit         | [§28](#28-checklist-antes-do-commit)                                   |
| Antes do push           | [§29](#29-checklist-antes-do-push)                                     |
| Antes do merge          | [§30](#30-checklist-antes-do-merge)                                    |
| Antes do release        | [§31](#31-checklist-antes-do-release)                                  |
| Antes da produção       | [§32](#32-checklist-antes-da-produção)                                 |
| Code review (reviewer)  | [CODE_REVIEW_CHECKLIST](governance/templates/CODE_REVIEW_CHECKLIST.md) |
| Definition of Ready     | [§13](#13-definition-of-ready-dor)                                     |
| Definition of Done      | [§14](#14-definition-of-done-dod)                                      |
