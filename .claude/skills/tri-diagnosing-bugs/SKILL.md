---
name: tri-diagnosing-bugs
description: Six-phase diagnosis loop for hard bugs and performance regressions. Used by CTO (小狄) during the REDTEAM stage — disciplined hypothesis formation, feedback loop construction, instrumentation, and post-mortem. Also serves downstream from tri-code-review findings.
disable-model-invocation: true
---

# Tri-Diagnosing-Bugs

A disciplined six-phase methodology for diagnosing hard bugs. Each phase gates the next — skip only when explicitly justified.

## Stage Scope

**REDTEAM.** Runs after `tri-code-review` surfaces bugs or when the user reports something broken, throwing, failing, or slow. Diagnosis feeds into the fix cycle (typically `tri-tdd` or `tri-implement` for the fix itself).

## Upstream / Downstream

| Direction | Skill | Relationship |
|-----------|-------|-------------|
| Upstream | `tri-code-review` | Review findings that identify bugs (not style issues) are the primary discovery source for this skill |
| Upstream | `tri-tdd` | Failing tests from the red-green cycle may reveal unexpected behaviour needing diagnosis |
| Downstream | `tri-tdd` | The minimised repro from Phase 2 becomes the failing test for the fix cycle |
| Downstream | `tri-implement` | Once root cause is identified, implementation proceeds on the actual fix |
| Downstream | `tri-code-review` | Fixed code re-enters review to verify the fix doesn't break Standards or Spec |
| Downstream | `tri-improve-codebase-architecture` (Wave 3) | Phase 6 architectural recommendations hand off here |

## Process

### Phase 1 — Build a feedback loop

**This is the skill.** Everything else is mechanical. If you have a **tight** pass/fail signal for the bug — one that goes red on _this_ bug — you will find the cause. Without one, no amount of staring at code will save you.

Spend disproportionate effort here. **Be aggressive. Be creative. Refuse to give up.**

#### Ways to construct one — try them in roughly this order

1. **Failing test** at whatever seam reaches the bug — unit, integration, e2e.
2. **Curl / HTTP script** against a running dev server.
3. **CLI invocation** with a fixture input, diffing stdout against a known-good snapshot.
4. **Headless browser script** (Playwright / Puppeteer) — drives the UI, asserts on DOM/console/network.
5. **Replay a captured trace.** Save a real network request / payload / event log to disk; replay it through the code path in isolation.
6. **Throwaway harness.** Spin up a minimal subset of the system (one service, mocked deps) that exercises the bug code path with a single function call.
7. **Property / fuzz loop.** If the bug is "sometimes wrong output", run 1000 random inputs and look for the failure mode.
8. **Bisection harness.** If the bug appeared between two known states (commit, dataset, version), automate "boot at state X, check, repeat" so you can `git bisect run` it.
9. **Differential loop.** Run the same input through old-version vs new-version (or two configs) and diff outputs.
10. **HITL bash script.** Last resort. If a human must click, drive _them_ with a structured script so the loop is still structured. Captured output feeds back to you.

Build the right feedback loop, and the bug is 90% fixed.

#### Tighten the loop

Treat the loop as a product. Once you have _a_ loop, **tighten** it:

- Can I make it faster? (Cache setup, skip unrelated init, narrow the test scope.)
- Can I make the signal sharper? (Assert on the specific symptom, not "didn't crash".)
- Can I make it more deterministic? (Pin time, seed RNG, isolate filesystem, freeze network.)

A 30-second flaky loop is barely better than no loop; a 2-second deterministic one is tight — a debugging superpower.

#### Non-deterministic bugs

The goal is not a clean repro but a **higher reproduction rate**. Loop the trigger 100×, parallelise, add stress, narrow timing windows, inject sleeps. A 50%-flake bug is debuggable; 1% is not — keep raising the rate until it's debuggable.

#### When you genuinely cannot build a loop

Stop and say so explicitly. List what you tried. Ask the user for: (a) access to whatever environment reproduces it, (b) a captured artifact (HAR file, log dump, core dump, screen recording with timestamps), or (c) permission to add temporary production instrumentation. Do **not** proceed to hypothesise without a loop.

#### Completion criterion — a tight loop that goes red

Phase 1 is done when the loop is **tight** and **red-capable**: you can name **one command** that you have **already run at least once** (paste the invocation and its output), and that is:

- [ ] **Red-capable** — it drives the actual bug code path and asserts the **user's exact symptom**, so it can go red on this bug and green once fixed.
- [ ] **Deterministic** — same verdict every run (flaky bugs: a pinned, high reproduction rate, per above).
- [ ] **Fast** — seconds, not minutes.
- [ ] **Agent-runnable** — you can run it unattended.

If you catch yourself reading code to build a theory before this command exists, **stop — jumping straight to a hypothesis is the exact failure this skill prevents.** No red-capable command, no Phase 2.

### Phase 2 — Reproduce + minimise

Run the loop. Watch it go red — the bug appears.

Confirm:

- [ ] The loop produces the failure mode the **user** described — not a different failure that happens to be nearby. Wrong bug = wrong fix.
- [ ] The failure is reproducible across multiple runs (or, for non-deterministic bugs, reproducible at a high enough rate to debug against).
- [ ] You have captured the exact symptom (error message, wrong output, slow timing) so later phases can verify the fix actually addresses it.

#### Minimise

Once it's red, shrink the repro to the **smallest scenario that still goes red**. Cut inputs, callers, config, data, and steps **one at a time**, re-running the loop after each cut — keep only what's load-bearing for the failure.

