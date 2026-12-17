---
name: tri-domain-modeling
description: Build and sharpen a project's domain model — maintain CONTEXT.md glossary, challenge fuzzy terms, write ADRs for irreversible decisions. Cross-cutting DESIGNING discipline used by CTO (小狄) and CPO (小乔). Required by tri-grill-docs, tri-improve-codebase-architecture.
disable-model-invocation: true
---

# Tri-Domain-Modeling

Actively build and sharpen the project's domain model as you design. This is the *active* discipline — challenging terms, inventing edge-case scenarios, and writing the glossary and decisions down the moment they crystallise.

> **吸收来源**：参考 `mattpocock/skills` → `domain-modeling/SKILL.md`（75 行），MIT 协议。TriMetaverse 适配增加六层文档系统映射、多模块 CONTEXT.md 分布与现有 ADR 实践对接。

Merely *reading* `CONTEXT.md` for vocabulary is not this skill — that's a one-line habit any skill can do. This skill is for when you're **changing the model**, not just consuming it.

## Stage Scope

**DESIGNING.** Domain modeling runs alongside architecture design — `tri-codebase-design` defines *how* modules are shaped, `tri-domain-modeling` defines *what* things are called and *why* irreversible decisions were made. Both feed into `tri-to-spec`.

## Upstream / Downstream

| Direction | Skill | Relationship |
|-----------|-------|-------------|
| Upstream | `tri-grill-docs` | Product intake summary surfaces domain terms that need sharpening; CONTEXT.md is updated during INTELLIGENCE→DESIGNING bridge |
| Downstream | `tri-to-spec` | Unified spec references CONTEXT.md glossary; ADRs justify architecture decisions in the CTO technical sections |
| Downstream | `tri-improve-codebase-architecture` | Deepening analysis checks code against domain model — **blocked without CONTEXT.md glossary** |
| Related | `tri-codebase-design` | Architecture vocabulary (module/seam/interface) and domain vocabulary (CONTEXT.md) are DESIGNING's two language layers |

## File structure

### Single context (most TriMetaverse modules)

```
<module>/
├── CONTEXT.md              ← Glossary for this module's domain
├── docs/
│   └── adr/
│       ├── 0001-slug.md    ← Architecture Decision Records
│       └── 0002-slug.md
└── src/
```

### Multi-context (TriMC, TriMetaverse root)

If a `CONTEXT-MAP.md` exists at the root, the repo has multiple contexts:

```
TriMC/
├── CONTEXT-MAP.md
├── docs/adr/                    ← system-wide decisions
├── src/
│   ├── soul-loader/
│   │   ├── CONTEXT.md           ← Soul loading domain
│   │   └── docs/adr/
│   ├── memory-injector/
│   │   ├── CONTEXT.md           ← Memory injection domain
│   │   └── docs/adr/
│   └── context-builder/
│       ├── CONTEXT.md           ← Context assembly domain
│       └── docs/adr/
```

Create files lazily — only when you have something to write. If no `CONTEXT.md` exists, create one when the first term is resolved. If no `docs/adr/` exists, create it when the first ADR is needed.

## During the session

### Challenge against the glossary

When the user uses a term that conflicts with the existing language in `CONTEXT.md`, call it out immediately. "Your glossary defines 'cancellation' as X, but you seem to mean Y — which is it?"

### Sharpen fuzzy language

When the user uses vague or overloaded terms, propose a precise canonical term. "You're saying 'account' — do you mean the Customer or the User? Those are different things."

### Discuss concrete scenarios

When domain relationships are being discussed, stress-test them with specific scenarios. Invent scenarios that probe edge cases and force the user to be precise about the boundaries between concepts.

### Cross-reference with code

When the user states how something works, check whether the code agrees. If you find a contradiction, surface it: "Your code cancels entire Orders, but you just said partial cancellation is possible — which is right?"

### Update CONTEXT.md inline

When a term is resolved, update `CONTEXT.md` right there. Don't batch these up — capture them as they happen. Use the format in [CONTEXT-FORMAT.md](./CONTEXT-FORMAT.md).

`CONTEXT.md` should be totally devoid of implementation details. Do not treat `CONTEXT.md` as a spec, a scratch pad, or a repository for implementation decisions. It is a glossary and nothing else.

### Offer ADRs sparingly

Only offer to create an ADR when all three are true:

1. **Hard to reverse** — the cost of changing your mind later is meaningful
2. **Surprising without context** — a future reader will wonder "why did they do it this way?"
3. **The result of a real trade-off** — there were genuine alternatives and you picked one for specific reasons

If any of the three is missing, skip the ADR. Use the format in [ADR-FORMAT.md](./ADR-FORMAT.md).

## TriMetaverse Context

### Existing glossary practice

TriMetaverse already has domain terminology defined across multiple sources. This skill maintains the **canonical glossary**:

| Source | Role | Maintained by |
|--------|------|--------------|
| Module `CONTEXT.md` | Canonical domain terms for that module | Domain-modeling discipline |
| `docs/registry/business-state.md` | Cross-module boundary terms | BusinessStrategy |
| `docs/三元宇宙架构与模块说明.md` | Architecture-level terminology | Project-level |
| `tmv-whitepaper.md` | Vision-level concepts | CEO |

When terms conflict across layers, the source-of-truth order applies: whitepaper → project.md → tricompany.md → architecture doc → registry.

### Key TriMetaverse domains needing glossary discipline

| Domain | Current State | Priority |
|--------|--------------|----------|
| **TriMC runtime** | Soul/Memory/Context/Tool concepts need canonical terms | HIGH — active development |
| **IPD workflow** | Stage names, artifact names, role handoff terms | HIGH — under active use |
| **TriModel providers** | Provider/Model/Adapter/Endpoint terminology | MEDIUM — Option B future |
| **Service domains** | Per-module domain terms | LOW — per-module, lazy creation |

### ADR candidates already identified

Existing decisions that should have ADRs (from BusinessStrategy CARRY-005):
- **D3**: Infrastructure modules first order (TriDeployment/TriTest/TriModel before product modules)
- **D4**: TriModel multi-provider = Option B (single DeepSeek, reserved interface)
- **TriMC architecture**: Claude Code 2.1.88 restored-src baseline, TypeScript agent loop, Go rewrite at commercial milestone
- **演练场统一**: Copilot CLI → Claude Code CLI migration path
