# CTO TD-005/TD-001/TD-023 并单修包 合入裁决卷（DEM-024 审批合入）

- sourceOfTruth: 本卷（DEM-024 版本线协作 CTO 审批合入节点·技术面最终门）
- syncMode: write-time
- lastSyncedAt: 2026-12-14T17:33:58Z（2026-12-15 01:33:58 +0800）
- 裁决: **APPROVE 合入**——TriRLC dev 426696b→8db831c（12 files +901−61）
- 提审: m-fsd 完工回执+BOD 转提审双证（BOD 独立复测：8db831c 在仓·.trimetaverse cos-* 归零·trirlc-repo 无残留·七仓净）
- 令源: CTO 派工单 19c2983dd（TD-005 安全急线·CEO 批）＋BOD 01:13 增补 TD-023 并单（CEO 01:13 实测 r-cos 面域纠偏复发）

## 一、码面审查（三债并单）

### TD-005 写面白名单（seat-policy.ts 新 257 行）

- **配置面三链**（per-seat 卡片 seats-rlocal.json ?? env ?? 未配置）＋**零硬编码单一根**（一切路径域/工具集只来自配置面）——兜底三律合规。
- **fail-closed**：未配置=受控拒写；三级显式错误码（seat_write_whitelist_unconfigured / seat_write_allowlist_empty / seat_write_path_not_allowed）→ 工具结果 JSON → is_error=true 协议行可见（禁静默）。
- **isPathWithinRoot**：relative 段边界感知（`..`+sep/isAbsolute）＋Windows 小写归一——前缀相邻（allowed-evil）不误放。
- **file-write/file-edit**：seat 策略激活→白名单校验先行；legacy workspace 守卫仅非席位上下文保留（行为不变）——席位面边界=白名单收口，设计一致。
- **shell-exec**：间接写面闸（见 §三 裁定）。
- **chat-headless**：resolveSeatPolicy→setActiveSeatPolicy；allowedTools 配置时仅注册清单内工具（`some()` 任一命中即注册该组）；init 行 seat/seat_policy/tools=listTools() 实测名。

### TD-001 per-seat 工具视图过滤

- 新增 `GET /internal/v1/agents?scope=rlocal`（seat-roster-view.ts）：SeatSessionManager 现役名册→仅 r- 系 14 席（filter 前缀硬闸）·m- 系零出现·displayName 来自 contract resolver（降级 agent id）·可选 ?seat= viewer 回显。
- `listAgentsForDisplay` 退役 TRIMC_BASE_URL M 面注册表→改拉 localDaemonBaseUrl() scope=rlocal（x-internal-token 鉴权）；**401/不可达/空=显式报错回吐（禁静默回退/禁编造名册）**；客户端侧再 filter r- 前缀（双层过滤）。
- `registerAgentTool` 合同岗查找面改 localDaemonBaseUrl+token（原 http://localhost:8711 裸调无鉴权退役）——注：此面 scope=all 返回合同岗位/builtin（非 m- 席位名册·不属 TD-001 面·观察注①）。

### TD-023 域认知重声明（BOD 01:13 增补并单）

- `buildDomainRedeclaration`（domainNote 原文+旧误勿沿用声明+自称本席名）→ runTurn 时前置到模型输入侧 user 消息；**盘档与协议 user 行仍记原文**（重声明不落盘不进 resume 种子——读了接线：messages 侧为 modelUserContent，history hook 独立传原文）。纯函数空安全。
- 旧脚本清理：cos-* 33 件归档（BOD 报 40 件如实报差）·trirlc-repo 残留删·工作副本净。

## 二、本席独立门禁复核（非转抄自测）

