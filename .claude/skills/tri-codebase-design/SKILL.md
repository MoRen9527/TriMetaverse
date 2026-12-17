---
name: tri-codebase-design
description: Shared vocabulary for designing deep modules — interface/seam/adapter/depth/leverage/locality. Foundation for all TriMetaverse architecture skills. Used by CTO (小狄) and CPO (小乔) during DESIGNING stage. Required prerequisite for tri-improve-codebase-architecture and tri-triage.
disable-model-invocation: true
---

# Tri-Codebase-Design

Design **deep modules**: a lot of behaviour behind a small interface, placed at a clean seam, testable through that interface. Use this language and these principles wherever code is being designed or restructured. The aim is leverage for callers, locality for maintainers, and testability for everyone.

> **吸收来源**：参考 `mattpocock/skills` → `codebase-design/SKILL.md`（115 行），MIT 协议。TriMetaverse 适配增加架构映射、阶段定位与上下游关系。

## Stage Scope

**DESIGNING.** This skill provides the vocabulary that `tri-to-spec`'s CTO technical sections, `tri-improve-codebase-architecture`, and `tri-triage` all depend on. It is the foundation DESIGNING skill — all architecture decisions are expressed in these terms.

## Upstream / Downstream

| Direction | Skill | Relationship |
|-----------|-------|-------------|
| Downstream | `tri-to-spec` | CTO Implementation Decisions section uses this vocabulary |
| Downstream | `tri-improve-codebase-architecture` | Deepening analysis uses module/interface/seam/depth terms — **blocked without this skill** |
| Downstream | `tri-triage` | Issue classification uses module boundary and seam terminology |
| Downstream | `tri-tdd` | Seam identification for test placement uses this vocabulary |
| Related | `tri-domain-modeling` | Domain terms live in CONTEXT.md; architecture terms live here — both are DESIGNING foundation |

## Glossary

Use these terms exactly — don't substitute "component," "service," "API," or "boundary." Consistent language is the whole point.

**Module** — anything with an interface and an implementation. Deliberately scale-agnostic: a function, class, package, or tier-spanning slice. _Avoid_: unit, component, service.

**Interface** — everything a caller must know to use the module correctly: the type signature, but also invariants, ordering constraints, error modes, required configuration, and performance characteristics. _Avoid_: API, signature (too narrow — they refer only to the type-level surface).

**Implementation** — what's inside a module, its body of code. Distinct from **Adapter**: a thing can be a small adapter with a large implementation (a Postgres repo) or a large adapter with a small implementation (an in-memory fake). Reach for "adapter" when the seam is the topic; "implementation" otherwise.

**Depth** — leverage at the interface: the amount of behaviour a caller (or test) can exercise per unit of interface they have to learn. A module is **deep** when a large amount of behaviour sits behind a small interface, **shallow** when the interface is nearly as complex as the implementation.

**Seam** _(Michael Feathers)_ — a place where you can alter behaviour without editing in that place; the *location* at which a module's interface lives. Where to put the seam is its own design decision, distinct from what goes behind it. _Avoid_: boundary (overloaded with DDD's bounded context).

