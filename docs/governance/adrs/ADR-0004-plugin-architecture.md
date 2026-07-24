# ADR-0004: Plugin Architecture

| Field                | Value                                                                                                |
| -------------------- | ---------------------------------------------------------------------------------------------------- |
| **Document ID**      | ADR0004-PEAI-2026                                                                                    |
| **Status**           | **Accepted**                                                                                         |
| **Date**             | 2026-07-23                                                                                           |
| **Parent**           | [ADR-0001 Architecture Freeze v1.0](ADR-0001-architecture-freeze-v1.md)                              |
| **Kernel alignment** | [Plugin Manager Kernel Architecture](../../architecture/PLUGIN_MANAGER_KERNEL_ARCHITECTURE.md) KRN10 |

---

## Objective

All external software integration **SHALL** occur through **isolated plugins**.

---

## Decision

| Platform    | Plugin path           | Contract      |
| ----------- | --------------------- | ------------- |
| Rhino       | `plugins/rhino`       | AUT04 · DEV06 |
| Grasshopper | `plugins/grasshopper` | AUT05 · DEV16 |
| Revit       | `plugins/revit`       | AUT06         |
| AutoCAD     | `plugins/autocad`     | AUT08         |
| QGIS        | `plugins/qgis`        | AUT07         |
| 3ds Max     | `plugins/max`         | AUT09         |

Plugins **SHALL communicate only through official contracts** — `packages/contracts` · SDK public API.

**Forbidden:** Direct platform SDK calls from domain · cognition · memory packages.

---

## Consequences

- KRN10 Plugin Manager governs load · lifecycle · isolation
- [`adr/0012`](../../../adr/0012-execution-engine-adapter-pattern.md) adapter pattern **aligned** — this ADR extends to full plugin registry
- ENG02 §5 plugin-first principle **mandated**

---

## Status

**Accepted**
