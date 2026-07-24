# Security Architecture

## ENG-09 — Autoridade Máxima sobre Segurança de Engenharia

| Field                      | Value                                                                                                                                                                                                                         |
| -------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**            | ENG09-PEAI-2026                                                                                                                                                                                                               |
| **Version**                | 1.0                                                                                                                                                                                                                           |
| **Status**                 | **Active — Maximum Security Architecture Authority**                                                                                                                                                                          |
| **Owner**                  | Security Lead · Platform Engineering                                                                                                                                                                                          |
| **Co-owners**              | Chief Software Architect · VP Engineering                                                                                                                                                                                     |
| **Issued under**           | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #106                                                                                                                                                    |
| **Parent authority**       | [Engineering Governance Architecture](ENGINEERING_GOVERNANCE_ARCHITECTURE.md) ENG01 · [Dependency Architecture](DEPENDENCY_ARCHITECTURE.md) ENG05                                                                             |
| **Architecture alignment** | [Quality Assurance Architecture](QUALITY_ASSURANCE_ARCHITECTURE.md) ENG06 · [Release Engineering Architecture](RELEASE_ENGINEERING_ARCHITECTURE.md) ENG08 · [Quality Gates Registry](../governance/QUALITY_GATES_REGISTRY.md) |
| **Last Reviewed**          | 2026-07-23                                                                                                                                                                                                                    |
| **Horizon**                | Permanent — controls evolve via EDR + security sprint gates                                                                                                                                                                   |
| **Nature**                 | **Security layer** — supply chain · secrets · sandbox · gates — no product logic                                                                                                                                              |

**Autoridade:** Este documento define **oficialmente** a Security Architecture do PE AI Studio.

Estabelece supply chain, SBOM, package signing, secrets management, plugin security, sandbox, credential policies e security gates integrados com quality e release.

**Nenhum artefacto poderá ser publicado ou implantado sem conformar esta arquitectura.**

---

## Distinção inviolável

| Documento                                                               | Pergunta                                         | Escopo                                           |
| ----------------------------------------------------------------------- | ------------------------------------------------ | ------------------------------------------------ |
| **Security Architecture (este doc)**                                    | _Como a segurança é arquitectada na engenharia?_ | Supply chain · secrets · sandbox · gates — ENG09 |
| [Quality Assurance Architecture](QUALITY_ASSURANCE_ARCHITECTURE.md)     | _Como qualidade inclui security scanning?_       | Static analysis · QG mapping — ENG06 §10         |
| [Dependency Architecture](DEPENDENCY_ARCHITECTURE.md)                   | _Quais dependências são permitidas?_             | Graph · import rules — ENG05                     |
| [Release Engineering Architecture](RELEASE_ENGINEERING_ARCHITECTURE.md) | _Como security integra no release?_              | Signed artifacts · SBOM attach — ENG08           |
| [Quality Gates Registry](../governance/QUALITY_GATES_REGISTRY.md)       | _Quais gates de segurança existem?_              | QG-12 · QG-13 definitions                        |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                      | _Como testar segurança?_                         | `tests/security/` playbook                       |

---

## Princípio Arquitetural Oficial

> _"A Security Architecture estabelece o sistema oficial de protecção do PE AI Studio — supply chain verificável, secrets isolados, plugins sandboxed, credenciais governadas e gates bloqueantes antes de merge e release."_

---

## Official Security Graph

O **Security Graph (SEC Graph)** — node type `SEC_*`:

```
Engineering Governance (ENG01)
    ↓
Dependency Architecture (ENG05) — Supply Chain Base
    ↓
Security Architecture (ENG09)
    ↓
Supply Chain · SBOM · Signing
    ↓
Secrets · Credentials · Sandbox
    ↓
Plugin Security
    ↓
Security Gates (PR · Nightly · Release)
    ↓
Quality Assurance (ENG06) · Release Engineering (ENG08)
```

