# PE AI Studio — Processo Oficial de Code Review

## Document Metadata

| Field                      | Value                                                                          |
| -------------------------- | ------------------------------------------------------------------------------ |
| **Version**                | 1.0                                                                            |
| **Status**                 | Active                                                                         |
| **Architecture Version**   | 1.0                                                                            |
| **Implementation Version** | Sprint 2+                                                                      |
| **Related ADRs**           | ADR-0001, ADR-0013, ADR-0020, ADR-0024, ADR-0025, ADR-0026, ADR-0027, ADR-0023 |
| **Owner**                  | Chief architect                                                                |
| **Last Reviewed**          | 2026-07-23                                                                     |
| **Audience**               | Todos os engenheiros, reviewers, tech leads, arquitetos                        |

**Autoridade:** Este documento define o processo **obrigatório** de revisão de código para todo Pull Request no PE AI Studio. Complementa [GOVERNANCE](../GOVERNANCE.md) §7, [ARCHITECTURE_QUALITY_GATES](../ARCHITECTURE_QUALITY_GATES.md) e **[QUALITY_GATES_REGISTRY](QUALITY_GATES_REGISTRY.md)** — **nenhum PR aprovado sem gates aplicáveis verdes**.

**Templates:** [Checklist](templates/CODE_REVIEW_CHECKLIST.md) · [Review](templates/REVIEW_TEMPLATE.md) · [Aprovação](templates/APPROVAL_TEMPLATE.md) · [Solicitação de Mudanças](templates/REQUEST_CHANGES_TEMPLATE.md) · [PR Template](../../.github/pull_request_template.md)

---

## 1. Princípio

> **Todo Pull Request deve ser auditado.** Nenhum merge em `main`, `master` ou `develop` sem revisão humana completa e gates automatizados verdes.

Code Review não é formalidade de estilo — é **gate de qualidade, segurança e integridade arquitetural** antes de código entrar no histórico permanente do produto.

---

## 2. Escopo e Responsabilidades

| Papel                     | Responsabilidade                                                                     |
| ------------------------- | ------------------------------------------------------------------------------------ |
| **Author**                | PR completo, self-review, `make ci` local, preencher template, responder comentários |
| **Reviewer**              | Auditar checklist obrigatório, emitir veredito (Aprovar / Solicitar mudanças)        |
| **Approver**              | Reviewer com autoridade de merge; confirma gates e ausência de blockers              |
| **Architecture Reviewer** | Obrigatório em PRs com impacto estrutural, ADR, BC novo, eventos, ports              |
| **Security Reviewer**     | Obrigatório em PRs com auth, secrets, input externo, AI prompts, SQL raw             |

### Quando exigir Architecture Reviewer

- Mudança de camadas, boundaries de BC, placement de ports
- Novos agregados, eventos de domínio, outbox/bus
- ADR novo ou supersede
- Composition root / DI factory
- Integração cross-engine (Atlas, Nexus, Orion, Lumen)

### Quando exigir Security Reviewer

- Autenticação, autorização, tokens, CORS
- Variáveis de ambiente, secrets, config produção
- SQL dinâmico, deserialização, upload de ficheiros
- Chamadas LLM com dados de projeto

---

## 3. Fluxo Oficial

```mermaid
flowchart TD
    draft[Author: branch + commits]
    self[Self-review + make ci local]
    pr[Abrir PR com template]
    auto[CI automatizado]
    assign[Atribuir reviewer(s)]
    audit[Auditoria checklist §5]
    verdict{Veredito}
    changes[Solicitar mudanças]
    fix[Author corrige + re-push]
    approve[Aprovar PR]
    merge[Merge se critérios §8]
    reject[Rejeitar / fechar PR §9]

    draft --> self --> pr --> auto
    auto -->|fail| changes
    auto -->|pass| assign --> audit --> verdict
    verdict -->|Changes requested| changes --> fix --> auto
    verdict -->|Approved| approve --> merge
    verdict -->|Reject| reject
```

