# Memory Index

> **随仓镜像（2026-10-06 20:27 CEO 令；20:42 令改触发形态）**：本目录全量自动镜像至 `TriMetaverse/docs/memory/`（触发=每小时 schtasks + 记忆新增时 PostToolUse hook 即时同步；只增改不删，删除面人工）——随仓记录不丢失，换机/迁移环境后纪律指向 `TriMetaverse/docs/memory/<name>.md` 仍可达；TriCompany 纪律引用项目记忆一律指向该镜像位。常驻长会话 hook 随下个重启窗生效，期间由每小时兜底（滞后≤1h）。
> 记忆治理分工（2026-08-27 CEO 规则）：项目/公司维度事实真源在仓库治理文档，本目录只留行为反馈与导航指针；映射真源=TriCompany/docs/engineering/governance-memory-index.md（LG-016）——见 [记忆治理分工](org-memory-governance-split.md)。台账真源=TriCompany/docs/workflow/hub-ledger-governance.md；心跳双跑真源=TriCompany/docs/engineering/heartbeat-dualrun-contract.md（LG-014）——本表 open-items-ledger 为其指针。
> 编排/中枢分权制（2026-08-28 CEO 指令）：直连会话只做编排，常驻小贾中枢（xiaojia-hub）持完整上下文执行任务——见 [编排中枢分权制](orchestrator-hub-split.md)。
> 索引行文准则（2026-10-13 16:0x CAO 压缩施工立）：本表=一行一条导航指针，只留「教训一句+正形一句+锚」；细节与案例全量权威位=各主题文件（15 条肥行原行快照已存档于主题文件尾部快照段）。

