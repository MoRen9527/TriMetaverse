---
name: tri-implement
description: Implementation execution framework — the CODING phase skill. Picks up tickets from tri-to-tickets, executes through the tri-tdd red-green-refactor loop, validates with typechecking, and commits. Used by CTO (小狄) during the CODING stage. Gates to tri-code-review at VERIFY-INTEGRATION.
disable-model-invocation: true
---

# Tri-Implement

The implementation execution framework for the CODING phase. This is not a thin coordinator — it is the discipline that turns tickets into working, tested, reviewable code. Every implementation cycle runs through: pick → red-green → typecheck → commit → next.

## Stage Scope

**CODING.** Activated after `tri-to-tickets` produces a tracer-bullet ticket breakdown. The skill runs ticket-by-ticket through the implementation cycle. Gates to `tri-code-review` at VERIFY-INTEGRATION. Also invoked standalone when the user asks to "implement this" with a spec or handoff in context.

## Upstream / Downstream

| Direction | Skill | Relationship |
|-----------|-------|-------------|
| Upstream | `tri-to-tickets` | Provides the ticket breakdown — tri-implement works through it ticket by ticket |
| Upstream | `tri-to-spec` | The unified spec is the ultimate truth for what each ticket must deliver |
| Downstream | `tri-tdd` | The red-green-refactor loop is the primary methodology for producing implementation code — invoked within each ticket cycle |
| Downstream | `tri-code-review` | After all tickets are implemented, the full diff enters two-axis review |
| Downstream | `tri-diagnosing-bugs` | If a ticket's implementation reveals unexpected behaviour, hand off for diagnosis |

## The Implementation Cycle

For each ticket in the tracer-bullet breakdown, run this cycle. Do not batch tickets — one ticket, one cycle, one commit.

### 1. Pick the next ticket

Work through tickets in the order `tri-to-tickets` specified. The tracer-bullet order encodes dependency chains — respect it. Skip a ticket only if its dependency tickets aren't done yet.

Before starting, read the ticket aloud: what it asks for, where in the codebase it touches, what the acceptance criteria are.

### 2. Red — write the failing test

Invoke `tri-tdd` Phase 1 (Red). Write the test **before** the implementation line:

- Find or create the correct test file in the module's test directory.
- Name the test after the ticket's acceptance criterion — the test name is the specification.
- Assert the **public interface**, not implementation internals.
- Run the test. Confirm it fails for the right reason (the feature isn't built yet), not a setup error.

If no correct test seam exists for this ticket, note it explicitly. Implement without TDD but flag the missing seam — it becomes a Phase 6 finding for `tri-code-review` or `tri-diagnosing-bugs` post-mortem.

### 3. Green — write the minimal implementation

Write the **minimum code** that makes the test pass. No more.

- Implement at the correct module boundary — respect module ownership and interface contracts.
- Use the module's existing patterns, types, and conventions — consult the module's `AGENTS.md` and registry.
- If the implementation needs a new dependency or cross-module call, justify it in the commit message.
- Run only this ticket's test file — keep the feedback loop tight.

### 4. Refactor — clean without changing behaviour

With green tests as safety net:

- Remove duplication introduced in the green step.
- Improve names to match the module's domain language.
- Inline abstractions that turned out unnecessary.
- Run the test file again after each refactor step — stay green.

The refactor step is bounded: it touches only what this ticket introduced or what the ticket's change made obviously wrong nearby. Do not refactor unrelated code — open a separate ticket.

### 5. Typecheck

Run the module's type checker on the changed files. Fix type errors before committing. A red typecheck is not "done."

In copilot-host, use whatever typechecking the language provides (`tsc --noEmit`, `mypy`, `cargo check`, etc.). If the module has no typechecking configured, note it but proceed.

### 6. Commit

One commit per ticket. Commit message format:

```
<imperative verb> <what> — <ticket reference>

<1–2 lines of rationale if the implementation is non-obvious>

Ref: <tri-to-tickets ticket ID>
Spec: <tri-to-spec requirement reference if applicable>
```

- Commit the test and implementation together — never separate them. A future `git bisect` should land on a commit where the feature works and is tested.
- If the ticket was implemented without TDD (no seam), note that in the commit body.
- Push or stay local — follow the project's branch convention.

### 7. Next ticket

Repeat from step 1 until all tickets are done or the user halts.

## Multi-Ticket Situations

### Ticket depends on another ticket's implementation

If ticket B needs code from ticket A that isn't committed yet, either:

1. **Commit A first** (preferred) — finish A's cycle fully, then start B.
2. **Stub the dependency** — if A is blocked, write a minimal stub in B that satisfies the interface and flag it with `// TODO: replace when ticket-A lands`. The stub must be obvious and searchable.

### Ticket reveals a spec ambiguity

Stop. The spec is upstream truth. If the ticket's requirements don't match the spec, or the spec is silent on a detail the ticket needs:

1. Note the ambiguity — quote the spec line and the ticket's requirement.
2. Ask the user or CPO to clarify. Do not guess.
3. If the user says "proceed," implement the most conservative interpretation and flag it in the commit message.

### Ticket scope creeps

If the implementation naturally requires more than the ticket described, don't silently expand. Either:

1. **Split the ticket** — implement what the ticket asked for, commit, then create a follow-up for the extra work.
2. **Ask** — if splitting is artificial, ask the user whether to expand scope.

## Completion Gate

When all tickets are implemented:

1. Run the **full test suite** once — not just the ticket test files. Catch regressions.
2. Confirm all commits are on the branch and pushed (if applicable).
3. Hand off to `tri-code-review` with the fixed point set to the branch point (typically `main` or the feature branch parent).

Do not hand off to review with uncommitted changes or failing tests.

## TriMetaverse Context

### Multi-module implementation

When tickets span multiple TriMetaverse modules:

- **One commit per module per ticket** — if a single ticket touches two modules, commit each module's changes separately so `git log <module-path>` tells a clean story.
- **Interface contracts first** — if tickets A and B cross a module boundary, implement the interface change first (the contract), then the consumers.
- **Each module's standards apply** — standards axis in tri-code-review checks each module independently.

### No CI in copilot-host

There is no automated CI pipeline. The typecheck and full test suite run are the CTO's responsibility before handing off to tri-code-review. Treat them as mandatory gates.

### Spec chain traceability

Every commit must trace back to the spec chain: `tri-handoff` → `tri-to-spec` → `tri-to-tickets` → commit. This traceability is what makes tri-code-review's Spec axis possible — the reviewer traces each commit to its originating requirement.

### Relationship with tri-tdd

`tri-tdd` is the **methodology tool** for the red-green-refactor loop. `tri-implement` is the **execution framework** that invokes it. Think of it as: tri-implement runs the cycle; tri-tdd provides the red-green-refactor discipline within steps 2–4. When a ticket has no test seam, tri-implement proceeds without tri-tdd but flags the gap.

## Why a Framework, Not a Coordinator

A thin coordinator ("run tdd, then typecheck, then review") assumes the agent already knows how to implement. The framework exists because:

- **Ticket-by-ticket discipline** prevents scope creep and keeps each commit reviewable.
- **Red-green-refactor per ticket** ensures every ticket produces test + code together, bisectable.
- **Typecheck gate per ticket** catches errors before they accumulate across tickets.
- **Commit format** encodes the spec chain — tri-code-review's Spec axis depends on it.
- **Completion gate** (full test suite before review) catches cross-ticket regressions.

Without the framework, implementation degrades into "write a bunch of code and commit once" — unreviewable, untestable, and untraceable.