---

## 1. Mission

Definir o **sistema oficial de segurança de engenharia** — supply chain controls, SBOM generation, artifact signing, secrets management, plugin isolation, credential policies e security gates alinhados com [Architecture Release 1.0](../../releases/v1.0/ARCHITECTURE_RELEASE.md) e [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) Phase 3 (Segurança).

**Baseline actual:** AuthorshipGuard active · `pip-audit`/`bandit` planned S3+ · no SBOM yet · secrets via env only.

---

## 2. Security Posture Overview

### 2.1 Defense layers

| Layer                | Control                                | Authority           |
| -------------------- | -------------------------------------- | ------------------- |
| **Supply chain**     | Pinned deps · audit · SBOM             | ENG09 §3 · ENG05    |
| **Build integrity**  | Reproducible build · signing           | ENG04 · ENG09 §5    |
| **Runtime secrets**  | No secrets in repo · vault injection   | ENG09 §6            |
| **Application auth** | JWT · AuthorshipGuard · port isolation | DEV docs · ENG09 §8 |
| **Plugin isolation** | Sandbox · capability policy            | ENG09 §7            |
| **CI/CD gates**      | SAST · dependency scan · secrets scan  | ENG09 §9 · ENG06    |
| **Release audit**    | SBOM attach · security sign-off        | ENG08 · ENG09       |

### 2.2 Threat model summary

| Threat                     | Mitigation                                             |
| -------------------------- | ------------------------------------------------------ |
| **Dependency compromise**  | pip-audit · Dependabot · pinned lockfiles — ENG09R3    |
| **Secret leakage**         | gitleaks · pre-commit · no `.env` in repo — ENG09R1    |
| **Plugin escape**          | Sandbox · capability whitelist — ENG09R4               |
| **Supply chain tampering** | SBOM · signing · checksum manifest — ENG09R2 · ENG09R5 |
| **Auth bypass**            | Explicit 401/403 tests · Security Reviewer — ENG09R9   |
| **Prompt injection**       | Gateway sanitization · QG-14 (target)                  | AI Platform |

### 2.3 ED-001 alignment

| ED-001 requirement               | ENG09 control                   |
| -------------------------------- | ------------------------------- |
| Phase 3 Segurança                | Security gates · score ≥75 v2.0 |
| Auth · secrets · AuthorshipGuard | Credential policies · ENG09R9   |
| Fail-fast prod config            | Security tests · env validation |

---

## 3. Supply Chain

### 3.1 Purpose

Ensure every dependency and build input is **known, pinned, audited, and traceable** from source to deployed artifact.

### 3.2 Supply chain components

| Component                 | Source                                   | Control                           |
| ------------------------- | ---------------------------------------- | --------------------------------- |
| **Python packages**       | PyPI via `pyproject.toml` · uv/pip       | Pin versions · hash lock (target) |
| **npm packages**          | npm registry via `pnpm-lock.yaml`        | Frozen lockfile in CI — ENG04     |
| **NuGet packages**        | NuGet via `.csproj`                      | PackageReference pinned           |
| **Git submodules**        | Forbidden unless ADR                     | ENG05                             |
| **Container base images** | Distroless/Alpine pinned digest (target) | SBOM + scan                       |
| **CI actions**            | GitHub Actions pinned SHA (target)       | Supply chain hardening            |

### 3.3 Supply chain policy

| Policy                         | Value                                                 |
| ------------------------------ | ----------------------------------------------------- |
| **Lockfiles required**         | `pnpm-lock.yaml` · `uv.lock` (target) in CI — ENG09R6 |
| **No floating ranges in prod** | Exact pins for release builds                         |
| **New dependency**             | ENG05 approval · Dependency Matrix update             |
| **Transitive audit**           | pip-audit · npm audit · Dependabot                    |
| **Banned packages**            | Denylist in ENG05 · security advisory                 |

