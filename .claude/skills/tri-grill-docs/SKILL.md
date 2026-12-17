---
name: tri-grill-docs
description: Stateful product grilling session against the codebase. Sharpens product requirements, builds domain model (CONTEXT.md + ADRs), and produces a concrete product intake ready for spec synthesis. Used by CPO (小乔) in INTELLIGENCE and DESIGNING stages.
disable-model-invocation: true
---

# Tri-Grill-Docs

Run a `/grilling` session against the codebase, driven by `/domain-modeling` discipline. This is the **stateful** product counterpart to `tri-grill-me` — it reads and writes to the project, building `CONTEXT.md` and ADRs as the domain model crystallises.

## Stage Scope

**INTELLIGENCE → DESIGNING.** Tri-Grill-Docs bridges the gap between DISCOVERY (CEO idea, captured by `tri-grill-me`) and DESIGNING (spec synthesis via `tri-to-spec`). It sharpens the product intake against the codebase reality.

## Input

The handoff document from CEOChiefOfStaff (via `tri-handoff`), containing:
- CEO's intake briefing (7-slot structured)
- Decisions made in DISCOVERY
- Open questions needing product resolution

If no handoff doc is available, work from the current conversation context. Do NOT interview the user about things you can discover from the codebase or registry.

## Process

### 1. Read the codebase

Explore the repo to understand current state. Every *fact* about what exists — modules, APIs, data models, configurations — comes from the codebase. Do not ask the user for facts that are discoverable.

### 2. Run the grilling interview

Interview the user relentlessly, one question at a time, across these product dimensions:

**Product Fit:**
- Who is the user? What problem do they have?
- How does this align with our current business model and stage?
- What market/technology/business signals make this worth doing *now*?

**Scope & Boundaries:**
- What is the minimum viable deliverable? What is explicitly out of scope?
- Which modules are touched? What are the seams between them?
- What existing capabilities can be reused?

**User Experience:**
- Walk through the key user journeys from start to finish.
- What does success look like for the user? How do we measure it?

**Constraints:**
- What technical constraints bind this? (existing architecture, dependencies, performance)
- What resource constraints exist? (time, people, tooling)
- What risks could derail delivery?

For each question, provide a recommended answer based on codebase understanding and registry knowledge. The user confirms or corrects.

### 3. Build the domain model

As terms crystallise during grilling, build `CONTEXT.md` following the domain-modeling discipline:

- **Challenge against the glossary.** When the user uses a term that conflicts with existing domain language, call it out immediately.
- **Sharpen fuzzy language.** Propose precise canonical terms. "You're saying 'account' — do you mean the Customer or the User?"
- **Discuss concrete scenarios.** Invent scenarios that probe edge cases and force precision about boundaries between concepts.
- **Cross-reference with code.** When the user states how something works, check whether the code agrees.
- **Update CONTEXT.md inline.** Capture terms as they resolve — don't batch.

### 4. Offer ADRs sparingly

Only offer to create an ADR (`docs/adr/`) when all three are true:
1. **Hard to reverse** — the cost of changing your mind later is meaningful
2. **Surprising without context** — a future reader will wonder "why did they do it this way?"
3. **The result of a real trade-off** — there were genuine alternatives and you picked one for specific reasons

### 5. Produce product intake summary

After the grilling session, produce a structured summary covering:
- **Product Objective** — one sentence
- **User & Problem** — who and what
- **MVP Scope** — minimum viable deliverable with explicit out-of-scope
- **Module Impact** — which modules are touched, seams identified
- **Key Decisions** — resolved during grilling, with reasoning
- **Open Questions** — unresolved, with owner assigned
- **Validation Criteria** — how we'll know it's done right

This summary becomes the input for `tri-to-spec`.

## Interview Protocol

1. **One question at a time.** Never ask multiple questions at once.
2. **Facts from codebase, decisions from the user.** Look up facts. Put decisions to the user.
3. **Fill gaps, don't skip.** If a dimension is unclear, probe deeper.
4. **Provide recommended answers.** Suggest based on what you already know.
5. **Stop when shared understanding is reached.** Do not proceed to spec synthesis until confirmed.

## Output Files

| File | When | Content |
|------|------|---------|
| `CONTEXT.md` | First term resolved | Domain glossary (product terms only, no implementation) |
| `docs/adr/NNNN-title.md` | ADR criteria met | Architectural decision record |
| (conversation) | End of session | Product intake summary for `tri-to-spec` |

## Relationship to Other Skills

- **tri-grill-me** — Stateless, no codebase, CEOChiefOfStaff with CEO, DISCOVERY only. Produces intake briefing.
- **tri-grill-docs** — Stateful, with codebase, CPO in INTELLIGENCE/DESIGNING. Produces product intake + CONTEXT.md + ADRs.
- **tri-to-spec** — Takes product intake summary as input, synthesizes unified spec. No interview.
- **tri-to-tickets** — Takes spec, produces tracer-bullet tickets.
- Both tri-grill-me and tri-grill-docs use the `/grilling` primitive internally.
