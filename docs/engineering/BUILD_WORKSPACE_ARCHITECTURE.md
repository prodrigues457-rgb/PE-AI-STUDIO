# Build & Workspace Architecture

## ENG-04 — Autoridade Máxima sobre Build e Workspace

| Field                      | Value                                                                                                                                       |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**            | ENG04-PEAI-2026                                                                                                                             |
| **Version**                | 1.0                                                                                                                                         |
| **Status**                 | **Active — Maximum Build & Workspace Authority**                                                                                            |
| **Owner**                  | Platform Engineering · Chief Software Architect                                                                                             |
| **Co-owners**              | CTO · DevOps Lead                                                                                                                           |
| **Issued under**           | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #101                                                                  |
| **Parent authority**       | [Package Architecture](PACKAGE_ARCHITECTURE.md) ENG03 · [Engineering Governance Architecture](ENGINEERING_GOVERNANCE_ARCHITECTURE.md) ENG01 |
| **Architecture alignment** | [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md) DEV01 §13 · [Repository Architecture](REPOSITORY_ARCHITECTURE.md) ENG13    |
| **Last Reviewed**          | 2026-07-23                                                                                                                                  |
| **Horizon**                | Permanent — tooling evolves via EDR                                                                                                         |
| **Nature**                 | **Build layer** — workspace, orchestration, cache, artifacts — no product logic                                                             |

**Autoridade:** Este documento define **oficialmente** a Build & Workspace Architecture do PE AI Studio.

Estabelece workspace, **pnpm**, **Turbo**, **TypeScript References**, builds incrementais, cache, modos Developer · CI · Release, artefactos e outputs oficiais.

**Nenhum build pipeline poderá operar fora desta arquitetura.**

---

## Distinção inviolável

| Documento                                                        | Pergunta                        | Escopo                                   |
| ---------------------------------------------------------------- | ------------------------------- | ---------------------------------------- |
| **Build & Workspace (este doc)**                                 | _Como o monorepo é construído?_ | pnpm · Turbo · cache · artifacts — ENG04 |
| [Package Architecture](PACKAGE_ARCHITECTURE.md)                  | _Quais packages existem?_       | Registry · lifecycle — ENG03             |
| [Repository Architecture](REPOSITORY_ARCHITECTURE.md)            | _Onde vivem os artefactos?_     | Paths · namespaces — ENG13               |
| [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md) | _Quais são os stages de build?_ | Pipeline stages — DEV01 §13              |

---

## Princípio Arquitetural Oficial

> _"A Build & Workspace Architecture estabelece o sistema oficial de construção do monorepo PE AI Studio, garantindo builds incrementais, cache reproduzível, workspaces unificados e artefactos auditáveis para desenvolvimento, CI e release."_

---

## Official Build Graph

O **Build Graph (BLD Graph)** — node type `BLD_*`:

```
Workspace (pnpm + Python)
    ↓
Turbo Orchestrator
    ↓
Package Graph (ENG03)
    ↓
Incremental Build + Cache
    ↓
Developer Build · CI Build · Release Build
    ↓
Artifacts · Outputs · Build Report
```

---

## 1. Mission

Definir o **sistema oficial de workspace e build** — unificando JavaScript/TypeScript (pnpm · Turbo) e Python/C# (Makefile · dotnet) sob orchestration consistente, cache incremental e artefactos reproduzíveis.

---

## 2. Scope

| Domain                | Tooling                                        | Authority |
| --------------------- | ---------------------------------------------- | --------- |
| **Workspace**         | pnpm workspaces · Python root `pyproject.toml` | ENG04 §3  |
| **Orchestration**     | Turborepo                                      | ENG04 §4  |
| **TypeScript**        | Project References · `tsconfig` base           | ENG04 §5  |
| **Incremental Build** | Turbo task graph · dependency order            | ENG04 §6  |
| **Build Cache**       | Turbo remote/local cache                       | ENG04 §7  |
| **Developer Build**   | `make` · `pnpm` · hot reload                   | ENG04 §8  |
| **CI Build**          | GitHub Actions · `make ci` · `turbo run ci`    | ENG04 §9  |
| **Release Build**     | Tagged pipeline · checksum manifest            | ENG04 §10 |
| **Artifacts**         | wheels · bundles · plugins · SDK               | ENG04 §11 |
| **Outputs**           | `dist/` · `.turbo/` · `build/`                 | ENG04 §12 |

---

## 3. Workspace Architecture