### 3.4 Supply chain pipeline

```
Dependency declared (ENG05)
    ↓
Lockfile updated · PR review
    ↓
pip-audit / npm audit (CI)
    ↓
Merge if zero critical/high — ENG09R3
    ↓
SBOM generated at release build
    ↓
Attached to Release Manifest — ENG08
```

### 3.5 Sprint 2 baseline

| Control                      | Status        |
| ---------------------------- | ------------- |
| `pyproject.toml` pinned deps | ✅ Active     |
| import-linter BC boundaries  | ✅ Active     |
| pip-audit CI                 | 📋 Planned S3 |
| Dependabot                   | 📋 Planned S3 |
| SBOM generation              | 📋 Planned S4 |

---

## 4. SBOM

### 4.1 Purpose

**Software Bill of Materials** — machine-readable inventory of all components in every release artifact for audit, vulnerability response, and compliance.

### 4.2 SBOM formats

| Format        | Standard            | Use                        |
| ------------- | ------------------- | -------------------------- |
| **CycloneDX** | OWASP CycloneDX 1.5 | Primary — JSON/XML         |
| **SPDX**      | ISO/IEC 5962        | Enterprise export (target) |

### 4.3 SBOM scope

| Artifact             | SBOM includes                   |
| -------------------- | ------------------------------- |
| **Python wheels**    | All PyPI deps · transitive      |
| **npm bundles**      | All npm deps · transitive       |
| **C# plugins**       | NuGet deps                      |
| **Container images** | OS packages · app deps (target) |
| **Release bundle**   | Aggregated platform SBOM        |

### 4.4 SBOM policy

| Policy                    | Value                                                                     |
| ------------------------- | ------------------------------------------------------------------------- |
| **Every Stable release**  | SBOM required — ENG09R2                                                   |
| **Storage**               | GitHub Release attachment · permanent archive                             |
| **Reference in manifest** | `release-manifest.json` → `sbom_url`                                      |
| **Tooling**               | `cyclonedx-py` · `@cyclonedx/cyclonedx-npm` · `dotnet-CycloneDX` (target) |
| **VEX linkage**           | Vulnerability exploitability exchange (target)                            |

### 4.5 SBOM generation pipeline (release)

```
Release Build (ENG04 §10)
    ↓
[1] cyclonedx-py export -o sbom-python.json
[2] cyclonedx-npm export -o sbom-npm.json
[3] Merge → sbom-platform.json
[4] SHA-256 checksum
[5] Attach to GitHub Release + Release Manifest
```

---

## 5. Package Signing

### 5.1 Purpose

Cryptographic proof of artifact integrity and publisher identity — detect tampering between build and deploy.

### 5.2 Signing scope

| Artifact             | Sign method                | When                       |
| -------------------- | -------------------------- | -------------------------- |
| **Git tags**         | GPG annotated tags         | Stable · LTS — recommended |
| **Python wheels**    | sigstore/cosign (target)   | Stable release             |
| **npm packages**     | npm provenance (target)    | Registry publish           |
| **C# plugins**       | Authenticode (target)      | Rhino/GH distribution      |
| **Release Manifest** | Ed25519 signature (target) | Every Stable               |

### 5.3 Signing policy

| Policy                | Value                                                       |
| --------------------- | ----------------------------------------------------------- |
| **Stable release**    | Signing mandatory before publish — ENG09R5 (target S5)      |
| **Key management**    | HSM / GitHub OIDC · no keys in repo                         |
| **Verification**      | CI verifies signature before deploy                         |
| **Key rotation**      | Annual · incident-triggered immediate                       |
| **Checksum fallback** | SHA-256 in Release Manifest until signing active — ENG04R10 |

### 5.4 Signing pipeline

```
Release artifacts built
    ↓
Generate checksums (ENG04R10)
    ↓
Sign with release key (OIDC/HSM)
    ↓
Record signature in Release Manifest
    ↓
Publish signed bundle
```

