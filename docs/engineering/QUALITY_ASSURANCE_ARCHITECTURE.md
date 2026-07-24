# Quality Assurance Architecture

## ENG-06 — Autoridade Máxima sobre Qualidade

| Field                      | Value                                                                                                                                             |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**            | ENG06-PEAI-2026                                                                                                                                   |
| **Version**                | 1.0                                                                                                                                               |
| **Status**                 | **Active — Maximum Quality Assurance Authority**                                                                                                  |
| **Owner**                  | QA Lead · Platform Engineering                                                                                                                    |
| **Co-owners**              | Chief Software Architect · CTO                                                                                                                    |
| **Issued under**           | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #103                                                                        |
| **Parent authority**       | [Engineering Governance Architecture](ENGINEERING_GOVERNANCE_ARCHITECTURE.md) ENG01 · [Dependency Architecture](DEPENDENCY_ARCHITECTURE.md) ENG05 |
| **Architecture alignment** | [Testing Strategy](../testing/TESTING_STRATEGY.md) · [Quality Gates Registry](../governance/QUALITY_GATES_REGISTRY.md)                            |
| **Last Reviewed**          | 2026-07-23                                                                                                                                        |
| **Horizon**                | Permanent — thresholds evolve via EDR + sprint gates                                                                                              |
| **Nature**                 | **Quality layer** — gates, validation, reports — no product logic                                                                                 |

**Autoridade:** Este documento define **oficialmente** a Quality Assurance Architecture do PE AI Studio.

Estabelece Quality Gates, coverage, lint, type checking, validações arquitecturais, de dependências, contratos e documentação, análise estática e Quality Reports.

**Nenhum merge ou release poderá contornar esta arquitetura.**

---

## Distinção inviolável

