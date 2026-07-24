# Checklist Obrigatório — Code Review PE AI Studio

> **Uso:** Copiar para o comentário de review ou marcar offline. **Nenhuma aprovação sem completar secções aplicáveis.**  
> **Referência:** [CODE_REVIEW_PROCESS.md](../CODE_REVIEW_PROCESS.md)

**PR:** `#___` · **Reviewer:** `@___` · **Data:** `YYYY-MM-DD`  
**Tipo:** [ ] Docs [ ] Bugfix [ ] Feature [ ] Architecture [ ] Security [ ] Release

---

## Metadados do PR

- [ ] Template de PR preenchido integralmente
- [ ] Scope alinhado com título e descrição — sem scope creep
- [ ] ADR referenciado (se aplicável): `ADR-____`
- [ ] Sprint / task ID referenciado (se aplicável): `S_-T___`
- [ ] CI verde no último commit

**N/A justificação (se alguma secção inteira não aplicável):** ___

---

## 1. DDD — Domain-Driven Design

### Agregados

- [ ] Aggregate root identificável e único por consistência transacional
- [ ] Invariantes enforced no domínio — não só no use case ou router
- [ ] Referências cross-aggregate por ID — não por objeto mutável partilhado
- [ ] Tamanho do agregado razoável — sem graph loading excessivo

### Value Objects

- [ ] VOs imutáveis (`frozen=True`, `slots=True` onde aplicável)
- [ ] Equality by value — não identity by reference
- [ ] Validação na construção — estado inválido irrepresentável
- [ ] Branded types para IDs (`ProjectId`, `ActorId`) — sem `str` raw

### Domain Events

- [ ] Nomenclatura past tense (`ProjectCreated`, não `CreateProject`)
- [ ] Payload mínimo — IDs e deltas, não entidades completas
- [ ] Herdam de `DomainEvent` base (`shared.domain.events`)
- [ ] Emitidos pelo agregado/domain service — não pelo adapter
- [ ] Alinhados com `DOMAIN_EVENTS_CATALOG.md` ou ADR-0029

### Factories

- [ ] Criação complexa encapsulada — construtores não expõem combinações inválidas
- [ ] Factory methods retornam agregados/VOs válidos ou levantam domain exception

### Repositories (domain language)

- [ ] Interface em `domain/ports/` — linguagem de persistência do domínio
- [ ] Sem métodos leak de SQL/ORM na interface do port
- [ ] `save`/`get`/`find` sem expor detalhes de infra

### Ubiquitous Language

- [ ] Naming consistente com PRD e docs de BC
- [ ] Sem sinónimos para o mesmo concepto de domínio

---

## 2. SOLID

- [ ] **SRP** — cada classe/módulo uma razão para mudar
- [ ] **OCP** — extensão via ports/adapters, não modificação cascata
- [ ] **LSP** — implementações de port substituíveis sem quebrar use cases
- [ ] **ISP** — ports pequenos e focados — sem interface gorda
- [ ] **DIP** — use cases dependem de abstrações (ports), não de concretos

---

## 3. Clean Architecture

- [ ] Dependências apontam **para dentro**: Presentation → Application → Domain ← Infrastructure
- [ ] Domain **zero** imports de: SQLAlchemy, FastAPI, Pydantic (wire), OpenAI, broker SDK
- [ ] Application **zero** imports de adapters concretos
- [ ] DTOs de API não vazam para domain/application
- [ ] Domain entities não aparecem em responses HTTP
- [ ] Regras de negócio não duplicadas em router/use case

---

## 4. Hexagonal Architecture (Ports & Adapters)

- [ ] **Ports** (driving/driven) definidos como interfaces/protocols
- [ ] **Adapters** implementam ports na infrastructure
- [ ] Use cases orquestram via ports — desconhecem tecnologia
- [ ] Inbound adapter (API) traduz HTTP → command/query
- [ ] Outbound adapters (repo, events, AI) isolados na infra

---

## 5. Ports (ADR-0027)

- [ ] Todos os ports em `{bc}/domain/ports/`
- [ ] **Não** em `application/ports/` (legacy — migrar se encontrado)
- [ ] Infrastructure importa `domain/ports/` — **não** `application/`
- [ ] Export correcto em `domain/ports/__init__.py`
- [ ] Docstring referencia ADR/decisão quando port é novo

---

## 6. Adapters

- [ ] Implementação concreta só em `infrastructure/`
- [ ] Mapper separado (domain ↔ persistence) — não ORM model no domain
- [ ] ACL/anti-corruption para integrações cross-BC ou externas
- [ ] Adapter não contém regra de negócio

---

## 7. Dependency Injection

- [ ] Composition root único: `api/dependencies.py` (ou `bootstrap/` per ADR-0022)
- [ ] Adapters concretos instanciados só no composition root
- [ ] Use cases recebem ports via constructor — testável com mocks
- [ ] Sem service locator / global singletons ocultos
- [ ] Lifespan/scopes correctos (session per request onde aplicável)

---

## 8. Naming & Style

- [ ] PEP 8 + Ruff clean
- [ ] MyPy strict — zero `# type: ignore` novos sem justificação
- [ ] Módulos/ficheiros: snake_case; classes: PascalCase
- [ ] Use cases: verbo + entidade (`CreateProject`, `GetProjectBrain`)
- [ ] Commands/queries separados de handlers
- [ ] Sem abreviações crípticas — ubiquitous language preferida

---

## 9. Testes

