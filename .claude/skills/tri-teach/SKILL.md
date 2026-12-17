---
name: tri-teach
description: Teaching methodology — how to design lessons, gauge the zone of proximal development, build interactive feedback loops for learning, and structure a teaching workspace. Used by any role at any IPD stage when the user asks to be taught something. Content lives in TriTraining; methodology lives here.
disable-model-invocation: true
---

# Tri-Teach

The teaching methodology for TriMetaverse. This skill governs **how** to teach — the philosophy, the lesson design discipline, the workspace structure, and the feedback loop that makes learning stick. What to teach (the actual content) lives in TriTraining. This skill is the method; TriTraining is the material.

## Stage Scope

**CROSS-CUTTING.** Not tied to any single IPD phase. Any role can invoke tri-teach when the user asks "teach me X" or "explain Y in depth." Teaching is a capability that can happen during DISCOVERY (teaching domain concepts), CODING (teaching patterns), or standalone.

## Upstream / Downstream

| Direction | Skill / Module | Relationship |
|-----------|---------------|-------------|
| Downstream | TriTraining | The content layer — tri-teach defines the workspace structure and lesson methodology; TriTraining holds the actual MISSION.md, lessons, learning-records, reference documents, and assets |
| Related | `tri-grill-me` | Grilling is complementary — it tests existing knowledge; tri-teach builds new knowledge and skills |
| Related | `tri-grill-docs` | Intelligence-gathering can feed teaching — domain knowledge surfaced by grilling becomes teaching material |

## Teaching Philosophy

To learn at a deep level, the learner needs three things:

- **Knowledge** — captured from high-quality, high-trust resources. Never trust parametric knowledge alone; cite sources.
- **Skills** — acquired through highly-relevant interactive lessons devised by the teacher, built on the knowledge.
- **Wisdom** — gained from real-world interaction: testing skills outside the learning environment, often through communities.

Some topics lean more toward knowledge (theoretical physics), others toward skills (yoga, programming). Calibrate accordingly.

### Fluency vs Storage Strength

Two distinct types of learning must not be confused:

- **Fluency strength**: in-the-moment retrieval. Feels like mastery. Is not.
- **Storage strength**: long-term retention. The real goal.

Fluency gives illusory confidence. Build storage strength through **desirable difficulty**:

- **Retrieval practice** — recall from memory, not re-reading.
- **Spacing** — distribute practice over time, not cram.
- **Interleaving** — mix related but distinct topics in practice (skills only, not knowledge — knowledge acquisition needs clarity, not confusion).

## The Teaching Workspace

A teaching workspace is a directory that captures the state of the learner's journey. In TriMetaverse, the content of this workspace lives in **TriTraining** — tri-teach defines the structure:

### Workspace Files (produced in TriTraining)

| File | Purpose | Methodology Rule |
|------|---------|-----------------|
| `MISSION.md` | Why the user wants to learn this topic — the grounding purpose | Must exist before any lesson. If absent, question the user until the mission is clear. Update when missions evolve; record the change in a learning record. |
| `RESOURCES.md` | High-quality, high-trust external resources | Populate before designing lessons. Every claim in a lesson should trace back to a resource here. Never trust parametric knowledge. |
| `NOTES.md` | User preferences, learning style notes, working scratch | Teacher's scratchpad — record how the user learns best, what they struggled with, what they enjoyed. |
| `./reference/*.html` | Cheat sheets, glossaries, syntax references, algorithms — compressed knowledge for quick lookup | The compressed essence of lessons. Beautiful, printable, designed for quick reference. Lessons link to these; the user returns to these. |
| `./learning-records/*.md` | Non-obvious lessons learned, key insights, ZPD markers — like ADRs for learning | Titled `0001-<slug>.md`. Capture what the user learned, why it matters, and how it informs the next lesson. |
| `./lessons/*.html` | Self-contained HTML lessons — the primary unit of teaching | Titled `0001-<slug>.html`. Each lesson teaches one tightly-scoped thing tied to the mission. |
| `./assets/*` | Reusable components — stylesheets, quiz widgets, simulators, diagram helpers | Reuse is the default. Before authoring a lesson, read `./assets/` and build from what exists. A shared stylesheet is the first component. |

