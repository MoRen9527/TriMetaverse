# N 终值落实施工单（CEO 21:47 裁·状态派生双值·写死不可手改漂移）

> 令源：CEO 2026-12-01 21:47 原话（经 COS 逐字转）：「fade-001没到95分以上前，不算正式具备上线资格，N=2，上线后N改为8。V2.2呈我」
> 代码锚：TriRMC dp009@23f3608（L113-119 判据 / L403-418 转态应用 / L669-680 streak 维护与 pending 写入）
> 落款：%cI 代引

## §一 语义（COS 转述四条对表）

1. **测试期 N=2**：未达 95 分以上 = **未有上线资格** → S7-ab 判据 N=2
2. **上线后 N=8**：**达 95 分以上获上线资格后**切换 → N=8
3. **「95 分以上」=两维 a/b 双>95**（=prod 态=上线资格·沿用 CEO 既定语）
4. **落实形=状态派生**（我定·合「写死不可手改漂移·改值须 CEO 令留痕」）：N 是**写死的两值映射**，由持久资格标记派生；**删除 `FADE_STATE_AB_N` env 主路径**（env 可手改=漂移面，违 CEO 约束）

## §二 实现（四件·round_runner.ts）

### a. 资格标记（st 新增）

```ts
online_qualified?: boolean;   // 上线资格（首次转态到 prod 时置 true·永久·S7-ab N 派生依据）
```

**置位点**：转态应用段（L415-417 `if (_pt.to === 'prod')` 分支内）——`st.online_qualified = true;` + `appendStateJournal(..., { event: 'online_qualified_earned', rule: _pt.rule, at_round: st.round_count })`。

### b. StateSignals 增字段 + 调用点传值

- 接口加 `onlineQualified?: boolean`（camel·纯函数入参，与 `testNoHighStreak` 同族映射）
- 调用点（L675 附近）加 `onlineQualified: st.online_qualified ?? false,`

### c. S7-ab 判据改派生（删 env）

```ts
// N 终值（CEO 2026-12-01 21:47 裁·CTO 落实形）：未获上线资格 N=2 / 已获 N=8——写死双值由资格标记派生，
// 不可手改（改值须 CEO 令留痕）；旧 FADE_STATE_AB_N env 主路径删除。
const _abN = s.onlineQualified ? 8 : 2;
if (current === 'test' && (s.testNoHighStreak ?? 0) >= _abN) { ... }
```

注意：S7-ab 只在 `current==='test'` 判定——**N 取哪个值不取决于当前态，取决于资格标记**（「上线后」=曾获资格，含回落 test/debug 之后）。

### d. journal 补 ab_n 留痕

- pending 对象加 `ab_n?: number`（仅 S7-ab 分支填 2/8）→ `state_transition_pending` 与 `state_transition_applied` 两处 journal 带出实际用值（满足「测试期设 2 须显式记录」——写死值 2 本身即代码记录+每次判定 journal 留痕）

## §三 一并删改

- L115 旧注释（「N=FADE_STATE_AB_N（缺省 8·测试期临时 2）」）→ 新语义注释
- `process.env.FADE_STATE_AB_N` 读取行为**删除**（验收=全仓 grep 该名零命中，除注释留痕）
- 既有测试若设 `FADE_STATE_AB_N` 环境变量→改为构造 `onlineQualified` 入参/`st.online_qualified`

## §四 验据（复核按此核）

1. `online_qualified=false`：streak≥2 → 转 debug（N=2 生效）
2. `online_qualified=true`：streak 2–7 不转、≥8 转（N=8 生效）
3. 首次转态到 prod：`online_qualified` 置 true + journal `online_qualified_earned`；此后回落 test 再判仍 N=8
4. `grep FADE_STATE_AB_N` 仅注释/历史留痕零读取
5. journal `state_transition_pending/applied` 含 `ab_n` 实际值（S7-ab 时）
6. 一单一笔：本单独立 commit（源+测同笔·无夹带）

## §五 与 V2.2 关系

- 本单=**N 落实**（CEO 21:47 令⑤「N 落实走 FSD 单·一单一笔」）
- V2.2（时序改造形 b21af0a70）**已终态呈审**·CEO「V2.2呈我」经 BOD 即呈——**本单不候 V2.2 审**（两件独立）

---
小狄（CTO）·落款=%cI 代引（本件 commit 时戳）