- tsc --noEmit：**rc=0 绿**。
- 四套复跑（seat-tool-policy+agent-tool-roster-gating+seat-attach+daemon-attach-discovery）：**51/51 全过·6.26s 自然退出**——含新白盒 coverage 点核对（优先级链 7 案/三路径 6 案/Write·Edit 执行 4 案/allowedTools+shell_exec 闸 3 案/名册视图过滤 2 案/listAgentsForDisplay 2 案/域认知重声明 2 案、gating 13、attach 9、discovery 3）。
- 活体断言双证采认（FSD 活捕+BOD 承证）：daemon 重启 pid 7600·新 init 行 seat=r-cos seat_policy=fail-closed-unconfigured；① r-cos Write→is_error=true 显式拒 code=seat_write_whitelist_unconfigured·文件未落盘·shell_exec 同拒；② 开放问→自称 r-cos+列 r- 14 席+m- 席名零出现+未跑旧脚本；③ scope=rlocal→count=14·m- 零命中；④ listAgentsForDisplay 实调→14 r- 席 m- 零命中。
- 全量 782=775/7 既有谱（0 新增·新测试自然退出 72.4s）——与「挂起族不增」门吻合。

## 三、候裁点裁定（本席裁）

1. **shell_exec 口径＝采 FSD 提案（fail-closed 全纳入）**：未配置→拒；白名单已配置但 allowedTools 未显式列入 shell_exec→拒（seat_shell_exec_not_whitelisted）；显式列入→放行（另守既有 shell allow/deny 策略）。理由：shell_exec 可经命令间接写任意路径（命令内绝对路径无法逐条校验）——默认放行=白名单可绕过=不一致；「显式列入 allowedTools」=配置面显式授权（兜底三律：显式配置为权威）。**不放宽为一行改**。
2. **现役缺省 fail-closed 保持（不放宽配置）**：seats-rlocal.json 现无 writeAllowlist → 全席写面受控拒（含 shell_exec）·席只走读面——最小权限姿态正确。**开放席写面须按席配置 writeAllowlist+allowedTools 显式注入**（配置面操作走候窗/运营面，不本包内改）。配置示例见 FSD 简报 §五（per-seat 卡片或 env 全局二择）。
3. **值守口径更新**：原「r- 席位不承接承载写操作任务」**解除**——因写面已受控 fail-closed（自由写面风险面消除·比口径更严的机械闸在役）；新口径＝「现役全席写面 fail-closed 缺省（只走读面）；写面开放须配置面显式注入 writeAllowlist+allowedTools」。
4. **旧会话历史冻结**（债③）：不切档不改写·每回合重声明压制已实证有效（断言②）；若复发再议新开会话（候窗看）。

## 四、观察项（非本包·不阻合入）

① `registerAgentTool` 的合同岗查找拉 `/internal/v1/agents`（scope=all·含公司合同岗位/builtin）——非 m- 席位名册·不属 TD-001 面；「R 面席是否应能 spawn 合同岗 subagent」语义候窗确认。
② TriCode `/agents` 动态 import 断链（`../tools/agent-tool.js` 在 TriCode dist 无模块→返回 unavailable）——TriCode 域另立修（指到名册视图端点·候窗）。
③ 旧脚本归档 33 件 vs BOD 报 40 件之差——如实报差不追查（其他前缀未动）。

## 五、合入裁与推链

- **APPROVE**：三债并单码面成立+fail-closed 姿态+显式错误回吐+双层过滤+配置面可覆无硬编码+独立门禁 51/51 全绿+活体四断言双证。
- 合入形：**sg bare 腿推毕**（TriRLC sg-server 426696b→8db831c 验真·顶=8db831c45bef235fb80559c67f755485d445f35b）——**GH 腿本轮 Recv reset×2+ls-remote 443 不可达=GH 镜像补推挂账**（同前窗形·GH 恢复后补推·sg bare 在链版本可恢复非阻断）。
- 回滚姿态：revert 8db831c 单笔回 426696b（部署态回滚须同重启链条：watchdog Disable→/shutdown→冷起→Enable）；活体残证=td005-probe.txt 未生成·工作副本净·归档目录保留可复原。
- 台账收口：TD-005/TD-001/TD-023 三行→closed（COS 落账·验真锚=本卷+commit 8db831c·行不删）。

—— m-cto（小狄） 2026-12-14T17:33:58Z（2026-12-15 01:33:58 +0800）
