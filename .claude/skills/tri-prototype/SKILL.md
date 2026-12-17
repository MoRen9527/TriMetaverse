---
name: tri-prototype
description: Build throwaway prototypes to answer design questions — logic prototypes (terminal TUI for state machines) or UI prototypes (variant switcher for page designs). Used by CTO (小狄) and CPO (小乔) during DESIGNING stage to validate assumptions before committing to spec.
disable-model-invocation: true
---

# Tri-Prototype

A prototype is **throwaway code that answers a question**. The question decides the shape.

> **吸收来源**：参考 `mattpocock/skills` → `prototype/SKILL.md`（27 行）+ `LOGIC.md`（79 行）+ `UI.md`（112 行），MIT 协议。TriMetaverse 适配增加 TypeScript/Node.js 技术栈映射与 IPD DESIGNING 阶段定位。

## Stage Scope

**DESIGNING.** Prototypes run during design exploration — *before* `tri-to-spec` finalizes the unified spec. A prototype validates or invalidates assumptions so the spec is grounded in tested behaviour, not speculation. For logic questions, the prototype's validated reducer/state-machine lifts into the real module. For UI questions, the winning variant informs the spec's UX direction.

## Upstream / Downstream

| Direction | Skill | Relationship |
|-----------|-------|-------------|
| Upstream | `tri-grill-docs` | Product intake summary may flag design questions needing prototype validation |
| Upstream | `tri-codebase-design` | Seam and interface design vocabulary used when scoping the prototype's module boundary |
| Downstream | `tri-to-spec` | Validated prototype findings feed into CTO Implementation Decisions and CPO User Stories |
| Downstream | `tri-tdd` | Prototype's validated logic module can seed the first red-green test cycle |

## Pick a branch

Identify which question is being answered — from the user's prompt, the surrounding code, or by asking if the user is around:

- **"Does this logic / state model feel right?"** → [LOGIC.md](LOGIC.md). Build a tiny interactive terminal app that pushes the state machine through cases that are hard to reason about on paper.
- **"What should this look like?"** → [UI.md](UI.md). Generate several radically different UI variations on a single route, switchable via a URL search param and a floating bottom bar.

The two branches produce very different artifacts — getting this wrong wastes the whole prototype. If the question is genuinely ambiguous and the user isn't reachable, default to whichever branch better matches the surrounding code (a backend module → logic; a page or component → UI) and state the assumption at the top of the prototype.

## Rules that apply to both

1. **Throwaway from day one, and clearly marked as such.** Locate the prototype code close to where it will actually be used (next to the module or page it's prototyping for) so context is obvious — but name it so a casual reader can see it's a prototype, not production. For throwaway UI routes, obey whatever routing convention the project already uses; don't invent a new top-level structure.
2. **One command to run.** Whatever the project's existing task runner supports — `pnpm <name>`, `python <path>`, `bun <path>`, etc. The user must be able to start it without thinking.
3. **No persistence by default.** State lives in memory. Persistence is the thing the prototype is _checking_, not something it should depend on. If the question explicitly involves a database, hit a scratch DB or a local file with a clear "PROTOTYPE — wipe me" name.
4. **Skip the polish.** No tests, no error handling beyond what makes the prototype _runnable_, no abstractions. The point is to learn something fast.
5. **Surface the state.** After every action (logic) or on every variant switch (UI), print or render the full relevant state so the user can see what changed.
6. **Capture it when done.** Fold any validated decision into the real code, then capture the prototype itself as a **primary source**: commit it to a throwaway branch, out of main, and leave a context pointer to that branch on the implementation issue. Capture the answer too — the verdict and the question it settled — in the issue or a commit. The main branch keeps only the validated decision.

## TriMetaverse Context

### Technology stack defaults

| Prototype type | Runtime | Framework | Notes |
|---------------|---------|-----------|-------|
| Logic (TUI) | Node.js + TypeScript | `readline` (stdlib) or `blessed` | Match the module's TypeScript config |
| UI (web) | Vite + React + TypeScript | TailwindCSS (preferred) | Match Tride/TriPilot frontend stack |

### When to prototype in TriMetaverse

| Scenario | Branch | Example |
|----------|--------|---------|
| TriMC Soul Loader state transitions | Logic | "Does this soul loading sequence handle partial injection failures correctly?" |
| TriMC Context Builder assembly logic | Logic | "Can the context assembler correctly merge soul + memory + tool contexts without conflicts?" |
| TriPilot dashboard layout | UI | "What should the agent monitoring dashboard look like?" |
| Tride tool configuration panel | UI | "Explore 3 variants for the tool enable/disable UI" |
| TriStaciss request/response pipeline | Logic | "Does the Anthropic-compatible message pipeline handle streaming edge cases?" |
| IPD workflow state machine | Logic | "Does the stage transition model prevent illegal stage jumps?" |

### Throwaway branch convention

TriMetaverse prototype branches follow: `prototype/<module>-<question-slug>`

Example: `prototype/trimc-soul-loader-partial-injection`

The branch exists only to preserve the prototype as a primary source. It is never merged to main. The validated decision (reducer logic, UI component, or design choice) is folded into main separately.
