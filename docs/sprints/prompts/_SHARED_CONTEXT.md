# Sprint 1 — Contexto Partilhado para Prompts Cursor

**Usar em conjunto com cada ficheiro `S1-T*.md`**

## Baseline

- Release: **v1.1.0** · Sprint 2 complete
- Repo: PE AI Studio · Python 3.12 · FastAPI · SQLAlchemy 2.x · Alembic
- BC activo: `src/atlas/project_brain/` only
- Tests: 173 (172 pass, 1 skip postgres)

## Regras arquitecturais globais (OBRIGATÓRIAS)

1. **Clean Architecture** — domain ← application ← infrastructure ← presentation (ADR-0001)
2. **Ports no domínio/application** — `domain/ports/` ou `application/ports/` (ADR-0027)
3. **Sem `shared/contracts/`** (ADR-0026)
4. **Domain/application NUNCA importam:** SQLAlchemy, FastAPI, OpenAI, broker SDK, ai_gateway
5. **Eventos:** past tense; payload mínimo; `shared.domain.events.DomainEvent` base
6. **Outbox:** ADR-0030 — persist before dispatch; dispatch = Sprint 2
7. **Composition root:** `api/dependencies.py` é único sítio com adapters concretos
8. **MyPy strict** + **Ruff** + **import-linter** must pass
9. **Sem breaking REST** nesta Sprint
10. **Não implementar:** InProcessEventBus, use case wire completo, ACL handlers — Sprint 2

## Comandos de validação

```bash
make ci
make docs-check
pytest -m postgres  # requires DATABASE_URL
```

## Referências obrigatórias

- `docs/DOMAIN_EVENTS_CATALOG.md`
- `docs/sprints/SPRINT_1_CORE_FRAMEWORK_PLAN.md`
- `adr/0013-event-driven-inter-engine-communication.md`
- `src/atlas/project_brain/application/services/event_collector.py` (estado actual)

## Padrões de código existentes

- Branded types: `shared.domain.types` (`ProjectId`, `ActorId`)
- Frozen dataclass VOs: `kw_only=True`, `slots=True`
- Repository: `_sql_base.py` + `session_scope`
- Mapper: `infrastructure/mappers/project_brain_mapper.py`
- Tests: `tests/unit/`, `tests/integration/`; `@pytest.mark.postgres`
