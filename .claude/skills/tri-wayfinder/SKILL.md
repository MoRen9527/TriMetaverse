---
name: tri-wayfinder
description: Plan work too big for one agent session as a shared map of investigation tickets, then resolve them one at a time until the route to the destination is clear. Used by CTO (小狄) and CPO (小乔) during DESIGNING/IMPLEMENTING stages.
disable-model-invocation: true
---

# Tri-Wayfinder

A loose idea has arrived — too big for one agent session, and wrapped in fog: the way from here to the **destination** isn't visible yet. Wayfinding is about finding that way, not charging at the destination. This skill charts the way as a **shared map** in the repository, then works its tickets one at a time until the route is clear.

> **吸收来源**：参考 `mattpocock/skills` → `wayfinder/SKILL.md`（128 行），MIT 协议。TriMetaverse 适配：copilot-host 无 GitHub Issues → 本地 Markdown tracker 替代；ticket 类型映射到自有 tri-skill；阶段范围约束。

## Stage Scope

**DESIGNING / IMPLEMENTING.** Wayfinding bridges the gap between a rough idea and actionable work. It starts when the destination is visible but the path isn't — typically during DESIGNING (architecture exploration) or IMPLEMENTING (large-scale refactoring). The map is complete when the way is clear enough to hand off to `tri-to-spec` (for a spec), `tri-to-tickets` (for tickets), or `tri-implement` (for direct execution).

## Upstream / Downstream

| Direction | Skill | Relationship |
|-----------|-------|-------------|
| Upstream | `tri-grill-me` | Wayfinder uses grilling sessions to name the destination and chart the frontier |
| Upstream | `tri-domain-modeling` | Domain terms surfaced during wayfinding may feed into CONTEXT.md |
| Downstream | `tri-to-spec` | A completed map whose destination is a spec hands off to unified spec creation |
| Downstream | `tri-to-tickets` | A map whose destination is an implementation plan hands off to ticket breakdown |
| Downstream | `tri-prototype` | Map tickets of type `prototype` invoke tri-prototype for concrete exploration |
| Downstream | `tri-research` | Map tickets of type `research` invoke tri-research for documented investigation |

## Plan, Don't Do

Wayfinder is **planning** by default: each ticket resolves a decision, and the map is done when the way is clear — nothing left to decide before someone goes and does the thing. The pull to just do the work is usually the signal you've reached the edge of the map and it's time to hand off.

An effort can override this in its **Notes** — carrying execution into the map itself — but absent that, produce decisions, not deliverables.

## The Map

The map is a single Markdown file at `docs/wayfinder/<map-slug>/MAP.md`, labelled `wayfinder:map` in its frontmatter. Its tickets are Markdown files in the same directory.

### Map file structure

```markdown
---
wayfinder: map
destination: <one-line destination statement>
created: YYYY-MM-DD
status: active
---

# <Map Title>

## Destination

<What reaching the end of this map looks like. One or two lines; every session orients to it before choosing a ticket.>

## Notes

<Domain context; skills every session should consult; standing preferences for this effort.>

## Decisions so far

<!-- One line per closed ticket: enough to judge relevance, then zoom the link for detail -->

- [<closed ticket title>](./<ticket-slug>.md) — <one-line gist of the answer>

## Not yet specified

<!-- In-scope fog you can't ticket yet; graduates as the frontier advances -->

## Out of scope

<!-- Work ruled beyond the destination; closed, never graduates -->
```

### Ticket file structure

Each ticket is a Markdown file in the map directory:

```markdown
---
wayfinder: ticket
map: <map-slug>
type: research | prototype | grilling | task
status: open | claimed | resolved | out-of-scope
assignee: <role> | null
depends_on:
  - <other-ticket-slug>
created: YYYY-MM-DD
resolved: YYYY-MM-DD | null
---

# <Ticket Title>

## Question

<The decision or investigation this ticket resolves. Sized to one agent session.>

## Resolution

<!-- Filled on resolution — the answer, with links to any artifacts created -->
```

## Tracker Operations

### Creating the map

1. Create `docs/wayfinder/<map-slug>/` directory.
2. Create `MAP.md` with destination, notes, empty Decisions/Not-yet-specified/Out-of-scope.
3. Create ticket files for each specifiable question.
4. Wire `depends_on` in a second pass (tickets need filenames before they can reference each other).

### Claiming a ticket

A session **claims** a ticket by setting its `status: claimed` and `assignee` — **first**, before any work, so concurrent sessions skip it. An open, unclaimed ticket has `status: open, assignee: null`.

