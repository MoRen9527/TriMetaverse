---
name: tri-research
description: Investigate a question against TriMetaverse primary sources and capture findings to a Markdown research note. Used by all roles during any IPD stage when a design question needs documented research before committing to a decision.
disable-model-invocation: true
---

# Tri-Research

Spin up a **background agent** to research a question, so you keep working while it reads. The output is a single Markdown research note committed to the repository — a cited primary source that downstream skills (tri-to-spec, tri-grill-docs, tri-domain-modeling) can reference.

> **吸收来源**：参考 `mattpocock/skills` → `research/SKILL.md`（13 行），MIT 协议。TriMetaverse 适配增加主源定义、输出路径约定和 IPD 阶段映射。

## Stage Scope

**Cross-cutting.** Research can be needed at any IPD stage — DISCOVERY (market/competitor research), INTELLIGENCE (product intake background), DESIGNING (technical feasibility), IMPLEMENTING (library/API evaluation). The research note becomes a primary source for the stage that commissioned it.

## Upstream / Downstream

| Direction | Skill | Relationship |
|-----------|-------|-------------|
| Upstream | `tri-grill-docs` | Product intake may surface questions needing background research |
| Upstream | `tri-grill-me` | CEO/CPO interviews may identify knowledge gaps to fill |
| Downstream | `tri-to-spec` | Research notes feed into spec's Background and Technical Context sections |
| Downstream | `tri-domain-modeling` | Research findings may introduce new domain terms for CONTEXT.md |
| Downstream | `tri-codebase-design` | Technical research informs seam/adapter decisions |

## Process

### 1. Receive the question

The user gives a research question. If the question is vague, ask one clarifying round: "Do you mean X or Y?" — but don't grill past one round. A fuzzy question that takes two rounds to sharpen should be routed to `tri-grill-me` first.

### 2. Spin up a background agent

Delegate the investigation to a background sub-agent. Give it:

- The exact question
- The primary source list below
- The output path convention
- The citation rule: every claim must trace back to a primary source

### 3. The agent's job

1. **Investigate against primary sources** — official docs, source code, specs, registry files, reference/ — not a secondary write-up of them. Follow every claim back to the source that owns it.
2. **Write findings to a single Markdown file**, citing each claim's source.
3. **Save it** to `docs/research/<YYYY-MM-DD>-<slug>.md`.

### 4. Hand back

When done, surface the research note path and a one-paragraph summary. The user decides whether to fold findings into downstream artifacts.

## TriMetaverse Primary Sources

In priority order:

| Tier | Source | What it owns |
|------|--------|-------------|
| 1 — Vision | `tmv-whitepaper.md` | Core concepts, business model, universe rules |
| 1 — Vision | `project.md` | Project-level architecture and module boundaries |
| 1 — Vision | `tricompany.md` | Company governance and role definitions |
| 2 — Architecture | `docs/三元宇宙架构与模块说明.md` | Module map, reference layer, absorption chain |
| 2 — Architecture | `docs/registry/business-state.md` | Cross-module boundaries, CARRY decisions, experiment scope |
| 3 — Module | `<module>/AGENTS.md` | Module-level agent instructions and conventions |
| 3 — Module | `<module>/README.md` | Module overview and status |
| 3 — Module | `<module>/CONTEXT.md` | Domain glossary for the module |
| 4 — Registry | `docs/registry/code-state.md` | Code structure and health |
| 4 — Registry | `docs/registry/product-state.md` | Product feature inventory |
| 4 — Registry | `<module>/docs/registry/` | Module-level registry files |
| 5 — Source | `<module>/src/` | Actual code (for implementation questions) |
| 5 — Source | `reference/` | Absorbed reference implementations |
| 6 — External | Official docs of dependencies | Only when TriMetaverse sources are silent |

When sources conflict, the tier order applies: tier 1 overrides tier 2, etc.

## Output Convention

Research notes live in `docs/research/`:

```
docs/research/
├── 2026-07-11-deepseek-api-streaming.md
├── 2026-07-10-claude-code-agent-loop.md
└── 2026-07-09-tri-model-provider-interface.md
```

### Research note template

```markdown
# <Question as title>

**Date**: YYYY-MM-DD
**Commissioned by**: <role>
**Stage**: <IPD stage>

## Question

<The exact question being investigated.>

## Findings

### <Finding heading>

<Claim, with inline citation to source path + line or section.>

### <Another finding>

<Claim with citation.>

## Sources

- `<path/to/source>` — <what was found here>
- `<path/to/another>` — <what was found here>

## Open Questions

- <Anything the research raised but didn't answer — candidates for a follow-up research note>
```

## Anti-patterns

- **Don't use secondary sources as authorities.** A blog post about DeepSeek is not primary — the DeepSeek API docs are. A comment in a GitHub issue about TriMC is not primary — `TriMC/src/` is.
- **Don't write a novel.** Research notes are reference documents, not essays. One finding per heading, one citation per claim.
- **Don't skip the "Open Questions" section.** Research that raises no new questions probably wasn't deep enough.
- **Don't batch unrelated questions into one note.** One question, one research note.

## TriMetaverse Adaptation Notes

### No internet access in copilot-host

The copilot-host environment has no general internet access. Research is scoped to **local repository primary sources** — docs, registries, source code, vendor snapshots, and reference implementations already in the repo. External dependency docs must be pre-vendored into `reference/` or `vendor/` before they can be researched.

### When to research vs. when to grill

| Scenario | Use |
|----------|-----|
| "What does the DeepSeek streaming API expect?" | `tri-research` — read vendored API docs |
| "Should our soul loader support partial injection?" | `tri-grill-me` — this is a design decision, not a fact-finding question |
| "How does Claude Code's agent loop dispatch tools?" | `tri-research` — read `reference/claude-code/` source |
| "What should the TriMC context builder output look like?" | `tri-domain-modeling` + `tri-grill-me` — domain modeling question |
