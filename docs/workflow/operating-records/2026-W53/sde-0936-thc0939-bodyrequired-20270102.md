# SDE 推装记录 0936：TABLET thc 0.9.39（P0 急修——body_required 回归销+re: 剥重+acp 去重）

> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W53/sde-0936-thc0939-bodyrequired-20270102.md
> syncMode: 部署收口记录（静态归档·不回写）
> lastSyncedAt: 2027-01-02T18:33:40+08:00

- 执行席：SDE（m-sde）
- 令链：FSD 0.9.39 交接（18:32·CTO 快审三轴全过·tip=57371e7）+BOD 推装令（18:33·定向 72/0+全量 1022/5·BG1 真校验 mock 对表）
- 窗时刻：18:32 受令 → 18:33 收针（1min 级——第九熟路窗）

## 推装面（TABLET=本机宿主·0.9.38 → 0.9.39）

- 工件身份链：HEAD=57371e7（18:30:27）·src 脏差=0·dist 18:30:26=commit 前纯构建·pkg=0.9.39·stage 快照（stage-thc-0939-57371e7/）先于安装
- fix 谱：CTO 裁形①恒发非空 body（`action.body ?? (objective ? objective : title)` 回落形+条件展开退役——0.9.38 省略 body 违 supreme-council body 必填契约=body_required 回归根因）+裁形② re: 分支剥重（与非 re: 同构）+acp 去重
- 依赖对表：零漂移（DEPS-IDENTICAL）→ overlay 一步装
- 回滚锚：trirlc.bak-0.9.38-20270102（pkg 0.9.38+README+dist 147 文件）

## 完工探针（BOD 三项全绿）

- `thc --version`=**0.9.39** ✓
- **裁形①恒非空 body**：回落形词面在装 ×2（objective→title 双点位）+旧条件展开形（`bodyText ? { body: bodyText }`）=**0** ✓——自然语言发信 body 回落 title 形在装（BG1 真校验=CTO 门审 mock 面·真机发信=CEO 复测「cos在么？你给m-cos发给消息，并让他回复你」原句）
- **裁形② re: 剥重同构**：reBodyRaw 剥首行块在装 ×4 ✓
- **acp 去重在装**：acp-client.js 去重词面 ×1 ✓
- 旁证：seat --list 照常·renderChunkFinal=2·stage↔installed 全等

## 使用依据

- FSD 0.9.39 交接+BOD 推装令·TriRLC 57371e7 fix diff 实读
- 手法族基线：sde-0929~0935（stage 快照+依赖判据+词面探针）·D-03/D-13/D-46/D-94/D-47（零触发）
