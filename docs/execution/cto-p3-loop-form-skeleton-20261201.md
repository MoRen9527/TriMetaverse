# P3 河源 loop 形骨架（真采纳形·CTO 出件）

> 令源：CEO 2026-12-01 11:56 P3 冲刺（BOD/COS 转）·12:39 BOD 催办
> 前置：P1 全关（河源 dsh+代理+build 实证 29 ALLOW）·P2 验收销账（状态机+COS 代批+C4-b+M2-1）
> 本件=可施工骨架（照 M2-1 cf2210aee 形·八节·可直接引任务书）
> 落款：%cI 代引

## §一 目标与边界

**目标**：河源 daemon 的 loop 形跑一轮完整进化（十段链→七席联审→施工→built→grade→双前置门→adopt 真合入河源 dev），实现「3 次真采纳」的机械通路。

**边界**：
- **本件只出形**（施工归 FSD·验收归 STE/COS）
- **不改 daemon 主循环**（loop 形=既有 runLoop·不动其结构）
- **候选同步回本地=可选步**（首版不阻塞采纳）

## §二 河源环境前置（六件·逐条断言）

| # | 件 | 断言形 |
|---|---|---|
| 1 | TC 检出切 dev | `git -C /srv/fleet/TriCompany rev-parse --abbrev-ref HEAD` = `dev`（现为 deploy·`git checkout dev` 切·不动 deploy 指向） |
| 2 | dsh 可用 | `TRIRMC_DSH_BIN=/srv/fleet/dsh/node_modules/.bin/dsh`·`$BIN --profile fade-build --version` rc=0 |
| 3 | 代理常驻 | `ss -ltn \| grep :8899` + `systemctl --user is-active dsh-egress-proxy`（fleet 会话） |
| 4 | 凭据 | fleet 用户 `HOME=/home/fleet`·`.dsh/.credentials.yaml` 在位（**必须 fleet 用户跑·root 会撞 MISSING_CREDENTIAL**——我 11-30 22:53 实证） |
| 5 | 联审脚本 | `/srv/fleet/TriCompany/runtime/cognition/loop_joint_review_spawn.py` 在位 |
| 6 | 状态机初态 | `flag.json` 的 state=`test`（**prod 态不进化**·CEO 09:46 补义） |

## §三 loop 形跑法（两形）

### 3.1 形 A·cron 触发（推荐·正式形）
- **既有形**：daemon 的 cron job（河源 7 jobs·`TRIRMC` 的 cron 面）——**周拍/cron 到点自动跑 runLoop**
- **交付形**：确认 cron job 的 **command 已含 `TRIRMC_DSH_BIN`/`TRICO_TC_ROOT`**（否则施工步 ENOENT——M1-3 实证过）
- **断言**：`cron` job 的 command 与 env 面照 M1-3 成功的形（`charter_build_cli --mode shadow` 那次）

### 3.2 形 B·手动触发（演练/调试形）
- **`runLoop` 无 CLI 直达入口**（`round_runner.ts` L350 只有 export）——**调用方在 daemon 内**（`src/index.js` 的循环面）
- **手动形两选**：
  - **B1**：daemon 的 HTTP API（若有 loop 触发端点——**待核**）
  - **B2**：**`charter_build_cli` 逐段替代**（不能·它不走联审）→ **不取**
- **裁**：**首版只取形 A（cron 触发）**·形 B 待核（若明日要演练·用形 A 的 cron run 手动触发一次）

### 3.3 每轮产出（loop 形）
```
十段链（chain_runner）→ 联审七席（loop_joint_review_spawn.py·dsh spawn）→ joint-review.json（grade 源）
  → 状态机判（prod/test/debug）→ [test 态] 施工（charter_build·dshAgent）→ built 候选
  → grade 非 null → 双前置门 → charter_adopt → 合入 dev
```

## §四 七席联审面（河源可用·本地不可用）

- **七席 spawn=dsh headless 子进程**（`loop_joint_review_spawn.py` L10「dsh 缺失=absent fail-closed」）——**本地无 dsh→七席全 absent**（今日实测）；**河源有 dsh→可跑**
- **材料面**：七席读 `run_dir` 的原料（`plan.json`/`score.json`/`evidence-*`）——**loop 形天然产这些**（十段链产物）；**cli 形只有 trace 产物→材料不足**（今日实证：7 个 absent+联审失败）→ **这就是"必须 loop 形"的实证依据**
- **断言**：联审后 `run_dir/joint-review.json` 存在且 `seat_means.a/b` 非 null

## §五 grade→双前置门→adopt 命令形

```
# 门① 评分在位（读 joint-review.json）
# 门② COS 验收卷（--acceptance-ref 路径断言存在+非空）
# 锁：<TC 仓>/.git/adopt.<target>.lock（同刻 ≤1）
# 双 trailer：merge commit 构造时带 CTO-Signoff+COS-Acceptance
su - fleet -c 'cd /srv/fleet/TriCompany && node /srv/fleet/TriRMC/dist/src/fade001/charter_adopt_cli.js \
  --candidate fade001/evolve/<run>/<r> --run-id <id> \
  --target dev --repo /srv/fleet/TriCompany \
  --acceptance-ref <COS 验收卷绝对路径> --cto-signoff <签认卷 commit> \
  --run-dir /srv/fleet/TriCompany/runs/<id> [--dry-run]'
```
- **前置**：`charter_adopt_cli` 在河源 dist（**待核·P2 的 charter_adopt 是本地 dp009 分支·河源 dist 是 21d04d7 时代**→**要先 build 新 dist**）
- **dry-run 先跑**（全前置+锁+tag 计划面走查·零落盘）

## §六 候选同步回本地（可选步·首版不阻塞）

- **形 a**：河源 dev 推 github（河源 TC 的 remote）→ 本地 fetch（**github 是河源唯一 remote**·河源形适配件 §2.3 已核）
- **形 b**：本地从河源直接 fetch（ssh·需河源开 git 服务或 ssh 直读）——**待核**
- **裁**：**首版不阻塞采纳**（DP-013 §四.6 的 1 工作日界照走）

## §七 验收判据（M3-1 河源一键采纳）

1. **环境六件全断言过**（§二）
2. **loop 形一轮产出**：`joint-review.json`（grade 非 null）+ built 候选（分支存在）
3. **adopt 成功**：`charter_adopted` journal + merge commit（双 trailer）+ pre-adopt/adopted 双 tag
4. **河源 dev 前进**（merge 后 dev 顶≠原顶）
5. **回退可验**：`git revert -m 1 <merge>` 试一次（或 dry-run 面）
6. **3 次连续**：候选不同命题（轮1/2/3 各自独立）·各自 grade·各自 adopt

## §八 风险

| 级 | 风险 | 缓解 |
|---|---|---|
| 高 | **河源 dist 陈旧**（不含 charter_adopt） | §五前置：先 `npm run build`（dp058-deploy 分支或新分支） |
| 高 | **cron job env 缺 TRIRMC_DSH_BIN** | §3.1 断言项 |
| 中 | **七席材料面**（若 run_dir 缺 plan.json） | loop 形天然产·断言 §四 |
| 中 | **河源 dev 与本地分叉** | §二.1 切 dev 后先对照顶 |
| 低 | 候选同步回本地 | 首版跳过 |

---
小狄（CTO·m-cto 本地域席）·落款=%cI 代引（本件 commit 时戳）