| Fase     | Artefacto                                                             | Regra                                          |
| -------- | --------------------------------------------------------------------- | ---------------------------------------------- |
| Pré-PR   | Branch descritiva, commits atómicos                                   | Sem WIP em PR aberto > 3 dias úteis sem update |
| Abertura | [PR Template](../../.github/pull_request_template.md)                 | 100% preenchido — secções vazias = incompleto  |
| CI       | GitHub Actions + `make ci`                                            | **Blocker** — zero falhas                      |
| Review   | [Checklist](templates/CODE_REVIEW_CHECKLIST.md)                       | Reviewer marca cada dimensão                   |
| Veredito | Aprovação ou [Request Changes](templates/REQUEST_CHANGES_TEMPLATE.md) | Comentários acionáveis, referência a ADR/regra |
| Merge    | §8 Critérios para Merge                                               | Approver confirma gates                        |

---

## 4. Dimensões de Auditoria (obrigatórias)

Cada PR é auditado nas **18 dimensões** abaixo. Detalhe operacional no [Checklist](templates/CODE_REVIEW_CHECKLIST.md).

| #   | Dimensão                                                     | Referência                                                             |
| --- | ------------------------------------------------------------ | ---------------------------------------------------------------------- |
| 1   | DDD — agregados, VOs, eventos, linguagem ubíqua              | [DOMAIN_ARCHITECTURE](../architecture/DOMAIN_ARCHITECTURE.md), PRD-001 |
| 2   | SOLID — SRP, OCP, LSP, ISP, DIP                              | ADR-0001                                                               |
| 3   | Clean Architecture — dependências inward                     | ADR-0001, GOVERNANCE §9                                                |
| 4   | Hexagonal — ports vs adapters                                | ADR-0027                                                               |
| 5   | Ports — placement em `domain/ports/`                         | ADR-0027                                                               |
| 6   | Adapters — infra implementa ports                            | INFRASTRUCTURE_ARCHITECTURE                                            |
| 7   | Dependency Injection — composition root único                | ADR-0022, `api/dependencies.py`                                        |
| 8   | Naming — past tense events, branded types, BC language       | DOMAIN_EVENTS_CATALOG                                                  |
| 9   | Testes — unit, integration, markers                          | DEVELOPMENT.md                                                         |
| 10  | Cobertura — paths críticos cobertos                          | ARCHITECTURE_QUALITY_GATES §2.5                                        |
| 11  | Performance — N+1, queries, cache, backpressure              | PERFORMANCE_AUDIT (advisory)                                           |
| 12  | Segurança — input validation, secrets, fail-fast             | SECURITY_AUDIT                                                         |
| 13  | Documentação — docs/adr sync, metadata                       | DOCUMENTATION_GOVERNANCE                                               |
| 14  | Complexidade — funções/módulos enxutos                       | Reviewer judgment                                                      |
| 15  | Technical Debt — TODOs justificados, sem atalhos silenciosos | ADR ou issue link                                                      |
| 16  | Observabilidade — logs estruturados, métricas, tracing       | Planned Sprint 4+                                                      |
| 17  | Erros — domain exceptions vs infra, sem swallow              | DOMAIN_ARCHITECTURE                                                    |
| 18  | Imutabilidade — frozen VOs, eventos imutáveis pós-emissão    | Domain patterns                                                        |

---

## 5. Checklist Obrigatório

O checklist completo está em [`templates/CODE_REVIEW_CHECKLIST.md`](templates/CODE_REVIEW_CHECKLIST.md).

**Regra:** Reviewer **não pode aprovar** sem marcar todas as secções aplicáveis. Secções N/A devem ser justificadas no comentário de review.

**Resumo executivo (blockers automáticos):**

- [ ] `make ci` verde (Ruff, MyPy strict, pytest, import-linter)
- [ ] ADR Accepted presente se PR arquitetural (GOVERNANCE §6)
- [ ] Zero imports proibidos: SQLAlchemy/FastAPI em domain/application
- [ ] Zero pacotes proibidos: `shared/contracts/`, `shared/utils/` (GOVERNANCE §11)
- [ ] Ports em `domain/ports/` — não `application/ports/` (ADR-0027)
- [ ] Composition root único — adapters concretos só em `api/dependencies.py`
- [ ] Testes para comportamento novo ou alterado
- [ ] Documentação atualizada se estrutura/API/eventos mudaram
- [ ] Sem secrets, tokens ou credenciais no diff
- [ ] Eventos: past tense, payload mínimo, base `DomainEvent`

