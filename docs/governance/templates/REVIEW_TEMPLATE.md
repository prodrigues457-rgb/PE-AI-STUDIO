## Code Review — PE AI Studio

**PR:** #<!-- ___ --> · **Reviewer:** @<!-- ___ --> · **Data:** <!-- YYYY-MM-DD -->

### Resumo da auditoria

<!-- 2–4 frases: o que o PR faz, qualidade geral, risco principal. -->

### Dimensões auditadas

| Dimensão                               | Status             | Notas |
| -------------------------------------- | ------------------ | ----- |
| DDD (agregados, VOs, eventos)          | ✅ / ⚠️ / ❌       |       |
| SOLID                                  | ✅ / ⚠️ / ❌       |       |
| Clean Architecture                     | ✅ / ⚠️ / ❌       |       |
| Hexagonal (ports/adapters)             | ✅ / ⚠️ / ❌       |       |
| Dependency Injection                   | ✅ / ⚠️ / ❌       |       |
| Naming                                 | ✅ / ⚠️ / ❌       |       |
| Testes                                 | ✅ / ⚠️ / ❌       |       |
| Cobertura                              | ✅ / ⚠️ / ❌       |       |
| Performance                            | ✅ / ⚠️ / ❌ / N/A |       |
| Segurança                              | ✅ / ⚠️ / ❌       |       |
| Documentação                           | ✅ / ⚠️ / ❌       |       |
| Complexidade                           | ✅ / ⚠️ / ❌       |       |
| Technical Debt                         | ✅ / ⚠️ / ❌       |       |
| Observabilidade (logs/metrics/tracing) | ✅ / ⚠️ / ❌ / N/A |       |
| Erros                                  | ✅ / ⚠️ / ❌       |       |
| Imutabilidade                          | ✅ / ⚠️ / ❌       |       |
| Eventos / EDA                          | ✅ / ⚠️ / ❌ / N/A |       |
| CI / Import Linter                     | ✅ / ❌            |       |

**Legenda:** ✅ Conforme · ⚠️ Observação não-blocker · ❌ Blocker · N/A Não aplicável

---

### Pontos positivos

<!-- O que está bem feito — reforço de padrões do projeto. -->

1.
2.

---

### Blockers (obrigatório corrigir antes de merge)

<!-- Referenciar critérios R-XX de CODE_REVIEW_PROCESS.md §9 quando aplicável. -->

| #   | Ficheiro / Linha | Problema | Regra / ADR   | Acção |
| --- | ---------------- | -------- | ------------- | ----- |
| 1   | `path:line`      |          | ADR-____ / §_ |       |
| 2   |                  |          |               |       |

---

### Observações (não-blocker — melhoria recomendada)

| #   | Ficheiro / Linha | Sugestão | Prioridade |
| --- | ---------------- | -------- | ---------- |
| 1   |                  |          | P2 / P3    |

---

### Perguntas ao author

<!-- Clarificações antes de veredito final. -->

1.

---

### Gates verificados

- [ ] `make ci` verde no último commit
- [ ] Checklist completo: [CODE_REVIEW_CHECKLIST.md](../docs/governance/templates/CODE_REVIEW_CHECKLIST.md)
- [ ] ADR Gate (se arquitetural): ADR-____ Accepted
- [ ] Docs Gate: `make docs-check` OK ou N/A
- [ ] Aprovações mínimas conforme tipo de PR (§7)

---

### Veredito

- [ ] **Aprovar** — usar [APPROVAL_TEMPLATE.md](APPROVAL_TEMPLATE.md)
- [ ] **Solicitar mudanças** — usar [REQUEST_CHANGES_TEMPLATE.md](REQUEST_CHANGES_TEMPLATE.md)
- [ ] **Rejeitar** — critérios §9; fechar ou RFC/ADR primeiro

**Próximo passo:** <!-- e.g. Author corrige blockers 1–2; re-review após push. -->

---

_Referência: [CODE_REVIEW_PROCESS.md](../CODE_REVIEW_PROCESS.md)_
