# Dependency Architecture

## ENG-05 — Autoridade Máxima sobre Dependências

| Field                      | Value                                                                                                                                       |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**            | ENG05-PEAI-2026                                                                                                                             |
| **Version**                | 1.0                                                                                                                                         |
| **Status**                 | **Active — Maximum Dependency Authority**                                                                                                   |
| **Owner**                  | Platform Engineering · Chief Software Architect                                                                                             |
| **Co-owners**              | Chief AI Architect · CTO                                                                                                                    |
| **Issued under**           | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #102                                                                  |
| **Parent authority**       | [Package Architecture](PACKAGE_ARCHITECTURE.md) ENG03 · [Engineering Governance Architecture](ENGINEERING_GOVERNANCE_ARCHITECTURE.md) ENG01 |
| **Architecture alignment** | [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md) DEV01 §10 · [Dependency Matrix](../../releases/v1.0/DEPENDENCY_MATRIX.md)  |
| **Last Reviewed**          | 2026-07-23                                                                                                                                  |
| **Horizon**                | Permanent — new edges via ADR + import-linter contract                                                                                      |
| **Nature**                 | **Dependency layer** — graph, isolation, validation — no runtime execution                                                                  |

**Autoridade:** Este documento define **oficialmente** a Dependency Architecture do PE AI Studio.

Estabelece Dependency Graph, imports permitidos e proibidos, política anti-ciclos, isolamento de camadas, adapters, ports, interfaces, validação automatizada, regras de compatibilidade e análise de impacto.

**Nenhuma dependência poderá existir fora desta arquitetura.**

---

## Distinção inviolável

| Documento                                                        | Pergunta                             | Escopo                               |
| ---------------------------------------------------------------- | ------------------------------------ | ------------------------------------ |
| **Dependency Architecture (este doc)**                           | _Quais dependências são permitidas?_ | Graph · imports · validation — ENG05 |
| [Package Architecture](PACKAGE_ARCHITECTURE.md)                  | _Quais packages existem?_            | Registry · tiers — ENG03             |
| [Dependency Matrix](../../releases/v1.0/DEPENDENCY_MATRIX.md)    | _Como documentos se dependem?_       | Normative doc edges — DEV30          |
| [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md) | _Quais regras de código?_            | DEV01 §10 summary                    |

---

## Princípio Arquitetural Oficial

> _"A Dependency Architecture estabelece o grafo oficial de dependências do PE AI Studio, garantindo aciclicidade, isolamento de camadas, integração exclusiva via contratos públicos e validação contínua em CI."_

---

## Official Dependency Graph

O **Dependency Graph (DEP Graph)** — node type `DEP_*`:

```
Architecture Release 1.0 (AR01)
    ↓
Package Graph (ENG03)
    ↓
Dependency Architecture (ENG05)
    ↓
Allowed Imports · Forbidden Imports
    ↓
Ports · Interfaces · Adapters
    ↓
import-linter · Dependency Validation
    ↓
Impact Analysis · Compatibility Rules
```

---

## 1. Mission

Definir o **sistema oficial de dependências** — grafo acíclico, imports permitidos, isolamento de camadas Clean Architecture, integração via ports/interfaces, validação CI e análise de impacto para evolução segura.

---

## 2. Dependency Graph

### 2.1 Code dependency layers

```
apps (T5)
    ↓ SDK only
sdk/ (language bindings)
    ↓ public API
packages T3 (platform: rhino, grasshopper, …)
    ↓ interfaces / public API
packages T2 (orchestration modules)
    ↓ interfaces / public API
packages T1 (cognitive core)
    ↓ direct
packages T0 (kernel: shared, interfaces, events)
    ↔ horizontal: interfaces/ · events/ (T0 cross-cutting)
```

### 2.2 Document dependency graph

Normative document dependencies — **142 edges · 0 cycles**:

Source: [Dependency Matrix](../../releases/v1.0/DEPENDENCY_MATRIX.md) · DEV30R2.

| Layer          | Documents                   | Dependency rule                   |
| -------------- | --------------------------- | --------------------------------- |
| L0 Governance  | GOV · ED-001 · DEV30 · AR01 | Root — no upstream to DEV         |
| L1 Foundation  | DEV01 · CA-01               | Depends on L0 only                |
| L2 Cognitive   | CA-02→06                    | Sequential stack                  |
| L3 Platform    | DEV02–30                    | Explicit DEV edges                |
| L4 Engineering | ENG01–05                    | Extends AR01 — no contract change |