---

## 6. Templates Oficiais

| Template                | Uso                                | Ficheiro                                                                         |
| ----------------------- | ---------------------------------- | -------------------------------------------------------------------------------- |
| Pull Request            | Preenchido pelo author na abertura | [`.github/pull_request_template.md`](../../.github/pull_request_template.md)     |
| Review                  | Comentário principal do reviewer   | [`templates/REVIEW_TEMPLATE.md`](templates/REVIEW_TEMPLATE.md)                   |
| Aprovação               | Comentário final antes de merge    | [`templates/APPROVAL_TEMPLATE.md`](templates/APPROVAL_TEMPLATE.md)               |
| Solicitação de Mudanças | Blockers e ações obrigatórias      | [`templates/REQUEST_CHANGES_TEMPLATE.md`](templates/REQUEST_CHANGES_TEMPLATE.md) |

---

## 7. Regras de Aprovação

| Tipo de PR                          | Aprovações mínimas | Reviewer obrigatório              |
| ----------------------------------- | ------------------ | --------------------------------- |
| Docs-only                           | 1                  | Qualquer senior+                  |
| Bugfix local (1 módulo)             | 1                  | Owner do BC                       |
| Feature BC existente                | 1                  | Owner do BC ou delegate           |
| Arquitetura / ADR / ports / eventos | 2                  | 1 Architecture Reviewer           |
| Segurança / auth / config prod      | 2                  | 1 Security Reviewer               |
| Cross-BC / shared kernel            | 2                  | Architecture Reviewer + BC owner  |
| Release / tag                       | 2                  | Tech lead + Architecture Reviewer |

**Self-approval:** proibido, excepto hotfix documentado com aprovação posterior em 24h.

**Stale approval:** aprovação invalidada se `main` avançou ou diff mudou materialmente após approve — re-review obrigatório.

---

## 8. Critérios para Merge

Merge **permitido** quando **todas** as condições abaixo são verdadeiras:

### 8.1 Gates automatizados

| Gate            | Critério                                                             |
| --------------- | -------------------------------------------------------------------- |
| CI Gate         | GitHub Actions verde — Ruff lint/format, MyPy, pytest, import-linter |
| Import Linter   | Contratos BC respeitados — zero violações                            |
| Dependency Rule | Domain/application sem imports de infra/framework                    |
| Docs Gate       | `make docs-check` sem erros (warnings aceites fora de sprint close)  |

### 8.2 Gates humanos

| Gate                 | Critério                                                                                  |
| -------------------- | ----------------------------------------------------------------------------------------- |
| Checklist completo   | [CODE_REVIEW_CHECKLIST](templates/CODE_REVIEW_CHECKLIST.md) — secções aplicáveis marcadas |
| Aprovações           | Quantidade mínima conforme §7                                                             |
| ADR Gate             | ADR Accepted se aplicável; index `adr/README.md` atualizado                               |
| Conversas resolvidas | Todos os threads do PR marcados resolved ou explicitly waived pelo Approver               |
| Template PR          | Secções obrigatórias preenchidas — sprint, ADR, test plan, rollback                       |
| Sem blockers abertos | Zero comentários "must fix" pendentes                                                     |

### 8.3 Qualidade mínima de código

| Área            | Critério de merge                                                               |
| --------------- | ------------------------------------------------------------------------------- |
| DDD             | Invariantes no domínio; agregados protegem consistência; eventos refletem facts |
| SOLID           | Sem God classes; dependências via abstrações (ports)                            |
| Testes          | Comportamento novo coberto; regressões não introduzidas                         |
| Segurança       | Input validado na borda; fail-fast em prod config; sem secrets no repo          |
| Observabilidade | Logs com contexto (request_id, BC, aggregate_id) onde aplicável                 |
| Debt            | TODOs com issue link; sem `@ignore` mypy/ruff sem justificação                  |

### 8.4 Merge mechanics

