---
name: tri-triage
description: Move issues through a state machine of triage roles — categorise, verify, grill if needed, and write agent-ready briefs. Used by CTO (小狄) and CPO (小乔) during any IPD stage when incoming work needs routing. Works with local Markdown tracker (copilot-host compatible).
disable-model-invocation: true
---

# Tri-Triage

Route incoming work through a small state machine of triage roles. Every item that arrives — bug report, feature idea, architecture concern, or external PR — gets classified, verified, and either dispatched to an agent with a brief or ruled out of scope with a durable record of why.

> **吸收来源**：参考 `mattpocock/skills` → `triage/SKILL.md`（113 行）+ `AGENT-BRIEF.md`（208 行）+ `OUT-OF-SCOPE.md`（106 行），MIT 协议。TriMetaverse 适配：GitHub Issues → 本地 Markdown tracker；`/triage` slash command → skill invocation；agent brief → 本地 ticket 文件节；AI disclaimer 移除（copilot-host 全量 AI）；验证步骤适配 copilot-host 无 git checkout 约束。

## Stage Scope

**ALL STAGES.** Triage is not stage-gated — incoming work arrives at any time, regardless of whether the IPD pipeline is in INTELLIGENCE, DESIGNING, or IMPLEMENTING. The triage state machine routes work to the right stage and the right owner.

## Upstream / Downstream

| Direction | Skill | Relationship |
|-----------|-------|-------------|
| Upstream | `tri-codebase-design` | Module/interface/seam vocabulary for classifying issues by architectural impact |
| Upstream | `tri-domain-modeling` | CONTEXT.md domain terms for matching issues to concepts; ADRs for prior rejection checks |
| Downstream | `tri-grill-me` | Grilling step (verify → grill) uses tri-grill-me for structured questioning |
| Downstream | `tri-wayfinder` | Complex triage that needs exploration becomes a wayfinder map |
| Downstream | `tri-to-spec` | Agent-ready briefs feed into unified spec creation |
| Downstream | `tri-implement` | Agent-ready briefs dispatch directly to implementation |

## Roles

Two **category** roles:

- `bug` — something is broken
- `enhancement` — new feature or improvement

Five **state** roles:

- `needs-triage` — maintainer needs to evaluate
- `needs-info` — waiting on reporter for more information
- `ready-for-agent` — fully specified, ready for an AFK agent
- `ready-for-human` — needs human implementation
- `wontfix` — will not be actioned

Every triaged item carries exactly one category role and one state role. If state roles conflict, flag it and ask the maintainer before doing anything else.

State transitions: an unlabeled item normally goes to `needs-triage` first; from there it moves to `needs-info`, `ready-for-agent`, `ready-for-human`, or `wontfix`. `needs-info` returns to `needs-triage` once the reporter replies. The maintainer can override at any time — flag transitions that look unusual and ask before proceeding.

## Local Tracker Model

TriMetaverse's copilot-host environment has no GitHub Issues. Triage operates on local Markdown tracker files in `docs/triage/`:

```
docs/triage/
├── inbox/
│   ├── BUG-001.md          # Un-triaged bug report
│   ├── ENH-001.md          # Un-triaged enhancement
├── .out-of-scope/
│   ├── dark-mode.md        # Rejected concept record
├── briefs/
│   ├── BRIEF-001.md        # Agent brief for dispatched work
```

### Inbox ticket format

```markdown
---
triage: ticket
category: bug | enhancement | null
state: needs-triage | needs-info | ready-for-agent | ready-for-human | wontfix
reporter: <name>
created: YYYY-MM-DD
updated: YYYY-MM-DD
---

# <Title>

## Description

<Original report body>

## Triage Notes

<!-- Filled during triage — established facts, questions asked, answers received -->

## Agent Brief

<!-- Filled when state → ready-for-agent -->
```

### Queue discovery (copilot-host equivalent of querying GitHub API)

Scan `docs/triage/inbox/` for tickets by frontmatter state. Present three buckets, oldest first:

1. **Unlabeled** — `category: null` or `state: null`. Never triaged.
2. **`needs-triage`** — evaluation in progress.
3. **`needs-info` with reporter activity since last triage notes** — needs re-evaluation.

Show counts and a one-line summary per item. Let the maintainer pick.

## Invocation

The maintainer invokes this skill by naming it or describing triage work. Interpret the request and act. Examples:

- "Show me anything that needs my attention" → queue discovery
- "Let's look at ENH-003" → triage a specific ticket
- "Move BUG-001 to ready-for-agent" → quick state override
- "What's ready for agents to pick up?" → filter for `ready-for-agent`

## Triage a specific ticket

