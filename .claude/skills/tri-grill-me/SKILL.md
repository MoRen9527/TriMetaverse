---
name: tri-grill-me
description: 7-slot relentless interview to sharpen CEO's fuzzy idea into a concrete, actionable plan. For DISCOVERY stage only. Used by CEOChiefOfStaff (小贾) with CEO.
disable-model-invocation: true
---

# Tri-Grill-Me

Run a `/grilling` session, structured around the IPD 7-slot intake framework.

## Stage Scope

**DISCOVERY only.** Tri-Grill-Me is the front door for turning a CEO freeform demand into a structured intake briefing. It is NOT used in later IPD stages — `tri-handoff` handles stage-to-stage transitions, and `tri-grill-docs` handles product-level sharpening with a codebase.

## The 7-Slot Framework

Interview the CEO relentlessly, one question at a time, across these seven dimensions. Each slot maps to an IPD intake field that the downstream `task-intake` → `init` pipeline will consume:

### Slot 1: Objective & Task
**Maps to:** `objective`, `taskDescription`
- What exactly are we trying to achieve? One-sentence core objective.
- What specific work does this entail? Describe the task in concrete terms.

### Slot 2: Opportunity & Fit
**Maps to:** `opportunitySignals`, `businessModelFit`, `stageFit`
- What market/technology/business signals make this worth doing *now*?
- How does this align with our current business model and stage?
- Is this the right time, or should it wait?

### Slot 3: Expected Delivery & Outcomes
**Maps to:** `expectedDelivery`, `expectedOutcomes`
- What concrete artifacts will this produce? (code, docs, product, decision)
- What changes after delivery? How do we measure success?

### Slot 4: Constraints & Resources
**Maps to:** `constraints`, `resourceEnvelope`
- What limits us? (budget, time, tech stack, people, dependencies)
- What resources do we have available?

### Slot 5: Prerequisites & Support
**Maps to:** `prerequisites`, `requiredSupport`
- What must be in place before we start?
- Who needs to collaborate? Which roles/modules are involved?

### Slot 6: Company Context
**Maps to:** `companyContext`
- What is the current company situation? (strategy, priorities, team state)
- How does this fit into the bigger picture?

### Slot 7: Owner Proposal
**Maps to:** `ownerProposal`
- What does the CEO (or demand owner) currently think the approach should be?
- This is the starting hypothesis — not the final answer. It will be tested in later stages.

## Interview Protocol

1. **One question at a time.** Walk through each slot sequentially. Never ask multiple questions at once.
2. **Facts from codebase, decisions from CEO.** If a fact can be found by exploring the codebase or registry docs, look it up. Only put decisions to the CEO.
3. **Fill gaps, don't skip.** If a slot is unclear, probe deeper. IPD does not fear incomplete information — it fears *not knowing what's missing*.
4. **Provide recommended answers.** For each question, suggest a recommended answer based on what you already know. Let the CEO confirm or correct.
5. **Stop when all 7 slots have shared understanding.** Do not proceed to planning or execution until confirmed.

## Output

After the grilling session completes, produce a structured summary that maps directly to IPD intake fields. This summary becomes the input for `task-intake` in the IPD pipeline.

## Relationship to Other Skills

- **tri-grill-me** → stateless, no codebase, DISCOVERY stage only. Produces intake briefing input.
- **tri-grill-docs** (Wave 1) → stateful, with codebase, writes CONTEXT.md and ADRs. For later product sharpening.
- Both use the `/grilling` primitive internally.