- Prefer **Squash merge** — mensagem segue [Conventional Commits](https://www.conventionalcommits.org/) quando possível
- Branch deletada após merge
- Nenhum merge com `--no-verify` ou bypass de CI

---

## 9. Critérios para Rejeição

PR **deve ser rejeitado** (Request Changes ou Close) quando qualquer condição abaixo se aplica:

### 9.1 Blockers arquiteturais (rejeição imediata)

| #    | Condição                                                                              |
| ---- | ------------------------------------------------------------------------------------- |
| R-01 | Violação Clean Architecture — domain/application importam infra, ORM, HTTP, AI SDK    |
| R-02 | Port definido fora de `domain/ports/` ou infra importa `application/`                 |
| R-03 | Pacote proibido criado (`shared/contracts/`, `shared/utils/`, `helpers/` genérico)    |
| R-04 | Mudança estrutural sem ADR Accepted                                                   |
| R-05 | ADR Accepted editado in-place (deve supersede com novo ADR)                           |
| R-06 | Composition root violado — adapter concreto instanciado fora de `api/dependencies.py` |
| R-07 | Bounded context boundary cruzada sem ACL/anti-corruption documentada                  |

### 9.2 Blockers de qualidade e segurança

| #    | Condição                                                        |
| ---- | --------------------------------------------------------------- |
| R-08 | `make ci` falha e author não corrige em tempo razoável          |
| R-09 | Comportamento novo sem testes (excepto docs-only explícito)     |
| R-10 | Secret, API key, password ou token no diff                      |
| R-11 | SQL injection surface — string concatenation em queries         |
| R-12 | Exception swallow — `except: pass` ou log sem re-raise indevido |
| R-13 | Breaking change REST/API sem versionamento ou ADR               |
| R-14 | Regressão de testes existentes aceite sem justificação          |

### 9.3 Blockers de domínio e eventos

| #    | Condição                                                                      |
| ---- | ----------------------------------------------------------------------------- |
| R-15 | Evento com nome present/future tense ou payload excessivo (PII, geometry raw) |
| R-16 | Agregado expõe mutação que viola invariante                                   |
| R-17 | Value Object mutável onde imutabilidade é requerida                           |
| R-18 | Repository retorna entidade de domínio contaminada com estado de infra        |
| R-19 | Eventos publicados antes de persistência transacional (viola outbox ADR-0030) |

### 9.4 Blockers de processo

| #    | Condição                                                          |
| ---- | ----------------------------------------------------------------- |
| R-20 | PR template incompleto após pedido de completar                   |
| R-21 | Scope creep — PR faz refactor não relacionado sem split           |
| R-22 | Self-approval sem excepção hotfix                                 |
| R-23 | Documentação arquitetural não atualizada após mudança estrutural  |
| R-24 | Technical debt introduzido sem issue/ADR — "fix later" silencioso |

### 9.5 Ações após rejeição

1. Reviewer usa [REQUEST_CHANGES_TEMPLATE](templates/REQUEST_CHANGES_TEMPLATE.md)
2. Author corrige ou discute com evidência (ADR, benchmark, teste)
3. Re-review obrigatório — não reutilizar approval anterior
4. Se irreconciliável: fechar PR, abrir RFC/ADR antes de nova implementação

---

## 10. Integração com Quality Gates

| Gate               | Code Review touchpoint                                     |
| ------------------ | ---------------------------------------------------------- |
| ADR Gate           | Checklist §1 — reviewer verifica ADR                       |
| CI Gate            | Blocker automático — §8.1                                  |
| Import Linter      | Checklist §3 Clean Architecture                            |
| Documentation Gate | Checklist §13 — `make docs-check`                          |
| Coverage Gate      | Checklist §10 — paths críticos (advisory até threshold CI) |
| Architecture Tests | Checklist §3 — quando `make architecture` activo           |

---

## 11. Métricas de Saúde do Processo (advisory)

| Métrica                        | Target      |
| ------------------------------ | ----------- |
| Tempo médio first review       | < 24h úteis |
| Tempo médio merge após approve | < 4h        |
| PRs merged sem checklist       | 0%          |
| PRs com CI red no merge        | 0%          |
| Revert rate pós-merge          | < 2%        |

---

## 12. Document History

| Version | Date       | Changes                                                                |
| ------- | ---------- | ---------------------------------------------------------------------- |
| 1.0     | 2026-07-23 | Processo oficial inicial — checklist, templates, merge/reject criteria |
