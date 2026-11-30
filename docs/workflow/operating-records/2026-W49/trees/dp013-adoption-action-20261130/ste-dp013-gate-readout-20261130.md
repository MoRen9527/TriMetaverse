# DP-013 门禁读数卷（STE·并行备跑制·只读测试不改仓）

- **席名**: m-duty-ste（STE 小柯）
- **对象**: sg TriRMC `dp013-adopt @ 5f84d1b`（charter_adopt 采纳动作本体+CLI 薄壳+白盒族 9 件·notice-161·TC-20261130-004 r1.7 三 item）
- **令源**: BOD 转（令源=COS 2026-11-30T22:32:49+0800·DP-013 门禁段·并行备跑制）
- 时戳: %cI 形=2026-11-30T23:1x+08:00（date 现查随 commit）

## §一 白盒复跑 9/9 ✓

- 白盒件=test/fade001/charter_adopt.test.ts（9 案）独立跑（loader 直引形）：**9/9 pass/0 fail EXIT=0**（值席自测 9/9 独立复现 ✓）。
- 九面对表（令面六面全覆盖）：双前置 fail-closed（grade 缺 grade_absent/验收卷缺 acceptance_missing/Signoff sha 缺 signoff_missing 三拒案）+dry-run 零落盘走查+merge --no-ff 双 trailer（CTO-Signoff+COS-Acceptance 面载）+双 tag pre-adopt/adopted+journal charter_adopted+--target adopted 事件分列 charter_staged（不标采纳完成）+冲突即停候选保留+并发锁 lock_busy 跨 run 互斥+连续 2 失败 upgrade=true BOD 转 CEO 机械判据。

## §二 重点六面勘定（代码面+测试面双锚）

| 面 | 代码锚（src/fade001/charter_adopt.ts） | 测试锚 | 判 |
|---|---|---|---|
| 双前置 fail-closed | grade.a/b 非 null（runDir/joint-review.json→computeJointGrade）+验收卷存在非空+Signoff sha fail-closed | 三拒案 code 值面+notify 路由面 | ✓ |
| merge --no-ff 双 trailer | merge commit 构造即带 CTO-Signoff+COS-Acceptance（DP-007 门交互） | 案5 trailer 面载断言 | ✓ |
| tag 幂等 | pre-adopt tag 打候选顶→merge→adopted 双 tag | 案5/案6（--target adopted 分列 staged 不标完成） | ✓ |
| journal 两时点 | adopted_at+pushed_at 初 null·推后回填（COS 按两时点判超期）·失败也记 charter_adopt_failed | 案5 journal 面载+案7 failed 面 | ✓ |
| 锁 | <target>/.git/adopt.<target>.lock 跨 run 互斥（存在即拒 lock_busy） | 案8 第二采纳拒 | ✓ |
| 冲突即停候选保留 | 冲突即停不自动解·候选保留+conflicted 清单·连续 2 失败/阻塞 1 工作日→升级 BOD 转 CEO | 案7+案9 upgrade 机械判据 | ✓ |

## §三 全谱+既有失败逐族归因（独立验·禁转抄遵守）

- **全谱（主仓 dp013-adopt 现役面·node_modules 在位形）**: **655 tests/644 pass/11 fail/EXIT=1**（npm test node22 形）。
- **白盒域（DP-013 引入面）净**：9/9+全谱 644 绿——5f84d1b 引入面零新增红 ✓。
- **11 fail 逐族归因（独立验实锚·零转抄）**：
  1. **node:sqlite 代际族**（server/config-endpoints+internal-auth+config-sync app-sync-status+cron app-cron 等文件级挂）：单跑深勘=**ERR_UNKNOWN_BUILTIN_MODULE: node:sqlite**——runner node22 build 无该内建模块·环境代际面非产码缺陷；
  2. **跨分支同红预存实证**：DP-058 门禁跑（dp058-adoption 分支）同族文件同挂（本席自跑两分支对照实锚·DP-058 卷 10 fail 家族同形）——非本分支引入；
  3. ctx.cwd TriMC×2（A-TriMC 面）/DP-032 R 形（env 档·DP-058 双定谳零因果承+两分支同红）/DP-057b 回退演练/LG-017 pre-receive sandbox/registry v3 14 employees（RMC 真源 14 席形态 vs MMC 13 面差·候勘不判）——同族预存/环境/形态差面。
- **归因小结**：11 fail 全数=环境代际面+跨分支同红预存面+形态差面——**零产码缺陷·DP-013 引入面零新增**。

## §四 附注

- 并行备跑制遵行（不候 CTO 复核·只读测试不改仓——白盒跑零写面·全谱跑零生产触·worktree 试跑因 node_modules 缺位废弃转主仓直跑如实注）。
- 首读数点后续跑全谱毕——本卷=全读数卷（首读数+终读数合一·时序在卷）。

## 使用依据

派令（BOD 转·COS 22:32:49+0800）；TriRMC 5f84d1b diff（charter_adopt.ts+白盒 9 件）；实测 log /tmp/dp013-full2.log+单跑勘形卷；DP-058 门禁读数卷（跨分支对照基座）。
