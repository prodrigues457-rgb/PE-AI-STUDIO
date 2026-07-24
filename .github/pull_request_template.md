## Summary

<!-- Descreva o "porquê" em 1–3 frases. Foco no problema resolvido, não na lista de ficheiros. -->

## Type

- [ ] Bugfix
- [ ] Feature
- [ ] Refactor
- [ ] Architecture / ADR
- [ ] Documentation
- [ ] CI / Tooling
- [ ] Security
- [ ] Release

## Sprint / Task

| Field   | Value                                           |
| ------- | ----------------------------------------------- |
| Sprint  | <!-- e.g. Execution Sprint 1 / MIP Sprint 3 --> |
| Task ID | <!-- e.g. S1-T006 -->                           |
| ADR     | <!-- e.g. ADR-0030 or N/A -->                   |

## Context

<!-- Contexto de negócio e técnico. Link para issue, RFC ou plano de sprint. -->

## Changes

<!-- Lista das mudanças principais por área (domain, application, infra, api, docs). -->

## Architecture Impact

- [ ] **No architectural impact** — lógica local, sem mudança de boundaries
- [ ] **Architectural impact** — requer ADR Accepted: `ADR-____`

### If architectural impact

- [ ] ADR Accepted incluído ou referenciado neste PR
- [ ] `adr/README.md` atualizado
- [ ] Layer docs atualizados (`docs/architecture/`)
- [ ] C4 atualizado (se estrutura mudou)
- [ ] Architecture Reviewer assigned: `@___`

## DDD / Domain Checklist (Author Self-Review)

- [ ] Invariantes no domínio — não duplicadas na API
- [ ] VOs imutáveis; branded types para IDs
- [ ] Eventos past tense, payload mínimo, base `DomainEvent`
- [ ] Agregados protegem consistência transacional
- [ ] Ports em `domain/ports/` (ADR-0027)

## Clean Architecture / Hexagonal (Author Self-Review)

- [ ] Domain/application sem imports SQLAlchemy, FastAPI, AI SDK
- [ ] Adapters concretos só no composition root (`api/dependencies.py`)
- [ ] Infrastructure implementa ports — não importa application
- [ ] Sem pacotes proibidos (`shared/contracts/`, `shared/utils/`)

## Test Plan

<!-- Checklist reproduzível para o reviewer. -->

- [ ] `make ci` passa localmente
- [ ] `make docs-check` passa (se docs tocados)
- [ ] Testes unitários adicionados/atualizados: <!-- paths -->
- [ ] Testes integração (se aplicável): <!-- paths -->
- [ ] `@pytest.mark.postgres` (se aplicável)

```bash
# Comandos executados pelo author
make ci
# pytest tests/unit/... -v
```

## Security

- [ ] Sem secrets, tokens ou credenciais no diff
- [ ] Input validation na borda
- [ ] SQL parametrizado
- [ ] Security Reviewer assigned (se auth/secrets/config prod): `@___` ou N/A

## Observability

- [ ] Logs com contexto adequado (request_id, BC, aggregate_id)
- [ ] Erros de domínio traduzidos na API — sem stack trace ao cliente
- [ ] Métricas/tracing (se infra disponível): <!-- N/A ou descrição -->

## Documentation

- [ ] Docs/ADR atualizados conforme mudança
- [ ] Docstrings em ports/use cases novos
- [ ] DEVELOPMENT.md (se setup/comandos mudaram)

## Performance Considerations

<!-- N/A ou descrição de impacto em queries, I/O, payload size. -->

## Technical Debt

<!-- TODOs com issue link. Workarounds justificados. -->

## Rollback Plan

<!-- Como reverter se merge causar problema em staging/prod. -->

## Screenshots / Logs

<!-- Se UI ou comportamento observável. N/A para backend-only. -->

## Reviewer Assignment

| Role                  | Assignee      |
| --------------------- | ------------- |
| Primary Reviewer      | `@___`        |
| Architecture Reviewer | `@___` ou N/A |
| Security Reviewer     | `@___` ou N/A |

---

**Processo:** [Code Review Process](../docs/governance/CODE_REVIEW_PROCESS.md) · **Checklist:** [CODE_REVIEW_CHECKLIST](../docs/governance/templates/CODE_REVIEW_CHECKLIST.md)
