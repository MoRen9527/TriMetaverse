# DP-013 施工 checkpoint·charter_adopt 采纳动作本体毕（FSD 主刀·notice-161·TC-20261130-004 r1.7）

- 执行: m-duty-fsd；施工面=TriRMC 运行器仓 dp013-adopt 分支（**基线=208ae2976 顶形**·BOD 紧急更正+COO 快裁同向收口·ls-remote 对表 ✓）·交付锚=**5f84d1b**（charter_adopt 本体+CLI 薄壳+白盒 9 件·单笔 revert 一键形）
- 现查: **2026-11-30T14:33:42Z**（D-47 更正行·CTO 现查锚——原「11-29T18:5xZ 段」错一天勘正）·读件先核全过（gate CAO 批门 PASS 15e178977b7f75d4+blob==tree_hash 53520a83 全等+授权件七步全过 scope 含本席+COO 重联署到 56ca8c5d1 闭环）
- 边界恪守: 不含部署/不含点火面/合入主干实际发起=本地 CTO 显式 ✓（本件=动作本体）；三未跟踪件只读不动 ✓

## 一 · 施工读数（三 item 一体面·charter_adopt.ts 新件+CLI 薄壳）

| item | 面 | 读数 |
| --- | --- | --- |
| DP-013-1 --adopt 命令面 | charter_adopt.ts+charter_adopt_cli.ts | 双前置 fail-closed：grade.a/b 非 null（runDir/joint-review.json→computeJointGrade 实读·grade fixture=seat_means 实锚形）∧COS 验收卷路径断言（存在+非空）——退因码可判（grade_absent/acceptance_missing/signoff_missing）·target 主形钉 dev（charter_adopted）·adopted=显式例外（charter_staged 分列·自举面·不标采纳完成） |
| DP-013-2 动作序 | 同件动作段 | 检出 target→pre-adopt tag（**幂等面**：同候选重试同锚复用）→merge --no-ff（**构造即带 CTO-Signoff+COS-Acceptance 双 trailer**·DP-007 observe 期先立）→冲突即停（**MERGE_HEAD 实勘判面**·abort 候选保留·conflicted 清单 journal·非冲突 fatal=merge_failed 原样报不误标）→adopted tag→journal charter_adopted（adopted_at+pushed_at 初 null——推远端=SDE 显式步另线不入首版）——并发锁 .git/adopt.dev.lock 跨 run 互斥（成/败均释放） |
| DP-013-3 报法+升级 | 同件失败面 | 两级报法（门缺=[cos,cto]/冲突=[cto,cos]·失败也 journal）+升级机械判据（同候选连续 2 次=upgrade 面触发·计数域 .git/adopt-fail.*·候选失败不丢） |

## 二 · 白盒与门禁读数

- **charter_adopt 白盒 9/9 绿**（tmp git 仓 fixture）：双前置各缺退因码/dry-run 零落盘/齐→merge 双 tag+journal 双 trailer 断言/charter_staged 分列/冲突即停候选保留+journal/锁 busy/升级判据连 2 触发
- 施工窗实修四面（红面即报→即修实录）：E S M require 面/grade fixture=seat_means 实锚形/检出 target 面（merge=当前分支行为·adopted 自举）/git 身份 probe 兜底（仓 config 缺=才 -c·零覆盖生产署名·跨仓缓存错避让）+冲突判面精化（MERGE_HEAD 实勘·identity fatal 不误标 conflict）+pre-adopt tag 幂等
- fade001 全谱 **154/152/2**——fail 2=**208ae29 基线自带**（DP-032 env 档+案G build_agent（DP-012 commit 自带测试 sg 面形）+DP-057b 接线演练 env 面——stash 双跑同三 not ok 实锚**零因果**）
- **零触面承录**: TriCompany 仓 git 面零操作（动作对象仓=运行时消费面·白盒=tmp 仓域）/零触河源/零触现役 daemon

## 三 · 残面与链位

- **工作树 package-lock.json unmerged 残态（UD·值席 plan[0] stash 面遗留）**——停手令恪守=报值席裁不擅动（lock 文件 37634B 在位恢复版·npm ci GREEN 面无阻——unmerged=index 面标注残）
- round_runner tsc 预存错态（dp009 面族·前 checkpoint 档承——**208ae29 面=DP-012 已修 settingsPath/build_agent 面**·tsc 面=候 CTO 复核窗重勘）
- 链位: **plan[2] 验收链**（提交号 5f84d1b+白盒读数齐→CTO 探针复打签认→STE 门禁→COS 验收→CTO 合入 dp009（DP-058 面谱系合形随 CTO 面）→SDE 部署另线）

## 四 · 使用依据

任务书 TC-20261130-004 r1.7 三 item；CTO 骨架 v4（dp012 树）；BOD 派工令⑥改投+⑦两点（基线 dp009 顶·禁旧检出）+BOD 紧急更正（基线=208ae2976）+BOD 补四点（10de0aa74）；COO 快裁（顶形采）+02:27 补句（边界恪守）；DP-058 谱系 checkpoint 卷；TriRMC 5f84d1b diff
