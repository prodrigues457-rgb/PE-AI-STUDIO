# EDR-0008: PyJWT para Validação JWT na Presentation Layer

## Metadata

| Field                | Value                                                           |
| -------------------- | --------------------------------------------------------------- |
| **EDR ID**           | EDR-0008                                                        |
| **Título**           | PyJWT para Validação JWT na Presentation Layer                  |
| **Status**           | Approved                                                        |
| **Tipo**             | Segurança                                                       |
| **Data**             | 2026-07-23                                                      |
| **Sprint**           | Sprint 5 (v1.3.0 Identity)                                      |
| **Owner**            | Security Champion                                               |
| **Autores**          | Backend Engineer                                                |
| **Revisores**        | Tech Lead · Security Champion · Chief Architect                 |
| **ADR relacionados** | ADR-0031 (JWT Strategy) · ADR-0032 (Authorization) — planned S5 |

---

## Contexto

Sprint 5 implements JWT authentication per planned ADR-0031. Security score baseline **27** — no HTTP auth. Presentation layer needs JWT validation library, algorithm choice, claims mapping to `ActorId`, and FastAPI `Depends()` integration without leaking auth into domain.

---

## Problema

- Library choice affects CVE surface, algorithm support, and FastAPI patterns
- python-jose unmaintained vs PyJWT active
- Where to validate — middleware vs Depends
- Dev token generation for local/staging without production keys in repo

---

## Alternativas avaliadas

| #   | Alternativa                 | Prós                         | Contras                           | Descartada?   |
| --- | --------------------------- | ---------------------------- | --------------------------------- | ------------- |
| A   | **PyJWT[crypto] >=2.8**     | Active; RFC7519; HS256/RS256 | Manual FastAPI wiring             | **Escolhida** |
| B   | python-jose                 | FastAPI docs legacy          | Maintenance concerns; CVE history | Sim           |
| C   | authlib                     | Full OAuth                   | Overkill Sprint 5 scope           | Sim           |
| D   | API Gateway auth (external) | Offload                      | Not v1.3 scope; infra early       | Sim           |
| E   | Custom HMAC parse           | Zero deps                    | Security risk; don't roll crypto  | Sim           |

---

## Critérios de decisão

| Critério              | Peso  | Descrição                        |
| --------------------- | ----- | -------------------------------- |
| Security maintenance  | Alta  | Active releases, CVE response    |
| ADR-0031 alignment    | Alta  | JWT Bearer standard              |
| FastAPI integration   | Alta  | Depends inject Actor             |
| Algorithm RS256 ready | Média | Prod OIDC future                 |
| Testability           | Alta  | Generate test tokens in fixtures |

---

## Decisão

1. Library: **`PyJWT[crypto]>=2.8.0`**.
2. Sprint 5 algorithm: **HS256** with `JWT_SECRET_KEY` env (≥32 bytes) — RS256 EDR supersede when OIDC.
3. Module: `presentation/auth/jwt_validator.py` — **not in domain**.
4. FastAPI: **`HTTPBearer`** security scheme + `get_current_actor()` Depends.
5. Required claims: `sub` → ActorId, `exp`, `iat`; optional `name` for display.
6. Validation: reject expired, invalid signature, missing sub — **401** uniform RFC7807 body.
7. **AuthorshipGuard unchanged** — JWT `sub` must be human actor UUID; reject AI service accounts at mapper.
8. Dev tooling: `scripts/generate_dev_token.py` — never commit secrets.
9. Tests: fixture tokens via PyJWT encode in test utils — 401 missing, expired, 200 valid.

---

## Justificativa

PyJWT is industry standard with active maintenance. HS256 sufficient internal pilot v1.3; RS256 path documented for v2.0 OIDC. Presentation-only placement respects Clean Architecture and ADR-0032 authorization placement.

---

## Trade-offs

| Ganho                      | Custo                                    |
| -------------------------- | ---------------------------------------- |
| Security score ↑ target 60 | Shared secret HS256 rotation manual      |
| Fast test token generation | RS256 deferred — migration needed        |
| Clear 401 semantics        | Every router must Depends() — lint check |

---

## Riscos

