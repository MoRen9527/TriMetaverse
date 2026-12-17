---
name: tri-ask
description: Ask which TriSkill or IPD flow fits your situation. The total router over all skills in TriSkill, mapping 赛博公司 roles and IPD 10-stage pipeline.
disable-model-invocation: true
---

# Tri-Ask

You don't need to remember every skill or IPD stage — ask here.

A **flow** is a path through the skills. Most paths run along one **main flow** (CEO idea → ship), with **on-ramps** that merge onto it. Everything else is standalone, or a vocabulary layer that runs underneath.

## 赛博公司 Roles

Tri-Ask routes to skills based on who you are and what stage you're in.

| Role | Agent Name | Responsibility |
|------|-----------|----------------|
| **CEO** | — | Freeform demand, strategic direction, final approval |
| **CEOChiefOfStaff** | 小贾 | Intake, DISCOVERY, cross-role orchestration, closeout |
| **CPO** | 小乔 | Product design, PRD, competitive analysis, requirements |
| **CTO** | 小狄 | Technical design, architecture, implementation, testing, deployment — CODING through DELIVERY |
| **RAndDTrainer** | — | Training, onboarding, skill cultivation |

> **模块 ≠ 角色：** TriDev / TriTest / TriDeployment 是**模块**（代码仓），不是角色。CODING → DELIVERY 的下游阶段由 CTO（小狄）统一承担，通过对应模块执行。未来招募下游角色后，handoff 链再延伸。

## The Main Flow: CEO Idea → Ship

The route most work travels. CEO has an idea and wants it built.

### 1. DISCOVERY — Sharpen the idea

**`tri-grill-me`** — 7-slot relentless interview. The CEOChiefOfStaff (小贾) uses this with the CEO to turn a fuzzy idea into a structured intake briefing.

- **When:** CEO has a freeform demand, no codebase context needed
- **Who:** CEOChiefOfStaff drives, CEO answers
- **Output:** Structured intake briefing mapping to IPD's 7 slots (objective, opportunity, delivery, constraints, prerequisites, company context, owner proposal)
- **Scope:** DISCOVERY stage only

If you already have a codebase and want stateful documentation (CONTEXT.md, ADRs), use **`tri-grill-docs`** (Wave 1) instead. Both run the `/grilling` primitive; tri-grill-me is the stateless front door.

### 2. Handoff to Product

**`tri-handoff`** — Compact the DISCOVERY conversation into a markdown handoff file, saved to OS temp directory. The CPO (小乔) picks it up in a fresh session.

- **When:** DISCOVERY complete, ready to pass to product design
- **From:** CEOChiefOfStaff → **To:** CPO
- **Tip:** Include suggested skills in the handoff doc (tri-grill-docs, tri-to-spec)

### 3. Productization (CPO)

**Branch — is this a multi-session product design?**

- **`tri-grill-docs`** (Wave 1) — Stateful grilling session that builds the project's domain model. Writes `CONTEXT.md` and ADRs. The CPO uses this to sharpen product requirements against the codebase.
- **`tri-to-spec`** (Wave 1) — Synthesize the conversation into a unified spec covering both product scope (Problem, Solution, User Stories) and technical decisions (Implementation, Testing). CPO creates the initial version; CTO extends the technical sections. This single skill absorbs what was previously split as a separate `tri-to-prd` — the upstream model treats spec and PRD as one document.
- **`tri-to-tickets`** (Wave 1) — Split the spec into tracer-bullet tickets, each declaring its blocking edges.

### 4. Handoff to Technical Design

**`tri-handoff`** — Pass the unified spec to CTO (小狄).

- **From:** CPO → **To:** CTO

### 5. Technical Design (CTO)

- **`tri-to-spec`** (Wave 1) — Unified spec synthesis. CPO creates initial (product sections), CTO extends (Implementation & Testing Decisions).
- **`tri-tdd`** (Wave 1) — Test-driven development. Write the failing test first, then only enough code to pass it. One seam, one test, one minimal implementation per cycle.
- **`tri-domain-modeling`** (Wave 3) — Sharpen domain language. Challenge fuzzy terms, resolve overloaded words, record hard-to-reverse decisions as ADRs.

### 6. Handoff to Technical Implementation

**`tri-handoff`** — Pass the unified spec to CTO (小狄) for technical design through delivery.

- **From:** CPO → **To:** CTO
- **Note:** CTO covers DESIGNING→CODING→VERIFY→REDTEAM→QA→DEPLOYMENT→ASSURANCE→DELIVERY. TriDev/TriTest/TriDeployment are modules used during execution, not handoff targets.

### 7. Technical Design → Implementation → Delivery (CTO)

**`tri-to-spec`** (Wave 1) — CTO extends the unified spec's Implementation Decisions and Testing Decisions sections with technical depth. The CPO-created spec serves as the baseline.

**Branch — multi-session build?**
- **Yes** → Work through tickets one at a time, clearing context between each. Kick off **`tri-implement`** per ticket.
- **No** → **`tri-implement`** right here, in the same context window.

Either way, **`tri-implement`** (Wave 2) builds each issue by driving **`tri-tdd`** (Wave 1) internally — one red-green slice at a time — then closes out by running **`tri-code-review`** (Wave 2), a two-axis review (Standards + Spec) of the diff, before committing.

Reach for **`tri-tdd`** on its own when you just want to build a concrete behaviour test-first without a full spec, and **`tri-code-review`** on its own whenever you want to review a branch or PR against a fixed point.

- **`tri-diagnosing-bugs`** (Wave 2) — For the hard bugs that resist a first glance.
- **`tri-domain-modeling`** (Wave 3) — Sharpen domain language. Challenge fuzzy terms, resolve overloaded words, record hard-to-reverse decisions as ADRs.

