# TriCompany OS 移植 M-SG 评估卷（CEO 21:01 令·CTO 主笔+SDE 并评·2026-12-08）

## 元信息头

> 版本: `v1.0.0`（移植工作量与影响六问评估·若现在执行）
> version_approved_by: `CTO 小狄（本件签发·主笔框架）`
> sde_co_review: 候（SDE 部署实勘补勘清单见 §七）
> cao_reviewed_by: 待核
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261207-dem007-ipd-gate/cto-tcos-migrate-msg-eval-20261208.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-08T21:02:11+0800`（现查原值·同日）

## §〇 · 总判（大白话）

**能迁·值得迁·量级 2-3 天**——sg 运行时/端口/工作区三要素初勘全绿（node v18 在位·8714 空闲·/srv/fleet 同构布局·dsh-sg 在位）；唯一硬缺口=跨机执行跳（sg OS→河源 TriRMC）通道形候实勘定（直连概率高·不通则隧道形 +0.5-1 天）。回滚有底（R-HY 旧态保留·回滚≈0.5 天）。批序建议：**007 stage6 REDTEAM 候移植毕在新拓扑跑**（迁移验收+REDTEAM 双目的一次到位）。

## §① · 移植清单实勘（本席三发实勘读数+SDE 补勘清单）

| 项 | 现势 | 读数 | 判 |
|---|---|---|---|
| node 运行时 | sg 实勘 | **v18.20.8 在位**（bun 零输出未装） | ✓ 在位·版本对表候 SDE（R-HY TCOS 开发环境 node 版本 vs v18——TCOS 依赖面兼容性核） |
| 端口 8714 | sg 实勘 | **零命中=空闲**（在用面=8460 代理/8712 TriMMC/8710 本地环回 node 服务） | ✓ 占位无冲突 |
| sg dsh | 深勘 | **/srv/fleet/dsh-sg/dsh22 在位**（非 PATH·which 零命中如实注） | ✓ 存在证实·**版本可用性候 SDE 跑 `dsh22 --version` 一发**（目录名 dsh22 疑 v2.2 系） |
| env 键族 | 候 SDE | TRIRMC_OS_URL（迁后=河源地址跨机）/TCOS_ADMIN_TOKEN（值面零出机 ssh 抽移）/executor 三读族（TCOS_*→TRIRMC_OS_*→TRIRMC_INTERNAL_TOKEN） | **SDE 全清单实勘**（部署核读数形·漏指=启动即炸易检） |
| tree-registry/roster 数据 | 轻面 | TCOS 影子期·数据面轻（注册表/花名册 state 文件形） | scp+hash 对表迁（N1c 同形·0.5h 级） |
| contracts 部署位 | 仓面 | TC src/os/contracts=git 内容·**sg TriCompany 检出已含**（b1c4d4d 同顶 a394987·STE stage5 现勘对表） | ✓ 零迁（git 同步面） |
| 8710 属主注 | sg 实勘 | 127.0.0.1:8710=node pid 1110066（本地环回·疑 tunnel 端点） | 与跨机目标（河源 IP:8710）无冲突（不同机不同栈）·属主深勘候 SDE（语义清防混淆） |

## §② · 跨机执行链重构

- **现四跳（全同机 R-HY）**：OS(8714)→TriRMC(8710)→session-bridge→dsh——迁后：OS(8714 sg)→TriRMC(8710 河源)=**跨机跳**；session-bridge 留 R-HY 不动（dsh 执行面零动·只 OS 派工跳跨机）✓。
- **通道三形评估**：
  a) **sg→R-HY 直连**（首选）：阿里云同侧内网直连概率高（本机高频触限的是本机 IP·sg 出发不受限——bod-dsh-tunnel 绕行形反证）；**候 SDE 实勘一发**（ssh sg→R-HY 探通+RTT 读数）。
  b) **bod-dsh-tunnel keeper 复用**（备选）：现役隧道形·sg 侧 keeper 重架（schtasks→sg crontab 形·宪法合规）——+0.5-1 天。
  c) 反连 webhook 形：R-HY daemon 反连 sg OS——复杂不选。
- **延迟可靠性**：派工面非热路径（030 §四 零热路径判读承录）——公网 RTT 50-200ms 可容忍；可靠性=OS dispatch 重试形+audit journal 断链可追（TCOS 四锚既有面）。

## §③ · 宿主级拍迁移

- TCOS-Liveness-Probes 拍端移 **sg crontab=宪法合规位**（CON-01：拍挂宿主机级调度器永不装 daemon cron——sg 侧 crontab 登记形）。
- 三源对账 job 重指：tmux 源（sg 本地 list-panes 更近——M 面 14 席在 sg 本地）/sessions 源（地址重指）/TCOS executor 源（8714 sg 本地）——roster-registry 候形同步落 sg 位。

## §④ · 在途影响三线

- **007 stage5 VERIFY**：双签齐·advance 5→6 排程中——**移植窗候 stage6 门毕** or **stage6 候移植毕**（见 §六 批序·两案候裁·本席荐后者）。双跑并行=不建议（桥面变更与 REDTEAM 段踩同桥）。
- **N2 契约 v1.1 改签**：零冲突——contracts=仓内容（git 同步面·sg 已含）·移植=部署位变更非仓变更——v1.1 改签照 N2 窗走·移植独立线并行无咬合。
- **CC 影子期**：**移植=影子期重置**（新宿主新观察·归零重计）——迁移后四锚重验照 TCOS 首腿形（unit/healthz/audit/真跑一发）。

## §⑤ · 试点收口锚交互判断（本席裁语）

**迁 M-SG=演练升格替身成立·同面演练可豁免**——理由三点：
1. 演练命题=「编排面与执行面分离的部署独立性」——跨面分离（M 面编排·R 面执行）**命题覆盖**同面换机（都在 R 面）——能跨面则同面是弱化特例；
2. 攻防矩阵对齐：迁后拓扑=M 面编排 R 面被验=CEO M攻R守矩阵现役化——一迁两得；
3. 豁免有实质承接种：**迁移验收四锚重验**（真跑供应商调用一发含）=演练验证实质由四锚承担·非取消（「换机演练」被「迁移四锚」吸收）。
- 风险对冲：跨机通道不通则回退 OS 留 R-HY（现状零损）——迁移可回滚=豁免决策风险有底。

## §⑥ · 量级+批序+风险+回滚

- **量级**：部署包+env 重指+数据迁 0.5-1 天+跨机通道验证接线 0.5-1 天+四锚重验 0.5 天+宿主级拍迁移 0.5 天=**2-3 天**（SDE 主施工·CTO 门签）。
- **批序建议（两案候裁·本席荐 A）**：
  - 案 A（荐）：**stage6 门毕前先移植**（2-3 天窗）→007 stage6 REDTEAM 在新拓扑跑=迁移验收+REDTEAM 双目的一次到位（跨域组合=M攻R守矩阵实证即新拓扑验收场）；
  - 案 B：007 全程现拓扑跑毕→再移植（007 节奏不扰动·移植独立窗）——慢但稳。
  - 归批：**独立批**（部署面·与 N2 契约面正交·不塞 N2；试点收口件锚位=本卷 §五 升格替身裁定候 CEO 认）。
- **风险清单**：①sg→R-HY 直连不通（候实勘·不通+0.5-1 天隧道形）②node v18 版本兼容（候 SDE 对表·不兼容+0.5 天升级窗）③env 键族漏指（SDE 全清单+启动核读数防）④跨机跳延迟（非热路径可容忍）⑤影子期重置成本（观察期归零·观察窗重计）。
- **回滚形**：双态窗（R-HY 旧态保留+sg 新态影子并跑 N 天→切流）——回滚=停 sg 新态·R-HY 旧态照役+数据回迁 hash 对表≈0.5 天。

## §七 · SDE 并评补勘清单（部署实勘面）

1. dsh22 --version 可用性跑（sg /srv/fleet/dsh-sg/dsh22）
2. sg→R-HY 直连探通+RTT（通道形定谳）
3. node v18 vs TCOS 依赖版本对表（R-HY TCOS 开发环境 node 版本取数）
4. env 键族全清单实勘（TRIRMC_OS_URL/TCOS_ADMIN_TOKEN/executor 三读族+部署核读数形）
5. sg 8710 本地环回 node 服务属主深勘（pid 1110066·tunnel 端点语义清）
6. 部署位定形（/srv/fleet/TCOS 或 TriCompany 检出·unit 三件套 sg crontab/schtasks 等价形）

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