### 3.1 Unified monorepo workspace

O PE AI Studio opera como **polyglot monorepo** com workspace unificado:

| Stack                     | Workspace manager  | Root config                |
| ------------------------- | ------------------ | -------------------------- |
| **JavaScript/TypeScript** | **pnpm**           | `pnpm-workspace.yaml`      |
| **Python**                | pip / uv workspace | `pyproject.toml` (root)    |
| **C#**                    | dotnet solution    | `PeAiStudio.sln` (planned) |

### 3.2 pnpm workspace (official)

```yaml
# pnpm-workspace.yaml (target)
packages:
    - 'apps/*'
    - 'packages/*'
    - 'sdk/typescript/*'
    - 'tools/*'
    - 'examples/*'
```

| Rule                   | Description                        |
| ---------------------- | ---------------------------------- |
| **Single lockfile**    | `pnpm-lock.yaml` at root — ENG04R3 |
| **Hoisting**           | Strict — no phantom dependencies   |
| **Workspace protocol** | `"@pe-ai/core-sdk": "workspace:*"` |
| **Node version**       | `.nvmrc` / `.node-version` pinned  |

### 3.3 Python workspace (transitional + target)

| Phase                  | Config                                     | Command                                       |
| ---------------------- | ------------------------------------------ | --------------------------------------------- |
| **Sprint 2 (current)** | Root `pyproject.toml` · `src/` layout      | `pip install -e .` · `make ci`                |
| **Target**             | uv workspace · `packages/*/pyproject.toml` | `uv sync` · `turbo run build --filter=python` |

### 3.4 Developer workspace files

| Path                      | Purpose                                       |
| ------------------------- | --------------------------------------------- |
| `.vscode/`                | Shared IDE settings · extensions — ENG13 §5.1 |
| `.vscode/settings.json`   | Formatters · typecheck · test discovery       |
| `.vscode/extensions.json` | Recommended extensions                        |
| `Makefile`                | Canonical developer entry — transitional      |
| `turbo.json`              | Turbo pipeline definition                     |

---

## 4. Turbo Architecture

### 4.1 Role

**Turborepo** é o **orchestrador oficial** de tasks cross-package — lint, typecheck, test, build — com paralelismo, cache e dependency graph.

### 4.2 Official turbo.json

```json
{
    "$schema": "https://turbo.build/schema.json",
    "globalDependencies": ["**/.env.*local"],
    "pipeline": {
        "lint": { "dependsOn": [], "outputs": [] },
        "typecheck": { "dependsOn": ["^typecheck"], "outputs": [] },
        "test": { "dependsOn": ["^build"], "outputs": ["coverage/**"] },
        "build": {
            "dependsOn": ["^build"],
            "outputs": ["dist/**", "build/**", ".next/**", "!.next/cache/**"]
        },
        "ci": {
            "dependsOn": ["lint", "typecheck", "test", "build"],
            "cache": false
        },
        "release": {
            "dependsOn": ["ci"],
            "cache": false
        }
    }
}
```

### 4.3 Turbo task rules

| Rule                    | Description                                      |
| ----------------------- | ------------------------------------------------ |
| **`^build` dependency** | Packages build before dependents — ENG04R5       |
| **Explicit outputs**    | Every cached task declares `outputs` — ENG04R6   |
| **`ci` no cache**       | CI aggregate task never cached — reproducibility |
| **`release` no cache**  | Release pipeline always fresh build              |
| **Filter support**      | `turbo run build --filter=@pe-ai/core-sdk`       |

### 4.4 Turbo + Makefile bridge (transitional)

| Command      | Delegates to                                  |
| ------------ | --------------------------------------------- |
| `make ci`    | Python gate (current) + future `turbo run ci` |
| `make build` | `turbo run build` (target)                    |
| `make lint`  | `turbo run lint` + `ruff check` (Python)      |

---

## 5. TypeScript References

### 5.1 Project References architecture

TypeScript packages usam **Project References** para builds incrementais type-safe:

```
tsconfig.base.json (root)
    ↓
packages/core-sdk/tsconfig.json  → references: []
sdk/typescript/client/tsconfig.json  → references: ["../../packages/core-sdk"]
apps/future-web/tsconfig.json  → references: ["../../sdk/typescript/client"]
```

### 5.2 Official tsconfig hierarchy

