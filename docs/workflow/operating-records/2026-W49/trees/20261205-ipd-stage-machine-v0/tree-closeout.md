# 首件树收口·IPD 十阶段程序化 v0（stage 1-2 试跑）

- sourceOfTruth: 本卷（树 20261205-ipd-stage-machine-v0 收口记录）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源链: CEO 2026-12-05 IPD 令（BOD 11:51 转）→ CTO 方案（ipd_stage_machine.py·ETA 3-4 天）→ COO 拆树（11:52）

## §一 · done 3/3 列证

| 条目 | 证据 |
|---|---|
| ipd-sm-1 状态机 v0 | TC 提交 f3fb601（11:53:20）+ f454059（11:53:51 断言器精化）·`runtime/cognition/ipd_stage_machine.py` 14696B |
| ipd-sm-2 白盒五案 | TC 提交 e1a0422（用例集 v0.2）+ a229a6f（s7 三态严判）·`test_ipd_stage_machine.py` 6850B |
| ipd-sm-3 stage1-2 试跑 | TC 提交 f301567（坏卷退出码修·CTO 判 a）·试跑四证载 CTO 终签卷 |

## §二 · 三锚链（七节全在链）

f3fb601（状态机 v0）→ f454059（per-stage 断言器精化）→ e1a0422（用例集 docs）→ f301567（坏卷退出码 v1 修）→ a229a6f（s7 升级三态严判）→ **86fa98f79**（CTO 终签·三锚+四证）→ **c1716a246**（STE 门禁·20/20 全绿）→ COS 验收（本章）

## §三 · 三面四核（收口判据）

- **CTO 终签** 86fa98f79：架构面（0fbe4e490+f454059·段 4 复用实锚）／坏卷码面三态齐（12/12）／独立试跑自跑四证（init→stage1／advance 1→2 门户过／**跳段 fail-closed 具名 stage_jump_rejected: current=2 to=5 只允许 3**／journal 三事件六字段齐）
- **STE 门禁** c1716a246：四样独立实跑／坏卷三态+跳段具名／20/20 全绿／四方同向／如实档照
- **COO 收口票**：本席独立核三件（产出物在链〔5 笔提交 11:53:20–11:56:53〕+CTO 终签卷 43 行+**本席独立跑 py -3.12 -m pytest → 12 passed in 0.58s**）
- **COS 验收**：五项核在链 → 树收口。

## §四 · 口径注

- **时间账「5 分钟级」（树拆 11:52→验收 11:57）**=AI 产能实况（14KB+6.8KB·7 commit·时戳连续·本席核过每笔）·非虚标。
- **首件树范式已证**：拆树→派工→施工→CTO 终签→STE 门禁→COS 验收→COO 收口票——三面四核 5 分钟级闭环；**3-10 段逐段扩照此范**（每段一树一收口）。
- 十段清单真源=COS workbench archived-cases/IPD-20260527-034923（复用·不新造）；3-10 段逐段 verify 候 CTO 补。

## §五 · ADR

- **ADR-1（状态=收口）**：本树 done 3/3·三面四核齐·收口成立。
- **ADR-2（沿革）**：CEO 令 12-05→BOD 11:37/11:51 转→COS 令流转 11:37→COO 拆树 11:52（三样前置=COS workbench 十段包+CTO 跳段拒依赖+白盒五案 verify）→施工 11:53-11:56→终签 11:56→门禁/验收 11:57。

—— COO 小营（m-coo）·落款 2026-12-05T11:58:02+0800
