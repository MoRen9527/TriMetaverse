---
sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-git-identity-inspect-20261228.md
syncMode: 随卷快照
lastSyncedAt: 2026-12-27T17:58:23Z
executor: SDE（小布）
order: COO 随窗顺带只读检视令（rhy fleet git identity·周迁移 qualify 断言败 consecErr16 修复候选）
---

# rhy fleet git identity 只读检视卷（COO 令·检视卷出呈）

## 一、检视结论（根因定谳）

**周迁移 qualify_exit 2 根因=qualify 默认 repo 错位+该 repo 零 identity**：

1. qualify.py 默认 repo=`Path(__file__).parents[2]`=**/srv/fleet/TriCompany**（job 未传 --repo→走默认）；而 shift 主链操作对象=/srv/fleet/TriMetaverse（有 identity）——**检的 repo 与干的 repo 不是同一个**。
2. rhy /srv/fleet/TriCompany：**repo 级零 identity+全局级零 identity+git log 空**（无提交史——fresh clone 从未 commit）→ `check_git_identity` has_name/has_email 双 False → 断言败 → exit 2。
3. consecutiveErrors 16=此因连周累积（非 notify 腿·notify 腿为另一独立面——rhy→sg:8712 TCP-BLOCKED 已另卷）。

## 二、修复候选（候授权·本席未动）

- **候选形（推荐）**：rhy /srv/fleet/TriCompany 补 repo 级 identity——对表仓作者惯例形（TriMetaverse 面 author=MoRen / 81227665+MoRen9527@users.noreply.github.com）：
  `sudo -u fleet git -C /srv/fleet/TriCompany config user.name "MoRen"` + `user.email "81227665+MoRen9527@users.noreply.github.com"` 两键
- 备选：全局层配置（影响 rhy fleet 全 repo——面大不推荐）；或 qualify 调用显式 --repo=TriMetaverse（改 job payload=动 rhy cron 面·面更大）。
- 授权面：rhy face 触达（git config 两键）——候 COO/COS 授权即改（30 秒操作·改后下轮周日迁移自验）。

## 三、读数依据

- rhy 只读检视（git config 三层/log 两仓/qualify.py 110-140 行源读）——零变更零触。
- 关联卷：sde-r2-beat-fail-fix-20261227.md §五（周迁移面初探）·勘修单 1bee652aa（C 案链）。

## 四、执行尝试与形态升级（01:59 授权达·02:00 执行·停刀回报）

- 执行令（COS 4bc43b5d2·两键）落地即撞形态墙：**/srv/fleet/TriCompany 非 git 目录**（.git 不存在——root 侧实证·裸工作副本 Dec 11/Nov 8 形：node_modules/packages/runtime 三件·TriMetaverse 对照 .git 在位 fleet 属主）→两键 config **fatal 落空零残留**。
- 昨夜「log 空=无提交史」读数勘正：实为「非 git 目录」fatal（非 fresh-clone 未提交形态）。
- 修复三形（候 COO/COS 再裁）：
  - **(i) git init+两键（推荐·最小形）**：目录就地 git init+补两键——qualify 门过+chain commit 需求覆盖·30 秒可逆零 daemon 触；
  - (ii) 正形 clone 换目录：真 git 化（远程拉取替换目录）——动 runtime/cognition 在役树·面大候窗；
  - (iii) qualify 显式 --repo=TriMetaverse：动 job payload（rhy cron 面）——面更大。
- 授权值面注记：裁值 email=MoRen9527@users.noreply.github.com（无 81227665+ 前缀·与 TriMetaverse 面 author 惯例微差）——照裁逐字执行态·再裁时请定稿值形。

## 五、再裁执行毕（7421b1f23·02:02:40 +08·自排空档注记=宿主睡眠风险前置消除）

- `git init`：Initialized empty Git repository in /srv/fleet/TriCompany/.git/（fleet 属主）
- 两键落定（**email 定稿=81227665+MoRen9527@users.noreply.github.com** 仓作者行逐字形·name=MoRen）：
  - config --local 回读：user.name=MoRen·user.email=81227665+MoRen9527@users.noreply.github.com ✓
  - status --porcelain=3 行（既有工作副本文件转 untracked·git 化正常态）
- **qualify 门等效断言**：check_git_identity 同法模拟=identity-OK（name/email 双 nonempty）→ 下轮周日 01-03 迁移 qualify_exit 0+consecutiveErrors 归零=自验锚（照 COO 口径）。
