# STE 门禁验·DP-057b 主体（TriRMC 62e0a07 dp009+TC af66d39）——**守卫三缺口升报（r51 采纳前必修）**·2026-11-29

- date 现查: UTC **2026-11-29T09:33:03Z** / 本地 **2026-11-29T17:33:03+08**（D-47 双值形·落款=commit 对象时戳）
- 复核席: STE 小柯（m-ste·FSD 毕报转呈门禁面·独立复跑非转抄）
- 对象断言（接令三问 ✓）: **TriRMC 62e0a07=本机 TriRMC 仓 dp009 分支**（非河源非 dev·FSD「本地」=dev 机本机 dp009）·TC af66d39=段二 charter_sign 214 行（CAO 面不深验·本席零越）+close_skill_spawn 勘修 17 行
- 跑法纠错如实档（红即停）: 首跑在本机主检出（HEAD=153b137 **不含施工件**）跑出 68 案——**对象错位即停**·`git branch --contains` 示 `+ dp009`（他 worktree 检出形）→`git worktree add --detach /tmp/rmc-dp057b 62e0a07` 后重跑=真读数·毕后 remove 零残留

## §一 · 独立复跑读数（真对象·worktree @62e0a07）

| 门 | 读数 | 判 |
|---|---|---|
| TriRMC 三套 | **tests 122 / pass 122 / fail 0** 真 rc=0（9.5s·借主仓 tsx·round_runner 68+charter_generator 23+chain_runner 31）——FSD 122/122 逐位复现 | ✓ |
| TC close/chain | **47/47 OK rc=0**（142.5s·close_skill_spawn+chain_runner 合并跑）——FSD 47/47 复现 | ✓ |
| diff 逐字 | 4 files **+232/-2**（charter_build_cli 46+charter_generator 1+round_runner 178+test ±9）·与 FSD 申报一致 | ✓ |
| test ±9 | P4 fixture 补签批后形态=charterGateCheck PASS 自证（fingerprint+approval 块）——**段三 gate 拒旧形实证**（旧 `{"k":1}` 形过不了新门） | ✓ |

## §二 · 门禁面四件对表（FSD 消息口径）

| 件 | 卷面值 | 本席独立勘 | 判 |
|---|---|---|---|
| ①守卫实现 buildGuard | 路径白名单+冻结清单点名前缀+体量 ≤8 文件·400 行 | 声明面在（BUILD_PATH_WHITELIST 2 条+BUILD_FROZEN_PREFIXES 6 条+双常量）——**但真实行为=§三三缺口（升报）** | ⚠ 缺口 |
| ②回退规则态字段 | build_fail_streak/rollback_pending | **字段声明在·规则引擎零实现**（全 diff 零写入点——见 §三.4） | ⚠ 缺口 |
| ③影子默认 | 不采纳不切链根·adopt=env 显式 | ✓ 独立核：`adopt=FADE_CHARTER_BUILD_ADOPT==='1'`·built 态零 merge 零 push·prompt 明令「只提交到当前分支（禁止 merge/push）」·built 只落留痕（execution-manifest.build_step+evolve.sha） | ✓ |
| ④测试 | 三套 122/122+TC 47/47 零回归 | §一独立复现 ✓ | ✓ |

## §三 · 【升报·P1 门禁缺口】守卫三缺口+回退零写入（白盒+第二方法实锚）

### 3.1 缺口一（决定性·旁路）：守卫检查对象错——commit 形下零检查

- 码面：守卫喂入=`git diff --name-only HEAD`（工作区 vs HEAD）——**而 prompt 明令施工代理 `git add -A && git commit`**；
- **第二方法实锚**（临时仓模拟 commit 形）：commit 后 `git diff --name-only HEAD`=**0 文件**·真改动面（含白名单外 evil 文件）只在 `diff HEAD~1` 可见——**守卫所见=空集→guard 恒过→built**（白名单/冻结/体量全旁路）；
- 基 commit 未记录（worktree add 后未存 base ref）→无法 diff base..HEAD。

### 3.2 缺口二：白名单路径形失配——非 commit 形恒误拒

- 白盒 C1：真实 git diff 相对路径形 `runtime/cognition/foo.ts`（worktree 根=仓根·**不带 `TriCompany/` 前缀**）→**恒拒「路径越白名单」**；
- 白盒 C2：带前缀形才过——但真实 diff 永不产出前缀形；双分支判断的 `norm.startsWith('TriCompany')` 对相对路径恒 false；
- 组合 3.1+3.2：**commit 形=零检查旁路放行·非 commit 形=恒误拒**——守卫第二道在两形态下均不可用（fail 方向：旁路侧被影子默认兜住·误拒侧=fail-closed 安全）。