Operational detail: [REPOSITORY_RELEASE_GUIDE §6.3](../../REPOSITORY_RELEASE_GUIDE.md) tag signing.

---

## 6. Secrets

### 6.1 Purpose

Prevent credential exposure — all secrets externalized, injected at runtime, never committed.

### 6.2 Secret categories

| Category            | Examples                     | Storage           |
| ------------------- | ---------------------------- | ----------------- |
| **API keys**        | LLM providers · embeddings   | CI vault · env    |
| **Database**        | `DATABASE_URL` · credentials | Secrets manager   |
| **JWT signing**     | Private keys                 | Vault · rotation  |
| **Plugin licenses** | Rhino/GH license keys        | User machine only |
| **CI tokens**       | GitHub · registry            | GitHub Secrets    |
| **Encryption keys** | At-rest encryption           | KMS (target)      |

### 6.3 Secrets policy

| Policy                | Value                                           |
| --------------------- | ----------------------------------------------- |
| **Zero in repo**      | No secrets in git — ever — ENG09R1              |
| **`.env` gitignored** | `.env.example` only — documented keys           |
| **Pre-commit scan**   | gitleaks · detect-secrets (target S3)           |
| **CI diff scan**      | Block PR with secret patterns                   |
| **Rotation**          | 90-day API keys · immediate on incident         |
| **Redaction in logs** | PII/secrets stripped — AI Platform sanitization |

### 6.4 Secrets layout

```
.env.example              # Documented keys — no values
configs/                  # Templates only — MONOREPO §4
.github/workflows/        # ${{ secrets.* }} references only
src/                      # NEVER hardcoded secrets
tests/                    # Mock credentials only · fake values
```

### 6.5 Sprint 2 baseline

| Control                     | Status                        |
| --------------------------- | ----------------------------- |
| `.env` gitignored           | ✅ Active                     |
| AuthorshipGuard             | ✅ Active — domain authorship |
| gitleaks pre-commit         | 📋 Planned S3                 |
| Secrets manager integration | 📋 Planned S5                 |

---

## 7. Plugin Security

### 7.1 Purpose

Rhino and Grasshopper plugins execute in host environments with elevated access — require explicit security boundaries.

### 7.2 Plugin categories

| Category                      | Architecture                | Security profile                         |
| ----------------------------- | --------------------------- | ---------------------------------------- |
| **First-party Rhino plugin**  | DEV04–DEV07                 | Signed · reviewed · sandboxed tool calls |
| **First-party GH components** | DEV08–DEV19                 | Same as Rhino                            |
| **Third-party plugins**       | Extension registry (target) | Security review mandatory — ENG09R10     |
| **Tool invocation**           | DEV24                       | Sandbox · timeout · policy               |

### 7.3 Plugin security controls

| Control                   | Description                             |
| ------------------------- | --------------------------------------- |
| **Capability manifest**   | Declared permissions per plugin         |
| **Code signing**          | Authenticode for distributed binaries   |
| **No network by default** | Explicit opt-in per capability          |
| **File system scope**     | User project dir only — no system paths |
| **Update channel**        | Signed updates from official registry   |
| **Security review**       | Checklist before registry publish       |

### 7.4 Plugin security pipeline

```
Plugin build (ENG04)
    ↓
Static analysis (Roslyn · bandit for Python bridge)
    ↓
Capability manifest review
    ↓
Security Reviewer sign-off — ENG09R10
    ↓
Sign binary (Authenticode)
    ↓
Publish to plugin registry
```

### 7.5 Sprint 2 baseline

| Status     | Notes                         |
| ---------- | ----------------------------- |
| 📋 Planned | Plugins not on disk — MEP S4+ |

---

## 8. Sandbox

### 8.1 Purpose

Isolate untrusted or elevated-privilege execution — tool calls, agent actions, plugin extensions, and LLM-generated code.

