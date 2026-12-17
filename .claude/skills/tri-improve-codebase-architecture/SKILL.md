---
name: tri-improve-codebase-architecture
description: Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick. Uses tri-codebase-design vocabulary and tri-domain-modeling CONTEXT.md. Used by CTO (小狄) during DESIGNING/IMPLEMENTING stages.
disable-model-invocation: true
---

# Tri-Improve-Codebase-Architecture

Surface architectural friction and propose **deepening opportunities** — refactors that turn shallow modules into deep ones. The aim is testability and AI-navigability.

> **吸收来源**：参考 `mattpocock/skills` → `improve-codebase-architecture/SKILL.md`（67 行）+ `HTML-REPORT.md`（124 行），MIT 协议。TriMetaverse 适配：`/` slash command → skill invocation；sub-agent 探索适配 copilot-host task tool；HTML 报告适配 Windows `%TEMP%`；grilling 映射到 `tri-grill-me`；domain modeling 映射到 `tri-domain-modeling`。

## Stage Scope

**DESIGNING / IMPLEMENTING.** Architecture improvement is DESIGNING work — you're redesigning module interfaces and seams. When the deepening is chosen and specified, implementation follows in IMPLEMENTING. This skill bridges both: explore and propose in DESIGNING, execute in IMPLEMENTING.

## Upstream / Downstream

| Direction | Skill | Relationship |
|-----------|-------|-------------|
| Upstream | `tri-codebase-design` | **Required prerequisite.** All architecture vocabulary (module, interface, seam, adapter, depth, leverage, locality) comes from here. DEEPENING.md's dependency categories and seam discipline apply. |
| Upstream | `tri-domain-modeling` | CONTEXT.md provides domain names for good seams; ADRs record decisions this skill should not re-litigate |
| Downstream | `tri-grill-me` | Grilling loop (Step 3) uses tri-grill-me for structured design interviews |
| Downstream | `tri-domain-modeling` | New domain terms surfaced during deepening feed back into CONTEXT.md |
| Downstream | `tri-tdd` | Deepened modules need new tests at the new interface — tri-tdd covers test placement |
| Related | `tri-to-spec` | A chosen deepening candidate may warrant a unified spec before implementation |

## Vocabulary

This skill is built on the shared design vocabulary from `tri-codebase-design`. Use these terms exactly in every suggestion — don't drift into "component," "service," "API," or "boundary."

| Term | Definition |
|------|-----------|
| **Module** | Anything with an interface and an implementation |
| **Interface** | Everything a caller must know to use the module correctly |
| **Implementation** | What's inside a module, its body of code |
| **Depth** | Leverage at the interface: behaviour per unit of interface |
| **Seam** | Where a module's interface lives (Feathers) |
| **Adapter** | A concrete thing that satisfies an interface at a seam |
| **Leverage** | What callers get from depth |
| **Locality** | What maintainers get from depth |

Apply these principles from `tri-codebase-design`:
- **The deletion test.** Imagine deleting the module. If complexity vanishes, it was a pass-through. If complexity reappears across N callers, it was earning its keep.
- **The interface is the test surface.** Callers and tests cross the same seam.
- **One adapter means a hypothetical seam. Two adapters means a real one.**
- **Depth is a property of the interface, not the implementation.**

## Process

### 1. Explore

Read the project's domain glossary (`CONTEXT.md`) and any ADRs in the area you're touching first.

Then use the task tool with `subagent_type=Explore` to walk the codebase. Don't follow rigid heuristics — explore organically and note where you experience friction:

- Where does understanding one concept require bouncing between many small modules?
- Where are modules **shallow** — interface nearly as complex as the implementation?
- Where have pure functions been extracted just for testability, but the real bugs hide in how they're called (no **locality**)?
- Where do tightly-coupled modules leak across their seams?
- Which parts of the codebase are untested, or hard to test through their current interface?

Apply the **deletion test** to anything you suspect is shallow: would deleting it concentrate complexity, or just move it? A "yes, concentrates" is the signal you want.

### 2. Present candidates as an HTML report

Write a self-contained HTML file to the OS temp directory so nothing lands in the repo. On Windows, use `$env:TEMP`; fall back to `C:\Temp`. Write to `<tmpdir>\architecture-review-<timestamp>.html` so each run gets a fresh file. Open it for the user — `start <path>` on Windows — and tell them the absolute path.