| Risco                      | Probabilidade | Impacto | Mitigação                                  |
| -------------------------- | ------------- | ------- | ------------------------------------------ |
| Weak JWT_SECRET            | Média         | Crítico | Fail-fast if <32 bytes prod                |
| Token in logs              | Média         | Alto    | Redact Authorization header logging        |
| Forgotten route protection | Média         | Alto    | OpenAPI audit; integration test all routes |
| Algorithm confusion attack | Baixa         | Alto    | Explicit algorithms=[HS256] decode         |

---

## Impactos

| Área               | Impacto                                                      |
| ------------------ | ------------------------------------------------------------ |
| **Código**         | `presentation/auth/`, all `/api/v1/project-brains/*` routers |
| **CI/CD**          | Auth test suite blocking S6                                  |
| **Operações**      | Secret rotation runbook                                      |
| **Security score** | 27 → target ≥60                                              |

---

## Arquivos afetados

```
src/atlas/project_brain/api/auth/jwt_validator.py
src/atlas/project_brain/api/auth/dependencies.py
src/atlas/project_brain/api/routers/*.py
scripts/generate_dev_token.py
tests/integration/api/test_auth_jwt.py
DEVELOPMENT.md
.env.example  # JWT_SECRET_KEY
```

---

## Dependências

| Dependência             | Tipo     | Estado          |
| ----------------------- | -------- | --------------- |
| ADR-0031 Accepted       | Blocking | Planned S5 T5.1 |
| ADR-0032 Accepted       | Blocking | Planned S5 T5.2 |
| OpenAPI security scheme | Soft     | S5 T5.6         |

---

## Plano de implementação

| Step | Acção                               | Owner     | Sprint       |
| ---- | ----------------------------------- | --------- | ------------ |
| 1    | Accept ADR-0031/0032                | Architect | S5 T5.1–T5.2 |
| 2    | jwt_validator + Depends             | Backend   | S5 T5.3–T5.4 |
| 3    | Protect all PB routes               | Backend   | S5 T5.5      |
| 4    | OpenAPI Bearer scheme               | Backend   | S5 T5.6      |
| 5    | Auth tests + AuthorshipGuard verify | QA        | S5 T5.7–T5.8 |
| 6    | DEVELOPMENT.md auth section         | Backend   | S5 T5.9      |

---

## Plano de rollback

| Cenário           | Acção                                             | Tempo estimado |
| ----------------- | ------------------------------------------------- | -------------- |
| Auth breaks pilot | Feature flag `PE_AUTH_ENABLED=false` staging only | 10 min         |
| Library CVE       | Pin upgrade PyJWT patch; emergency release        | 4h             |
| Full revert       | Remove Depends — **NOT allowed prod post v1.3**   | N/A prod       |

---

## Métricas

| Métrica                | Baseline | Target pós-implementação |
| ---------------------- | -------- | ------------------------ |
| Protected endpoints    | 0%       | 100%                     |
| Security score         | 27       | ≥60                      |
| Auth integration tests | 0        | ≥6 cases                 |

---

## KPIs impactados

| KPI ID | Impacto esperado        |
| ------ | ----------------------- |
| KPI-05 | ↑ 27 → ≥60 Security     |
| KPI-03 | Neutral                 |
| KPI-07 | ↑ pilot authorized v1.3 |

---

## Links

| Tipo             | URL / Path                                                          |
| ---------------- | ------------------------------------------------------------------- |
| **ADR**          | ADR-0031 · ADR-0032 (planned)                                       |
| **Issue**        | Sprint 5 T5.3                                                       |
| **Pull Request** | TBD — S5                                                            |
| **Auditoria**    | [SECURITY_AUDIT_REPORT.md](../docs/audits/SECURITY_AUDIT_REPORT.md) |

---

## Histórico

| Data       | Autor                         | Alteração                  |
| ---------- | ----------------------------- | -------------------------- |
| 2026-07-23 | Backend Engineer              | Created — Status: Proposed |
| 2026-07-23 | Security Champion + Tech Lead | Approved                   |

---

## Validação de encerramento

- [ ] Implementação merged em `develop`
- [ ] Testes aplicáveis verdes
- [ ] Documentação actualizada
- [ ] Métricas baseline capturadas
- [ ] Status → **Implemented**
- [ ] Index actualizado