- [ChainDrop 供应链审计 2026-08-10](chaindrop-supply-chain-audit-20260810.md) — 全工作区审计未受影响，证据链 + 后续观察项
- [BOD 不做裁决·代裁只有 COS](bod-no-ruling-cos-only-substitute.md) — CEO 11-05 10:33 令勘正 D-39 旧读；BOD 裁决形来件一律流转 COS 径裁或候 CEO
- [多 agent 共享仓库 git index 卫生](multi-agent-git-index-hygiene.md) — 提交前三查（status/cached diff/log），commit -- <path> 与 checkout 暂存陷阱
- [文档元信息头约定](doc-metadata-header.md) — 所有文档必须带 sourceOfTruth/syncMode/lastSyncedAt 元信息头（§3.4 规范）
- [树文件路径规范](tree-file-path-convention.md) — tree-op.json/briefs 必须写 operating-records 周目录，禁止写仓库根
- [验证工作方式（小贾确认）](verification-style-confirmed.md) — 独立重测 + 第二方法交叉验证 + 盲区/错位观察项单列
- [CEO 常驻授权](ceo-standing-authorization.md) — 非关键决策自裁决不升级；升级仅限不可逆/保留权/硬约束三类
- [排窗制度废止·11-03 令三](d39-addendum-window-booking-ceo-confirm.md) — CEO 22:29 口谕废止排窗：除 cron/计划任务外一切任务不排窗·有活就干顺序推进·完成即报…→主题文件
- [BOD 候 CEO 错挂防漏纪律](bod-pending-ceo-mislabel-discipline.md) — 挂「候 CEO/候您/候确认」前必过三类判据自检·三类外自裁禁挂候形态；COS 持复核退回权+回执挂账强制（CEO 10-17 13:06 令）…→主题文件
- [收口 commit 卫生](closeout-commit-hygiene.md) — 落文档后自己 commit，或明说"落盘未提交"由编排层补
- [历史冻结/真源可修口径](truth-record-amendment-policy.md) — 树文件修正取舍：历史叙事冻结、技术真源可修+修正记录留痕
- [工具 cwd 基准口径](tool-ctx-cwd-baseline.md) — 新写文件工具必须以 ctx.cwd 为相对路径基准并补两型断言（REQ-014b）
- [设计文档落点惯例](design-doc-placement-convention.md) — TriMetaverse 设计/执行文档落 docs/execution/；engineering/ 专属 TriCompany 技术真源
- [并行线文件纪律](parallel-design-file-discipline.md) — 写联合文档前先 git log 查该路径并行落盘，磁盘列表滞后于并行提交
- [事实引用须可溯源](fact-citation-source-required.md) — 设计引用事实必须带 OP 条目/commit/代码来源，推断显式标注
- [git index 提交纪律](git-index-commit-convention.md) — **D-94 五步形必填（2026-12-01 取代旧形）**：add 显式路径→diff --cached 核对→`git diff <路径>` 先验空→**`commit -- <路径>`（原子封竞态·旧「禁用」已废）**→post-check；**rename 批次路径单须新旧两侧全含+post-check 加 ls-tree 树内容断言**（2026-12-07 跨目录 rename 删除半边出单实锚·285ec0b 补笔形）…→主题文件
- [amend 前必验 HEAD 归属](amend-head-ownership-check.md) — 共享仓多席并行：amend 前三查（HEAD==自己上一提交/工作区并行在途/已推远端）；ts 勘正用动态生成禁手写预填
- [TriLC daemon 重启纪律](trilc-daemon-restart-discipline.md) — 权威路径禁裸杀；stop 前验监听 pid==pidfile pid；优雅停=POST /shutdown+token 门；/end 不可靠（正形链=/shutdown→验 port FREE→/run）；完工三断言=uptime 重置+pid/CIM 对表+watchdog.log 旁证
- [cron job state 卫生](cron-job-state-hygiene.md) — 手动改 job state 禁抹 nextRunAtMs（缺它永不调度）；只 patch 目标字段+改 cron 后重算
- [真源核查纪律](source-verification-discipline.md) — 答不存在前必须全仓扫过；白皮书已迁 docs/tmv-whitepaper.md；位置类记忆随迁移窗刷新
- [subagent 落盘纪律+时刻引用纪律](subagent-persist-discipline.md) — 先写后报+路径行数证据；收稿三查；报时必现查 date（UTC Z 后缀 +8，禁推算）；跨域纪律归纪律册
- [共学周记 ADE 规范](journal-recording-ade-spec.md) — 记周记先走规范（四问/三查/五查），格式基准取最近周，内部台账不入册
- [模型事实禁凭记忆](llm-limits-never-from-memory.md) — 上下文/价格/发布日期先查 claude-api skill；网搜失败明说无法验证，禁编造来源
- [周平面迁移执行点](weekly-plane-shift-executor.md) — 唯一执行点=河源 TriRMC cron 周日 23:50 北京（10-18 CEO 令改·f72bdc64e）；整树迁移三面分工+顺序单进程拆树周未完树≤1~2（正身=W43 rulings卷 §五）…→主题文件
- [FADE 管线架构](fade-pipeline-architecture.md) — FADE=框架（非字母缩写）；PACE=路径之一；hook 快通道+cron 慢通道；face 字段面路由；攒批窗周二/周五+周三兜底
- [GLM 部署点位图](glm-model-deployment-map.md) — glm-5.3 三端配置位置+重启要求；node_modules/trimodel 是符号链接
- [TriLC 双线分叉待合并](trilc-lineage-divergence.md) — 本地 28 提交 vs sg tc001-canonical；app.ts 必冲突需人工合并
- [hook 内 GIT_DIR 陷阱](post-receive-gitdir-trap.md) — git hook 里操作其他仓库必须 unset GIT_DIR 系变量，git -C 也挡不住…→主题文件
- [ps1 中文须 UTF-8 BOM](ps1-utf8-bom-requirement.md) — PS5.1 无 BOM 按 ANSI 读中文乱码破坏语法；写完补 BOM+冒烟
- [任务中枢挂账台账](open-items-ledger.md) — 现役 12+已销账 15+元项 M-001..M-004；台账真源=hub-ledger-governance.md；写时镜像=.fade/hub-snapshots/ledger-mirror.md
- [bigmodel H1.1 代理缓解位](bigmodel-h1-proxy-mitigation.md) — sg 13 席走本地 8460 代理（WAF 拦 Bun TLS 指纹）；分诊 1210=指纹族/1310=配额族；settings env 覆盖 shell env
- [sg GitHub 直推通道](sg-github-pat-push-channel.md) — 新 PAT 09-30 收官（12-22 前后提请轮换）；推进=本机主推+sg 备援；坑族（sudo HOME/access 面可编辑/认证失败清 store/PS→ssh CRLF 剥 \r/零真值先脱敏）见主题文件

