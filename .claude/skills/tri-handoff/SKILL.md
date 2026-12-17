---
name: tri-handoff
description: Compact the current conversation into a handoff document for another agent to pick up. Designed for IPD stage transitions between 赛博公司 roles.
argument-hint: "What will the next session be used for?"
disable-model-invocation: true
---

# Tri-Handoff

Write a handoff document summarising the current conversation so a fresh agent can continue the work. Save to the temporary directory of the user's OS — not the current workspace.

## IPD Role Transition

Tri-Handoff is designed for 赛博公司 IPD stage transitions. When the current stage completes and work passes to the next role, this skill:

1. Compacts the full conversation context into a structured markdown handoff file
2. Records stage metadata: `from_stage`, `to_stage`, `from_role`, `to_role`, `case_id` (if applicable)
3. Preserves key decisions, unresolved questions, and reasoning chains that a fresh context window would lose

### Typical IPD Handoff Chains

```
CEO (freeform demand)
  → tri-handoff →
CEOChiefOfStaff/小贾 (intake + DISCOVERY via tri-grill-me)
  → tri-handoff →
CPO/小乔 (productization via tri-grill-docs / tri-to-spec)
  → tri-handoff →
CTO/小狄 (technical design → implementation → testing → delivery)
```

> **注意：** TriDev / TriTest / TriDeployment 是**模块**（代码仓），不是角色。当前在岗角色只有 CEO / CEOChiefOfStaff / CPO / CTO，CODING 及之后的下游阶段全部由 CTO（小狄）承担。handoff 只在角色之间流转，不向模块流转。

## Handoff Document Structure

Include the following sections:

1. **Stage Transition** — `from_role` → `to_role`, current IPD stage, case reference
2. **Decisions Made** — what was decided and why, with reasoning chains preserved
3. **Open Questions** — what remains unresolved and who needs to answer it
4. **Artifacts** — reference paths/URLs to specs, ADRs, issues, commits (do not duplicate content)
5. **Suggested Skills** — which skills the receiving agent should invoke first
6. **Context Summary** — compact narrative of what happened in this session

## Rules

- Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.
- Redact any sensitive information, such as API keys, passwords, or personally identifiable information.
- If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.
- Save to OS temp directory (not workspace), using naming convention: `tri-handoff-<from_role>-to-<to_role>-<yyyyMMdd-HHmmss>.md`
