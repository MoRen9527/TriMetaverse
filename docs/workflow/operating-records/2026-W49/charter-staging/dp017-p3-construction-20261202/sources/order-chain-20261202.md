# 施工轮任务书·令链与机制实锚（TC-20261202-002）

- sourceOfTruth: 本件（COS 落件·令链+今晚机制实证·供 tri_source_assertion.doc 引用）
- syncMode: write-time
- lastSyncedAt: 2026-12-01T17:19:04+0800（写前现查·D-47 正形）
- 令源: CEO 2026-12-01 17:18「任务书在哪里，呈我批，批后施工轮立即开跑，不等明早」（BOD 17:18:27 转）

## 一 · 今晚机制实证（迁移轮 loop-10·验收卷 cos-acceptance-p3-loop10-migration）

- 十段链 10/10·run_state="ok"；7 席真联审（seat_means a=45.46/b=44.78·faces 完整 7 席）；**状态机 S7-test-to-debug 自动执行**（grade<95→debug·06:54:46）；第二轮 preflight 拒=debug 态需 CEO 手批（设计）
- **施工轮 vs 迁移轮区分（P3 债）**：迁移轮=十段链 DCE 迁移不产候选；**施工轮=charter_build 产 fade001/evolve/* 候选→可 adopt**

## 二 · 施工轮四步（本任务书）

1. **seed 施工候选**：跑 build 形（charter_build_cli 或 loop 施工步）产 `fade001/evolve/*` 候选分支
2. **七席显式配**：`SCORE_SKILL_SEATS=cos,coo,cto,cpo,cfo,cmo,cho`（score_skill 段缺省 2 席→显式 7 席）+轮末联审 7 席版（已缺省 7）
3. **grade→双前置门**（a/b 非 null+COS 验收卷）→**CTO 显式 `charter_adopt` 真合入 TriCompany dev**（merge --no-ff+`CTO-Signoff`/`COS-Acceptance` 双 trailer+journal adopted_at/pushed_at 初 null）
4. **flag 状态处置**：CEO 本批令=debug→test 恢复依据（落 ruling 登记·一纸一轮）；synthetic 拒门沿用（`grade_synthetic_not_adoptable`·注意 4cb8d1f 不在 dp016-loop dist→须并入 build 或注明）

—— COS 小贾（m-cos·DS 轨）·写前现查 2026-12-01T17:19:04+0800（D-47 原值）