| File                             | Role                                          |
| -------------------------------- | --------------------------------------------- |
| `tsconfig.base.json`             | Shared compiler options — strict mode         |
| `tsconfig.json` (root)           | Solution-style root — references all packages |
| `packages/*/tsconfig.json`       | Per-package config · composite: true          |
| `sdk/typescript/*/tsconfig.json` | SDK bindings                                  |

### 5.3 TypeScript build rules

| Rule                      | Description                                       |
| ------------------------- | ------------------------------------------------- |
| **`composite: true`**     | Required on referenced projects — ENG04R4         |
| **`declaration: true`**   | `.d.ts` for downstream consumers                  |
| **`incremental: true`**   | Per-package `.tsbuildinfo`                        |
| **No cross-root imports** | Via package name only — ENG03R3                   |
| **Build order**           | Turbo `dependsOn: ["^build"]` enforces refs order |

### 5.4 TypeScript outputs

| Output           | Path                | Consumer             |
| ---------------- | ------------------- | -------------------- |
| **Compiled JS**  | `dist/`             | Runtime · bundlers   |
| **Declarations** | `dist/*.d.ts`       | TypeScript consumers |
| **Build info**   | `dist/.tsbuildinfo` | Incremental rebuild  |

---

## 6. Incremental Build

### 6.1 Incremental strategy

| Layer          | Mechanism                           | Scope              |
| -------------- | ----------------------------------- | ------------------ |
| **TypeScript** | Project References + `.tsbuildinfo` | Per TS package     |
| **Python**     | Package-level rebuild · mypy cache  | Per Python package |
| **Turbo**      | Task graph · input hashing          | Cross-package      |
| **C#**         | dotnet incremental build            | Per plugin project |

### 6.2 Build order (official)

```
T0 kernel packages (shared, interfaces, events)
    ↓
T1 cognitive packages (core-sdk, runtime, memory, …)
    ↓
T2 orchestration sub-packages
    ↓
T3 platform packages (rhino, grasshopper, …)
    ↓
SDK bindings (typescript, csharp, python)
    ↓
Apps (rhino-plugin, cli, future-web, …)
```

Aligned with [Package Architecture](PACKAGE_ARCHITECTURE.md) tiers · DEV01 §5.4.

### 6.3 Incremental rules

| Rule                   | Description                                           |
| ---------------------- | ----------------------------------------------------- |
| **Upstream first**     | Dependencies always build before dependents — ENG04R5 |
| **Skip unchanged**     | Turbo hashes inputs — skip if cache hit               |
| **No partial release** | Release build always full graph — ENG04R8             |
| **Local parity**       | Developer incremental ≡ CI incremental logic          |

---

## 7. Build Cache

### 7.1 Cache layers

| Layer            | Technology                                  | Scope            | Invalidation             |
| ---------------- | ------------------------------------------- | ---------------- | ------------------------ |
| **Turbo local**  | `.turbo/`                                   | Task outputs     | Input hash change        |
| **Turbo remote** | Vercel Remote Cache / self-hosted (planned) | CI + team shared | Input hash · lockfile    |
| **TypeScript**   | `.tsbuildinfo`                              | TS incremental   | Source · tsconfig change |
| **Python**       | `.mypy_cache/` · `.ruff_cache/`             | Lint · typecheck | Source change            |
| **pytest**       | `.pytest_cache/`                            | Test collection  | Test file change         |

### 7.2 Cache policy

| Mode                | Local cache                    | Remote cache        |
| ------------------- | ------------------------------ | ------------------- |
| **Developer Build** | ✅ Enabled                     | Optional            |
| **CI Build**        | ✅ Enabled                     | ✅ Enabled (target) |
| **Release Build**   | ❌ Disabled for `release` task | ❌ Fresh build      |

### 7.3 Cache rules

| Rule                    | Description                                                     |
| ----------------------- | --------------------------------------------------------------- |
| **ENG04R6**             | Todo task cacheable deve declarar `outputs` explícitos no Turbo |
| **ENG04R7**             | Lockfile change invalidates dependency-sensitive cache          |
| **ENG04R8**             | Release build não usa cache de artefactos finais                |
| **No secrets in cache** | Env files excluded from hash — `globalDependencies`             |

---

## 8. Developer Build

### 8.1 Purpose

Fast feedback loop for local development — incremental, cached, single-command entry.

### 8.2 Official developer commands