| Documento                                                                                                                           | Pergunta                                        | Escopo                                 |
| ----------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- | -------------------------------------- |
| **Quality Assurance (este doc)**                                                                                                    | _Como a qualidade é garantida e medida?_        | Gates · validation · reports — ENG06   |
| [Engineering Governance Architecture](ENGINEERING_GOVERNANCE_ARCHITECTURE.md)                                                       | _Quais políticas de qualidade?_                 | ENG01 §13 summary                      |
| [Testing Architecture](TESTING_ARCHITECTURE.md)                                                                                     | _Como a arquitectura de testes é organizada?_   | Test types · matrix — ENG07            |
| [Release Engineering Architecture](RELEASE_ENGINEERING_ARCHITECTURE.md)                                                             | _Como releases são entregues?_                  | Lifecycle · pipelines — ENG08          |
| [Security Architecture](SECURITY_ARCHITECTURE.md)                                                                                   | _Como segurança é arquitectada?_                | Supply chain · gates — ENG09           |
| [Observability Architecture](OBSERVABILITY_ARCHITECTURE.md)                                                                         | _Como observability integra nos gates?_         | QG-17–20 — ENG10                       |
| [Performance Engineering Architecture](PERFORMANCE_ENGINEERING_ARCHITECTURE.md)                                                     | _Como performance é budgetada?_                 | QG-09–11 — ENG11                       |
| [Developer Experience Architecture](DEVELOPER_EXPERIENCE_ARCHITECTURE.md)                                                           | _Como a DX é arquitectada?_                     | Onboarding · validate — ENG12          |
| [Memory Engine Implementation Architecture](../implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                         | _Como materializar memória?_                    | QG-10 · consistency — IMP03            |
| [Knowledge Engine Implementation Architecture](../implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                   | _Como materializar conhecimento?_               | Graph · inference — IMP04              |
| [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                         | _Como materializar interpretação de intenções?_ | Parse · classify · resolve — IMP05     |
| [Workflow Engine Implementation Architecture](../implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                     | _Como materializar composição de workflows?_    | Builder · templates · validate — IMP06 |
| [Planning Engine Implementation Architecture](../implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                     | _Como materializar geração de planos?_          | Plan · dependencies · optimize — IMP07 |
| [Task Execution Engine Implementation Architecture](../implementation/TASK_EXECUTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)         | _Como materializar execução de tarefas?_        | Schedule · queue · recovery — IMP08    |
| [Agent Coordination Engine Implementation Architecture](../implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | _Como materializar coordenação de agentes?_     | Assign · sync · health — IMP09         |
| [Tool Invocation Engine Implementation Architecture](../implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)       | _Como materializar invocação de ferramentas?_   | Registry · invoke · normalize — IMP10  |
| [Session Engine Implementation Architecture](../implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                       | _Como materializar gestão de sessões?_          | Lifecycle · context · recovery — IMP11 |
| [Conversation Engine Implementation Architecture](../implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)             | _Como materializar gestão de conversações?_     | Messages · turns · history — IMP12     |
| [Human Interaction Engine Implementation Architecture](../implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)   | _Como materializar interação humano–sistema?_   | Channels · input · output — IMP13      |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                                                                  | _Como executar testes?_                         | Fixtures · DoD · sprint phases         |
| [Quality Gates Registry](../governance/QUALITY_GATES_REGISTRY.md)                                                                   | _Quais gates existem (QG-01–25)?_               | Full gate catalog                      |

---

## Princípio Arquitetural Oficial

> _"A Quality Assurance Architecture estabelece o sistema oficial de garantia de qualidade do PE AI Studio, assegurando que cada artefacto passa por gates bloqueantes, validações automatizadas e relatórios auditáveis antes de merge e release."_

---

## Official Quality Graph

O **Quality Graph (QAL Graph)** — node type `QAL_*`:

```
Engineering Governance (ENG01)
    ↓
Quality Assurance Architecture (ENG06)
    ↓
Quality Gates (PR · CI · Release)
    ↓
Validation Layer (Lint · Types · Arch · Deps · Contracts · Docs)
    ↓
Testing Layer (Unit · Integration · Contract)
    ↓
Static Analysis · Security Scan
    ↓
Quality Report
```

---

## 1. Mission

Definir o **sistema oficial de garantia de qualidade** — gates bloqueantes, thresholds mensuráveis, validações automatizadas em CI e relatórios auditáveis alinhados com [Architecture Release 1.0](../../releases/v1.0/ARCHITECTURE_RELEASE.md).

---

## 2. Quality Gates

### 2.1 Gate tiers

| Tier              | When               | Blocking              | Examples                                |
| ----------------- | ------------------ | --------------------- | --------------------------------------- |
| **PR Gate**       | Every pull request | ✅ Mandatory          | lint · typecheck · unit · import-linter |
| **CI Gate**       | Main push · PR     | ✅ Mandatory          | full `make ci` · integration            |
| **Sprint Gate**   | Sprint close       | ✅ Mandatory          | coverage threshold · docs-check         |
| **Release Gate**  | SemVer tag         | ✅ Mandatory          | full suite · conformance · manifest     |
| **Nightly Gate**  | Scheduled          | ⚠ Advisory → Blocking | mutation · perf · security deep scan    |
| **Advisory Gate** | PR optional        | ❌ Non-blocking       | coverage report · complexity            |

### 2.2 Official PR gate pipeline

```
PR opened
    ↓
[1] Lint (QG-21 · QG-22)           — blocking
    ↓
[2] Type Checking                  — blocking
    ↓
[3] Unit Tests + Coverage          — blocking (threshold advisory → blocking)
    ↓
[4] Integration Tests              — blocking
    ↓
[5] Architecture Validation        — blocking (import-linter)
    ↓
[6] Dependency Validation          — blocking (ENG05)
    ↓
[7] Contract Validation            — blocking (public API diff)
    ↓
[8] Documentation Validation       — warn → blocking per sprint
    ↓
[9] Static Analysis                — blocking (security baseline)
    ↓
[10] Code Review (ENG01R7)         — blocking
    ↓
Merge approved
```

### 2.3 Mapping to Quality Gates Registry

| ENG06 validation           | QG Registry   | Tier      |
| -------------------------- | ------------- | --------- |
| Architecture Validation    | QG-01 · QG-04 | Structure |
| Lint                       | QG-21         | CI        |
| Formatting                 | QG-22         | CI        |
| Coverage                   | QG-07         | Test      |
| Security / Static Analysis | QG-12 · QG-13 | Security  |
| Documentation Validation   | QG-25         | Docs      |
| Mutation (nightly)         | QG-08         | Test      |
| Performance (nightly)      | QG-09         | NFR       |

Full catalog: [Quality Gates Registry](../governance/QUALITY_GATES_REGISTRY.md).

### 2.4 Release gate (additional)

| Check                              | Authority                                                       |
| ---------------------------------- | --------------------------------------------------------------- |
| Full test suite green              | [Testing Strategy](../testing/TESTING_STRATEGY.md)              |
| Conformance Report pass            | [Conformance Report](../../releases/v1.0/CONFORMANCE_REPORT.md) |
| Release Manifest + checksums       | ENG04 · ENG08 · ENG01R8                                         |
| No P0/P1 open defects              | Engineering Manual                                              |
| Architecture Release compatibility | ENG06R12                                                        |

---

## 3. Coverage

### 3.1 Coverage policy

| Scope                       | Threshold (target)               | Threshold (Sprint 2 actual) | Tool                 |
| --------------------------- | -------------------------------- | --------------------------- | -------------------- |
| **Repository overall**      | ≥ 70% (Sprint gate) → ≥ 80% (GA) | Advisory (`fail_under = 0`) | pytest-cov           |
| **Per package**             | ≥ 80%                            | Planned                     | coverage.py          |
| **Domain layer**            | ≥ 90%                            | Target                      | branch coverage      |
| **Application layer**       | ≥ 85%                            | Target                      | branch coverage      |
| **Infrastructure adapters** | ≥ 70%                            | Target                      | integration-assisted |
| **New code in PR**          | ≥ 80% diff coverage              | Target                      | CI diff gate         |

### 3.2 Coverage rules

| Rule                       | Description                                         |
| -------------------------- | --------------------------------------------------- |
| **No untested public API** | Every public method has ≥1 test — ENG01R6           |
| **Domain first**           | Highest coverage priority on domain/                |
| **Advisory → blocking**    | QG-07 escalates S3→S14 per MEP                      |
| **Report required**        | Coverage uploaded to CI artifact · codecov (target) |

### 3.3 Coverage commands

| Command                                      | Output                          |
| -------------------------------------------- | ------------------------------- |
| `pytest --cov=src --cov-report=term-missing` | Terminal report                 |
| `pytest --cov=src --cov-report=html`         | `htmlcov/`                      |
| `make test`                                  | CI baseline (coverage optional) |

---

## 4. Lint

### 4.1 Lint stack

| Stack          | Tool                      | Config                         | Gate           |
| -------------- | ------------------------- | ------------------------------ | -------------- |
| **Python**     | Ruff (lint + format)      | `pyproject.toml` `[tool.ruff]` | QG-21 · QG-22  |
| **TypeScript** | ESLint                    | `eslint.config.js` (target)    | QG-21          |
| **C#**         | dotnet format · analyzers | `.editorconfig` (target)       | QG-21          |
| **Markdown**   | markdownlint (target)     | docs/ CI                       | QG-25 advisory |

### 4.2 Lint policy

| Policy       | Value                                         |
| ------------ | --------------------------------------------- |
| **Errors**   | Zero tolerance — blocking                     |
| **Warnings** | Zero on new code · legacy tracked             |
| **Auto-fix** | `ruff format` · `ruff check --fix` pre-commit |
| **Scope**    | `src/` · `tests/` · `packages/` (target)      |

### 4.3 Commands

```bash
make lint      # ruff check src tests
make format    # ruff format src tests
```

---

## 5. Type Checking

### 5.1 Type checking stack

| Stack          | Tool                     | Strictness           | Scope                          |
| -------------- | ------------------------ | -------------------- | ------------------------------ |
| **Python**     | MyPy                     | Strict on public API | `src/` · `packages/`           |
| **TypeScript** | tsc · `strict: true`     | Full strict          | `packages/` · `sdk/` · `apps/` |
| **C#**         | Nullable reference types | Enabled              | plugins · SDK                  |

### 5.2 Type checking policy

| Policy         | Value                                    |
| -------------- | ---------------------------------------- |
| **Public API** | Zero type errors — blocking              |
| **Internal**   | Zero errors (target) · warn transitional |
| **Stubs**      | Required for vendor SDKs in adapters     |
| **PR gate**    | `make typecheck` must pass               |

### 5.3 Configuration

```toml
# pyproject.toml (excerpt)
[tool.mypy]
python_version = "3.11"
strict = true
packages = ["atlas", "shared"]
```

---

## 6. Architecture Validation

### 6.1 Purpose

Enforce Clean Architecture boundaries, package tiers, and import contracts.

### 6.2 Validation tools

| Tool                     | Command                                         | Validates                         |
| ------------------------ | ----------------------------------------------- | --------------------------------- |
| **import-linter**        | `make import-lint`                              | Forbidden imports · BC boundaries |
| **Architecture tests**   | `tests/governance/` (target)                    | Layer rules · tier order          |
| **Baseline conformance** | `scripts/run_baseline_conformance.py`           | Doc registry · AR01               |
| **Repository validator** | `scripts/run_repository_validator.py` (planned) | ENG13 structure                   |

### 6.3 Architecture validation checks

| Check                        | Source             | Blocking |
| ---------------------------- | ------------------ | -------- |
| No domain → infrastructure   | ENG05R6 · ADR-0001 | ✅       |
| No upward tier deps          | ENG05R5            | ✅       |
| No app → package direct      | DEV01R3 · ENG05R8  | ✅       |
| import-linter contracts pass | `pyproject.toml`   | ✅       |
| Clean Architecture layers    | QG-04              | ✅       |

### 6.4 Current contracts (Sprint 2)

| Contract                            | Validation    |
| ----------------------------------- | ------------- |
| BCs must not import ai_gateway      | import-linter |
| Atlas must not import design_critic | import-linter |

---

## 7. Dependency Validation

### 7.1 Purpose

Validate dependency graph acyclicity and allowed edges per [Dependency Architecture](DEPENDENCY_ARCHITECTURE.md).

### 7.2 Validation tools

| Tool                        | Command                   | Scope               |
| --------------------------- | ------------------------- | ------------------- |
| **import-linter**           | `make import-lint`        | Python import graph |
| **Dependency diff**         | CI PR comment (target)    | New imports flagged |
| **Turbo graph**             | `turbo run build --graph` | Package build order |
| **Dependency Matrix audit** | Sprint gate manual        | Normative doc edges |

### 7.3 Dependency validation checks

| Check                          | Rule     | Blocking |
| ------------------------------ | -------- | -------- |
| Zero circular imports          | ENG05R1  | ✅       |
| No forbidden edges             | ENG05 §4 | ✅       |
| New cross-package dep reviewed | ENG05R11 | ✅       |
| Lockfile committed             | ENG04R7  | ✅       |

---

## 8. Contract Validation

### 8.1 Purpose

Protect frozen public APIs defined in [Public Contract Registry](../../releases/v1.0/PUBLIC_CONTRACT_REGISTRY.md) — DEV30R4 · ENG01R2.

### 8.2 Validation mechanisms

| Mechanism               | Scope                     | When        |
| ----------------------- | ------------------------- | ----------- |
| **Port contract tests** | `tests/*/contract/`       | PR          |
| **API snapshot tests**  | OpenAPI schema diff       | PR          |
| **Public surface diff** | `api/` module exports     | PR          |
| **SemVer check**        | Breaking change detection | Release     |
| **ADR requirement**     | Breaking without ADR      | Block merge |

### 8.3 Contract validation checks

| Check                        | Source            | Blocking    |
| ---------------------------- | ----------------- | ----------- |
| Public API unchanged or ADR  | ENG01 §13 · PCR   | ✅          |
| No internal API cross-import | ENG03R3 · ENG05R3 | ✅          |
| OpenAPI schema compatible    | API tests         | ✅ (target) |
| SDK major tracks platform    | ENG04 · DEV01     | Release     |

### 8.4 Contract test example

```python
# tests/unit/atlas/project_brain/infrastructure/test_repository_port_contract.py
# Validates adapter satisfies ProjectBrainRepositoryPort
```

---

## 9. Documentation Validation

### 9.1 Purpose

Ensure tier-1 documentation metadata, links, and manifest completeness.

### 9.2 Validation tools

| Tool                     | Command                               | Scope                 |
| ------------------------ | ------------------------------------- | --------------------- |
| **Documentation Gate**   | `make docs-check`                     | Tier-1 manifest paths |
| **Baseline conformance** | `scripts/run_baseline_conformance.py` | 36 normative docs     |
| **Stale pattern scan**   | `check_documentation.py`              | Drift detection       |
| **Link validator**       | CI (target)                           | Broken internal links |

### 9.3 Documentation validation checks

| Check                       | Source                      | Blocking           |
| --------------------------- | --------------------------- | ------------------ |
| Tier-1 metadata complete    | DOCUMENTATION_MANIFEST.yaml | Warn → Sprint gate |
| Document ID present         | DEV30 §11                   | Sprint gate        |
| Implementation version sync | Manifest gate               | Sprint gate        |
| ADR index matches files     | adr/README.md               | Sprint gate        |
| ENG docs in manifest        | ENG01–11                    | Sprint gate        |

### 9.4 Manifest tier-1 includes

All CA · DEV · ENG · AR01 release artifacts — see [DOCUMENTATION_MANIFEST.yaml](../DOCUMENTATION_MANIFEST.yaml).

---

## 10. Static Analysis

### 10.1 Static analysis stack

| Category              | Tool                             | Tier         | When        |
| --------------------- | -------------------------------- | ------------ | ----------- |
| **Python lint**       | Ruff                             | PR           | Every PR    |
| **Python types**      | MyPy                             | PR           | Every PR    |
| **Security (Python)** | Bandit (target)                  | PR + nightly | S3+         |
| **Dependency audit**  | pip-audit / Dependabot           | PR           | S3+         |
| **Secrets scan**      | gitleaks / pre-commit            | PR           | S3+         |
| **C# analyzers**      | Roslyn analyzers (target)        | PR           | Plugin PRs  |
| **TS strict**         | ESLint security plugins (target) | PR           | TS packages |
| **Complexity**        | Ruff McCabe · QG-06              | Advisory     | PR          |

### 10.2 Static analysis policy

| Policy                 | Value                                 |
| ---------------------- | ------------------------------------- |
| **Zero high/critical** | Blocking on merge                     |
| **Medium**             | Tracked · fix within sprint           |
| **New issues**         | Zero tolerance on touched files       |
| **Suppressions**       | Require inline justification + ticket |

### 10.3 Nightly extended analysis

| Analysis               | QG    | Target sprint |
| ---------------------- | ----- | ------------- |
| Mutation testing       | QG-08 | S14           |
| OWASP ZAP / DAST       | QG-13 | S5+           |
| Prompt injection suite | QG-14 | S7+           |
| Performance regression | QG-09 | S11           |

---

## 11. Quality Reports

### 11.1 Report types

| Report                    | Producer                | Consumer        | Frequency           |
| ------------------------- | ----------------------- | --------------- | ------------------- |
| **PR Quality Report**     | CI                      | Reviewers       | Every PR            |
| **Sprint Quality Report** | QA Lead                 | Sprint review   | Sprint close        |
| **Build Report**          | CI/Release              | DevOps          | Every build — ENG04 |
| **Coverage Report**       | pytest-cov              | QA · leads      | Every CI            |
| **Architecture Audit**    | Conformance scripts     | Chief Architect | Release             |
| **Quality Dashboard**     | CI aggregation (target) | Leadership      | Continuous          |

### 11.2 PR Quality Report schema

```json
{
    "schema": "pe-ai-quality-report/v1",
    "pr": 142,
    "sha": "abc123",
    "timestamp": "2026-07-23T22:00:00Z",
    "gates": {
        "lint": { "status": "pass", "errors": 0 },
        "typecheck": { "status": "pass", "errors": 0 },
        "unit_tests": { "status": "pass", "passed": 172, "failed": 0, "skipped": 1 },
        "integration_tests": { "status": "pass", "passed": 12, "failed": 0 },
        "import_linter": { "status": "pass", "broken_contracts": 0 },
        "coverage": { "status": "advisory", "percent": 78.5, "threshold": 70 },
        "docs_check": { "status": "pass", "warnings": 0 },
        "contract_validation": { "status": "pass" },
        "static_analysis": { "status": "pass", "high": 0, "medium": 0 }
    },
    "overall": "pass"
}
```

### 11.3 Sprint Quality Report contents

- Gate pass/fail summary (QG-01–25 applicable)
- Coverage trend · delta vs last sprint
- New technical debt items (QG-24)
- Flaky test register
- Documentation drift warnings
- Architecture conformance status
- Release readiness recommendation

### 11.4 Quality Report rules

| Rule                             | Description                   |
| -------------------------------- | ----------------------------- |
| **Every CI run produces report** | Stored as artifact — ENG06R10 |
| **Sprint close requires report** | QA Lead sign-off — ENG06R11   |
| **Release attaches report**      | Permanent archive — ENG01R11  |

---

## 12. Quality Modes

| Mode             | Command                                     | Gates active            |
| ---------------- | ------------------------------------------- | ----------------------- |
| **Local dev**    | `make lint` · `make test`                   | Lint · unit (advisory)  |
| **Pre-commit**   | pre-commit hooks                            | Format · lint subset    |
| **PR / CI**      | `make ci` + docs-check                      | Full PR gate §2.2       |
| **Sprint close** | `make ci` + docs-check + coverage threshold | Sprint gate             |
| **Release**      | Full pipeline §2.4                          | All gates + conformance |

### Sprint 2 baseline (`make ci`)

```
ruff check → mypy → pytest → import-linter
```

173 tests (172 pass · 1 skip) — current CI baseline.

---

## 13. Rules

| Rule         | Statement                                                                |
| ------------ | ------------------------------------------------------------------------ |
| **ENG06R1**  | Todo PR deve passar o PR Quality Gate antes de merge.                    |
| **ENG06R2**  | Lint deve reportar zero erros — blocking.                                |
| **ENG06R3**  | Type checking deve passar sem erros na API pública — blocking.           |
| **ENG06R4**  | Testes unitários e de integração devem passar — blocking.                |
| **ENG06R5**  | Architecture Validation (import-linter) deve passar — blocking.          |
| **ENG06R6**  | Dependency Validation deve conformar ENG05 — blocking.                   |
| **ENG06R7**  | Contract Validation deve preservar APIs públicas ou ADR — blocking.      |
| **ENG06R8**  | Documentation Validation executada em todo sprint gate.                  |
| **ENG06R9**  | Coverage thresholds escalam conforme MEP — nunca regredem sem EDR.       |
| **ENG06R10** | Todo CI run produz Quality Report arquivado.                             |
| **ENG06R11** | Sprint close exige Sprint Quality Report assinado por QA Lead.           |
| **ENG06R12** | Quality Assurance Architecture permanece compatível com AR01 · ENG01–05. |

**Status:** Frozen — threshold changes require EDR + ENG06 amendment.

---

## 14. Compatibility Declaration

| Scope           | Reference                  | Relationship                           |
| --------------- | -------------------------- | -------------------------------------- |
| **AR01**        | Architecture Release 1.0   | Quality preserves frozen contracts     |
| **ENG01**       | Engineering Governance     | Implements ENG01 §13 Quality Policy    |
| **ENG04**       | Build & Workspace          | CI pipeline integration                |
| **ENG05**       | Dependency Architecture    | Dependency validation source           |
| **ENG07**       | Testing Architecture       | Test results feed quality gates        |
| **ENG08**       | Release Engineering        | Release gate · manifest                |
| **ENG09**       | Security Architecture      | Log/trace redaction                    |
| **ENG10**       | Observability Architecture | SLI measurement                        |
| **ENG11**       | Performance Engineering    | QG-09–11 budget authority              |
| **ENG12**       | Developer Experience       | validate · onboarding · CLI            |
| **IMP03**       | Memory Engine              | QG-10 memory · consistency             |
| **IMP04**       | Knowledge Engine           | Graph · inference · contract           |
| **IMP05**       | Intent Engine              | Classification · resolution · contract |
| **IMP06**       | Workflow Engine            | Composition · validation · contract    |
| **IMP07**       | Planning Engine            | Planning · optimization · contract     |
| **IMP08**       | Task Execution Engine      | Execution · recovery · contract        |
| **IMP09**       | Agent Coordination Engine  | Coordination · load · contract         |
| **IMP10**       | Tool Invocation Engine     | Security · invoke · contract           |
| **IMP11**       | Session Engine             | Recovery · lifecycle · contract        |
| **IMP12**       | Conversation Engine        | Flow · history · contract              |
| **IMP13**       | Human Interaction Engine   | Interaction · accessibility · contract |
| **DEV30**       | Conformance Report         | Release quality baseline               |
| **QG Registry** | QG-01–25                   | Detailed gate definitions              |

---

## 15. Integration

| Document                                                                      | Integration                      |
| ----------------------------------------------------------------------------- | -------------------------------- |
| [Engineering Governance Architecture](ENGINEERING_GOVERNANCE_ARCHITECTURE.md) | Quality policy — ENG01 §13       |
| [Dependency Architecture](DEPENDENCY_ARCHITECTURE.md)                         | Dependency validation — ENG05    |
| [Build & Workspace Architecture](BUILD_WORKSPACE_ARCHITECTURE.md)             | CI build modes — ENG04           |
| [Testing Architecture](TESTING_ARCHITECTURE.md)                               | Release-tier tests — ENG07       |
| [Release Engineering Architecture](RELEASE_ENGINEERING_ARCHITECTURE.md)       | Release gate integration — ENG08 |
| [Security Architecture](SECURITY_ARCHITECTURE.md)                             | Security gate authority — ENG09  |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                            | Execution playbook               |
| [Quality Gates Registry](../governance/QUALITY_GATES_REGISTRY.md)             | QG-01–25                         |
| [Code Review Process](../governance/CODE_REVIEW_PROCESS.md)                   | Review gate                      |
| [Conformance Report](../../releases/v1.0/CONFORMANCE_REPORT.md)               | Release audit                    |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)           | #103                             |

### Ownership matrix

| Topic                              | Owner                         |
| ---------------------------------- | ----------------------------- |
| **Quality Assurance Architecture** | **ENG06 (this doc)**          |
| **PR gate pipeline**               | Platform Engineering · DevOps |
| **Coverage thresholds**            | QA Lead                       |
| **Quality Gates Registry**         | Chief Architect               |
| **Sprint Quality Report**          | QA Lead                       |

---

## 16. Epilogue

Qualidade não é fase — é **propriedade contínua** do pipeline.

Com ENG06, o PE AI Studio possui gates bloqueantes explícitos, oito dimensões de validação automatizada, relatórios auditáveis e escalada progressiva de thresholds alinhada ao Master Engineering Program.

> _"A Quality Assurance Architecture estabelece o sistema oficial de garantia de qualidade do PE AI Studio, assegurando que cada artefacto passa por gates bloqueantes, validações automatizadas e relatórios auditáveis antes de merge e release."_

---

## Document History

| Version | Date       | Author                         | Changes                                                  |
| ------- | ---------- | ------------------------------ | -------------------------------------------------------- |
| 1.0     | 2026-07-23 | QA Lead · Platform Engineering | Initial Quality Assurance Architecture — ENG06-PEAI-2026 |

**Retention:** Permanent — quality governance record.  
**Distribution:** All engineering; QA · DevOps; audit on request.