- [ ] Testes unitários para domain e application (sem DB/HTTP)
- [ ] Testes de integração para adapters SQL/eventos onde aplicável
- [ ] `@pytest.mark.postgres` para testes que exigem PostgreSQL
- [ ] Fixtures reutilizáveis — sem copy-paste de setup
- [ ] Testes nomeiam comportamento — não implementation detail
- [ ] Regressões cobertas para bugs corrigidos
- [ ] `make ci` / `pytest` passa localmente

---

## 10. Cobertura

- [ ] Paths críticos novos têm testes (domain rules, use cases, adapters)
- [ ] Happy path + pelo menos um error path por use case alterado
- [ ] Mapper coverage quando mapper alterado
- [ ] Sem código morto introduzido
- [ ] Coverage não regrediu materialmente em módulos tocados (advisory)

---

## 11. Performance

- [ ] Sem N+1 queries — eager loading ou batch onde necessário
- [ ] Sem loops O(n²) desnecessários em hot paths
- [ ] I/O async/blocking consciente — sem block event loop
- [ ] Payloads API paginados quando lista pode crescer
- [ ] Cache justificado e invalidation documentada (se aplicável)
- [ ] Sem premature optimization — mas sem regressão óbvia

---

## 12. Segurança

- [ ] Zero secrets/tokens/passwords no diff
- [ ] Input validation na borda (API) + invariantes no domain
- [ ] SQL parametrizado — zero string concatenation
- [ ] Fail-fast em config produção (variáveis obrigatórias)
- [ ] Dependências scanned — sem CVE crítico conhecido (pip-audit quando CI activo)
- [ ] AuthN/AuthZ no sítio correcto (quando aplicável)
- [ ] Dados sensíveis não em logs ou event payloads
- [ ] LLM prompts não expõem PII não necessária

---

## 13. Documentação

- [ ] `docs/` ou `adr/` atualizado se estrutura/eventos/API mudaram
- [ ] Metadata Tier-1 intacta (Version, Status, Related ADRs)
- [ ] `make docs-check` passa (ou justificação se warn-only)
- [ ] Docstrings em ports e use cases públicos
- [ ] README/DEVELOPMENT.md se comandos ou setup mudaram
- [ ] Anti-drift: PR com `src/` structural change inclui doc update

---

## 14. Complexidade

- [ ] Funções < ~40 linhas ou justificadas
- [ ] Cyclomatic complexity razoável — sem nested hell
- [ ] Abstrações ganham clareza — não indirection gratuita
- [ ] PR reviewable em < 400 linhas net (prefer split se maior)

---

## 15. Technical Debt

- [ ] TODO/FIXME com issue link (`#123` ou Linear/Jira)
- [ ] Sem `@ignore` linter/type permanentes sem plano
- [ ] Workarounds documentados com contexto e expiry
- [ ] Debt consciente — não "fix later" silencioso
- [ ] Refactors incluídos justificados no PR template

---

## 16. Observabilidade

### Logs

- [ ] Logs estruturados (nível, mensagem, contexto)
- [ ] Contexto: `request_id`, BC, aggregate_id onde aplicável
- [ ] Sem log de secrets ou payloads completos sensíveis
- [ ] Nível correcto — ERROR para falhas, DEBUG não em hot path prod

### Métricas

- [ ] Contadores/histogramas para operações críticas (quando infra disponível)
- [ ] Naming convention consistente (`pe_ai_studio_*`)

### Tracing

- [ ] Spans/propagação de trace ID quando middleware activo
- [ ] Correlação log ↔ trace

### Erros

- [ ] Domain exceptions semânticas — traduzidas na API layer
- [ ] Sem swallow silencioso
- [ ] Stack traces não expostos ao cliente em produção
- [ ] Error responses consistentes (status, code, message)

---

## 17. Imutabilidade

- [ ] VOs e events imutáveis após criação
- [ ] Agregados: mutação via métodos de domínio — não setters públicos indiscriminados
- [ ] Collections expostas como tuple/frozen views quando read-only
- [ ] Dataclasses domain: `frozen=True` por defeito

---

## 18. Eventos (EDA)

- [ ] Collect → persist (outbox) → dispatch (quando bus activo)
- [ ] Sem dispatch antes de commit transacional (ADR-0030)
- [ ] Event collector não descarta eventos silenciosamente
- [ ] Idempotência considerada para handlers (ProcessedEventStore quando aplicável)
- [ ] Sem InProcessEventBus prematuro fora de scope do sprint

---

## 19. Forbidden Packages (GOVERNANCE §11)

- [ ] Sem `shared/contracts/`
- [ ] Sem `shared/utils/`, `shared/common/`, `shared/helpers/`
- [ ] Sem root `helpers/`, `misc/`, `common/`

---

## 20. Import Linter & CI

- [ ] `make ci` verde
- [ ] Import-linter contracts pass
- [ ] Ruff lint + format check pass
- [ ] MyPy strict pass

---

## Veredito do Reviewer

| Campo                       | Valor                                           |
| --------------------------- | ----------------------------------------------- |
| **Resultado**               | [ ] Aprovar [ ] Solicitar mudanças [ ] Rejeitar |
| **Blockers (R-\__)**        |                                                 |
| **Observações não-blocker** |                                                 |
| **Architecture Reviewer**   | [ ] N/A [ ] @___ aprovado                       |
| **Security Reviewer**       | [ ] N/A [ ] @___ aprovado                       |