### 2.3 Runtime dependency graph (package-level)

| From                         | To                    | Edge type               |
| ---------------------------- | --------------------- | ----------------------- |
| `apps/rhino-plugin`          | `sdk/csharp`          | SDK binding             |
| `sdk/*`                      | `packages/*/api`      | Public API              |
| `packages/runtime`           | `packages/core-sdk`   | Public API              |
| `packages/core-sdk/planning` | `packages/interfaces` | Port                    |
| `packages/knowledge`         | `packages/memory`     | Interface (read)        |
| `infrastructure/` (same BC)  | `domain/ports/`       | Adapter implements port |

---

## 3. Allowed Imports

### 3.1 Matrix — allowed dependencies

| From                | To                     | Mechanism                       | Rule               |
| ------------------- | ---------------------- | ------------------------------- | ------------------ |
| **App**             | SDK                    | Direct import                   | DEV01R3 · DEV04R1  |
| **App**             | packages               | ❌ **Forbidden**                | DEV01R8            |
| **SDK**             | Package public API     | `from pe_ai.<pkg>.api import …` | ENG03R3            |
| **T2 module**       | T1 public API          | Service facade                  | ENG05R3            |
| **T1 package**      | T0 kernel              | Direct                          | ENG05R5            |
| **T3 platform**     | T1–T2 via SDK          | No direct domain                | ENG05R8            |
| **application/**    | domain/ · interfaces/  | Same package                    | Clean Architecture |
| **infrastructure/** | domain/ports/          | Implements port                 | ADR-0001           |
| **infrastructure/** | vendor SDKs            | Adapter only                    | ENG05R7            |
| **tests/**          | any (test scope)       | Test imports                    | `@test` scope      |
| **Cross-package**   | `packages/interfaces/` | Port · DTO                      | ENG05R4            |

### 3.2 Allowed import examples

```python
# ✅ Application use case — port from interfaces
from pe_ai_studio.interfaces.context import ContextPort

# ✅ Public API consumption
from pe_ai_studio.context.api import ContextService

# ✅ Infrastructure implements domain port (same BC)
from atlas.project_brain.domain.ports.repository import ProjectBrainRepositoryPort

# ✅ Test imports
from atlas.project_brain.domain.entities.project_brain import ProjectBrain
```

### 3.3 Horizontal allowed paths

| Package                | Role                        | Import rule             |
| ---------------------- | --------------------------- | ----------------------- |
| `packages/interfaces/` | Cross-package ports + DTOs  | Importable by T1–T3     |
| `packages/events/`     | Event envelope schema       | Importable by all tiers |
| `packages/shared/`     | Kernel types · errors · IDs | Importable by all tiers |

---

## 4. Forbidden Imports

### 4.1 Matrix — forbidden dependencies

| From              | To                            | Reason                         | ADR / Rule          |
| ----------------- | ----------------------------- | ------------------------------ | ------------------- |
| `domain/`         | `infrastructure/`             | Dependency inversion violation | ADR-0001 · ENG05R6  |
| `domain/`         | `ai_gateway/`                 | Gateway is infrastructure      | ADR-0014            |
| `domain/`         | `RhinoCommon` / `rhino3dm`    | Execution isolation            | ADR-0012            |
| Any package       | `utils/` generic              | Forbidden catch-all            | DEV01R11 · ADR-0024 |
| Plugin app        | Any package except SDK        | Thin host rule                 | DEV01R3 · DEV04R1   |
| T0 kernel         | T1+                           | Upward dependency              | ENG05R5             |
| Package A         | Package B domain internals    | Cross-BC leak                  | DEV01R8 · ENG05R3   |
| Any               | `shared/contracts/` top-level | Eliminated layer               | ADR-0026            |
| Cognitive package | Platform SDK direct           | Must via Runtime               | DEV03R11            |
| **Any cycle**     | A → B → A                     | Acyclic graph                  | ENG05R1 · DEV01R1   |

### 4.2 Forbidden import examples

```python
# ❌ Cross-package domain entity
from pe_ai_studio.knowledge.domain.entities.claim import Claim

# ❌ Infrastructure in domain
from pe_ai_studio.knowledge.infrastructure.postgres import PostgresKGRepository

# ❌ App bypassing SDK
from pe_ai_studio.core_sdk.planning import PlanningService

# ❌ Upward tier dependency
from pe_ai_studio.core_sdk import CoreSDK  # inside packages/shared/
```

### 4.3 Sprint 2 enforced contracts (current)

From `pyproject.toml` import-linter:

| Contract                            | Source                                                 | Forbidden     |
| ----------------------------------- | ------------------------------------------------------ | ------------- |
| BCs must not import ai_gateway      | shared · atlas · design_critic · orion · nexus · lumen | ai_gateway    |
| Atlas must not import design_critic | atlas                                                  | design_critic |

Validated via `scripts/run_import_linter.py` · `make import-lint`.

---

## 5. Circular Dependency Policy

### 5.1 Policy statement

**Zero tolerance** for circular dependencies — code, packages, and normative documents.

| Scope              | Detection                                 | Action        |
| ------------------ | ----------------------------------------- | ------------- |
| **Python imports** | import-linter · `import-linter contracts` | Block merge   |
| **Package graph**  | Turbo · ENG03 tier validation             | Block merge   |
| **Normative docs** | Dependency Matrix audit                   | Block release |
| **Runtime DI**     | Constructor cycle detection (target)      | Block startup |

### 5.2 Resolution protocol

| Step | Action                                            |
| ---- | ------------------------------------------------- |
| 1    | Detect cycle in CI                                |
| 2    | Identify minimal cycle path                       |
| 3    | Extract shared contract to `packages/interfaces/` |
| 4    | ADR if architectural boundary change              |
| 5    | Update import-linter contract                     |
| 6    | Update ENG05 registry                             |

### 5.3 Rules

| Rule                  | Description                                                 |
| --------------------- | ----------------------------------------------------------- |
| **ENG05R1**           | Nenhuma dependência circular é permitida em qualquer scope. |
| **ENG05R2**           | Ciclos detectados bloqueiam merge — sem excepção.           |
| **Shared extraction** | Prefer interfaces/ over mutual imports                      |

---

## 6. Layer Isolation

### 6.1 Clean Architecture layers (per package)

```
┌─────────────────────────────────────┐
│  api/ · presentation/               │  ← external surface
├─────────────────────────────────────┤
│  application/                       │  ← use cases
├─────────────────────────────────────┤
│  domain/                            │  ← entities · ports · events
├─────────────────────────────────────┤
│  infrastructure/                    │  ← adapters · DB · HTTP · LLM
└─────────────────────────────────────┘
         ↑ depends inward only ↑
```

### 6.2 Layer dependency rules

| Layer               | May import                        | Must not import                              |
| ------------------- | --------------------------------- | -------------------------------------------- |
| **domain/**         | domain/ (same BC) · shared kernel | infrastructure/ · application/ · vendor SDKs |
| **application/**    | domain/ · interfaces/ ports       | infrastructure/ concrete                     |
| **infrastructure/** | domain/ports/ · vendor SDKs       | application/ use cases                       |
| **api/**            | application/ · DTOs               | domain/ internals (prefer facades)           |

### 6.3 Cross-package layer isolation

| Rule                 | Description                                          |
| -------------------- | ---------------------------------------------------- |
| **ENG05R6**          | domain/ nunca importa infrastructure/ — ADR-0001     |
| **BC boundary**      | No cross-BC domain imports — DEV01R8                 |
| **Public surface**   | Cross-package via api/ or interfaces/ only — ENG05R3 |
| **Plugin isolation** | Apps consume SDK — never packages directly — DEV01R3 |

---

## 7. Ports

### 7.1 Port definition

**Ports** are abstract interfaces defined in `domain/ports/` (BC-internal) or `packages/interfaces/` (cross-package).

| Port type           | Location                        | Visibility    | Example                      |
| ------------------- | ------------------------------- | ------------- | ---------------------------- |
| **Repository port** | `domain/ports/`                 | BC-internal   | `ProjectBrainRepositoryPort` |
| **Service port**    | `packages/interfaces/`          | Cross-package | `ContextPort`                |
| **Event port**      | `packages/events/`              | Cross-package | `DomainEventEnvelope`        |
| **Platform port**   | `packages/interfaces/platform/` | T3 adapters   | `RhinoDocumentPort`          |

### 7.2 Port rules

| Rule                          | Description                                      |
| ----------------------------- | ------------------------------------------------ |
| **Define in domain**          | BC-internal ports live in domain/ports/          |
| **Publish via interfaces/**   | Cross-BC ports published to packages/interfaces/ |
| **No implementation in port** | Ports are ABC · Protocol only                    |
| **Version with SemVer**       | Breaking port change = major — ENG05R9           |
| **One port per concern**      | No god-interfaces — ADR-0026                     |

---

## 8. Adapters

### 8.1 Adapter definition

**Adapters** implement ports in `infrastructure/` — the only layer that touches vendor SDKs, databases, and external APIs.

| Adapter type           | Location                         | Implements      | Example                          |
| ---------------------- | -------------------------------- | --------------- | -------------------------------- |
| **Repository adapter** | `infrastructure/persistence/`    | Repository port | `PostgresProjectBrainRepository` |
| **Platform adapter**   | `infrastructure/adapters/rhino/` | Platform port   | `RhinoDocumentAdapter`           |
| **LLM adapter**        | `infrastructure/adapters/llm/`   | Inference port  | `OpenAIAdapter`                  |
| **Event adapter**      | `infrastructure/messaging/`      | Event port      | `OutboxPublisher`                |

### 8.2 Adapter rules

| Rule                  | Description                                        |
| --------------------- | -------------------------------------------------- |
| **ENG05R7**           | Vendor SDKs exist only in infrastructure/ adapters |
| **Isolation**         | Adapters never imported by domain/ or application/ |
| **Replaceability**    | Swap adapter without domain change — ADR-0001      |
| **Testability**       | InMemory adapters for unit tests — mandatory       |
| **No business logic** | Adapters translate — do not decide                 |

---

## 9. Interfaces

### 9.1 Interface packages

| Package                | Content                    | Rule                                    |
| ---------------------- | -------------------------- | --------------------------------------- |
| `packages/interfaces/` | Cross-package ports + DTOs | Versioned SemVer — ADR-0026 alternative |
| BC `domain/ports/`     | BC-internal ports          | Not exported to SDK                     |
| `packages/events/`     | Event envelope schema      | Immutable additive changes only         |
| Public `api/` modules  | Facade services            | Documented in Public Contract Registry  |

### 9.2 Interface vs implementation

```
Consumer (application/)
    → imports Port from packages/interfaces/
    → receives Implementation via DI (infrastructure/)
    → never imports infrastructure/ directly
```

### 9.3 Interface rules

| Rule                     | Description                                                   |
| ------------------------ | ------------------------------------------------------------- |
| **ENG05R4**              | Cross-package integration via interfaces/ or public api/ only |
| **No shared/contracts/** | Top-level contracts layer forbidden — ADR-0026                |
| **DTO immutability**     | DTOs in interfaces/ are frozen dataclasses / pydantic         |
| **Documentation**        | Every public interface in Public Contract Registry            |

---

## 10. Dependency Validation

### 10.1 Validation pipeline

```
PR opened
    ↓
[1] import-linter (pyproject.toml contracts)
    ↓
[2] Tier validation (ENG03 package tiers)
    ↓
[3] Architecture tests (tests/governance/ — target)
    ↓
[4] Dependency diff report (new imports flagged)
    ↓
[5] Merge gate — ENG05R10
```

### 10.2 Validation tools

| Tool                     | Command                                             | Scope                             |
| ------------------------ | --------------------------------------------------- | --------------------------------- |
| **import-linter**        | `make import-lint` · `scripts/run_import_linter.py` | Python import contracts           |
| **MyPy**                 | `make typecheck`                                    | Type-level dependency consistency |
| **Turbo graph**          | `turbo run build --graph`                           | Package build order               |
| **Baseline conformance** | `scripts/run_baseline_conformance.py`               | Doc registry                      |
| **Dependency Matrix**    | Manual + CI check (target)                          | Normative doc edges               |

### 10.3 New dependency protocol

| Step | Requirement                                |
| ---- | ------------------------------------------ |
| 1    | Justify in PR description                  |
| 2    | ADR if architectural impact — ENG05R11     |
| 3    | Add import-linter contract if new boundary |
| 4    | Update ENG05 if new package edge           |
| 5    | Update Dependency Matrix if doc edge       |
| 6    | Review by Dependency Manager               |

### 10.4 Target: configs/import-linter/

```
configs/import-linter/
├── contracts/
│   ├── t0-kernel.yaml
│   ├── t1-cognitive.yaml
│   ├── t2-orchestration.yaml
│   ├── t3-platform.yaml
│   └── clean-architecture.yaml
└── README.md
```

---

## 11. Compatibility Rules

### 11.1 Dependency compatibility matrix

| Change type                 | Compatibility      | Process               |
| --------------------------- | ------------------ | --------------------- |
| **New T0 kernel type**      | Compatible (minor) | PR + import-linter    |
| **New port in interfaces/** | Compatible (minor) | PR + registry update  |
| **New adapter**             | Compatible (minor) | PR + tests            |
| **Port signature change**   | Breaking (major)   | ADR + SemVer major    |
| **New forbidden edge**      | Policy change      | ADR + ENG05 amendment |
| **New package dependency**  | Review required    | ENG05R11              |
| **Remove port/adapter**     | Breaking           | ADR + migration guide |
| **New platform package**    | Future             | DEV30R12 declaration  |

### 11.2 SemVer dependency rules

| Artifact            | Dependency versioning                         |
| ------------------- | --------------------------------------------- |
| **Python packages** | Pin major in prod · lockfile committed        |
| **interfaces/**     | Independent SemVer — breaking = major         |
| **SDK**             | Tracks platform major · independent minor     |
| **Vendor SDKs**     | Pinned in adapter pyproject · ADR for upgrade |

### 11.3 Compatibility with Architecture Release

| Rule                  | Description                                             |
| --------------------- | ------------------------------------------------------- |
| **ENG05R12**          | Dependency Architecture compatible with AR01 · ENG01–04 |
| **No contract break** | Frozen public APIs preserved — DEV30R4                  |
| **Future platforms**  | New edges via Compatibility Declaration — DEV30R12      |

---

## 12. Impact Analysis

### 12.1 Impact analysis triggers

| Trigger                        | Analysis scope                       |
| ------------------------------ | ------------------------------------ |
| **New import-linter contract** | All affected modules                 |
| **Port/API change**            | All consumers via Dependency Graph   |
| **Package tier change**        | Downstream build order · ENG04       |
| **Adapter replacement**        | BC test suite · integration tests    |
| **ADR dependency change**      | Full Dependency Matrix re-validation |
| **Release**                    | Full graph audit                     |

### 12.2 Impact report template

```yaml
impact_analysis:
    change_id: 'ENG05-2026-001'
    type: 'new_forbidden_edge | port_change | new_package_dep'
    source: 'packages/knowledge'
    target: 'packages/memory'
    affected_packages: ['core-sdk', 'runtime']
    affected_tests: ['tests/knowledge/', 'tests/integration/']
    breaking: false
    adr_required: false
    import_linter_update: true
    reviewer: 'Dependency Manager'
```

### 12.3 Impact severity levels

| Level             | Criteria                       | Approval                             |
| ----------------- | ------------------------------ | ------------------------------------ |
| **L0 — Info**     | Test-only · dev-deps           | Tech lead                            |
| **L1 — Low**      | New adapter · same tier        | PR reviewer                          |
| **L2 — Medium**   | Cross-tier edge · new port     | Senior engineer + Dependency Manager |
| **L3 — High**     | Breaking port · tier violation | ADR + Chief Architect                |
| **L4 — Critical** | Cycle introduction attempt     | Blocked — redesign required          |

---

## 13. Rules

| Rule         | Statement                                                                              |
| ------------ | -------------------------------------------------------------------------------------- |
| **ENG05R1**  | Nenhuma dependência circular é permitida — código · packages · documentos.             |
| **ENG05R2**  | Dependências circulares detectadas bloqueiam merge automaticamente.                    |
| **ENG05R3**  | Integração cross-package ocorre exclusivamente via APIs públicas ou interfaces/.       |
| **ENG05R4**  | Cross-package ports publicados em packages/interfaces/ — nunca domain/ direct.         |
| **ENG05R5**  | Dependências downward-only — T5→T0 — nunca upward.                                     |
| **ENG05R6**  | domain/ nunca importa infrastructure/ — Clean Architecture — ADR-0001.                 |
| **ENG05R7**  | Vendor SDKs existem exclusivamente em infrastructure/ adapters.                        |
| **ENG05R8**  | Apps e plugins consomem SDK — nunca packages directamente — DEV01R3.                   |
| **ENG05R9**  | Alteração breaking em port ou public API exige ADR + SemVer major.                     |
| **ENG05R10** | Toda dependência deve passar import-linter em CI — blocking gate.                      |
| **ENG05R11** | Nova dependência cross-package exige review do Dependency Manager.                     |
| **ENG05R12** | Dependency Architecture permanece compatível com AR01 · ENG01 · ENG13 · ENG03 · ENG04. |

**Status:** Frozen — changes require EDR + ENG05 amendment.

---

## 14. Compatibility Declaration

| Scope        | Reference                | Relationship                                         |
| ------------ | ------------------------ | ---------------------------------------------------- |
| **AR01**     | Architecture Release 1.0 | Preserves frozen public contracts                    |
| **ENG01–04** | Engineering stack        | Implements ENG01R3 · ENG03 tiers · ENG04 build order |
| **DEV01**    | Monorepo Architecture    | DEV01 §10 — complementary                            |
| **DEV30**    | Dependency Matrix        | Doc-level graph — 0 cycles                           |
| **ADR-0001** | Clean Architecture       | Layer isolation authority                            |
| **ADR-0026** | No shared/contracts      | interfaces/ replaces contracts layer                 |

---

## 15. Integration

| Document                                                                        | Integration                             |
| ------------------------------------------------------------------------------- | --------------------------------------- |
| [Package Architecture](PACKAGE_ARCHITECTURE.md)                                 | Package tiers · ENG03 dependency matrix |
| [Build & Workspace Architecture](BUILD_WORKSPACE_ARCHITECTURE.md)               | Build order follows DEP graph           |
| [Repository Architecture](REPOSITORY_ARCHITECTURE.md)                           | import-linter scripts path              |
| [Dependency Matrix](../../releases/v1.0/DEPENDENCY_MATRIX.md)                   | Normative document dependencies         |
| [Public Contract Registry](../../releases/v1.0/PUBLIC_CONTRACT_REGISTRY.md)     | Public API contracts                    |
| [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md)                | DEV01 §10                               |
| [Quality Assurance Architecture](QUALITY_ASSURANCE_ARCHITECTURE.md)             | QA gates · reports — ENG06              |
| [Testing Architecture](TESTING_ARCHITECTURE.md)                                 | Test types · matrix — ENG07             |
| [Release Engineering Architecture](RELEASE_ENGINEERING_ARCHITECTURE.md)         | Release lifecycle — ENG08               |
| [Security Architecture](SECURITY_ARCHITECTURE.md)                               | Supply chain · SBOM · signing — ENG09   |
| [Observability Architecture](OBSERVABILITY_ARCHITECTURE.md)                     | Runtime observability — ENG10           |
| [Performance Engineering Architecture](PERFORMANCE_ENGINEERING_ARCHITECTURE.md) | ATAM · budgets — ENG11                  |
| [Developer Experience Architecture](DEVELOPER_EXPERIENCE_ARCHITECTURE.md)       | Toolchain · lint integration — ENG12    |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)             | #102                                    |

### Ownership matrix

| Topic                        | Owner                                       |
| ---------------------------- | ------------------------------------------- |
| **Dependency Architecture**  | **ENG05 (this doc)**                        |
| **import-linter contracts**  | Platform Engineering                        |
| **Dependency Matrix (docs)** | Chief Architect                             |
| **Impact analysis**          | Dependency Manager                          |
| **Port/interface registry**  | packages/interfaces/ — Platform Engineering |

---

## 16. Epilogue

Dependências são **contratos invisíveis** — quando violados, a arquitectura colapsa silenciosamente.

Com ENG05, o PE AI Studio possui grafo oficial acíclico, imports permitidos e proibidos explícitos, isolamento de camadas enforced, ports/adapters/interfaces formalizados, validação CI blocking e análise de impacto para evolução segura.

> _"A Dependency Architecture estabelece o grafo oficial de dependências do PE AI Studio, garantindo aciclicidade, isolamento de camadas, integração exclusiva via contratos públicos e validação contínua em CI."_

---

## Document History

| Version | Date       | Author               | Changes                                           |
| ------- | ---------- | -------------------- | ------------------------------------------------- |
| 1.0     | 2026-07-23 | Platform Engineering | Initial Dependency Architecture — ENG05-PEAI-2026 |

**Retention:** Permanent — dependency governance record.  
**Distribution:** All engineering; Platform Engineering; audit on request.
