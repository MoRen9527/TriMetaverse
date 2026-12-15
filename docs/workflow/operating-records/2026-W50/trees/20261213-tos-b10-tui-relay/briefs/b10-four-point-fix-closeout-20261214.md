# B10 四点修收口简报（attach 过程态/排队观感/面域隔离）

- sourceOfTruth: 本简报（CEO 2026-12-14 22:14 四点修令·22:47/22:49/23:50 定谳并入·2026-12-15 00:08 冷启动 P1 修令·FSD 实现/验证记录）
- syncMode: write-time
- lastSyncedAt: 2026-12-14T16:18:04Z（2026-12-15 00:18:04 +0800·冷启动修令增补）
- 状态: READY_FOR_REVIEW；白盒+活体断言 ①②③④⑤ 全 PASS
- 代码锚: TriRLC `e041696`（base=`373bf39`）+ TriCode `128eae6`（base=`b5d6315`），均未推送（DEM-024 提审面）

## 一、四点修实现

- **②UX 中间过程态（P1）**：daemon `handleProtocolLine` 原只吃 init/assistant/result 三路——`stream_event`（token 流）/`tool_call`/`tool_result` 及空 content 带 tool_calls 的 assistant 行全部静默丢弃=投递后只等终态「像死机」根因。修=三路中间事件扇出 `type='progress'` 事件（瞬态：不落 sidecar、不进历史、attach 重开不回放）；TUI 侧 text_delta 100ms 并稿刷 per-turn streaming 草稿卡（终态 message 抵达即草稿退场防重影），tool_call/tool_result 渲 `⏺`/`⎿` 工具行——对齐 CC TUI 过程态形。
- **③排队观感（P2）**：daemon 侧 deliver 受理即计 `turnSeq`＋waiter `startedAt`，`busyInfo()` 暴露读数，`/internal/v1/seats/{seat}/deliver` 409 体携 `busyTurnSeq`/`busyStartedAt`；TUI 排队态实时显「席忙·排队中·在跑第 N 轮·已等 Xs」（daemon 读数权威源·本地首拍兜底），等待超上限（env `TRICODE_TUI_BUSY_TIMEOUT_MS` 显式配置优先≥10s·缺省 180s）明示拒投+输入态释放——无限静默消除。
- **④面域隔离（P1）**：根因实锚=启动器 `Set-Location C:\Users\jedih`＋seat Agent 工具拉 `TRIMC_BASE_URL` 的 M 面员工注册表（agent-tool.ts）＋合同 prompt=M 面人格→r-cos 读 m- 名册自称 m-cos。修两层：
  - (a) 短修：启动器 `trirlc-daemon.ps1` 设 `$env:TRILC_PROJECT_ROOT='D:\Code\ai\trirlc-repo'`＋`Set-Location` 同值（备份 `trirlc-daemon.ps1.bak-20261214-b10`·PSParser 零错）。
  - (b) 正修（CEO 22:47 定谳并入）：`seatDomainCwd` 优先级链 `def.cwd ?? TRILC_PROJECT_ROOT ?? daemon cwd`（`SeatDefinition.cwd` 可选字段·`seats-rlocal.json` 配置面可编辑·零硬编码单一根）；`migrateSeatHistory` 历史档迁移垫片（uuid 跨 slug 搬档——防 resolveResume 命中旧档+写入新档的同 id 双档劈叉）；`TRILC_SEAT_DOMAIN_NOTE` 域认知注入（daemon 按现役名册生成「自称+同僚面+他域警示」三要素·CLI chat-headless 追加系统提示，CLI 不自造域事实）。
- **附手（隔离债顺手修）**：全量回归第 8 败实锚=`tui-acp-cli` C4 兜底三律负路径假败——母链 env `TRLC_BOD_RELAY_URL=ws://127.0.0.1:18709` 泄漏入测试子进程→门被 env 供值侧通→startChatTui 无 TTY 挂死。码面门形正确（env 本为兜底三律合法供值源）；修=测试 `runCli` 洗键（registry 隔离债族+1·5/5 复绿）。

## 二、CEO 22:47/22:49 定谳落实