1. **Gather context.** Read the full ticket. Parse any prior triage notes so you don't re-ask resolved questions. Explore the codebase using `tri-domain-modeling`'s CONTEXT.md, respecting ADRs in the area. Run two checks against the codebase: (a) **redundancy** — search for an existing implementation of the requested behavior by domain concept (not just the request's wording), and report where you looked. If found, it's an already-implemented `wontfix` (step 5). (b) **prior rejection** — read `docs/triage/.out-of-scope/*.md` and surface any that resembles this request.

2. **Recommend.** Tell the maintainer your category and state recommendation with reasoning, plus a brief codebase summary relevant to the request — including whether it's already implemented. Wait for direction.

3. **Verify the claim.** Before any grilling, check that the claim holds up. For a bug, reproduce it from the reporter's steps — read the relevant source, run any available tests or commands. For an enhancement, confirm the described gap exists in the current codebase. Report what happened: confirmed (with code path), failed, or insufficient detail (a strong `needs-info` signal). A confirmed verification makes a much stronger agent brief.

4. **Grill (if needed).** If the request needs fleshing out, run `tri-grill-me` and `tri-domain-modeling` together — grill it into shape one question at a time, sharpening domain terms and updating `CONTEXT.md`/ADRs inline as decisions land.

5. **Apply the outcome:**
   - `ready-for-agent` — write an agent brief in the ticket's `## Agent Brief` section ([AGENT-BRIEF.md](AGENT-BRIEF.md)).
   - `ready-for-human` — same structure as an agent brief, but note why it can't be delegated (judgment calls, external access, design decisions, manual testing).
   - `needs-info` — post triage notes in the ticket's `## Triage Notes` section (template below).
   - `wontfix` — close, with the reason depending on *why*:
     - **Already implemented** — the change already exists in the codebase. Point to where it lives; do **not** write to `.out-of-scope/` (that KB is for *rejected* requests, not built ones).
     - **Rejected (bug)** — polite explanation, update ticket state to `wontfix`.
     - **Rejected (enhancement)** — write to `.out-of-scope/`, link to it from the ticket, update ticket state to `wontfix` ([OUT-OF-SCOPE.md](OUT-OF-SCOPE.md)).
   - `needs-triage` — apply the state. Optional notes if there's partial progress.

## Quick state override

If the maintainer says "move ENH-003 to ready-for-agent", trust them and apply the state directly. Confirm what you're about to do (state changes, brief creation), then act. Skip grilling. If moving to `ready-for-agent` without a grilling session, ask whether they want to write an agent brief.

## Needs-info template

```markdown
## Triage Notes

**What we've established so far:**

- point 1
- point 2

**What we still need from you (@reporter):**

- question 1
- question 2
```

Capture everything resolved during grilling under "established so far" so the work isn't lost. Questions must be specific and actionable, not "please provide more info".

## Resuming a previous session

If prior triage notes exist on the ticket, read them, check whether the reporter has answered any outstanding questions, and present an updated picture before continuing. Don't re-ask resolved questions.

## TriMetaverse Context

### Local tracker vs GitHub Issues

| GitHub-native operation | Local Markdown equivalent |
|------------------------|--------------------------|
| `gh issue list --label needs-triage` | `grep 'state: needs-triage' docs/triage/inbox/*.md` |
| Apply label | Edit `state:` / `category:` in YAML frontmatter |
| Post comment | Append to `## Triage Notes` or `## Agent Brief` section |
| Close issue | `state: wontfix` or move to `briefs/` when dispatched |
| `.out-of-scope/` directory | `docs/triage/.out-of-scope/` — same format, local |

### Integration with tri-wayfinder

When triage reveals work too complex for a single agent brief — foggy destination, multiple decisions, cross-module impact — create a `tri-wayfinder` map instead of an agent brief. The triage ticket becomes the seed; the wayfinder map is the expansion. Link the ticket to the map in triage notes.

### Classification vocabulary

When classifying issues by architectural impact, use `tri-codebase-design` terminology:

| Impact | Terms to use |
|--------|-------------|
| Module boundary change | "Changes the interface at the [module name] seam" |
| Deepening candidate | "Shallow module — interface nearly matches implementation" |
| New adapter needed | "New adapter at the [seam name] seam; one-adapter → two-adapter transition" |
| Cross-cutting concern | "Touches N modules across M seams — needs deepening before implementation" |

### BusinessStrategy constraints

- **Infrastructure modules first** (CARRY-005 D3): bugs/enhancements affecting TriDeployment, TriTest, TriModel get elevated priority — route to `ready-for-agent` faster than product-facing equivalents.
- **TriMC is the unified runtime surface**: issues touching TriMC's orchestration layer are higher-severity — they affect all service domains.