Why bother: a minimal repro shrinks the hypothesis space in Phase 3 (fewer moving parts left to suspect) and becomes the clean regression test in Phase 5.

Done when **every remaining element is load-bearing** — removing any one of them makes the loop go green.

Do not proceed until you have reproduced **and** minimised.

### Phase 3 — Hypothesise

Generate **3–5 ranked hypotheses** before testing any of them. Single-hypothesis generation anchors on the first plausible idea.

Each hypothesis must be **falsifiable**: state the prediction it makes.

> Format: "If \<X\> is the cause, then \<changing Y\> will make the bug disappear / \<changing Z\> will make it worse."

If you cannot state the prediction, the hypothesis is a vibe — discard or sharpen it.

**Show the ranked list to the user before testing.** They often have domain knowledge that re-ranks instantly, or know hypotheses they've already ruled out. Cheap checkpoint, big time saver. Don't block on it — proceed with your ranking if the user is AFK.

### Phase 4 — Instrument

Each probe must map to a specific prediction from Phase 3. **Change one variable at a time.**

Tool preference:

1. **Debugger / REPL inspection** if the env supports it. One breakpoint beats ten logs.
2. **Targeted logs** at the boundaries that distinguish hypotheses.
3. Never "log everything and grep".

**Tag every debug log** with a unique prefix, e.g. `[DEBUG-a4f2]`. Cleanup at the end becomes a single grep. Untagged logs survive; tagged logs die.

**Perf branch.** For performance regressions, logs are usually wrong. Instead: establish a baseline measurement (timing harness, profiler, query plan), then bisect. Measure first, fix second.

### Phase 5 — Fix + regression test

Write the regression test **before the fix** — but only if there is a **correct seam** for it.

A correct seam is one where the test exercises the **real bug pattern** as it occurs at the call site. If the only available seam is too shallow (single-caller test when the bug needs multiple callers, unit test that can't replicate the chain that triggered the bug), a regression test there gives false confidence.

**If no correct seam exists, that itself is the finding.** Note it. The codebase architecture is preventing the bug from being locked down. Flag this for Phase 6.

If a correct seam exists:

1. Turn the minimised repro into a failing test at that seam.
2. Watch it fail.
3. Apply the fix.
4. Watch it pass.
5. Re-run the Phase 1 feedback loop against the original (un-minimised) scenario.

### Phase 6 — Cleanup + post-mortem

Required before declaring done:

- [ ] Original repro no longer reproduces (re-run the Phase 1 loop)
- [ ] Regression test passes (or absence of seam is documented)
- [ ] All `[DEBUG-...]` instrumentation removed (grep the prefix)
- [ ] Throwaway prototypes deleted (or moved to a clearly-marked debug location)
- [ ] The hypothesis that turned out correct is stated in the commit message — so the next debugger learns

**Then ask: what would have prevented this bug?** If the answer involves architectural change (no good test seam, tangled callers, hidden coupling) hand off to `tri-improve-codebase-architecture` (Wave 3) with the specifics. Make the recommendation **after** the fix is in, not before — you have more information now than when you started.

## TriMetaverse Context

### copilot-host adaptation

In copilot-host, the feedback loop runs sequentially in a single context — no background sub-agents. The user is naturally part of the loop: Phase 3 hypothesis review leverages the user's domain knowledge directly, and Phase 1 HITL scripts (method 10) can drive the user through structured reproduction steps. In future TriMC, parallel loops and sub-agent bisection become available.

### Multi-module bugs

When a bug spans multiple TriMetaverse modules:

- Build the feedback loop at the **integration boundary** — where the two modules meet. A failing integration test is the ideal loop.
- Phase 3 hypotheses must account for cross-module state: check each module's registry and AGENTS.md for known coupling points.
- Phase 6 architectural recommendations should name the specific module boundary that failed.

### Bug source — no GitHub Issues

TriMetaverse's copilot-host environment has no issue tracker. Bug descriptions come from:

1. **tri-code-review findings** — the primary discovery source (Spec-axis "implementation appears wrong" findings)
2. **User report** — direct description of broken/throwing/failing/slow behaviour
3. **tri-tdd failing tests** — red tests that don't resolve with obvious fixes
4. **Conversation context** — bugs surfaced during implementation or testing

### Spec chain during diagnosis

When a bug relates to a spec requirement, trace the original intent through the spec chain: `tri-handoff` → `tri-to-spec` → `tri-to-tickets`. The bug may be in the code, or it may reveal an ambiguity in the spec itself — note this in Phase 6.

### No PRs — commit message post-mortem

Phase 6's post-mortem goes in the commit message (not a PR body). Format: a single sentence naming the root cause hypothesis that proved correct, plus any architectural flag. Example: `Root cause: race condition in session init (no mutex on shared map). Flag: no correct test seam — session init needs a testable boundary.`

## Why Six Phases

Jumping to a hypothesis without a feedback loop (Phase 1) is the most common debugging failure mode. The six-phase structure enforces:

1. **Tight loop first** — you cannot skip to "I think it's X" without a red-capable command.
2. **Reproduce + minimise** — ensures you're fixing the user's actual bug, not a nearby lookalike.
3. **Multiple hypotheses** — prevents anchoring on the first plausible idea.
4. **Instrument, don't guess** — each probe maps to a falsifiable prediction.
5. **Regression test before fix** — locks the bug down so it stays fixed.
6. **Post-mortem** — makes the root cause visible to the next debugger, and flags architectural debt.