**Adapter** — a concrete thing that satisfies an interface at a seam. Describes *role* (what slot it fills), not substance (what's inside).

**Leverage** — what callers get from depth: more capability per unit of interface they learn. One implementation pays back across N call sites and M tests.

**Locality** — what maintainers get from depth: change, bugs, knowledge, and verification concentrate in one place rather than spreading across callers. Fix once, fixed everywhere.

## Deep vs shallow

**Deep module** = small interface + lots of implementation:

```
┌─────────────────────┐
│   Small Interface   │  ← Few methods, simple params
├─────────────────────┤
│                     │
│  Deep Implementation│  ← Complex logic hidden
│                     │
└─────────────────────┘
```

**Shallow module** = large interface + little implementation (avoid):

```
┌─────────────────────────────────┐
│       Large Interface           │  ← Many methods, complex params
├─────────────────────────────────┤
│  Thin Implementation            │  ← Just passes through
└─────────────────────────────────┘
```

When designing an interface, ask:

- Can I reduce the number of methods?
- Can I simplify the parameters?
- Can I hide more complexity inside?

## Principles

- **Depth is a property of the interface, not the implementation.** A deep module can be internally composed of small, mockable, swappable parts — they just aren't part of the interface. A module can have **internal seams** (private to its implementation, used by its own tests) as well as the **external seam** at its interface.
- **The deletion test.** Imagine deleting the module. If complexity vanishes, it was a pass-through. If complexity reappears across N callers, it was earning its keep.
- **The interface is the test surface.** Callers and tests cross the same seam. If you want to test *past* the interface, the module is probably the wrong shape.
- **One adapter means a hypothetical seam. Two adapters means a real one.** Don't introduce a seam unless something actually varies across it.

## Designing for testability

Good interfaces make testing natural:

1. **Accept dependencies, don't create them.**

   ```typescript
   // Testable
   function processOrder(order, paymentGateway) {}

   // Hard to test
   function processOrder(order) {
     const gateway = new StripeGateway();
   }
   ```

2. **Return results, don't produce side effects.**

   ```typescript
   // Testable
   function calculateDiscount(cart): Discount {}

   // Hard to test
   function applyDiscount(cart): void {
     cart.total -= discount;
   }
   ```

3. **Small surface area.** Fewer methods = fewer tests needed. Fewer params = simpler test setup.

## Relationships

- A **Module** has exactly one **Interface** (the surface it presents to callers and tests).
- **Depth** is a property of a **Module**, measured against its **Interface**.
- A **Seam** is where a **Module**'s **Interface** lives.
- An **Adapter** sits at a **Seam** and satisfies the **Interface**.
- **Depth** produces **Leverage** for callers and **Locality** for maintainers.

## Rejected framings

- **Depth as ratio of implementation-lines to interface-lines** (Ousterhout): rewards padding the implementation. We use depth-as-leverage instead.
- **"Interface" as the TypeScript `interface` keyword or a class's public methods**: too narrow — interface here includes every fact a caller must know.
- **"Boundary"**: overloaded with DDD's bounded context. Say **seam** or **interface**.

## TriMetaverse Context

### Module mapping

TriMetaverse architecture maps naturally to this vocabulary:

| TriMetaverse Concept | Codebase-Design Term | Notes |
|---------------------|---------------------|-------|
| TriMC Soul Loader | Module | Interface = injection contract; Implementation = soul file parsing + injection logic |
| TriStaciss Anthropic endpoint | Adapter at a Seam | Seam = `POST /v1/messages`; Adapter satisfies Anthropic-compatible contract |
| TriModel Provider config | Adapter | DeepSeek adapter (current) / future multi-provider; Seam = Provider interface |
| Service domain (registry) | Module | Interface = public API; Implementation = domain logic |
| TriDeployment profile | Adapter | Seam = deploy interface; Adapter = env-specific profile |
| TriMC Context Builder | Module | Interface = context injection contract; Implementation = assembly logic |

### Architecture constraints from BusinessStrategy

- **Infrastructure modules first** (CARRY-005 D3): TriDeployment, TriTest, TriModel take current execution priority over product-facing modules. Apply deep-module discipline to infrastructure interfaces — they will have the most callers.
- **TriMC is the unified runtime surface**: all service domains and task execution are TriMC runtime slices. Deep modules behind TriMC's orchestration layer get maximum leverage.
- **TriModel multi-provider is Option B** (CARRY-005 D4): single DeepSeek adapter at present. The seam is defined but only one adapter exists — a hypothetical seam until a second provider materializes.

### When to apply this skill

- Designing a new module's interface before implementation
- Evaluating whether an existing module is deep or shallow (deepening candidate)
- Deciding where to place a seam in a multi-module architecture
- Preparing the technical sections of a `tri-to-spec` unified spec
- Any time another skill needs the shared architecture vocabulary

## Going deeper

- **Deepening a cluster given its dependencies** — see [DEEPENING.md](DEEPENING.md): dependency categories, seam discipline, and replace-don't-layer testing.
- **Exploring alternative interfaces** — see [DESIGN-IT-TWICE.md](DESIGN-IT-TWICE.md): spin up parallel sub-agents to design the interface several radically different ways, then compare on depth, locality, and seam placement.
