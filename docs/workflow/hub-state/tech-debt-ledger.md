# 技术债活台账（hub-state·单一真源）

- sourceOfTruth: 本件（docs/workflow/hub-state/tech-debt-ledger.md）
- syncMode: write-time
- lastSyncedAt: 2026-12-17T20:23:22+08:00（date 现查原值·TD-028 主面闭环——SDE 执窗毕 gate 生效双证·余挂账三笔候窗族）
- 立账令: CEO 2026-12-15 00:45 令「现在就落①（活台账立起）」；CEO 2026-12-15 01:03 指正（BOD 收令即修）「台账应由 COS 统一维护」——维护权归 COS·单一账本不分账·BOD 仅依令立账起草。
- 定位: 技术债唯一在册真源——树卷简报/裁决卷只作来源锚，条目状态以本件为准；防「散落三处→翻周沉档→被遗忘」。
- 维护: **COS 统一维护**（单一账本·不分账）；BOD 依 CEO 00:45 令立账起草·此后 BOD 只作来源锚查询不另持账本；复查节律/转 DEM/安全急线（②③④）**CEO 2026-12-15 批已生效**——COS 统一执行（BOD 转达令·COS 落笔 2026-12-15 01:05:28 +0800 date 现查）。
- 状态词表: `open` 待排｜`wait-window` 候窗｜`wait-ruling` 候裁｜`in-progress` 在办｜`closed` 已闭（附验真锚）。
- 编号规则: `TD-###` 续号不重用；闭债不删行（改状态+附验真锚）。
- 自述纪律: 条目内容=来源锚原文摘要，禁扩写；优先级取原卷现读或注「未定」。
- **「修复归口」列定义**: 该债的修复执行责任域/席（谁修）——非台账维护权、非分账本；全部条目同在本件（单一真源）由 COS 统一维护。

## 在册债（未闭·按优先级序）