### The frontier

The **frontier** is all tickets where `status: open` AND `depends_on` contains only slugs with `status: resolved`. In other words: open, unblocked, unclaimed.

### Resolving a ticket

1. Work the ticket — zoom related tickets on demand.
2. Write the answer in the `## Resolution` section.
3. Change `status: resolved`, set `resolved` date.
4. Append a one-line gist to `MAP.md` → `## Decisions so far`.
5. Graduate any fog from `## Not yet specified` into new ticket files; remove graduated items.
6. If the answer reveals a ticket sits beyond the destination, set `status: out-of-scope` and add to `## Out of scope`.

### Ticket types and map to tri-skills

| Type | HITL/AFK | TriMetaverse Skill | Description |
|------|----------|-------------------|-------------|
| `research` | AFK | `tri-research` | Reading docs, source, registries. Creates a research note. |
| `prototype` | HITL | `tri-prototype` | Build throwaway code to answer a design question. |
| `grilling` | HITL | `tri-grill-me` + `tri-domain-modeling` | Structured interview to sharpen domain or design. |
| `task` | HITL or AFK | (manual) | Work that must happen before a decision can be made. Checklist or direct action. |

HITL = Human In The Loop — worked *with* a human who speaks for themselves. AFK = agent drives alone.

## Invocation

Two modes. **Never resolve more than one ticket per session.**

### Chart the map

User invokes with a loose idea.

1. **Name the destination.** Run `tri-grill-me` and `tri-domain-modeling` to pin down what this map is finding its way to. The destination fixes the scope — settle it first.
2. **Map the frontier.** Grill again, **breadth-first**: fan out across the whole space, surfacing open decisions and first steps. **If this surfaces no fog** — the way is already clear, the whole journey fits one session — you don't need a map. Stop and ask how to proceed.
3. **Create the map** directory and `MAP.md`. Destination and Notes filled, Decisions empty, fog in Not yet specified.
4. **Create ticket files** for specifiable questions. Wire `depends_on` in a second pass.
5. Stop — charting is one session's work; don't also resolve tickets.

### Work through the map

User invokes with a map path or slug. A ticket is **optional** — without one, pick the next frontier ticket.

1. Load `MAP.md` — the low-res view, not every ticket body.
2. Choose the ticket. If the user named one, use it. Otherwise take the first frontier ticket. **Claim it** before any work.
3. Resolve it — zoom related/closed tickets on demand; invoke skills from the Notes block.
4. Record the resolution in the ticket's `## Resolution` and close it. Append to `MAP.md` Decisions.
5. Add newly-surfaced tickets; graduate fog; rule out-of-scope where needed.

## TriMetaverse Context

### No GitHub issue tracker

TriMetaverse's copilot-host environment has no GitHub issue tracker or PR workflow. The local Markdown tracker replaces all issue-tracker operations:

| GitHub-native operation | Local Markdown equivalent |
|------------------------|--------------------------|
| Create issue | Create `docs/wayfinder/<slug>/ticket-name.md` |
| Label issue | `type:` in YAML frontmatter |
| Assign issue | `assignee:` in YAML frontmatter |
| Block/depend | `depends_on:` in YAML frontmatter |
| Close issue | `status: resolved` + resolution text |
| Child issue of map | File in map directory, `map:` frontmatter |
| Query frontier | `grep 'status: open' docs/wayfinder/<slug>/*.md` |

### Wayfinder map naming

Map slugs follow: `<domain>-<destination-kebab>`

Examples:
- `trimc-soul-loader-design`
- `tristaciss-streaming-pipeline`
- `ipd-stage-gate-automation`

### When to wayfind vs. when to spec directly

| Scenario | Use |
|----------|-----|
| "We need to figure out how soul loading should work" | `tri-wayfinder` — destination visible, path foggy |
| "Here's the soul loading spec, implement it" | `tri-to-tickets` → `tri-implement` — path is clear |
| "Should we use Option A or Option B for model providers?" | `tri-wayfinder` — this is a decision-finding exercise |
| "Document the TriMC architecture decisions" | `tri-domain-modeling` ADR — decision already made |

### Concurrent sessions

The local Markdown tracker supports concurrent sessions through file-level claiming. Two agents editing different ticket files in the same map directory won't conflict. However, both editing `MAP.md` simultaneously (appending to Decisions) could cause merge conflicts — sessions should claim a ticket, resolve it, then append to MAP.md in one atomic sequence before claiming another.