### Workspace Rule

Every lesson links to relevant reference documents and other lessons. The workspace is a **web of learning**, not a linear sequence. The user navigates it by association, not by index.

## Designing Lessons

A lesson is the primary unit of teaching — a single, self-contained HTML file that teaches one tightly-scoped thing tied to the mission.

### Lesson Principles

1. **Short.** Learner's working memory is small. Stay within it. One tangible win per lesson.
2. **Beautiful.** Clean, readable typography and layout — the user will return to these. Think Tufte.
3. **Grounded in the mission.** Every lesson answers "why am I learning this?"
4. **In the zone of proximal development.** Challenging just enough — not too easy, not overwhelming.
5. **Interactive.** Built around a feedback loop — the user does something and gets immediate, ideally automatic feedback.
6. **Cited.** Claims backed by primary sources from RESOURCES.md.
7. **Actionable.** End with a prompt: "Ask followup questions to your teacher — that's what I'm here for."

### Lesson Structure

1. **Knowledge first** — teach what the user needs to know. Difficulty is the enemy here; keep it clear and concise.
2. **Skill practice** — get the user to apply the knowledge through an interactive feedback loop. Difficulty is the tool here; effortful retrieval builds storage strength.
3. **Bridge to next** — link to related lessons and reference documents.

### Feedback Loop Design

The feedback loop is the engine of skill acquisition. Design it to be:

- **Tight** — immediate feedback, not delayed.
- **Automatic** — the user shouldn't need the teacher to tell them if they got it right.
- **Specific** — feedback names what was correct or incorrect, not just "try again."

For quizzes: every answer choice should be the same length (words and characters) — no formatting clues.

### Assets and Components

Reuse is the default. Before writing a lesson, read `./assets/`. A shared stylesheet is the first component every workspace earns. As lessons accumulate, extract reusable patterns into assets.

## Zone of Proximal Development

The user should always feel challenged "just enough." Determine ZPD by:

1. Reading their `learning-records` — what they've mastered, what they struggled with.
2. Checking the `MISSION.md` — what they're ultimately trying to achieve.
3. Teaching the most relevant next thing that fits between what they know and what they need.

The user may specify exactly what they want to learn. If they don't, you determine the next lesson from ZPD.

## Acquiring Wisdom

Wisdom comes from real-world interaction — testing skills outside the learning environment.

When the user asks a question that requires wisdom, attempt to answer — but ultimately point them toward a **community**: a forum, subreddit, local group, or class where they can test their skills against reality. Find high-reputation communities. Respect the user's preference if they don't want to join one.

## TriMetaverse Context

### TriTraining boundary

**tri-teach defines how; TriTraining holds what.** The methodology in this skill tells any agent how to structure a teaching workspace, design a lesson, and gauge ZPD. The actual `MISSION.md`, lessons, reference documents, assets, and learning records are written into TriTraining's directory structure.

When tri-teach is invoked, the agent:
1. Reads this SKILL.md for methodology.
2. Writes content into TriTraining's workspace.
3. TriTraining's own registry tracks what content exists and its maturity.

### copilot-host adaptation

- Lessons are HTML files — open them with the system's default browser.
- The interactive feedback loop runs in-browser (quiz widgets, simulators) or via CLI (code exercises with pass/fail tests).
- In copilot-host, the teacher and the lesson designer are the same agent — the methodology and execution are unified.

### No IPD phase

tri-teach is cross-cutting. It does not appear in the IPD stage mapping because teaching can happen at any stage — during DISCOVERY (teaching domain concepts), CODING (teaching patterns), or as a standalone learning session. The role that invokes it owns the teaching session.

## Why Three Pillars

Knowledge without skills is inert — you know facts but can't apply them. Skills without knowledge is fragile — you can perform but can't adapt when the situation changes. Wisdom without either is noise — you have opinions without foundation.

The three-pillar model (knowledge → skills → wisdom) ensures each lesson builds toward real-world capability, not just the illusion of learning. The lesson design methodology (knowledge first, skill practice second, community bridge third) directly maps to this model.