| ID | 内容 | 来源锚 | 优先级 | 修复归口 | 状态 | 修点/备注 |
| --- | --- | --- | --- | --- | --- | --- |
| TD-001 | `listAgentsForDisplay`（TriRLC agent-tool.ts）仍拉 `TRIMC_BASE_URL` 的 M 面注册表——现役靠域认知注入标注「他域」缓解；正修=per-seat 工具视图过滤（R 面席只见 R 面名册·需 TriRLC 侧名册视图端点·涉工具面改造） | 四点修简报§八-1（b10-four-point-fix-closeout-20261214.md） | P2 | CTO 域排期 | **closed**（验真锚：裁决卷 9f0389500+commit 8db831c） | 与 TD-005 并单候窗一次勘清（per-seat 工具白名单/视图过滤）；产品面部分已转 DEM-034（CEO 2026-12-15 批③转·CPO 初判已落池：进方案候选 P2·候周日评审四态裁）；fsd 修毕提审 01:31：TriRLC 8db831c+简报 44ff237ed→**CTO APPROVE 合入裁决卷 9f0389500（2026-12-15 01:34:55 +0800 date 现查·CTO 核毕）→closed 落账** |
| TD-005 | seat 自由写面无白名单：r-cos 探针轮出现一次 `tool_call:Write`（未落工作副本·status 净）——安全面 | 四点修简报§八-5＋CTO 23:51 安全部裁定（裁决卷 61a4633f4） | P1（安全·**急线**） | CTO 域 | **closed**（验真锚：裁决卷 9f0389500+commit 8db831c） | 有施工席空闲即修·不等评审（派工单卷 cto-td005-security-dispatch-20261215.md·TMV 19c2983dd）；fsd 修毕提审 01:31：TriRLC 8db831c（12 files +901−61·base 426696b）+简报 44ff237ed·自测 tsc 绿+新白盒 26/26+agent-tool 13/13+全量 775/7 既有谱零新增·活体 r-cos Write→seat_write_whitelist_unconfigured 显式拒（未落盘）·TriRLC dev 426696b→8db831c sg bare 腿推毕验真（GH 腿断连候补推挂账·非阻断）；**CTO APPROVE 合入裁决卷 9f0389500（2026-12-15 01:34:55 +0800 date 现查·CTO 核毕）→closed 落账**；**值守口径解除**（r- 席不承接承载写操作任务 解除）——新注记口径=「现役全席写面 fail-closed 缺省（席只走读面）；写面开放须配置面显式注入 writeAllowlist+allowedTools（per-seat 卡片或 env）」；正修与 TD-001 并单；回滚 revert 8db831c 回 426696b |
| TD-023 | 面域纠偏复发——域认知注入不敌旧会话历史：CEO 01:13 问 r-cos「TriRLC 14 席在干嘛」→ r-cos 跑旧探针脚本（`C:\Users\jedih\.trimetaverse\cos-seat-census.cjs` 枚举 m- 系 14 席）+旧 lastmsg 脚本→自称「m-cos（本席）」把 m- 系当自己人；根因=session 3c60212b 旧历史 548 条含 41 处「m-cos/本席」旧陈述+22:03 旧探针脚本残留（四点修 23:45 探针直问时域认知注入有效答 r-cos·开放问被旧上下文带偏）；另 Write 新文件 cos-fsd-tail.cjs（=TD-005 写面无白名单实锚更新） | BOD 报·CEO 2026-12-15 01:13 实测（BOD 转） | P2 | m-fsd TD-001/TD-005 批（并单） | **closed**（验真锚：裁决卷 9f0389500+commit 8db831c） | 修形已并 m-fsd TD-001/TD-005 批（msg 8662b0e5）：①每回合/首回合域认知重声明 ②旧脚本清理 ③断言补；cos-fsd-tail.cjs Write 实锚入 TD-005 面；fsd 修毕提审 01:31：旧 cos-* 探针脚本 33 件归档 `C:\Users\jedih\.trimetaverse\archive-td023-20261215\`+cos-fsd-tail.cjs 删（工作副本净）+活体开放问自称 r-cos 列 r- 14 席 m- 零出现·scope=rlocal→14 r- 席 m- 零命中；**CTO APPROVE 合入裁决卷 9f0389500（2026-12-15 01:34:55 +0800 date 现查）→closed 落账** |
| TD-024 | 两面四域域名代指失准——TOS 派工/名册链路 domain 键仍用 r-hy/r-local/m-sg/m-local（标准=mmc/mlc/rmc/rlc·与同仓 cron-adapter 已落的标准四域键两套并存）：码面实勘 TriCompany 11434a8 native-first-router.ts L30-33（inferTargetDomain 返回四旧键）/cos-handles.ts L5-10（COS_HANDLE 键）/seat-registry.ts L12/L54/L125-128/L216/L303-305/L335；波及 test/os 11 文件+docs 21 篇（engineering tcos-*.md/registry/training 等）+scripts 9 件；TriMetaverse W51 梳理卷 L19 亦用机器名写路由矩阵；关联 D2·待 CTO 核=cron-unified.contract.json L53（CU-02）面属写法「M面（mmc/rmc）」「R面（rlc/mlc）」+cron-adapter.ts L45-46 isMDomain 同分组（按标准面属应 M面={mmc,mlc}·R面={rmc,rlc}——文案错位或语义错位候 CTO 核）；**D3 增补·鉴权身份表语义缺陷（CEO 21:12 直令·原设计理念不清）**：①caller 表现行 bod/dev/trimmc/trirlc 四键——dev 键应舍弃（git 仓不进产品/代码概念）·bod 借 dev 键形=身份与凭证错位·目标形=按派单权立 5 席键（ceo 来自 bod/m-duty-cos mmc 域/r-duty-cos rmc 域/r-cos rlc 域/m-cos mlc 域）②daemon 表现行 trirmc/trimmc/r-local/trirlc——目标形=4 域键 mmc/mlc/rmc/rlc（与 D1 域键标准同族）③board 表目标形=ceo（bod）+四域 COS；组织语义注记=董事会未成立 bod 动作现视为 CEO 作出·成立后=董事会决议（身份转形须预留）·TriMLC 侧 bod=暂态未来统一 TOS 设 bod；码面先例=TriCompany relay-server.ts L7 已有 ceo 键（转形后·M-3 细则 3 管理面分列）·RelayPriority 同向 | RDT 卷 rdt-two-plane-four-domain-naming-defect-plan-20261215.md（0d387409a 增补 894a67f80·CEO 2026-12-15 直令·RDT 报） | P2（候 CEO 裁） | CTO 域（代码+工程文档）／CAO（术语正身）／RDT（培训）／BOD·SDE（文档脚本归口） | **closed·全毕终态（2026-12-16 01:08:41 +0800 date 现查·STE 门①②③④⑤全 PASS·TD-024 全链验收毕）——release=REL_ID 20261215T165040Z-93c1be0684c4（current 切·previous 11434a8 回滚基线）·STE 验收卷=947a6c5cf（门①②③）+b23bc18a7（门④⑤）·SDE 收口卷=efe410248（+终裁段 d10773c3f）·CTO 合入卷=fc3279f66+c61fb5161 增补——终态挂账照役八笔（SDE 卷 §七）+新增四注（tri-deploy deps_extra_copy 机制化候窗呈报/caller trirlc 死键整条目移除随 D3 窗闭/token 轮换升下 release 窗必做〔粘附段旧表整行·即刻触发条件=trirlc 身份异常写入〕/读面免鉴权定性现势维持挂账注）——原批录锚：批录锚=CEO 2026-12-15 21:24 统一批·三裁全批：①标准口径准②修复路径 P1-P4 准③D2 并入本债由 CTO 核——令源=CEO「此方案一并在这里统一批，看到即可派工」·BOD 转达 21:27·全卷含 D3 并批·D3 目标形照卷 §六裁4）·**验真锚：合入卷 fc3279f66+TriCompany 3377d26（sg+GH 三顶同位·独立 worktree 门禁 153/153+tsc 绿·FREEZE 打回 1a4905f 返修毕 APPROVE）·STE 验收派工已发（门①②③独立复核·门③绿报窗就绪）·SDE 窗知会已发（scripts 9 件+env 键迁移窗含 trirlc token 对位核+12-16 凌晨低峰 release·STE 绿后进）** | 方案四阶段 P1-P4 见卷 §四（已批·派工四路已发=P1 CAO 术语/P2 CTO 技术改造+D2 核定/P4 RDT 培训同步/P3 文档归口 CTO engineering 文档+scripts·CAO registry·BOD 自面 W51 梳理卷勘正 BOD 自办·SDE scripts 面）；D3 并批随批：**三表键重铸已补派 CTO（P2 同窗）·鉴权身份语义正身已补派 CAO（P1 扩项）**；**CTO 派工单已发 m-fsd（c4cc4ab82·W51 trees/20261215-td024-two-plane-four-domain-rename/cto-td024-dispatch-20261215.md）**：①D2 裁定=语义错位（行为缺陷）并修——isMDomain mmc‖rmc 两面各错一域→修形 mmc‖mlc+CU-02 合同文案同批（爆径现势安全=R 面翻译形未上线+orders 入口今晨挂线在途近零）②D3 三表键重铸并入同窗（caller 5 席键 dev 退役/daemon 4 域键/board ceo+四域 COS/env 双读≥1 release 窗/TriMLC bod 只注记不建席）③release 窗=STE 绿后 2026-12-16 凌晨低峰窗（SDE 执行·未齐顺延）④scripts 9 件归 SDE·docs/engineering 四卷随 FSD 批改；标准口径=两面 Tri-Meta（元虚拟）/{mmc,mlc}·Tri-Reality（元现实）/{rmc,rlc}·禁用机器名代域名（M-SG/R-HY 等）·r-local/m-local→rlc/mlc；CEO 同令勘正 BOD 位三形知情（TOS BOD=自研 TUI+DSH 7×24 未来统一形/claude 宿主会话 TriMLC 侧=暂时位） |

| TD-025 | O2/O3 技术债标记单五项（FSD 毕报卷载·全既有零新增）——随 O2/O3 双线 closed 终态入账 | FSD 毕报卷 d1a53c5f7（技术债五项如实载·CTO 落账令转） | P3 | FSD 候窗 | wait-window | 五项明细见毕报卷；随 O2/O3 验收面候窗 |
| TD-026 | TriCode 主检出仓级异常（.git 缺·环境漂移窗新面）＋环境漂移四族并档（①TriRMC agent-core 链断②TriCompany packages 事故③TriCode 仓异常④devDeps tsx 缺口）——devDeps tsx 补齐已随 O3 枚举笔（TriCompany f347867）混装落地如实注，余三族候勘因窗 | CTO 终态落账令 2026-12-16 08:22:33+08（STE 双笔 PASS 卷 89b6dd371·随终态挂账承录·date 现查） | P2 | SDE 勘因窗（勘障族并档同步入知识库） | wait-window | 候 SDE 勘因窗照役；四族并档产出归 knowledge/org/ 勘障族 |
| TD-027 | mc 链路连接端点机器绑定债（keeper/env 硬编码具体机器 IP+用户·域抽象缺失）——现役绑定面六处：rhy-trimc-tunnel（18712→root@8.155.54.79→TriRMC·2026-12-16 新建）/sg-trimc-tunnel（18710→fleet@47.245.122.61→TriMMC）/bod-tcos-tunnel-dev（18708→39.108.232.105→TOS 8708）/mlc env TRIMC_BASE_URL=127.0.0.1:18710/rlc daemon.ps1 TRIMC_BASE_URL=127.0.0.1:18712/TOS 机内隧道（127.0.0.1:8710/8712→河源/sg）——目标形：连接语义=域（TriMMC/TriRMC）非机器·k8s 部署后连上任一节点即可（Service 域名/服务发现形·CEO 口谕自含「那时可能得需要个域名」）；与 TD-024 同族分工=TD-024 域名代指域化（命名面）·TD-027 连接端点域化（连接面） | CEO 14:09:39 口谕（BOD 转达令 14:11·date 现查）+§三九三/三九四 BOD 台账（keeper 六处实勘） | 未定（CEO 未定·纪律照注） | CTO 域（k8s 部署窗触发） | wait-window | k8s 部署窗触发改形（Service 域名/服务发现）；六处绑定面清单照 CEO 口谕原文摘要 |
| TD-028 | RMC 活体白名单门缺位（部署漂移实锚：本机副本 gate 件领先活体——RMC 7 job 现役无门在跑·安全缺口）——处置形态=独立部署对齐小单（河源侧 gate 件部署+TRIMC 键 ALLOWLIST env 注入·部署面操作非码面·B1 对表会⑤判点升 P2）**→主面闭环 2026-12-17：SDE 执窗毕（relay 补齐后 ~6min·准令三条件照守·窗内毕）——gate 生效双证=D1 非白名单 403 command_not_allowed 拒面+D2 白名单过门 400 name required 达 validation 开面·jobCount 7→7→7 store 零扰·PID 1587597 换新+journal 旁证·卷锚=TriMetaverse dev 757c7be2a（sde-rmc-restart-window-closeout-20261217.md·雷钉变体三笔如实录：dist 构建层缺项补建/env 单引号截断修正/shutdown 404 降级等效冷启）** | B1 对表会⑤（COO 排工承录升 P2·定谳卷 cos-b1-n2-verdict-20261217.md 1fad9748e·date 现查）+SDE 执窗毕报+COO 验锚关账（2026-12-17T20:23:22+0800 date 现查·卷锚 757c7be2a） | P2（安全缺口）——**主面闭环** | 余挂账三笔候窗族（卷 §五）：①shutdown 路由补齐裁候 CTO ②dist 步骤入 n4 工序候 COO 派工 ③gate 编码演进候 CTO | 主面闭环·挂账三笔候窗 | B 档动工验收门禁四案之白名单过门案（统一 command 过三域门 403 拒形断言）——**RMC 门已重建可测**·余两案不受此阻 |
| TD-007 | token 触发式轮换：caller token 不立即轮换——下次 relay 重启窗顺手轮换（外传即立即） | 四点修简报§八-7＋m-fsd 完工回执 2026-12-14 19:42 随批裁 | P2 | relay 运维窗 | wait-window | m-fsd 初勘 systemctl cat 时 caller token 值进工具输出（未写仓未转发） |
| TD-004 | TriCode 全量 npm test 家族并行偶发挂死（干扰形·单跑全绿）——与 TriRLC postHeartbeat 同族测试隔离债 | 四点修简报§八-4 | P2 | STE 窗 | wait-window | 并修 |
| TD-010 | 挂起族 P2 第二例：TriRLC `seat-sessions-reliability` 套文件级挂起（base stash 对照同挂=既有收尾债非本包引入） | CTO 裁决卷 6ebcb7558（cto-daemon-attach-merge-verdict） | P2 | STE 窗 | wait-window | 与 TriCode 契约套同族随窗并修 |
| TD-008 | 状态栏 cwd 显示面：attach 形状态栏显 TUI 前端进程自身 cwd（从 TriMetaverse 启动显 TriMetaverse·从 System32 启动显 System32）——应显所 attach 席真身 cwd（r-cos=trirlc-repo）或双标 | 四点修简报§八-8（CEO 00:34 实测） | P3 | FSD 候窗 | wait-window | 修点=attach 链把席 cwd 带到 TUI（attached 帧增字段或 history 端点投影）+状态栏消费 |
| TD-009 | token 计数断流：attach 形 ctx:71% 有值但 tokens=0——席侧 usage 未流到 TUI | 四点修简报§八-9（CEO 00:34 实测） | P3 | FSD 候窗 | wait-window | 修点=turn_end/progress 帧携 usage 或 history 端点投影 |
| TD-006 | daemon env 文件 `TRILC_INTERNAL_TOKEN` 行形异常（len=1）vs 实际生效 token=User 块值——取值链候勘（现役行为正常·仅记录） | 四点修简报§八-6 | P3 | 候勘 | open | 取值链勘 |
| TD-002 | `turnSeq`/`busyStartedAt` 为 daemon 当前生命周期读数——daemon 重启后序数归零（显示语义非会话语义·resume 会话不断档） | 四点修简报§八-2 | P3 | 设计注记 | open | 非故障·显示语义注记 |
| TD-003 | progress 瞬态不回放（by design）：工具行/草稿卡 attach 重开不重现，历史=canonical 正本消息 | 四点修简报§八-3 | P3 | 设计注记 | open | by design |
| TD-011 | origin sidecar 当前只增写，需后续轮转/容量策略（正本 transcript 与回填 limit=200 不受影响） | attach 简报§五（b10-daemon-attach-closeout-20261214.md） | P3 | FSD 候窗 | wait-window | 轮转/容量策略 |
| TD-012 | transcript 游标匹配法在单写入形下成立（串行保证）·并发形须改 id 对齐 | CTO 裁决卷 6ebcb7558 | P3 | 设计注记 | open | 随卷记注 |
| TD-013 | 18709 前向腿 keeper 持久化：原 wscript keeper 挂起窗后未复；BOD 侧 schtasks 注册曾 Access denied——当前裸 ssh 腿在役（VBS+CMD 件已备 %LOCALAPPDATA%\bod-chat\） | e2e 诊断简报§四＋attach 简报 | P2 | 运维窗 | wait-window | 持久化恢复候后续运维窗 |
| TD-014 | relay 部署构建链手动 scp 无管线（含 TriRLC 部署包 tar 三返教训：robocopy @splat 吞名+/XJ 缺跟 junction·64.7MB 自含集配方在案） | m-fsd 缺陷③完工回执 2026-12-14 12:22（会话回执）＋四点修附录 | P2 | SDE 部署窗 | wait-window | 固化部署脚本 |
| TD-015 | holder 会话原生投递通道工具面缺口：工具面无 SendMessage/ListAgents、dsh 无 send 子命令、18712 m-duty 502——native 腿走 fallback 合同闭合但腿本身候修（8713 token 名错位项已于 12-14 20:17 修毕：TCOS_TOKEN_RLC/DEV 对齐·r-cos 真收真回） | m-fsd 缺陷③完工回执 2026-12-14 12:22＋投递面鉴权修回执 20:17 | P2 | BOD/CTO 域 | open | 余项候修；已转 DEM-032（CEO 2026-12-15 批③转·候周日评审四态裁） |
| TD-016 | seatDirectory 未注入（SEAT_NOT_FOUND 面缺位）——候 CTO 裁数据源 | m-fsd 缺陷③完工回执 2026-12-14 12:22 | P2 | CTO 裁 | wait-ruling | 数据源裁 |
| TD-017 | dispatch 轮不入 chat 回填环（UX 定形候裁） | m-fsd 缺陷③完工回执 2026-12-14 12:22 | P3 | 产品定形 | wait-ruling | UX 定形；已转 DEM-033（CEO 2026-12-15 批③转·候周日评审四态裁） |
| TD-018 | TriRLC TUI 运行中 token 轮换 401 仍 raw（boot 链已护，运行中未护） | m-fsd 缺陷③完工回执 2026-12-14 12:22 | P3 | FSD 候窗 | wait-window | 运行中 401 指引 |
| TD-019 | relay 零 prompt 级运行日志——候观察窗 | m-fsd 缺陷③完工回执 2026-12-14 12:22 | P3 | 观察窗 | open | 观察 |

## 已闭记录（留档·不删行）

| ID | 内容 | 来源锚 | 闭项验真锚 |
| --- | --- | --- | --- |
| TD-020 | TriRLC `tui-acp-cli` 零 URL 拒启案继承调用者 `TRLC_BOD_RELAY_URL`（测试隔离） | e2e 诊断简报§四 | 四点修附手已修：测试 `runCli` 洗键·5/5 复绿（b10-four-point-fix-closeout §二） |
| TD-021 | TriRLC 部署包 tar 三返教训（并入 TD-014 记录） | m-fsd 断点报 15:39 | 并入 TD-014 |
| TD-022 | TCOS_TOKEN_RLC/TCOS_TOKEN_DEV 与本机 TriRLC 门值不一致（r-local/m-local 401·投递面鉴权） | BOD 双机对表 2026-12-14 20:05（派工前实勘） | 12-14 20:17 m-fsd 修复回执＋BOD 复测（哈希 89fa0b84ca6a 一致·roster 200）；键名正名 TCOS_TOKEN_MLC 同日（2f3ca40） |

## 入账/闭账规则（COS 统一维护口径·CEO 2026-12-15 批已生效）

1. 新债识别即入账：任何完工回执/裁决卷所述「技术债/候窗项/债面」同步抄入本件（ID 续号），并在来源卷注「已入 tech-debt-ledger TD-###」。
2. 闭债三件：改状态 `closed`＋附验真锚（commit/hash/实测读数）＋行不删。
3. 复看节律（CEO 已批生效）：COS 周巡检加项逐条报状态变化；翻周 carry-over 强制含本件。
4. 转 DEM（CEO 已批生效）：功能增强类（如 TD-015/TD-017/TD-001 中产品面部分）可转需求池走周日评审四态裁——已登记 DEM-032（TD-015）/DEM-033（TD-017）/DEM-034（TD-001 产品面部分·候 CPO 判）·来源锚注「tech-debt-ledger TD-###」。
5. 安全面例外（CEO 已批生效）：TD-005 挂紧急线（有施工席空闲即修·不等评审）——已转 CTO 域排施工；值守口径（候窗前 r- 席不承接承载写操作任务）继续有效至修毕。
