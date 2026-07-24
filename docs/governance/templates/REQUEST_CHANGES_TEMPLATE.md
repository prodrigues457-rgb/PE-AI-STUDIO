## 🔄 Solicitação de Mudanças — PE AI Studio

**PR:** #<!-- ___ --> · **Reviewer:** @<!-- ___ --> · **Data:** <!-- YYYY-MM-DD -->

### Veredito

**SOLICITAR MUDANÇAS** — merge **bloqueado** até resolução dos itens abaixo.

> Não aprovar parcialmente. Re-review obrigatório após push corretivo.

---

### Blockers obrigatórios

<!-- Cada item deve ser acionável: ficheiro, regra violada, acção concreta. -->

#### Blocker 1 — <!-- título curto -->

| Campo               | Valor                                                                                         |
| ------------------- | --------------------------------------------------------------------------------------------- |
| **Critério**        | R-<!-- __ --> · [CODE_REVIEW_PROCESS §9](../CODE_REVIEW_PROCESS.md#9-critérios-para-rejeição) |
| **Regra / ADR**     | ADR-<!-- ____ --> · GOVERNANCE §<!-- _ -->                                                    |
| **Localização**     | `<!-- path:line -->`                                                                          |
| **Problema**        | <!-- descrição objetiva -->                                                                   |
| **Acção requerida** | <!-- o que o author deve fazer -->                                                            |

---

#### Blocker 2 — <!-- título curto -->

| Campo               | Valor         |
| ------------------- | ------------- |
| **Critério**        | R-<!-- __ --> |
| **Regra / ADR**     |               |
| **Localização**     |               |
| **Problema**        |               |
| **Acção requerida** |               |

<!-- Duplicar secção para blockers adicionais -->

---

### Resumo por dimensão

| Dimensão           | Status | Blocker?                               |
| ------------------ | ------ | -------------------------------------- |
| DDD                | ❌     | Sim — <!-- resumo -->                  |
| Clean Architecture | ❌     | Sim                                    |
| Ports (ADR-0027)   | ✅     |                                        |
| Testes             | ❌     | Sim — falta cobertura de <!-- X -->    |
| Segurança          | ✅     |                                        |
| Documentação       | ⚠️     | Não — follow-up opcional               |
| CI                 | ❌     | Sim — `make ci` falha em <!-- step --> |

---

### Sugestões não-blocker (opcional corrigir neste PR)

1. <!-- melhoria P2/P3 -->
2.

---

### Checklist para re-submit

Author deve confirmar antes de pedir re-review:

- [ ] Todos os blockers acima resolvidos
- [ ] `make ci` verde localmente
- [ ] Testes adicionados para comportamento corrigido
- [ ] Template PR atualizado se scope mudou
- [ ] Resposta a cada comentário inline (fixed / wontfix com justificação)

---

### Prazo / Escalation

| Campo                   | Valor                             |
| ----------------------- | --------------------------------- |
| Re-review esperado      | <!-- e.g. 48h úteis -->           |
| Escalation se bloqueado | Tech lead / Architecture Reviewer |

---

### Alternativa: Rejeição total

Se blockers são arquitecturais irreconciliáveis (R-04, R-07, scope errado):

- [ ] **Fechar PR** — abrir RFC/ADR primeiro
- [ ] **Dividir PR** — scope demasiado grande (R-21)

---

_Referência: [CODE_REVIEW_PROCESS.md §9](../CODE_REVIEW_PROCESS.md#9-critérios-para-rejeição) · [Checklist](../templates/CODE_REVIEW_CHECKLIST.md)_
