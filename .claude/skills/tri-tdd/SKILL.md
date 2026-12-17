---
name: tri-tdd
description: Test-driven development — red-green-refactor loop for building features or fixing bugs test-first. Used by CTO (小狄) during CODING and QA stages.
disable-model-invocation: true
---

# Tri-TDD

Test-driven development — the red → green loop — applied to the TriMetaverse multi-module monorepo. Every test is written **before** the implementation line that makes it pass. This skill is the reference for producing tests worth keeping: what a good test is, where tests go, the anti-patterns, and the rules of the loop.

When exploring the codebase, read `CONTEXT.md` (if it exists) so test names and interface vocabulary match the project's domain language, and respect ADRs in the area you're touching.

## What a good test is

Tests verify behaviour through **public interfaces**, not implementation details. Code can change entirely; tests shouldn't. A good test reads like a specification — "user can checkout with valid cart" tells you exactly what capability exists — and survives refactors because it doesn't care about internal structure.

See [tests.md](tests.md) for examples and [mocking.md](mocking.md) for mocking guidelines.

## Seams — where tests go

A **seam** is the public boundary you test at: the interface where you observe behaviour without reaching inside. Tests live at seams, never against internals.

**Test only at pre-agreed seams.** Before writing any test, write down the seams under test and confirm them with the user. No test is written at an unconfirmed seam. You can't test everything — agreeing the seams up front is how testing effort lands on the critical paths and complex logic instead of every edge case.

In the TriMetaverse multi-module context, seams typically live at:
- **Module boundary interfaces** — the public API one module exposes to another
- **CLI entry points** — TriMC commands a user or agent invokes
- **HTTP / WebSocket endpoints** — service-domain request/response contracts
- **Contract interfaces** — data models, schema validators, serialization boundaries

Ask: "What's the public interface, and which seams should we test?"

## Anti-patterns

- **Implementation-coupled** — mocks internal collaborators, tests private methods, or verifies through a side channel (querying the database instead of using the interface). The tell: the test breaks when you refactor but behaviour hasn't changed.
- **Tautological** — the assertion recomputes the expected value the way the code does (`expect(add(a, b)).toBe(a + b)`, a snapshot derived by hand the same way, a constant asserted equal to itself), so it passes by construction and can never disagree with the code. Expected values must come from an independent source of truth — a known-good literal, a worked example, the spec.
- **Horizontal slicing** — writing all tests first, then all implementation. Bulk tests verify _imagined_ behaviour: you test the _shape_ of things rather than user-facing behaviour, the tests go insensitive to real changes, and you commit to test structure before understanding the implementation. Work in **vertical slices** instead — one test → one implementation → repeat, each test a **tracer bullet** that responds to what the last cycle taught you.

## Rules of the loop

1. **Red before green.** Write the failing test first, then only enough code to pass it. Don't anticipate future tests or add speculative features.
2. **One slice at a time.** One seam, one test, one minimal implementation per cycle.
3. **Refactoring is not part of the loop.** It belongs to the review stage (use `tri-code-review`), not the red → green implementation cycle.

## TriMetaverse Context

### Test execution

Tests are executed via the project's standard runner (e.g., `pytest` for Python modules, `vitest`/`jest` for TypeScript modules). The CTO is responsible for knowing each module's test setup. Run tests from the module root unless the project-level test runner is configured otherwise.

### Test location

Tests live in each module's test directory following that module's convention. Do not invent new conventions — match what already exists in the module.

### Multi-module discipline

When a change crosses module boundaries, write integration tests at the **highest seam that covers both modules** — the module boundary interface or the CLI entry point. Do not test internal wiring between modules; expose the contract and test through it.

## Relationship to Other Skills

- **tri-to-spec** → upstream, identifies testing seams and defines what makes a good test for this feature
- **tri-to-tickets** → upstream, each ticket lists acceptance criteria that tri-tdd's tests must satisfy
- **tri-code-review** (Wave 2) → downstream, refactoring after the red-green loop
- **tri-diagnosing-bugs** (Wave 2) → use tri-tdd to write a failing test that reproduces the bug, then fix