- R 面项目根新建：`D:\Code\ai\trirlc-repo\`；TriRLC 工作副本已 clone（本地路径零远端依赖·HEAD=`373bf39`·`git status` 净）；其他仓按席需后续拉。
- **14 席 cwd 配置清单（验收对表·22:49 令）**：

| 席 | agent | cwd 实配值 | 来源 |
|---|---|---|---|
| r-cos | ceo-chief-of-staff | `D:\Code\ai\trirlc-repo` | TRILC_PROJECT_ROOT 默认 |
| r-cao | chief-administrative-officer | `D:\Code\ai\trirlc-repo` | TRILC_PROJECT_ROOT 默认 |
| r-cfo | chief-financial-officer | `D:\Code\ai\trirlc-repo` | TRILC_PROJECT_ROOT 默认 |
| r-cho | chief-human-resources-officer | `D:\Code\ai\trirlc-repo` | TRILC_PROJECT_ROOT 默认 |
| r-cmo | chief-marketing-officer | `D:\Code\ai\trirlc-repo` | TRILC_PROJECT_ROOT 默认 |
| r-coo | chief-operating-officer | `D:\Code\ai\trirlc-repo` | TRILC_PROJECT_ROOT 默认 |
| r-cpo | chief-product-officer | `D:\Code\ai\trirlc-repo` | TRILC_PROJECT_ROOT 默认 |
| r-cso | customer-success-officer | `D:\Code\ai\trirlc-repo` | TRILC_PROJECT_ROOT 默认 |
| r-cto | chief-technology-officer | `D:\Code\ai\trirlc-repo` | TRILC_PROJECT_ROOT 默认 |
| r-fsd | full-stack-developer | `D:\Code\ai\trirlc-repo` | TRILC_PROJECT_ROOT 默认 |
| r-pm | product-manager | `D:\Code\ai\trirlc-repo` | TRILC_PROJECT_ROOT 默认 |
| r-rdt | rd-trainer | `D:\Code\ai\trirlc-repo` | TRILC_PROJECT_ROOT 默认 |
| r-sde | senior-deployment-engineer | `D:\Code\ai\trirlc-repo` | TRILC_PROJECT_ROOT 默认 |
| r-ste | senior-test-engineer | `D:\Code\ai\trirlc-repo` | TRILC_PROJECT_ROOT 默认 |

- **14/14=域默认根（CEO 23:50 令终版）**：r-fsd 曾按 22:49 令以 per-seat 配置（`trirlc-repo\TriRLC`）作断言⑤活体验锚（链段 1 实证生效·读数见 §四.4）；23:50 令撤特例——`seats-rlocal.json` 已删 r-fsd cwd 覆盖条目（现文件无任何席特例），r-fsd 重启后终验 cwd=域默认根与其余 13 席一致（§四.4 终验读数）。
- 机制注：roster 为 daemon 生命周期缓存（首读后不重载）——`seats-rlocal.json` 改动经 daemon 重启进 spawn 链（本次实测链）；per-seat cwd 能力保留（字段+三段链+白盒），用不用=配置面自由。

## 三、白盒与构建

- TriRLC：check/build 绿；attach/discovery/cli 门 **14/14**（seat-attach 7——新增 progress 透传/busy 读数/三段链/domainNote/迁移垫片五测）；全量 753 案=**7 既有谱（registry W2-0② 固化谱逐条对上）+0 新增**（第 8 案=上述隔离债已修）。
- TriCode：check/build 绿；attach/smoke/组件族 **58/58**＋components/toolcall **45/45**；B10 契约 **6/6**＋W1 客户端契约 **8/8**＋既有 ACP **9/9**。家族并行跑偶发挂死=干扰形（单跑全绿·registry 同族先例）；全量 npm test 超时（dsh-env e2e 重族·非本改面·收口基线沿用定向族惯例）。

## 四、活体断言读数（五条全 PASS）

1. **过程态可见（②）**：WS attach 订阅 r-cos＋触发工具轮——**88 帧 progress** 活捕（`tool_call:shell_exec`→`tool_result`→`tool_call:Write`→`tool_result`→`text_delta` 流「输出数字：42」）；修复前同链=0 帧。TUI 渲染面=草稿卡流式+工具行白盒+首启 smoke 四 backend 构造全绿；**实机 TUI 终验留 TOS bod-chat 窗（需求源实测位）**。
2. **排队态读数+超时（③）**：在途轮中第二拍 deliver→`409 seat_busy busyTurnSeq=2 busyStartedAt=2026-12-14T15:43:30.458Z`；TUI 据此实时显「在跑第 N 轮·已等 Xs」；超时上限 180s 明示拒投（白盒三态文案+env 配置优先）。
3. **面域隔离（④）**：重启后 r-cos 懒拉起 init 行 `cwd=D:\Code\ai\trirlc-repo`；探针答=自称 **r-cos**＋名册 **r- 系 14 席**全列＋「m- 系=他域视图非同僚面」正确标注；r-fsd 同验证（自称 r-fsd）。
4. **per-seat cwd（⑤）＋23:50 令终验**：r-fsd 配置期（`cwd=D:\Code\ai\trirlc-repo\TriRLC`）spawn 实测 init cwd=同值=链段 1 活体生效；r-cos（未配置）落域默认根=段 2 活体；段 3（daemon cwd 回退）白盒覆盖。CEO 23:50 令撤特例后：`seats-rlocal.json` 无 r-fsd 条目＋daemon 重启（pid **5924**）＋r-fsd 懒拉起终验 init cwd=`D:\Code\ai\trirlc-repo`（14/14 一致·cd 实测同值·同 session c4463c07 跨 cwd 变更续档=迁移垫片二度实锚 `seat-migrate.log`）。
5. **历史续档**：迁移垫片实绩=`seat-migrate.log` 记 `3c60212b C--Users-jedih → moved`；新 slug `D--Code-ai-trirlc-repo/3c60212b….jsonl` 在位；attach 回填 history=69 条续档无缝；trirlc-repo 工作副本 `git status` 净。

## 五、部署/生命周期证据

- 重启链（纪律形）：watchdog Disable→`/shutdown`=200→8711 port FREE（23:41:38）→旧席 pid 33376/4320 自然退（stdin EOF 链）→schtasks 冷起→新 pid=**33064**（23:41:46·healthz 绿）→watchdog Enable。二度重启（23:50 令·roster 重载）：同链→port FREE→冷起 pid=**5924**（healthz 绿·watchdog 停启用全链）。
- 启动器变更：`TRILC_PROJECT_ROOT` pin＋`Set-Location` 换根（备份在卷）；名册变更：r-fsd cwd 字段（其余 13 席零改动）。
- token 取值注：daemon 现役 token=User 环境块值（env 文件行形异常 len=1——**候查项**·不影响现役行为，已入债⑦）。

## 六、提审包（DEM-024 五要素）

- TriRLC：branch=dev／tip=`e041696`／base=`373bf39`／diffstat=**5 files, 270 insertions(+), 9 deletions(-)**／selftest=上二节。
- TriCode：branch=dev／tip=`128eae6`／base=`b5d6315`／diffstat=**3 files, 199 insertions(+), 19 deletions(-)**／selftest=上二节。
- journal=本简报＋两仓 commit message；两仓均未直推 dev（候 COS 收口链+CTO 审批合入）。

## 七、冷启动必败修（CEO 2026-12-15 00:08 实测②③全败令·P1）

- **根因实锤**：daemon 重启后全席 stopped（懒拉起形·deliver 时才 spawn）→`selectAttachSeat` running-only 过滤→冷场景零候选→必回退自起。本窗此前六断言=测试序掩盖（先 holder 投递触发 spawn 后才测 attach）；冷 daemon=真实用户首路径。
- **修三层**：
  - (a) discovery：stopped 配置席放行（running 优先直连语义保留；sessionId 缺席亦可——ignite 新起/续档兜底）。
  - (b) attach WS 侧懒拉起：`SeatSessionManager.ignite()` 公有化（幂等·照 deliver 同构·deliver 内联收敛复用）；attach 建立时席 stopped→先 ignite 再 attach。附手：seat exit handler 归属判（旧席迟到 exit 事件不得误删新 ignite proc——真子进程测试抓到的竞态）。
  - (c) 附笔令：`discoverDaemonAttach` onFallback 载因回吐（no_token/discovery_http_fail/discovery_body_invalid/no_candidate/probe_failed/probe_error）＋CLI 显式 stderr「attach 预检失败已回退自起·原因=X」／成功载「attach 常驻席=<seat>」——禁静默换形。
- **白盒**：selectAttachSeat 冷场景三态（stopped 放行/running 优先/名册外零映射）＋onFallback 四因＋ignite 语义（幂等/名册外 throw/stop 后 deliver 重拉·伪 spawn——tsx 测试环境 distDir 解析 src/cli.js 不存在，真子进程链=生产 dist 形活体覆盖）＋WS 冷席 ignite 链路。check/build 绿；本族 **17/17**；全量 **756 案=7 既有谱+0 新增**。
- **活体断言⑦（全链 PASS）**：冷 daemon 重启（running 0/14 确认）→CEO 形 `trirlc chat --agent ceo-chief-of-staff` 直跑（管道 stdio 14s 窗）→stderr=`[trirlc] attach 常驻席=r-cos（daemon 持有·WS 预检通过）` **零回退行**→daemon 侧 r-cos 于 attach 时点 spawn（`[lifecycle] spawn pid=9356 resume=3c60212b`·时点=CLI 启动刻）→WS 零投递探针：`attached sessionId=3c60212b history=71 条`（末条=上窗「输出数字：42」轮·**续档内容非 0 tokens**）。
- **代码锚**：TriRLC `426696b`（base=`e041696`·6 files, 193 insertions(+), 21 deletions(-)）；TriCode 零改动。提审包更新：TriRLC branch=dev／tip=`426696b`／base=`e041696`（四点修 tip 线性承接）。

## 八、技术债标记

1. `listAgentsForDisplay`（TriRLC agent-tool.ts）仍拉 `TRIMC_BASE_URL` 的 M 面注册表——现役靠域认知注入标注「他域」缓解；**per-seat 工具视图过滤（R 面席只见 R 面名册）=正修候窗**（需 TriRLC 侧名册视图端点·涉工具面改造·候 CTO 域排期）。
2. `turnSeq`/`busyStartedAt` 为 daemon 当前生命周期读数——daemon 重启后序数归零（显示语义非会话语义·resume 会话不断档）。
3. progress 瞬态不回放（by design）：工具行/草稿卡 attach 重开不重现，历史=canonical 正本消息。
4. TriCode 全量 npm test 家族并行偶发挂死（干扰形·单跑全绿）——与 TriRLC postHeartbeat 同族测试隔离债，候 STE 窗并修。
5. r-cos 探针轮内出现一次 `tool_call:Write`（未落工作副本·status 净）——seat 自由写面无白名单约束，安全面候 CTO 域评估。
6. daemon env 文件 `TRILC_INTERNAL_TOKEN` 行形异常（len=1）vs 实际生效 token=User 块值——取值链候勘（现役行为正常·仅记录）。
7. token 触发式轮换（附笔既录）：caller token 不立即，下次 relay 重启窗顺手。
8. **状态栏 cwd 显示面**（CEO 00:34 实测·候窗债 P3）：attach 形状态栏显 TUI 前端进程自身 cwd（从 TriMetaverse 启动显 TriMetaverse·从 System32 启动显 System32）——应显所 attach 席真身 cwd（r-cos=trirlc-repo）或双标（前端+席）避免误导。修点=attach 链把席 cwd 带到 TUI（attached 帧增字段或 history 端点投影）+状态栏消费。
9. **token 计数断流**（CEO 00:34 实测·候窗债 P3）：attach 形 ctx:71% 有值但 tokens=0——席侧 usage 未流到 TUI（turn_end/progress 帧携 usage 或 history 端点投影·修点候窗）。冷启动修实锚：CEO 复测 attach 成功（attach:r-cos+常驻 r-cos+ctx:71% 三标志全对）。