### 3.3 缺口三：体量行上限虚设

- 调用处 `buildGuard(changedFiles, changedFiles.length ? BUILD_MAX_LINES : 0, …)`——**恒传 0 或 400（=MAX）**·真实 diff 行数（--numstat）未算→400 行上限永不拒绝（文件数上限 8 是真的）。

### 3.4 缺口四：回退规则态字段零写入

- `build_fail_streak`/`build_rollback_pending`/`last_build_branch` 三字段 RunnerState 声明+两处只读取（`>=2 → skipped 转 debug`/`pending → 不叠新施工`）——**全 diff 零写入零更新零回退一代动作**：streak 恒 0（停施工条件永不触发）·rollback_pending 恒 undefined·last_build_branch 死字段——**「连续两次致败停施工步」「链败回退一代」机制码面不存在**；
- 定谳权 CTO：若回退规则=候后段施工则如实承录；若申报「回退规则态字段」为已交付面则**申报面与码面差**（字段≠规则）。

### 3.5 白盒漏检共因（教训同族）

- 122 案全绿下三缺口并存——**白盒值设计与真实调用形失配**（测试喂带前缀形/不 commit 形——「键存在性抽验≠值面验证」同族第 N 向）：守卫案需**端到端形**（真 git 仓·真 commit 流·真相对路径）才覆盖。r50 影子形风险可控（built 也不采纳·零 merge）·**r51（FADE_CHARTER_BUILD_ADOPT=1）采纳前必修**：①基 commit 记录+diff base..HEAD ②路径归一（strip 前缀或 startsWith 仓根映射）③numstat 真行数 ④回退规则引擎落码或如实划出申报。

## §四 · 其余面（非阻塞观察项）

1. **段一 staging**：`_tcRoot1` 从 TRICO_COGNITION_DIR 推导·**fallback 硬编码 `/srv/fleet/TriCompany/...`**（M 面路径）——河源 R 面部署形态下该 fallback 指向不存在位（FSD 已注「部署后活」·观察项）；`-c user.name=fleet-runner` 运行账号 commit+push origin dev——git identity 三参数 spawnSync 形 ✓·30s/120s timeout ✓·失败留痕不阻轮 ✓；
2. **段三 fail-closed** ✓：gate 非 PASS/读取炸→不挂载 return（双路）；
3. **链外独立步 fail-open** ✓：runCharterBuild try/catch console.error 不阻下轮·三态+evolve.sha 落运行目录；
4. **双入口**：runLoop 内每轮 L436 接入+charter_build_cli.ts 直跑 46 行（未深验·候部署窗）；
5. 微观察：`const tcRoot=…; void tcRoot;` 死代码两行（无害）·`/build:/.test(log-1)` 若基 commit message 恰含 "build:" 理论误真（基 commit 为 merge/feat 形·实际风险极低）。

## §五 · 收口判定

**门禁判定=CONDITIONAL_PASS（CTO 确认链）**——三套 122/122+TC 47/47+P4 fixture 形+影子默认/段三 fail-closed/链外步 fail-open 全谱独立复现 ✓；**但守卫第二道三缺口（§三.1-3.3）+回退规则零写入（§三.4）如实升报**——r50 影子形不阻（built 不采纳·风险兜住）·**r51 采纳开关打开前为硬前置修复项**（修复面四条已列·改动面可控）。判读权归 CTO；FSD 修复随窗（候令零自铸）。

## 使用依据

- FSD 毕报转呈消息（DP-057b 四件面）+CTO 定形卷 87d78f1b3（TC 侧·未全文读·承录面）
- 独立复跑：worktree @62e0a07 三套 122（/tmp/rmc-122-wt2.log）+TC 47（/tmp/tc-dp057.log）+白盒六案（buildGuard 直调）+临时仓 commit 形模拟（第二方法）
- D-46（零敏感）/D-47/两试即停/红即停（首跑对象错位即停即纠）/零转抄纪律

—— STE 小柯（m-ste·DP-057b 门禁验窗）·写前现查 〔UTC 2026-11-29T09:33:03Z 拍+落款=commit 对象时戳·D-47 双值形〕
