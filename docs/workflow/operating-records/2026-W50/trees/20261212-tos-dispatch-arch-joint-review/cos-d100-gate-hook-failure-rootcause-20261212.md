# D-100/D-101 闸「hook failed / 闸身不可达」根因与修复卷（sg 域内自修）

- date 现查：2026-12-12T16:08:38+0800（D-47 原值）
- 令源：BOD 派修 ntf-mxk4p2du1sf2eg（CEO 直令转派·sg 域内自修·不占联审主线）
- 牵头：m-duty-cos；验证：sg 14 席
- 范围：sg 本机 `/srv/fleet/TriCompany/scripts/ops/gate/` 闸件归位——**零改 settings.json·零改 hook 代码·零动本地域/R 面**

## §一 · 现象

CEO 观察：M-SG 14 席大量出现「PreToolUse:Bash hook failed」「[d100-gate] 闸身不可达」（同族还有「[d101-gate] 闸正身不可达」，COO 席本日 15:4x pane 实录）。

## §二 · 根因（实证）

**根因：sg 的 `/srv/fleet/TriCompany` 在 2026-12-11 19:56 被收敛成只剩 `node_modules/ packages/ runtime/` 三个目录（非 git 检出），`scripts/ops/gate/` 闸正身随之消失。** 三个 PreToolUse hook 都按固定相对路径找闸正身，找不到即按设计 fail-open 并以退出码 1 + stderr 留痕——这正是「hook failed / 闸身不可达」的来源。

| 证据 | 读数 |
|---|---|
| 目录现场（修前） | `/srv/fleet/TriCompany` 只有 node_modules（12-11 12:02）、packages（12-11 16:54）、runtime（11-08）；目录 mtime=2026-12-11 19:56:03；`git rev-parse` 报 not a git repository |
| hook 闸正身解析 | `.claude/hooks/d100-gate-hook.mjs:16` `GATE_REL=['..','TriCompany','scripts','ops','gate','d100-tool-entry-gate.mjs']`；d101/d47 hook 同形（d101-denied-retry-gate.mjs / d47-timestamp-gate.mjs） |
| fail-open 退出码 | `d100-gate-hook.mjs:92-95`：`if (r.missing) { console.error('[d100-gate] 闸正身不可达…'); process.exit(1); }`——退出码 1=非阻断错误，Claude Code 将其显示为 hook failed |
| 闸件来源完好 | bare `/srv/git/TriCompany.git` dev（8171a71）`scripts/ops/gate/` 三闸齐全 |

**排除项（逐条核过）**：

1. **BOD 改 settings.json 不是原因**：`~/.claude/settings.json` 对 `.bak-20261212-model-tiers` 的 diff 只有新增 `ANTHROPIC_DEFAULT_*_MODEL(_NAME)`、`ANTHROPIC_MODEL`、`model` 等模型档键；**用户级 settings 修前修后都没有 hooks 段**。hooks 全部挂在项目级 `.claude/settings.json`，该文件最后一次改动是 2026-12-02（212f3262c 时刻闸 enforce 挂载），本次未动。
2. **2.1.346 升级不是根因**：hook 事件名、入参形（`hook_event_name/tool_name/tool_input/cwd/session_id`）在本版照常工作——修复后三 hook 真 envelope 模拟均 rc=0，time-gate hook 本日 15:57（CTO 席）和 16:06（本席 SendMessage）都正常拦截，说明 hook 链本身在跑。升级的作用只是**放大可见度**：14 席本日 15:4x 统一重启到 2.1.346 后，退出码 1 的 stderr 以「hook failed」显式呈现，于是大面积被看见。闸件缺失本身从 12-11 19:56 起就存在（CTO J1 d101 顺判与 COO 席 pane 实录同源）。

## §三 · 修复

- 动作：`git -C /srv/git/TriCompany.git archive dev scripts/ops/gate | tar -x -C /srv/fleet/TriCompany`——**只补回闸件目录**，不覆盖、不删除既有的 node_modules/packages/runtime（谁收敛了该目录、为何收敛=另案候查，本修不翻其决定）。
- 完整性：三闸 sha256 前 16 位与 bare dev 逐件对表一致——d100 `5be47e74a9b2a7ef`、d101 `c844b9976b28b01e`、d47 `990c02f5e244f3e6`。
- 修复时刻：2026-12-12 16:05:54（目录 mtime）。

## §四 · 验证

**本机自测**：d100 hook `--selftest` ALL PASS；d47 hook `--selftest` ALL PASS；d101 hook 自测需正身样本（SKIP·非故障）。真 envelope 模拟（Bash `ls`）：d100 rc=0、d101 rc=0。

**抽席验证（3 席）**：FSD／STE／SDE 各执行一次 Bash 探针（echo d100-probe-<席> ; uname -n），均回报**无**「hook failed / 闸身不可达 / 闸正身不可达」字样。

**14 席全量复验**（原生 SendMessage 派探针·席位原生回执）：

| 席 | 结果 | 席 | 结果 |
|---|---|---|---|
| m-duty-cos（本席） | 无（本席自 16:05 起 Bash 调用零 hook 报错） | m-duty-cso | 无 |
| m-duty-coo | 无 | m-duty-pm | 无 |
| m-duty-cto | 无（并注 time-gate 拦截正常＝hook 链在跑） | m-duty-rdt | 无 |
| m-duty-cpo | 无 | m-duty-sde | 无 |
| m-duty-cmo | 无 | m-duty-fsd | 无 |
| m-duty-ste | 无 | m-duty-cfo | 无 |
| m-duty-cho | 无 | m-duty-cao | 无 |

**结论：14/14 席 Bash 工具调用零 hook 报错（复验收齐 2026-12-12T16:09:25+0800）。**

## §五 · 残面与建议

1. **复发风险**：`/srv/fleet/TriCompany` 现仍不是 git 检出，闸件是单点归位——**谁在 12-11 19:56 收敛了该目录**需查清（疑为部署/清理脚本或某席手动操作）；若再次收敛，闸件会再丢。建议（设计面·候 BOD 派定）：①恢复 sg TriCompany 只读检出（并定期 fetch 跟 dev），或 ②给 sg 席位设 `TRI_COMPANY_ROOT` 指向专用只读检出（hook 已支持该 env·`d100-gate-hook.mjs:21-23`）——②需写 settings env，属配置面，须 CEO 直接确认。
2. **可见度建议**：hook 缺闸时目前退出码 1（每次 Bash 都报），在长期缺件场景下会淹没真告警；可考虑「首次报+之后静默计数」——属 hook 代码改动，归 CTO 设计、BOD 派施工，不在本次自修范围。
3. **联审互引**：CTO J1 卷「d101 sg 闸停用（P2）」按本卷**已归位销项**（CTO 16:0x 回执确认）；J4 汇总 P2 清单相应标注。

## §六 · 实施归属

- 本次修复：sg 域内自修（BOD 明令·闸件归位=数据面恢复·不涉代码与配置改动）。
- 残面 1/2：设计建议，施工候 BOD 派定（TRI_COMPANY_ROOT 涉 settings=CEO 直接确认）。

—— m-duty-cos（D-100 闸派修牵头·根因卷）