### 8.2 Sandbox domains

| Domain                 | Architecture        | Isolation                                             |
| ---------------------- | ------------------- | ----------------------------------------------------- |
| **Tool Invocation**    | DEV24               | Process/container sandbox · timeout · resource limits |
| **Agent execution**    | DEV23               | Capability-scoped actions                             |
| **Rhino/GH plugins**   | DEV04–08            | Host API boundary · mocked in CI                      |
| **LLM code execution** | AI Gateway (target) | No arbitrary code exec in prod                        |
| **MCP adapters**       | Tool layer          | Schema validation · sandbox manager                   |

### 8.3 Sandbox policy

| Policy               | Value                                                |
| -------------------- | ---------------------------------------------------- |
| **Default deny**     | No host access without explicit capability — ENG09R4 |
| **Timeout**          | Tool calls ≤ configured max (DEV24 Tool Policy)      |
| **Resource limits**  | CPU · memory · disk quota                            |
| **Network egress**   | Deny by default · allowlist per tool                 |
| **Audit log**        | Every sandbox invocation logged                      |
| **Escape detection** | Alert on boundary violation attempts                 |

### 8.4 Sandbox architecture (target)

```
Tool Request
    ↓
Policy Engine (capability check)
    ↓
Sandbox Manager
    ├── Process isolation
    ├── Network deny/allowlist
    ├── Filesystem jail
    └── Timeout watchdog
    ↓
Result normalization · audit event
```

Reference: [Tool Invocation Architecture](../development/TOOL_INVOCATION_ARCHITECTURE.md) · [Core SDK Architecture](../development/CORE_SDK_ARCHITECTURE.md) § plugin sandbox.

---

## 9. Credential Policies

### 9.1 Purpose

Govern identity, authentication credentials, and authorization tokens across services, plugins, and CI.

### 9.2 Credential types

| Type                     | Policy                                      | Rotation                         |
| ------------------------ | ------------------------------------------- | -------------------------------- |
| **User JWT**             | Short-lived access + refresh                | Access 15m · refresh 7d (target) |
| **Service accounts**     | Scoped to single BC                         | 90-day rotation                  |
| **CI OIDC**              | GitHub OIDC → cloud — no long-lived tokens  | Automatic                        |
| **Database credentials** | Least privilege · read/write split (target) | 90-day                           |
| **LLM API keys**         | Per-environment · rate limited              | On compromise                    |
| **Plugin licenses**      | User-owned · never server-stored            | N/A                              |

### 9.3 Credential policy rules

| Rule                   | Value                                                    |
| ---------------------- | -------------------------------------------------------- |
| **Least privilege**    | Minimum scope for every credential                       |
| **No shared accounts** | Individual or service identity only                      |
| **Rotation mandatory** | Documented schedule · automated where possible — ENG09R7 |
| **Revocation**         | Immediate on offboarding · incident                      |
| **Storage**            | Vault/secrets manager — never plaintext in config        |
| **AuthorshipGuard**    | Domain authorship verification — ENG09R9                 |

### 9.4 Auth test requirements

| Change type     | Required tests                   |
| --------------- | -------------------------------- |
| Auth middleware | 401/403 explicit tests           |
| New endpoint    | Authorization matrix test        |
| JWT validation  | Token expiry · invalid signature |
| AuthorshipGuard | Domain authorship scenarios      |
| Secrets config  | Fail-fast prod config test       |

Location: `tests/security/` per [Testing Architecture](TESTING_ARCHITECTURE.md) ENG07.

---

## 10. Security Gates

### 10.1 Gate tiers

