---
name: tri-to-spec
description: Synthesize the current conversation (or product intake from tri-grill-docs) into a unified spec covering both product and technical scope. No interview — pure synthesis of what has already been discussed. Used by CPO (小乔) to create the initial spec, extended by CTO (小狄) for implementation and testing decisions.
disable-model-invocation: true
---

# Tri-To-Spec

Synthesize the current conversation context and codebase understanding into a **unified spec** — one document covering both product scope and technical decisions. Do NOT interview the user — just synthesize what you already know.

In the upstream model, this document is what some teams call a PRD and others call a spec. Tri-To-Spec produces a single document with both product-facing sections (Problem, Solution, User Stories) and technical sections (Implementation Decisions, Testing Decisions). CPO creates the initial version; CTO extends the technical sections.

## Stage Scope

**DESIGNING.** Runs after `tri-grill-docs` (product grilling) produces a product intake summary. Output feeds into `tri-to-tickets` (tracer-bullet breakdown) or directly into `tri-implement` for small work.

## Process

### 1. Gather context

Work from whatever is already in the conversation context:
- Product intake summary from `tri-grill-docs` (preferred)
- Handoff document from `tri-handoff`
- Any open conversation thread about the feature

If a reference (spec path, issue URL) is passed as an argument, fetch and read its full body.

### 2. Explore the codebase

Understand the current state of the codebase. Use the project's domain glossary vocabulary (`CONTEXT.md`) throughout the spec, and respect any ADRs in the area you're touching.

### 3. Identify seams for testing

Sketch out the seams at which you're going to test the feature:
- Prefer existing seams over new ones
- Use the highest seam possible
- If new seams are needed, propose them at the highest point
- The fewer seams across the codebase, the better — ideal number is one

**Check with the user that the seams match their expectations** before writing the spec.

### 4. Write the unified spec

Use the template below. Cover both product and technical scope in ONE document.

## Spec Template

### Problem Statement

The problem the user is facing, from the user's perspective. One paragraph.

### Solution

The solution to the problem, from the user's perspective. One paragraph. How the user's world changes after this is delivered.

### User Stories

A LONG, numbered list of user stories. Each in the format:

> N. As an \<actor\>, I want \<feature\>, so that \<benefit\>

This list should be extensive and cover all aspects of the feature. Every user-facing behaviour should be traceable to at least one story.

*Example:* "As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending."

### Implementation Decisions

A list of implementation decisions made during product grilling and technical analysis:

- The modules that will be built or modified
- The interfaces of those modules that will be modified
- Technical clarifications
- Architectural decisions (reference ADRs where applicable)
- Schema changes
- API contracts
- Specific interactions

Do NOT include specific file paths or code snippets — they go stale fast. Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it within the relevant decision and note briefly that it came from a prototype. Trim to the decision-rich parts.

### Testing Decisions

A list of testing decisions:

- What makes a good test (test external behaviour, not implementation details)
- Which modules will be tested
- Prior art for the tests (similar types of tests in the codebase)
- Testing seams identified in step 3

### Out of Scope

What is explicitly NOT included in this spec. Be specific — "everything else" is not useful.

### Further Notes

Any further notes about the feature, risks, dependencies, or follow-up work.

## Role Split

| Section | Primary Owner | Notes |
|---------|-------------|-------|
| Problem Statement | CPO | Product-facing |
| Solution | CPO | Product-facing |
| User Stories | CPO | Product-facing |
| Implementation Decisions | CTO | CPO drafts initial notes; CTO finalizes |
| Testing Decisions | CTO | CPO may draft initial notes |
| Out of Scope | CPO | Product boundary |
| Further Notes | Both | Either role can add |

CPO creates the initial spec with all sections drafted. CTO reviews and extends the Implementation Decisions and Testing Decisions sections with technical depth.

## Publishing

Save the spec to the project's documentation location (e.g., `docs/specs/<feature-slug>.md`). If the project has an issue tracker configured, publish it there with the `ready-for-agent` label — no need for additional triage.

## Relationship to Other Skills

- **tri-grill-docs** → upstream, produces product intake summary that feeds into tri-to-spec
- **tri-to-tickets** → downstream, breaks the spec into tracer-bullet tickets
- **tri-to-spec** is the unified spec document — CPO writes product sections (Problem, Success Criteria, User Journey), CTO extends with Implementation Decisions and Testing Decisions. No separate tri-spec document is needed; the Implementation & Testing sections already cover CTO's architectural depth scope.