| Command                          | Action                    | Output              |
| -------------------------------- | ------------------------- | ------------------- |
| `make install-dev`               | Install Python dev deps   | editable install    |
| `pnpm install`                   | Install JS workspace deps | `node_modules/`     |
| `make ci`                        | Full PR gate locally      | pass/fail           |
| `make lint` / `turbo run lint`   | Lint all changed packages | console             |
| `make test` / `turbo run test`   | Run tests                 | coverage advisory   |
| `make build` / `turbo run build` | Build changed packages    | `dist/` per package |
| `make docs-check`                | Documentation gate        | console             |
| `make clean`                     | Purge caches              | —                   |

### 8.3 Developer build characteristics

| Attribute       | Value                                    |
| --------------- | ---------------------------------------- |
| **Incremental** | ✅ — only changed packages rebuild       |
| **Cache**       | ✅ — local Turbo + TS buildinfo          |
| **Parallelism** | ✅ — Turbo max workers                   |
| **Watch mode**  | Per-package `dev` script (planned)       |
| **Time target** | < 60s incremental · < 5min cold (target) |

### 8.4 Transitional state (Sprint 2)

Current developer build is **Python-only** via Makefile:

```
make ci = ruff + mypy + pytest + import-linter
```

Turbo + pnpm workspace activates on monorepo migration (packages/ on disk).

---

## 9. CI Build

### 9.1 Purpose

Reproducible, blocking validation on every PR and main push — ENG01R10 · ENG04R9.

### 9.2 CI pipeline (official)

```
[1] Checkout + cache restore (Turbo remote)
[2] pnpm install --frozen-lockfile
[3] Python/uv sync (target)
[4] turbo run ci --filter=[origin/main...]
[5] make docs-check
[6] Architecture validators (import-linter · baseline)
[7] Upload artifacts (coverage · build report)
[8] Cache publish
```

### 9.3 CI vs Developer

| Aspect        | Developer Build           | CI Build              |
| ------------- | ------------------------- | --------------------- |
| **Scope**     | Changed packages (filter) | All affected packages |
| **Cache**     | Local primary             | Remote + local        |
| **Blocking**  | Advisory                  | Mandatory merge gate  |
| **Docs gate** | Optional locally          | Required              |
| **Secrets**   | Local `.env`              | CI vault injection    |

### 9.4 CI artifacts (uploaded)

| Artifact            | Path                  | Retention |
| ------------------- | --------------------- | --------- |
| **Coverage report** | `coverage/` · codecov | 30 days   |
| **Build report**    | `build-report.json`   | 90 days   |
| **Test results**    | `pytest-results.xml`  | 30 days   |
| **Turbo log**       | CI stdout             | 7 days    |

---

## 10. Release Build

### 10.1 Purpose

Reproducible, auditable build for SemVer tags — ENG01R8 · ENG04R8.

### 10.2 Release pipeline (official)

```
[1] Tag trigger (v*.*.*)
[2] Full workspace install — frozen lockfiles
[3] turbo run release (cache: false)
[4] Python wheel build — all packages
[5] C# plugin build — rhino-plugin · grasshopper-platform
[6] TypeScript SDK bundle
[7] Generate Release Manifest + checksums
[8] Sign artifacts (target)
[9] Publish to registry / GitHub Release
[10] Build Report archived permanently
```

### 10.3 Release build characteristics

| Attribute        | Value                                    |
| ---------------- | ---------------------------------------- |
| **Incremental**  | ❌ — full graph rebuild                  |
| **Cache**        | ❌ — no artifact cache                   |
| **Reproducible** | ✅ — pinned lockfiles · SHA recorded     |
| **Manifest**     | ✅ — Release Manifest required — ENG01R8 |
| **Checksums**    | SHA-256 per artifact — ENG04R10          |

---

## 11. Artifacts

### 11.1 Official artifact registry

| Artifact                    | Producer                  | Path                       | Format      | Consumer      |
| --------------------------- | ------------------------- | -------------------------- | ----------- | ------------- |
| **Python wheel**            | Python packages           | `dist/*.whl`               | wheel       | pip · uv      |
| **Python sdist**            | Python packages           | `dist/*.tar.gz`            | sdist       | pip           |
| **TypeScript bundle**       | TS packages               | `dist/`                    | ESM/CJS     | apps · SDK    |
| **TypeScript declarations** | TS packages               | `dist/*.d.ts`              | .d.ts       | TS consumers  |
| **C# plugin binary**        | apps/rhino-plugin         | `build/*.rhp`              | .rhp        | Rhino         |
| **C# GH component**         | apps/grasshopper-platform | `build/*.gha`              | .gha        | Grasshopper   |
| **CLI executable**          | apps/cli                  | `dist/pe-ai`               | binary      | ops           |
| **SDK Python**              | sdk/python                | `dist/pe_ai_studio-*`      | wheel       | external      |
| **SDK C#**                  | sdk/csharp                | `build/PeAiStudio.Sdk.dll` | NuGet       | plugins       |
| **SDK TypeScript**          | sdk/typescript            | `dist/`                    | npm package | future-web    |
| **Build Report**            | CI/Release                | `build-report.json`        | JSON        | audit         |
| **Release Manifest**        | Release                   | `release-manifest.json`    | JSON        | release train |