| Tier             | When                 | Tools                                        | Blocking                    |
| ---------------- | -------------------- | -------------------------------------------- | --------------------------- |
| **PR Gate**      | Every PR             | gitleaks · pip-audit (S3+) · bandit (S3+)    | Critical/high CVE — ENG09R3 |
| **PR + Auth**    | Auth/secrets touched | Security Reviewer · auth tests               | Mandatory — ENG09R9         |
| **Nightly Gate** | Scheduled            | Full bandit · dependency rescan · DAST (S5+) | Advisory → blocking         |
| **Release Gate** | Stable/LTS tag       | SBOM · signing · pen test (major)            | Mandatory — ENG09R8         |

### 10.2 Mapping to Quality Gates Registry

| ENG09 control    | QG Registry       | Tier        |
| ---------------- | ----------------- | ----------- |
| Dependency audit | QG-12             | Security    |
| OWASP / DAST     | QG-13             | Security    |
| Secrets scan     | QG-12 (extension) | Security    |
| Prompt injection | QG-14             | AI Security |
| Auth tests       | QG-12             | Security    |
| SBOM attach      | QG-12 (release)   | Security    |

Full catalog: [Quality Gates Registry](../governance/QUALITY_GATES_REGISTRY.md).

### 10.3 PR security pipeline

```
PR opened
    ↓
[1] gitleaks / secrets diff scan          — blocking (S3+)
    ↓
[2] pip-audit / npm audit                 — blocking critical/high
    ↓
[3] bandit -r src/                        — blocking high (S3+)
    ↓
[4] pytest tests/security/ (if exists)    — blocking
    ↓
[5] Security Reviewer (if auth/secrets)   — blocking
    ↓
Merge approved
```

### 10.4 Release security pipeline

```
RC tagged
    ↓
Full security suite (nightly + extended)
    ↓
SBOM generated and attached
    ↓
Artifact signing verified
    ↓
Security Lead sign-off on Release Manifest
    ↓
Stable publish authorized — ENG08
```

### 10.5 Security score (ED-001)

| Milestone | Target score | Gates active                           |
| --------- | ------------ | -------------------------------------- |
| Sprint 3  | ≥ 40         | pip-audit warn · gitleaks              |
| Sprint 6  | ≥ 75         | pip-audit blocking · Security Reviewer |
| v2.0 GA   | ≥ 90         | Full QG-12/13 · SBOM · signing         |

---

## 11. Integration with Engineering Stack

| Layer     | Integration                             |
| --------- | --------------------------------------- |
| **ENG05** | Dependency graph · supply chain base    |
| **ENG06** | Static analysis · security in QA gates  |
| **ENG07** | `tests/security/` · security test types |
| **ENG08** | SBOM · signing in release manifest      |
| **ENG04** | No secrets in build cache               |
| **ENG01** | Security Manager role · ED-001 Phase 3  |

---

## 12. Rules

| Rule         | Statement                                                                      |
| ------------ | ------------------------------------------------------------------------------ |
| **ENG09R1**  | Nenhum secret em repositório — env/secrets manager exclusivamente.             |
| **ENG09R2**  | Todo release Stable exige SBOM anexado ao Release Manifest.                    |
| **ENG09R3**  | CVEs critical/high bloqueiam merge — zero tolerância.                          |
| **ENG09R4**  | Plugins e tool calls executam em sandbox — sem acesso host directo sem policy. |
| **ENG09R5**  | Artefactos de release Stable assinados antes de publicação (target S5+).       |
| **ENG09R6**  | Dependências pinned em lockfiles — audit em todo PR (S3+).                     |
| **ENG09R7**  | Credenciais seguem least privilege com rotação documentada.                    |
| **ENG09R8**  | Security gates QG-12/13 mandatory antes de release Stable.                     |
| **ENG09R9**  | Alterações auth/secrets exigem Security Reviewer e testes 401/403.             |
| **ENG09R10** | Plugins third-party exigem security review antes de registry.                  |
| **ENG09R11** | Incidentes de segurança reportados em 24h com incident report.                 |
| **ENG09R12** | Security Architecture permanece compatível com AR01 · ENG01–08.                |