### Context Hygiene

Keep steps 1–2 (DISCOVERY + handoff) in **one unbroken context window**. Each downstream stage (CPO → CTO) starts fresh, working from the handoff document. The limit is the **smart zone** (~120k tokens): if a session approaches it before completion, `/tri-handoff` and continue in a fresh thread.

## On-Ramps

A starting situation that generates work, then merges onto the main flow.

- **Something's broken** → **`tri-diagnosing-bugs`** (Wave 2). For the hard ones: the bug that resists a first glance, the intermittent flake, the regression that crept in. Refuses to theorise until it has a tight feedback loop — one command that already goes red on *this* bug — then fixes with a regression test. Its post-mortem hands off to **`tri-improve-codebase-architecture`** (Wave 3) when the real finding is that there's no good seam to lock the bug down.

- **A huge, foggy effort — a greenfield project or a huge feature build, too big for one session** → **`tri-wayfinder`** (Wave 3). Charts a shared map of investigation tickets and resolves them one at a time — producing decisions, not deliverables — until the fog clears. Then merges onto the main flow at tri-to-spec (or tri-implement if small enough).

- **Bugs and requests piling up** → **`tri-triage`** (Wave 3). Moves issues through triage roles and produces agent-ready issues for tri-implement to pick up.

## Codebase Health

Not feature work — upkeep.

- **`tri-improve-codebase-architecture`** (Wave 3) — Run periodically to keep the codebase good for agents. Surfaces deepening opportunities; picking one generates an idea for the main flow.
- **`tri-codebase-design`** (Wave 3) — The deep-module vocabulary (module, interface, depth, seam, adapter, leverage, locality) for designing a module's shape.
- **`tri-domain-modeling`** (Wave 3) — Sharpen domain language. The active discipline that tri-grill-docs drives to keep `CONTEXT.md` a clean glossary.

## Vocabulary Underneath

Two model-invoked references that run *beneath* the other skills — each the single source of truth for its vocabulary. Reach for them directly when the words, not the process, are the problem.

- **`tri-domain-modeling`** (Wave 3) — Sharpen the project's domain language.
- **`tri-codebase-design`** (Wave 3) — Design a module's shape: a lot of behaviour behind a small interface at a clean seam.

## Crossing Sessions

- **`tri-handoff`** — When a thread is full or you need to branch off, this compacts the conversation into a markdown file. You don't continue in place — you open a **new session and reference that file** to carry the context across. It's the bridge between context windows and between IPD stages.
- **`compact`** (built-in) — Stay in the same conversation, letting earlier turns be summarized. Use at intentional breaks between phases. Don't compact mid-phase — the agent can lose its way. tri-handoff forks; compact continues.

## 经营维护（CEOChiefOfStaff 专属）

- **`tri-weekly-shift`** — 周工作平面迁移规划 skill（小贾专用）。标准化：读当前周 OP → 算 carry-over（done/active/frozen + 4w/8w 预警）→ 产出迁移计划 JSON → 交 weekly_plane_shift CLI。完整 ADE 五段闭环的第②段（agent plan skill）。周末 cron 触发后由小贾执行规划。

## Standalone

Off the main flow entirely.

- **`tri-grill-me`** — The same relentless interview as tri-grill-docs, but for when you have **no codebase**. Stateless: saves nothing locally, builds no `CONTEXT.md`. DISCOVERY stage only.
- **`tri-prototype`** (Wave 3) — A small, throwaway program that answers one design question. Keep the answer, delete the code.
- **`tri-research`** (Wave 3) — Delegate reading legwork to a background agent. Investigates against primary sources, leaves a cited Markdown file.
- **`tri-teach`** (Wave 2) — Learn a concept over multiple sessions, using the current directory as a stateful workspace. Methodology owned by TriSkill; training content owned by TriTraining.
- **`tri-writing-great-skills`** (Wave 3) — Reference for writing and editing skills well.

## IPD Stage Mapping

| IPD Stage | Primary Skill | Role | Module |
|-----------|-------------|------|--------|
| CEO_DEMAND | (freeform input) | CEO | — |
| DISCOVERY | tri-grill-me | CEOChiefOfStaff | — |
| INTELLIGENCE | tri-grill-docs (Wave 1) | CPO | — |
| DESIGNING | tri-to-spec (Wave 1) | CPO / CTO | — |
| CODING | tri-implement / tri-tdd (Wave 1-2) | CTO | TriDev |
| VERIFY-INTEGRATION | tri-code-review (Wave 2) | CTO | TriDev |
| REDTEAM | tri-diagnosing-bugs (Wave 2) | CTO | TriTest |
| QA | tri-tdd (Wave 1) | CTO | TriTest |
| DEPLOYMENT | (TriMC orchestration) | CTO | TriDeployment |
| ASSURANCE | tri-code-review (Wave 2) | CTO | — |
| DELIVERY | tri-handoff | CEOChiefOfStaff | — |

## Wave Status

| Wave | Skills | Status |
|------|--------|--------|
| **Wave 0** | tri-ask, tri-handoff, tri-grill-me | ✅ Current — infrastructure layer |
| **Wave 1** | tri-grill-docs, tri-to-spec, tri-to-tickets, tri-tdd | ✅ 完成（CPO + CTO 全部产出） |
| **Wave 2** | tri-code-review | ✅ 完成 |
| **Wave 2** | tri-diagnosing-bugs | ✅ 完成 |
| **Wave 2** | tri-implement | ✅ 完成 |
| **Wave 2** | tri-teach | ✅ 完成 |
| **Wave 3** | tri-triage, tri-wayfinder, tri-prototype, tri-research, tri-improve-codebase-architecture, tri-codebase-design, tri-domain-modeling, tri-writing-great-skills | 📋 Long-term reference |