### 11.2 Artifact rules

| Rule                       | Description                                      |
| -------------------------- | ------------------------------------------------ |
| **No committed artifacts** | `dist/` · `build/` gitignored — ENG04R11         |
| **Checksum required**      | Release artifacts SHA-256 in manifest — ENG04R10 |
| **Version embedded**       | Every artifact carries SemVer metadata           |
| **Traceability**           | Build Report links artifact → package → DEV doc  |

---

## 12. Outputs

### 12.1 Output directories (official)

| Directory            | Contents                                      | Gitignored |
| -------------------- | --------------------------------------------- | ---------- |
| **`dist/`**          | Compiled package outputs (TS · Python wheels) | ✅         |
| **`build/`**         | C# · native build intermediates               | ✅         |
| **`.turbo/`**        | Turbo cache                                   | ✅         |
| **`coverage/`**      | Test coverage reports                         | ✅         |
| **`htmlcov/`**       | HTML coverage                                 | ✅         |
| **`.next/`**         | Next.js build (future-web)                    | ✅         |
| **`node_modules/`**  | pnpm install                                  | ✅         |
| **`.tsbuildinfo`**   | TS incremental state                          | ✅         |
| **`.mypy_cache/`**   | MyPy cache                                    | ✅         |
| **`.pytest_cache/`** | pytest cache                                  | ✅         |
| **`.ruff_cache/`**   | Ruff cache                                    | ✅         |

### 12.2 Output conventions

| Convention              | Rule                                                     |
| ----------------------- | -------------------------------------------------------- |
| **Per-package `dist/`** | Each package emits to own `dist/` — no shared output dir |
| **No root `dist/`**     | Root never collects artifacts — ENG04R1                  |
| **Clean command**       | `make clean` + `turbo run clean` purge all outputs       |
| **CI artifact upload**  | Only declared paths uploaded — no cache dirs             |

---

## 13. Build Report

Every CI and Release build produces a **Build Report**:

```json
{
    "schema": "pe-ai-build-report/v1",
    "gitSha": "abc123",
    "version": "1.2.0",
    "timestamp": "2026-07-23T22:00:00Z",
    "mode": "ci | release | developer",
    "packages": [{ "name": "@pe-ai/core-sdk", "version": "1.0.0", "built": true }],
    "tests": { "passed": 172, "failed": 0, "skipped": 1 },
    "lint": { "errors": 0 },
    "typecheck": { "errors": 0 },
    "importLinter": { "broken": 0 },
    "artifacts": [{ "path": "dist/core-sdk-1.0.0.whl", "sha256": "..." }],
    "turboCacheHits": 12,
    "turboCacheMisses": 3
}
```

---

## 14. Rules

| Rule         | Statement                                                                                |
| ------------ | ---------------------------------------------------------------------------------------- |
| **ENG04R1**  | Todo build deve operar dentro do workspace oficial — pnpm · root pyproject · turbo.json. |
| **ENG04R2**  | Turbo é o orchestrador oficial de tasks cross-package.                                   |
| **ENG04R3**  | pnpm é o package manager oficial para JavaScript/TypeScript.                             |
| **ENG04R4**  | TypeScript packages devem usar Project References com `composite: true`.                 |
| **ENG04R5**  | Builds incrementais respeitam a ordem de dependências do Package Graph — ENG03.          |
| **ENG04R6**  | Todo task Turbo cacheable declara `outputs` explícitos.                                  |
| **ENG04R7**  | Alteração de lockfile invalida cache de dependências.                                    |
| **ENG04R8**  | Release build executa rebuild completo — sem cache de artefactos finais.                 |
| **ENG04R9**  | CI build é blocking gate — nenhum merge sem pipeline verde.                              |
| **ENG04R10** | Todo artefacto de release possui checksum SHA-256 no Release Manifest.                   |
| **ENG04R11** | Artefactos compilados nunca são commitados — outputs gitignored.                         |
| **ENG04R12** | Build & Workspace Architecture permanece compatível com AR01 · ENG01 · ENG13 · ENG03.    |

