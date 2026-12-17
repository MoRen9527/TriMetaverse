---
name: tri-code-review
description: Two-axis code review — Standards (does the code follow documented conventions?) and Spec (does it implement what was asked for?). Used by CTO (小狄) during VERIFY-INTEGRATION stage, or standalone on any branch/diff against a fixed point.
disable-model-invocation: true
---

# Tri-Code-Review

Two-axis review of the diff between `HEAD` and a fixed point:

- **Standards** — does the code conform to this project's documented coding standards?
- **Spec** — does the code faithfully implement the originating spec / handoff / ticket?

Both axes are deliberately separate. A change can pass one and fail the other — reporting them side by side stops either from masking the other.

## Stage Scope

**VERIFY-INTEGRATION.** Runs after `tri-implement` (or `tri-tdd` cycles) produces code changes. The review gate before merging or handing off to QA. Can also be invoked standalone on any branch, WIP diff, or when the user asks "review this."

## Upstream / Downstream

| Direction | Skill | Relationship |
|-----------|-------|-------------|
| Upstream | `tri-to-spec` | The unified spec is the primary Spec-axis source — review checks each requirement against implemented behaviour |
| Upstream | `tri-tdd` | Tests produced by the red-green loop are evidence for the Spec axis; anti-patterns flagged in review |
| Downstream | `tri-diagnosing-bugs` | If review finds a bug (not just a style violation), hand off to the diagnosis loop |
| Downstream | `tri-implement` | Review findings may trigger a re-implement cycle on specific tickets |

## Process

### 1. Pin the fixed point

Whatever the user says is the fixed point — a commit SHA, branch name, tag, `main`, `HEAD~3`, etc. If they didn't specify one, ask.

Capture the diff command: `git diff <fixed-point>...HEAD` (three-dot, comparison against the merge-base). Also list commits: `git log <fixed-point>..HEAD --oneline`.

Confirm the fixed point resolves (`git rev-parse <fixed-point>`) and the diff is non-empty. Fail here on a bad ref or empty diff — don't proceed.

### 2. Identify the spec source

Look for the originating spec, in this order:

1. **Handoff document** — `tri-handoff` output in the session's temp directory, referenced in conversation context.
2. **Unified spec** — `tri-to-spec` output (`docs/specs/` or the session's working file).
3. **Tickets** — `tri-to-tickets` tracer-bullet breakdown, for per-ticket acceptance criteria.
4. **Commit message references** — issue IDs, ticket IDs, milestone markers in commit subjects.
5. If nothing is found, ask the user. If there is no spec, note this — the Spec axis will report "no spec available" and scope its findings to internal consistency.

### 3. Identify the standards sources

Anything in the repo that documents how code should be written:

- Module-level `AGENTS.md` or `CODING_STANDARDS.md`
- Project-level `CONTRIBUTING.md`
- `docs/registry/code-state.md` for module-level conventions
- ADRs in the area being touched (`docs/adr/` or module `docs/adr/`)

On top of whatever the repo documents, the Standards axis always carries the **smell baseline** — a fixed set of Fowler code smells (_Refactoring_, ch.3) that applies even when nothing is documented. Two rules bind it:

- **The repo overrides.** A documented repo standard always wins; where it endorses something the baseline would flag, suppress the smell.
- **Always a judgement call.** Each smell is a labelled heuristic, never a hard violation — and skip anything tooling already enforces.

Each smell reads *what it is* → *how to fix*; match it against the diff:

- **Mysterious Name** — a function, variable, or type whose name doesn't reveal what it does or holds. → rename it; if no honest name comes, the design's murky.
- **Duplicated Code** — the same logic shape appears in more than one hunk or file in the change. → extract the shared shape, call it from both.
- **Feature Envy** — a method that reaches into another object's data more than its own. → move the method onto the data it envies.
- **Data Clumps** — the same few fields or params keep travelling together (a type wanting to be born). → bundle them into one type, pass that.
- **Primitive Obsession** — a primitive or string standing in for a domain concept that deserves its own type. → give the concept its own small type.
- **Repeated Switches** — the same `switch`/`if`-cascade on the same type recurs across the change. → replace with polymorphism, or one map both sites share.
- **Shotgun Surgery** — one logical change forces scattered edits across many files in the diff. → gather what changes together into one module.
- **Divergent Change** — one file or module is edited for several unrelated reasons. → split so each module changes for one reason.
- **Speculative Generality** — abstraction, parameters, or hooks added for needs the spec doesn't have. → delete it; inline back until a real need shows.
- **Message Chains** — long `a.b().c().d()` navigation the caller shouldn't depend on. → hide the walk behind one method on the first object.
- **Middle Man** — a class or function that mostly just delegates onward. → cut it, call the real target direct.
- **Refused Bequest** — a subclass or implementer that ignores or overrides most of what it inherits. → drop the inheritance, use composition.

### 4. Run the two axes

In copilot-host, run both axes **sequentially** in the same context — the diff is read once and reviewed against both lenses. In TriMC, the axes can run as parallel sub-agents.

**Standards axis** — review the diff for:

1. Violations of each documented standard (cite the file + rule).
2. Baseline smell matches (name the smell, quote the hunk).
3. Distinguish hard violations from judgement calls: documented-standard breaches can be hard; baseline smells are always judgement calls, and a documented repo standard overrides the baseline.
4. Skip anything tooling already enforces (linter, formatter, type checker).

**Spec axis** — review the diff for:

1. Requirements the spec asked for that are missing or partial — quote the spec line.
2. Behaviour in the diff that wasn't asked for (scope creep) — quote the offending code.
3. Requirements that look implemented but where the implementation appears wrong — explain why.
4. If the spec is missing, skip this axis and note it in the final report.

### 5. Report

Present findings under `## Standards` and `## Spec` headings. Do not merge or re-rank findings across axes — they are deliberately separate.

End with a one-line summary per axis: total findings, and the single worst issue within each axis (if any). Don't pick a winner across axes.

## TriMetaverse Context

### Multi-module review

When the diff spans multiple TriMetaverse modules:

- **Standards axis** checks each module against its own documented conventions. Module A's standards don't govern Module B's code.
- **Spec axis** checks cross-module requirements: does the integration match what the spec describes? Missing glue code between modules is a Spec finding.

### No GitHub PRs in copilot-host

TriMetaverse's copilot-host environment has no GitHub issue tracker or PR workflow. Spec sources are handoff documents, unified specs, and ticket breakdowns — not external issue references. If a commit message references an external issue, treat it as informational only; the primary spec source is within the repository.

### Review gate

`tri-code-review` is the **approval gate** before merging or handing off. A clean review (no hard Standards violations, no missing Spec requirements) means the change is ready. Findings categorised as judgement calls are advisory — the CTO decides whether to act on them.

## Why Two Axes

A change can pass one axis and fail the other:

- Code that follows every standard but implements the wrong thing → **Standards pass, Spec fail.**
- Code that does exactly what the spec asked but breaks the project's conventions → **Spec pass, Standards fail.**

Reporting them separately stops one axis from masking the other — and prevents the common failure mode where a technically clean implementation gets merged despite missing half the requirements.