- [工具权限双层探边教训](tool-authz-double-layer-testing.md) — 清单可见≠执行放行，黑盒须断言实际调用非 blocked（LG-026 第五型实证）
- [命令链断言失败须断整链](chained-command-assert-abort.md) — 校验失败≠流程停止；验证输出禁 head 截断关键行；git push RC 守卫=rebase 失败后禁无守卫连推…→主题文件
- [manifest 身份验证](manifest-identity-verification.md) — 「实盘未落」断言前必验文件身份（三 identity·一名多文件）；grep 无命中≠未落盘；矛盾证据先 json 对表
- [M-004 席位派工口径](m004-seat-dispatch-via-sendmessage.md) — 派工默认 SendMessage 直达常驻席，spawn 仅限三残留场景
- [M-004 适用域：registry agent 可 spawn](m004-scope-registry-agents-spawn-ok.md) — M-004 只约束 13 员工常驻席；registry 型非常驻 spawn 合规；发纠偏令前先分类核验
- [键存在性抽验≠值面验证](key-presence-vs-value-validation.md) — 数据面核验必含值面三查；内部自洽+门全绿并存先疑解析基座
- [BOD harness 自动化授权](bod-harness-automation-authorization.md) — 自动化代敲 /compact 仅限独立窗口可唯一定位，VS Code 多 tab 拓扑禁用
- [BOD 发任务前先对时间](bod-date-check-before-report.md) — 发任务/回报先 date 现查+星期算验；监督者不豁免；时点=date 原样粘贴禁推算
- [全量读数回报纪律](full-regression-reading-report-discipline.md) — 完工回报必含全量四项读数+既有失败逐族归因；「既有」定性禁转抄须独立验
- [CEO 大白话汇报规矩](ceo-plain-language-reporting.md) — 上报大白话+摘要段（干了什么→结果→候 CEO 决什么）；指令面=收到即照单执行；席间互报免附
- [执行令时点交叉核对](exec-order-time-crosscheck-discipline.md) — 执行令必含绝对时点+date 现查与令文比对；任一矛盾即停回询
- [排程令接收三对表](schedule-order-intake-triple-check.md) — 排程令到时施工在途=先对令源时序/D-23 双段/节奏约束三表再决策；核他面理由漏自家条款=自检链漏步（LG-077 窗差实锚）
- [元叙事·M/R 两面定性](meta-narrative-two-planes.md) — CEO 2026-10-14 定谳：两面四副本皆研发环境（M=第三方/R=完全自研·元虚拟/元现实）+仓=元认知螺旋迭代；禁称生产部署；白皮书注与 LG-078 候批
- [组织流向·1BOD+4COS](org-flow-one-bod-four-cos.md) — CEO 2026-10-14 定谳：四 COS 互备·转发即域定·域内整班组独立闭环（目标态）·R←M 经 BOD 各 COS 流转；制度域对照盘点候窗
- [会话取证三要点](session-forensics-basics.md) — transcript 时戳是 UTC（本地-8h）；PS 工具每调用留引擎事件；stdout/stderr 分文件=Start-Process 指纹
- [「已发/已转」主张先查发信记录](forward-claims-verify-send-log.md) — 写「已转 N 件」前逐件回查回执；收口并发会遮蔽漏转（LG-034 实证）；漏发更正声明「非丢信家族」
- [服务器正名 M-SG-ip / R-HY-ip / TOS](m-sg-r-hy-server-naming.md) — sg=M面新加坡机、河源=R面机、**TOS=39.108.232.105=TriCompany OS 机（12-11 CEO 正名·TCOS 8708 统一调度位端口）**；部署副本≠权威位
- [新服务器 star-city 初始化](new-server-star-city-bootstrap.md) — 39.108.232.105 fleet+SSH+sudo 已配；**12-10 参照对照清杀 9 WebShell·SaaS 恢复·CEO 定位=TriCompany OS 目标机·全机未审净**
- [双控制器端口定性](dual-controller-ports-m-mlc-r-rlc.md) — 8713=TriMLC=M面本地域/8711=TriRLC=R面本地域——并行机制位不同面，非新旧退役（CEO 面授勘正）；统称/语源两层面并注（11-04 术语入册·registry〈四控制器统称术语〉节 6a1dc4e）
- [TriRMC 独立仓拓扑](trirmc-independent-repo-topology.md) — TriRMC=独立仓≠TriRLC 仓，查 R 面代码先分仓；拓扑禁推定先活体现探；dubious ownership 用 -c safe.directory 单次豁免
- [任务书树协议恢复](task-charter-tree-protocol-restore.md) — 执行层标准=任务书挂周平面→face 路由→自动拾取→拆树→节点收口；台账销账必附树指针；可自含打包的活禁走便道
- [UI spec 必附实现态走查](ui-spec-needs-implementation-walkthrough.md) — 纸面合格≠实现合格；UI spec 必读实现源码对照+结构词汇禁入 UI+三遍走查+四族排查
- [MVP 划线纪律](mvp-line-core-requirement-discipline.md) — 核心原始需求不得划出首版；划线须对 CEO 原始令逐条回对；被形态取代的 P2 项及时销项
- [概念建模一等实体](concept-modeling-first-class-entity.md) — 设计前先问「领域一等实体是什么」；实体=命名+可管理+可被指向；「类 X」原型类比主动回查
- [兜底三律·配置化+单调+可探](fallback-configurable-defense-monotonic.md) — **码内硬编码兜底=烂设计非欠账**（CEO 12-07 训话）；兜底值只来自 env/card＋代码默认不得覆盖显式配置＋兜底通性须探针；评审三问硬判据
- [本机切换＝切自己](local-settings-switch-self-targeting.md) — **settings.json 是含 BOD 自身全部本地会话的活体源·切本机 provider=自杀**（CEO 12-07 训话·断线 5.5h 实锚）；切换前三问：对象机是谁/谁受影响/自身中断谁值守
- [DS 端点拒收 MCP 块](ds-endpoint-mcp-block-incompat.md) — **DS 面禁 MCP 工具**：mcp_tool_use/mcp_tool_result 进窗口即 422 砖化（GLM 宽容埋雷）；修复=scrub-mcp-blocks.py 整块换 text·停席→scp→重拉→ALIVE 探针（12-07 m-cfo 三轮实锚）
- [UI 交付渲染验证门](ui-delivery-render-gate.md) — code review+逻辑门禁对首启 UX 全盲；硬门=非作者手测+jsdom 首启链冒烟+新端点真链路案
- [活体优先诊断法](liveness-first-diagnostics.md) — 环境状态类第一步直接测活体当前态，禁远程推演历史
- [batch 偏移错位家族](batch-offset-misalignment-family.md) — 修改运行中 .cmd 启动器=wrapper 旧偏移错位续读 skip-set 拉起旧 env daemon+抢 port…→主题文件
- [token 实测协议](token-metering-protocol.md) — CFO 成本读数=transcript usage 逐条汇总；窗级+turn 级冷/热双口径+cacheR 分列+不折现金
- [绩效记分·CFO 成本源](performance-scoring-cfo-cost-source.md) — 2026-09-18 生效：周 100 基−缺陷扣+验证加分封顶；正身=performance-scoring-workflow.md（TC f537a1e）
- [LG-034 常驻授权](lg034-cos-coo-standing-authz.md) — CEO 2026-09-11：实验范围文件实审发起权=COS+COO 联署面；实验收口后失效
- [bash cd 后台链坑](bg-chain-cd-trap.md) — 「cd X && cmd &」使 cd 随链后台化落旧 cwd；后台服务用独立行 cd 或子壳包裹
- [tmux Enter 吞噬坑](tmux-sendkeys-enter-trap.md) — send-keys 文本附带的 Enter 常被 bracketed paste 吞——补发独立 Enter+capture-pane 验空框
- [tmux capture 暗示提示判读](tmux-capture-suggestion-ghost-line.md) — ❯ 后文字可能是暗示提示非真实输入；Tab 采纳才变真实输入；验证提交只认对话流增量
- [第四型盲区·跨刷新持久](fourth-type-cross-reload-persistence.md) — jsdom/进程内复刻不覆盖真 reload boot 链；持久化 E2E 必含保存→reload→断言仍在完整周期
- [发布重渲攒批节奏](republish-batch-rhythm.md) — 每日收口一批+攒批窗并批，急件单独追；push 断连切 HTTP/1.1+ls-remote 核真值
- [Windows 计划任务无窗纪律](windows-schtasks-no-window.md) — powershell 直启必闪黑窗；合格式=VBS 包装或 pythonw；正身=D-29 已入册
- [Claude Code 模型 env 键语义](claude-code-model-env-semantics.md) — _MODEL 系=真 ID / _NAME 系=展示名 / [1M]=客户端开关发请求前剥除；双凭据键同写消解优先级
- [本机席位复活名址缺口](local-seat-relaunch-name-registration-gap.md) — 根因=CLAUDE_CODE_CHILD_SESSION=1 环境遗传；修复=启动前清该变量+FORCE_SESSION_PERSISTENCE=1；BOD 代起常驻进程前必清
- [联审收稿双查](joint-review-intake-dual-check.md) — 段稿正位=树目录未必发消息；催办「欠稿」断言前三查（误催双席教训）
- [嵌套 pwsh -Command $env 转义坑](nested-pwsh-command-dollar-escape.md) — 一行式经外层双引号转发 $env: 被先展开成空；整条单引号或 .ps1 启动器；验证命令漏转义会造假阴性
- [PowerShell→ssh stdin CRLF 行尾坑](powershell-ssh-stdin-crlf-trap.md) — PS 管道经 ssh stdin 落盘物行尾粘 CR 致精确匹配零命中（原行嵌真实 CR 已存档主题文件）；修=sed 剥 \r 或管道侧统一 LF；跨管道行尾族三坑并档
- [TriRLC cron command 白名单精确等值](trilc-cron-command-allowlist-exact-match.md) — ALLOWLIST=精确全串比对（双入口 fail-closed）：command 字段任何变更含路径迁移=必 403 须追加+重启；转发壳须有退役时点
- [Bash 链调 5.1 的 PSModulePath 污染](powershell51-modulepath-bash-chain.md) — Bash→powershell.exe 继承 pwsh7 目录致 5.1 加载错版 Utility；坑随父链 env 走跨入口结论不可互推
- [git credential approve 隐式写面](git-credential-approve-implicit-write.md) — 认证成功即 approve 重写凭证文件：store 环境网络操作 mtime 面一律视为有写面；不知情未报≠隐瞒
- [幻觉时点·compaction/挂起窗 后首回合高发](cto-phantom-timestamp-compaction-resume.md) — 家族谱现势=**38 案（正谱权威=主题文件·引用案号先查主题文件）**；33 案=信面正文时点推算嵌值（载体面首例…→主题文件
- [重启窗完工判据=进程内生效验证](restart-window-completion-criteria.md) — healthz 绿≠配置生效；完工锚必含目标变更值面探针；env 遗传族正解=冷起整树+父链断言
- [席位启动器/重启件教训族](seat-launcher-restart-pitfalls.md) — 新进程 env 继承父链不读注册表（启动器须显式重建+进程内指纹对表）；WT 关旧 tab=TerminateProcess(h,0) 非注入 exit；try 内 Write-Error 被自吞…→主题文件
- [PreToolUse 钩子可改写入参·占位符现填](pretooluse-updatedinput-placeholder-fill.md) — updatedInput 可改写 SendMessage 入参且不必带 allow（CC 2.1.332 实测）；语义化占位符 `{{NOW}}` 会被模型自填→须非语义记号+缺即拒…→主题文件
- [Copilot CLI 仓库钩子事实](copilot-cli-hooks-facts.md) — `.github/hooks/**/*.json` 可用（PascalCase 事件名被归一化）；Windows 下 command 由 PowerShell 执行…→主题文件
- [闸脚本改动＝在役行为变更](gate-script-change-reporting.md) — 闸脚本是现役消费面·改即全席生效：「CTO 裁＋显式呈报 BOD 转 CEO」·不因没动 settings 免呈（COS 口径·D-47 v1.1 实锚）；信尾识别=末行优先·末行勿放未来时刻数字形
- [TriMMC 与 TriMLC cron addJob 行为分野](trimc-mlc-addjob-divergence.md) — 四 daemon cron 行为分野勿互套（F-3 家族性三查=201+next_run 值面+enabled=1）；造件 payload 形/ALLOWLIST/河源通道=ssh -J sg R-HY·repo git 操作必 sudo -u fleet…→主题文件
- [TriMLC 勘修窗 2026-10-11](trimlc-repair-window-20261011.md) — 三件独立 commit+重启链实操序（watchdog Disable→/shutdown→port FREE→schtasks 冷启→pid/CIM 对表→Enable）+Git Bash schtasks 路径转换坑
- [值面字段禁进打印路径](value-face-never-print-path.md) — 含密值面禁进打印路径·正形=脱敏前置取段层+token 变量读入+先 split 后掩码值不进管道文本+掩码兜底「值段全替」宁过掩不放过；摸底/注释行/宽匹配不豁免；**单行混排文件按行 grep=整行出值（12-10 q .env 实锚·先插行再取值）**…→主题文件
- [PS5.1 Remove-Item 穿 junction](ps-removeitem-junction-penetration.md) — Remove-Item -Recurse 穿链接面递归删真实目标；正形=git worktree remove+rmdir 断链；删前断言 REPARSE_POINT 即改道；围栏先于施工+活体保活优先
- [cmd 批文件程序化写入必保 CRLF+实跑探针](cmd-batch-crlf-preservation.md) — LF-only set 区静默失效最毒（端口不生效→绑默认崩）；写前测行尾写后断 CR 数；验证含安全形态实跑探针；反常形态必追源
- [append 脚本 open-w 二犯](append-script-openw-double-blow.md) — io.open("w") 先清空、write 参数 join 后炸=0字节；安全版唯一正形=拼好 new_lines 再单次 open-w（模板在条目内禁手写变形）；炸后 git checkout 秒回…→主题文件
- [落卷段文禁 markdown 反引号](seg-backtick-shell-substitution.md) — python -c 双引号段内反引号被 bash 命令替换吞成空串静默丢文（275 实锚·赋值形静默/路径形报错）——行内代码用「」；stderr bash 报错=必有吞段 commit 前核段文
- [trimc cron 日志 token 嵌 header](trimc-cron-log-token-in-header.md) — cron logs header 嵌明文 token，tail 前必 grep -vE "^command:|^runAs" 滤；root git 操作后必清点归还属主（**12-10 再犯实锚：rebase/reset 检出全域重写=清点必 find 全域禁子集·sg git 操作一律 sudo -u fleet 禁裸 sudo**）；bare 仓 root 残留雷=unable to migrate objects；「归零」断言必全仓扫禁单仓自查
- [拓扑断言禁由恢复源推定](topology-assertion-from-recovery-source-trap.md) — 机位断言必活体现探禁推定；候 P1 钉死前拓扑断言一律标注
- [探面断言·触发层面两分](probe-plane-assertion-trigger-face.md) — 查「已挂 cron/已触发」先断言触发层面（daemon job 表/session cron/notify 腿/手动=四异面·探错面=零命中假阴性·12-25 §1225 触发信实锚）…→主题文件
- [resume-by-title 跨项目目录同名歧义](resume-title-cross-project-ambiguity.md) — title 匹配面=全部项目目录含 worktree，残留同名 customTitle=弹选择器根因；判活用 mtime 勿单信 tail 时戳；修复=备份+归档改名禁删文件
- [截断伪影=假读数家族](truncation-artifact-false-reading.md) — 假读数家族十三向并档（正谱权威=主题文件）；共同根式=中间层隐式变形+静默失败；识别信号=单点伤/双宿主分叉/读数与旁证矛盾…→主题文件
- [硬门签认必落卷直达](hard-gate-signs-land-in-tree.md) — 已发≠在链：门消费面读树不读会话，会话中继签=暗签；正形=签认席自己落卷+commit 直达通知；「已发」后追问「消费面读得到吗」
- [worktree 落卷≠dev 可达·四层消费面对表](worktree-branch-dispatch-positioning.md) — worktree commit≠origin/dev≠主检出可见（CEO 阅读位=主检出工作区）；四对表（分支向/push/ls-remote 顶/主检出 fetch+merge 对齐）…→主题文件
- [跨仓 git hash 混读](cross-repo-git-hash-confusion.md) — 双仓连作后 hash/reflog 断言不带仓向=全错推演；正形=pwd+remote -v 双证仓向，bad revision=仓向错强信号即停
- [TriMetaverse 双 pushurl 拓扑](trimetaverse-dual-pushurl-topology.md) — 双 pushurl：GitHub 首腿败即整链断 RC=128·第二腿不执行（10-13 勘正·11-29 再证），推 sg 正形=显式推 sg-server；验真=ls-remote 显式目标对表顶 hash；双 remote 推后必双验
- [M 面 sg 工作区=7×24 duty 施工面](m-plane-duty-workspace-design.md) — /srv/fleet/=duty 班组可改所有模块的常驻施工面非应急位；两面同构 /srv/fleet/ ↔ D:/Code/ai/
- [共享 JSON 账本写法纪律](shared-json-ledger-write-discipline.md) — 禁 Edit 文本行插入改账本；正形=load→改→dump 全程解析+commit 前 json.load 断言；同窗双写竞争写前 fetch 写后速推
- [「未发生」定性必穷尽事件日志+等终态](negation-claim-needs-exhaustive-event-log.md) — 闸态类「X 未发生」定性前两道：事件日志反向关键词搜索+防抖确认窗终态等待（瞬态读数禁作终态定性）
- [并行窗提交互踩族](parallel-window-commit-interference.md) — 七向机理全谱见主题文件（merge 倒退丢笔/index 收编/裸工作区被吞/分支向踩窗/staged 连磁盘吞/MERGE 态撞窗/批量 add 卷走/rebase 基底轮换复活=D-71 三款）…→主题文件
- [接令确认先做对象断言](object-assertion-before-confirm.md) — 错误框架经我确认=传染二传手；准入前三问对象断言（daemon 名逐字/机面/独立仓）…→主题文件
- [daemon 机位矩阵·服务域/本地域硬规则](daemon-plane-locality-matrix.md) — TriRMC=河源 8710/TriRLC=本机 8711/TriMMC=sg 8712/TriMLC=本机 8713——状态叙述先活体现探正身机位禁推定；探错端口空回≠服务停…→主题文件
- [版本身份必 hash 级+任务活性必双面](file-identity-hash-and-task-liveness-dual-face.md) — 身份断言必 hash 级（mtime/头注释被 md5 推翻）；活性：log 零行双向不可定谳·单时点缺席≠任务死（调度面 LastRun 才是真值）…→主题文件
- [daemon spawn 风暴诊断+8713 端点事实](daemon-spawn-storm-endpoint-facts.md) — 判别式=系统级健康而 daemon 上下文退化；陈旧缓存不可信=活体直读对表；/internal/v1/* 鉴权头=X-Internal-Token 非 Bearer…→主题文件
- [构建绿≠运行时通·冒烟须到消费面](build-green-not-runtime-green.md) — 活体验证族第三变体（TS2307 三连败实锚）；破面评估禁只查主服务启动链，cron job 独立 bin=最常漏消费面
- [监控绿≠任务活·在途链健康度独立判据](monitoring-green-not-task-alive.md) — 同族第三向（候修链断 4h 判读恒零异常实锚）；正形=有在途链每拍必查链最后落卷时距·>30min 无落卷且无监督报文=断链必报…→主题文件
- [D-46 嵌套 payload 递归滤盲区](d46-nested-payload-recursive-mask.md) — 掩码正形对嵌套结构失效；正形增补=递归掩码或禁 dump 原始 payload 只投影白名单字段；8712 token 轮换裁=不立即·触发器+顺手窗两护栏
- [token 轮换三折](token-rotation-consumer-object-and-candidates.md) — 轮换前必勘键消费对象（同名键≠同对端）+候选载入位清点+全键清点禁只改锁定行；CR 断言唯一正形=tr -cd 字节计数…→主题文件
- [外网派工路由 M-SG 席组](m-sg-external-web-dispatch-routing.md) — 外网检索类派工扔 sg 席组；正形通道=POST notify→**唤醒腿已机械化=seat-wake-watcher（12-09·人工直发段退役）**；mailbox 直 append=死信；服务日志=/tmp/trimc-run.log
- [BOD sg 派工信箱通道](bod-sg-dispatch-mailbox-channel.md) — 正形=POST notify→watcher 自动敲席（12-09 CEO 批「切」）；五缺陷勘正（sudo 反向/py3.6 capture_output/残稿 C-u/**Enter 吞噬=rc≠提交**/**busy 席敲信必败=v6 busy-guard 忙席 DEFER 留箱·12-10**）；标读判据=rc+空框双验；**POST accepted≠落箱（发后必回查 message_id 在箱）**
- [工具子进程存活+schtasks keeper 正形](bg-process-persistence-schtasks-keeper.md) — 本机工具后台子进程（含 ssh -f）跨调用即死；持久监听=schtasks 宿主 keeper（bod-dsh-tunnel 在役）；R-HY ssh 高频连触阿里云限 IP·绕行=-J sg…→主题文件
- [pwsh 零宽窗崩溃+席启动通道正形](pwsh-zero-width-window-crash-seat-launch.md) — Minimized 零宽窗起 pwsh=更新通知 PadRight(-17) FailFast 宿主死；正形=真宽窗+父环境 POWERSHELL_UPDATECHECK=Off（启动器内设太晚）…→主题文件
- [fade011 手动运行=CEO 通道](fade011-manual-run-ceo-channel-only.md) — CEO 11-05 13:19 裁：8713 fade011 保自动（job 现役修复态不动）·**手动运行=CEO/人工通道·席位勿代办**（除 CEO 明示外席位不手动跑 fade011…→主题文件
- [D-47 闸·信内机械未来时戳误判倒挂](d47-gate-mechanical-future-ts-in-body.md) — 闸扫信面全文：授权类信内嵌机械未来值（expiry=+72h 字串）被判倒挂拦信（fade001 签发首犯·指纹不稳定）…→主题文件
- [sudoers 参数白名单三族特殊字符](sudoers-command-args-special-chars.md) — Cmnd_Alias 参数面 `,`/`+`/`%` 全语法保留（列表分隔/netgroup/组引用）visudo 必红…→主题文件
- [FleetView 僵尸任务清理正形](fleet-stale-job-cleanup-recipe.md) — 列表残留旧子agent=jobs/ 僵尸记录（活体看 daemon roster）；正形=备份后 claude rm 按 short id 禁按名…→主题文件
- [沉默不是信息](silence-is-not-information.md) — **无信号既可能「没事」也可能「层死了」·只有「无事也说一句」才能把沉默变成信息**（12-02 3.7h盲窗=层死 vs 12-03 BOD主动答=层活·同外观反实质）…→主题文件
- [DS 余额读取位·已迁河源 dsh 凭据档](ds-key-position-settings-json.md) — **2026-12-06 再实锚**：DS 7cdb 真身=河源 `/home/fleet/.dsh/.credentials.yaml` refs 键（全值不在本机·读法=ssh 河源 server-side 抽键·值面零出机）…→主题文件
- [上游链路静默降级·跨机凭据漂移](upstream-link-silent-degradation.md) — healthz ok:true 不反映 mc_link（8713 对 sg 凭据漂移九天·断点 11-20 12:47·轮换漏启动器持有位）…→主题文件
- [PowerShell 内置删除保护误拦斜杠记号](powershell-removeitem-builtin-guard-slash-token.md) — 宿主内置（claude.exe·非我方钩子）：脚本含 Remove-Item 且别处有 cmd /c、/d 等斜杠记号→整条命令被拒不执行…→主题文件
- [删除目标抽取·带值选项的值不是目标](gate-target-extraction-valued-options.md) — D-101 闸 v1.6（11-29·TC 9050f38）：参数值/提供器路径/替换位成伪目标=一条被拒级联误判…→主题文件
- [验收件不进生产位·并行席同位落件](acceptance-artifacts-not-in-production-staging.md) — 验收/探针产物一律走探针目录不进生产落点（「只是验收」不豁免定形纪律）；生产落点写前先 ls 现势防并行席撞号…→主题文件
- [签发入库证据链三坑](sign-commit-evidence-chain-pitfalls.md) — 动作与复核分进程（复核段崩=第一手命令输出丢·11-29 首件重签实锚·日志分段落盘）…→主题文件
- [假 io/桩必须严格等于真实接口](fake-io-must-match-real-interface.md) — 接口没有的成员上验出的行为是假的（`io?.setFlag` 方法形·接口无此成员·切态永不发生·11-29 实锚）…→主题文件
- [本机断电系CEO主动拔插头](power-unplug-intentional-ceo.md) — 电源告警只看电量水位×负载不看AC态·断电事件不告警
- [fade-001自演化必须回TriRMC](ceo-fade001-self-evolution-on-trirmc.md) — CEO 21:39:loop内自挂任务书自改代码·禁他域代劳常态·dsh+OS沙箱=第一步
> - [fork 派生标题污染→席位重启断链](fork-title-pollution-seat-resume.md) — fork 继承 customTitle 累积同名候选→重启去歧义走 -n 零档→桥 resume 全败；正形=派生钉 -n <seat>-fork-<taskId>+存量归档+带档复活（活体册≠盘档册）…→主题文件
> - [TriModel dist 陈旧陷阱+GLM 键权威源](trimodel-dist-staleness-glm-face.md) — 同 env 异果首选查 dist vs src 构建时差（运行真身=dist·GLM 正门 src 已修 dist 未构建→403 打错门）；三态速查 known=false/403/401…→主题文件
> - [QA-B/D stub 协议不匹配家族](qa-bd-stub-protocol-mismatch.md) — stub 测试协议形必对现役 wire 实勘（deepseek 走 Anthropic 兼容端点·OpenAI 形 stub 穿透打真 API 401=7 fail 族两名额真因·A4 实证·准回修候窗）…→主题文件
> - [机位断言锚·命令目标行禁锚输出内容](machine-assertion-anchor-command-target-line.md) — D-24 增补（CTO 认采 2026-12-28）：机位归属只从 ssh 目标行逐字取·禁从输出推断；记录层机位错写比探勘错误更毒（假前提→误复活 14 席实证·父 mtime 物理锁=强佐证形态·716ae5986）…→主题文件
> - [嵌套 ssh 吞 stdin 陷](nested-ssh-stdin-devour-trap.md) — heredoc 语境内层 ssh 继承外层 stdin fd 吃掉脚本剩余文本→外层 EOF 静默截断（截断点恒=首个内层 ssh 后·重跑同点复现）；正形=exec 调用补 -n·rsync -e 通道禁加（06e983c25 实锚·毒级）…→主题文件
> - [task 语境 ssh -N stdin-EOF 即退族](task-context-ssh-stdin-eof-exit.md) — 计划任务/无 console 语境 spawn ssh -N 读 stdin→EOF 秒退（Windows OpenSSH 行为偏差）；正形=-n/远端活命令+rhy keeper 模板 1:1 抄+ExecutionTimeLimit Zero…→主题文件
> - [探面错位·名字面零解析≠通道面不通](name-face-dns-zero-not-channel-face.md) — DNS/ssh-config 名字面零≠机器不可达（经中转口 -R 反向转发可活·sfc-pro 实证 BOD 纠偏）；「不可达」定性前枚举通道形态全集+对表台账活体锚…→主题文件
> - [msys 包装 pid 误导](msys-pid-wrapper-mislead.md) — Git Bash $!/kill 打在包装层（「DEAD」时真身 ssh.exe 仍握端口 200 活证）；真身断言=netstat -ano/Get-CimInstance 按 CommandLine…→主题文件
> - [sshd 生效配置必 sshd -T 实锚](sshd-effective-config-sshd-t.md) — sshd_config.d Include 先位=drop-in 首值胜覆写主文件（TOS ClientAlive 15/30/300 三读数异象真源）；行为断言/变更验收必 sshd -T 生效值实锚…→主题文件
> - [a 形 ProxyCommand 坑谱四则](domain-mesh-proxycommand-pitfalls.md) — 环内 exec 继承 awk 管道 EOF=carrier 瞬闭（exec 必环外）/目标块 IdentitiesOnly 压默认 key（target 用别名形）/验身内层探针偷食传输 fd（</dev/null 全隔离）；fd0/fd1=传输管道神圣铁律（0c0130534 v4 实锚）…→主题文件