**Status:** Frozen — control changes require EDR + ENG09 amendment.

---

## 13. Compatibility Declaration

| Scope           | Reference                | Relationship                        |
| --------------- | ------------------------ | ----------------------------------- |
| **AR01**        | Architecture Release 1.0 | Security preserves frozen contracts |
| **ENG01**       | Engineering Governance   | Security Manager role               |
| **ENG05**       | Dependency Architecture  | Supply chain foundation             |
| **ENG06**       | Quality Assurance        | Security static analysis            |
| **ENG08**       | Release Engineering      | SBOM · signing at release           |
| **ED-001**      | Phase 3 Segurança        | Score · auth · fail-fast            |
| **QG Registry** | QG-12 · QG-13            | Gate definitions                    |

---

## 14. Integration

| Document                                                                        | Integration                        |
| ------------------------------------------------------------------------------- | ---------------------------------- |
| [Engineering Governance Architecture](ENGINEERING_GOVERNANCE_ARCHITECTURE.md)   | Security policy · Security Manager |
| [Dependency Architecture](DEPENDENCY_ARCHITECTURE.md)                           | Supply chain · audit — ENG05       |
| [Quality Assurance Architecture](QUALITY_ASSURANCE_ARCHITECTURE.md)             | Static analysis · gates — ENG06    |
| [Release Engineering Architecture](RELEASE_ENGINEERING_ARCHITECTURE.md)         | SBOM · signing — ENG08             |
| [Testing Architecture](TESTING_ARCHITECTURE.md)                                 | Security tests — ENG07             |
| [Tool Invocation Architecture](../development/TOOL_INVOCATION_ARCHITECTURE.md)  | Sandbox — DEV24                    |
| [Quality Gates Registry](../governance/QUALITY_GATES_REGISTRY.md)               | QG-12 · QG-13                      |
| [Engineering Golden Rules](../ENGINEERING_GOLDEN_RULES.md)                      | Security oath                      |
| [Observability Architecture](OBSERVABILITY_ARCHITECTURE.md)                     | Log redaction · no PII — ENG10     |
| [Performance Engineering Architecture](PERFORMANCE_ENGINEERING_ARCHITECTURE.md) | ATAM · budgets — ENG11             |
| [Developer Experience Architecture](DEVELOPER_EXPERIENCE_ARCHITECTURE.md)       | Secrets · env profiles — ENG12     |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)             | #106                               |

### Ownership matrix

| Topic                      | Owner                                |
| -------------------------- | ------------------------------------ |
| **Security Architecture**  | **ENG09 (this doc)**                 |
| **Supply chain audit**     | Security Lead · Platform Engineering |
| **SBOM generation**        | DevOps · Release Manager             |
| **Secrets management**     | Platform Engineering · Security Lead |
| **Plugin security review** | Security Lead + Plugin team          |
| **Security gates**         | Security Lead · QA Lead              |
| **Incident response**      | Security Lead · VP Engineering       |

---

## 15. Epilogue

Segurança não é feature — é **propriedade transversal** de supply chain, build, runtime e release.

Com ENG09, o PE AI Studio possui supply chain auditável, SBOM por release, signing de artefactos, secrets isolados, plugins sandboxed, credenciais governadas e gates bloqueantes integrados com quality e release engineering.

> _"A Security Architecture estabelece o sistema oficial de protecção do PE AI Studio — supply chain verificável, secrets isolados, plugins sandboxed, credenciais governadas e gates bloqueantes antes de merge e release."_

---

## Document History

| Version | Date       | Author                               | Changes                                         |
| ------- | ---------- | ------------------------------------ | ----------------------------------------------- |
| 1.0     | 2026-07-23 | Security Lead · Platform Engineering | Initial Security Architecture — ENG09-PEAI-2026 |

**Retention:** Permanent — security governance record.  
**Distribution:** All engineering; Security Lead · audit on request.