**Status:** Frozen — changes require EDR + ENG04 amendment.

---

## 15. Compatibility Declaration

| Scope     | Reference                | Relationship                       |
| --------- | ------------------------ | ---------------------------------- |
| **AR01**  | Architecture Release 1.0 | Build preserves frozen contracts   |
| **ENG01** | Engineering Governance   | CI/CD · release · quality policies |
| **ENG13** | Repository Architecture  | Workspace paths · `.vscode/`       |
| **ENG03** | Package Architecture     | Build order follows package tiers  |
| **DEV01** | Monorepo Architecture    | DEV01 §13 pipeline stages          |

**Não altera contratos públicos.** **Não modifica packages.** Define exclusivamente build e workspace.

---

## 16. Integration

| Document                                                                                          | Integration                                 |
| ------------------------------------------------------------------------------------------------- | ------------------------------------------- |
| [Engineering Governance Architecture](ENGINEERING_GOVERNANCE_ARCHITECTURE.md)                     | CI/CD · release — ENG01                     |
| [Repository Architecture](REPOSITORY_ARCHITECTURE.md)                                             | Workspace paths — ENG13                     |
| [Package Architecture](PACKAGE_ARCHITECTURE.md)                                                   | Build order · artifacts per package — ENG03 |
| [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md)                                  | DEV01 §13 Build Pipeline                    |
| [Engineering Manual](../ENGINEERING_MANUAL.md)                                                    | Developer commands                          |
| [Dependency Architecture](DEPENDENCY_ARCHITECTURE.md)                                             | Build order · tier validation — ENG05       |
| [Quality Assurance Architecture](QUALITY_ASSURANCE_ARCHITECTURE.md)                               | CI quality gates — ENG06                    |
| [Testing Architecture](TESTING_ARCHITECTURE.md)                                                   | Test layout · matrix — ENG07                |
| [Release Engineering Architecture](RELEASE_ENGINEERING_ARCHITECTURE.md)                           | Release build · manifest — ENG08 §12        |
| [Security Architecture](SECURITY_ARCHITECTURE.md)                                                 | No secrets in build cache · SBOM — ENG09    |
| [Observability Architecture](OBSERVABILITY_ARCHITECTURE.md)                                       | OTel · logging — ENG10                      |
| [Performance Engineering Architecture](PERFORMANCE_ENGINEERING_ARCHITECTURE.md)                   | App cache vs build cache — ENG11            |
| [Developer Experience Architecture](DEVELOPER_EXPERIENCE_ARCHITECTURE.md)                         | Bootstrap · make ci · CLI — ENG12           |
| [Core SDK Implementation Architecture](../implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md) | Kernel bootstrap · DI — IMP01               |
| [Runtime Implementation Architecture](../implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md)   | Cold start · bootstrap budget — IMP02       |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                               | #101                                        |

### Ownership matrix

| Topic                              | Owner                               |
| ---------------------------------- | ----------------------------------- |
| **Build & Workspace Architecture** | **ENG04 (this doc)**                |
| **Turbo pipeline**                 | Platform Engineering                |
| **pnpm workspace**                 | Platform Engineering                |
| **Makefile / Python CI**           | Platform Engineering (transitional) |
| **Release build**                  | Release Manager · DevOps            |

---

## 17. Epilogue

Build não é detalhe operacional — é **contrato de entrega**.

Com ENG04, o PE AI Studio possui workspace unificado, orchestration via Turbo, TypeScript References incrementais, cache reproduzível e três modos de build distintos — Developer · CI · Release — cada um com artefactos e outputs oficiais auditáveis.

> _"A Build & Workspace Architecture estabelece o sistema oficial de construção do monorepo PE AI Studio, garantindo builds incrementais, cache reproduzível, workspaces unificados e artefactos auditáveis para desenvolvimento, CI e release."_

---

## Document History

| Version | Date       | Author               | Changes                                                  |
| ------- | ---------- | -------------------- | -------------------------------------------------------- |
| 1.0     | 2026-07-23 | Platform Engineering | Initial Build & Workspace Architecture — ENG04-PEAI-2026 |

**Retention:** Permanent — build governance record.  
**Distribution:** All engineering; Platform Engineering · DevOps; audit on request.