The report uses **Tailwind via CDN** for layout and styling, and **Mermaid via CDN** for diagrams where a graph/flow/sequence reliably communicates the structure. Mix Mermaid with hand-crafted CSS/SVG visuals — use Mermaid when relationships are graph-shaped (call graphs, dependencies, sequences), and hand-built divs/SVG when you want something more editorial (mass diagrams, cross-sections, collapse animations). Each candidate gets a **before/after visualisation**. Be visual.

For each candidate, render a card with:

- **Files** — which files/modules are involved
- **Problem** — why the current architecture is causing friction
- **Solution** — plain English description of what would change
- **Benefits** — explained in terms of locality and leverage, and how tests would improve
- **Before / After diagram** — side-by-side, custom-drawn, illustrating the shallowness and the deepening
- **Recommendation strength** — one of `Strong`, `Worth exploring`, `Speculative`, rendered as a badge

End the report with a **Top recommendation** section: which candidate you'd tackle first and why.

**Use CONTEXT.md vocabulary for the domain, and the tri-codebase-design vocabulary for the architecture.** If `CONTEXT.md` defines "Order," talk about "the Order intake module" — not "the FooBarHandler," and not "the Order service."

**ADR conflicts**: if a candidate contradicts an existing ADR, only surface it when the friction is real enough to warrant revisiting the ADR. Mark it clearly in the card (e.g. a warning callout: _"contradicts ADR-0007 — but worth reopening because…"_). Don't list every theoretical refactor an ADR forbids.

See [HTML-REPORT.md](HTML-REPORT.md) for the full HTML scaffold, diagram patterns, and styling guidance.

Do NOT propose interfaces yet. After the file is written, ask the user: "Which of these would you like to explore?"

### 3. Grilling loop

Once the user picks a candidate, run `tri-grill-me` to walk the design tree with them — constraints, dependencies, the shape of the deepened module, what sits behind the seam, what tests survive.

Side effects happen inline as decisions crystallize — run `tri-domain-modeling` to keep the domain model current as you go:

- **Naming a deepened module after a concept not in `CONTEXT.md`?** Add the term to `CONTEXT.md`. Create the file lazily if it doesn't exist.
- **Sharpening a fuzzy term during the conversation?** Update `CONTEXT.md` right there.
- **User rejects the candidate with a load-bearing reason?** Offer an ADR, framed as: _"Want me to record this as an ADR so future architecture reviews don't re-suggest it?"_ Only offer when the reason would actually be needed by a future explorer to avoid re-suggesting the same thing — skip ephemeral reasons ("not worth it right now") and self-evident ones.
- **Want to explore alternative interfaces for the deepened module?** Use `tri-codebase-design`'s DESIGN-IT-TWICE parallel sub-agent pattern.

## TriMetaverse Context

### Exploration in copilot-host

On copilot-host, the task tool replaces the reference's Agent tool. Use `subagent_type=Explore` to walk the codebase. The tool has read access to all repository files — no GitHub API, no issue tracker, no PR diff. Focus exploration on the repository file tree.

### HTML report on Windows

- Temp directory: `$env:TEMP` (typically `C:\Users\<user>\AppData\Local\Temp`)
- Open command: `Invoke-Item <path>` or `start <path>`
- Tailwind and Mermaid CDNs are loaded at report-open time — no network needed at generation time

### Deepening candidates in TriMetaverse

Current known candidates (from `tri-codebase-design/DEEPENING.md`):

- **TriMC Context Builder + Tool Gater** — overlapping responsibilities, candidate for deepening into a single Execution Context module. Category: in-process (both are pure computation modules within TriMC).

### BusinessStrategy constraints

- **Infrastructure modules first** (CARRY-005 D3): prioritize deepening candidates in TriDeployment, TriTest, TriModel over product-facing modules.
- **Single-model provider** (CARRY-005 D4): the TriModel provider seam has only one adapter (DeepSeek). Don't propose deepening at that seam until a second provider materializes — it's a hypothetical seam.
- **TriMC is the unified runtime surface**: deepening behind TriMC's orchestration interface gives maximum leverage — all service domains benefit.

### Dependency category mapping

| Category | TriMetaverse Example |
|----------|---------------------|
| In-process | TriMC Context Builder, Tool Gater, registry parsers |
| Local-substitutable | SQLite session DB (in-memory stand-in available) |
| Remote but owned | TriMC → service domain HTTP adapters; TriStaciss API |
| True external | DeepSeek API (via TriStaciss), blockchain RPCs |
