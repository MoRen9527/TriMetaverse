# phase-2 探针读数卷·TriMMC 迁移评估 v1.0 补全面（SDE·2026-12-09）

- sourceOfTruth: 本卷（W50/dem030-tcos-migrate 树 sde-phase2-probe-20261209.md）
- syncMode: write-time
- 树: 20261208-dem030-tcos-migrate（phase-2 评估·BOD §二六八点头·骨架 cos-trimmc-phase2-assessment-20261209.md v0.1）·SDE 纯勘察零写零迁
- 节点状态: **三件探针毕**（候选清单+sg 快照基线+拓扑对表）·候 COS 合入骨架成 v1.0→候 CEO 批

## §A · 探针件① 新机候选清单（§二 补全）

### 云区实锚（阿里云 metadata 元数据现查）

| 机 | region-id | instance-id |
|---|---|---|
| HY（R 面） | **cn-heyuan**（河源区） | i-f8ziw57ydktu77fsld9y |
| SG（现役 M 面） | **ap-southeast-1**（新加坡区） | i-t4n2ppusbxaxtj2qse7d |

- **跨区实锚**：现 sg↔HY=跨区公网（RTT 206.7ms 实锚一致）——**同云商内网直连=须同区**（现役零内网面）

### 候选清单（形 A 优选·MC_link 跳数最小）

**形 A（荐）**：新机=**cn-heyuan 同区 ECS**（2C4G 级起）——↔HY TriRMC 8710 **同区 VPC 内网直连**（RTT<1ms·MC_link 主链跳数量级降）——↔本机 TriRLC 8711=公网（本机宽带↔阿里云公网·与现 sg↔本机相当或优）——↔M-SG TCOS 8714=跨区公网（TCOS 派工面=非热路径·206ms 级容忍·030 §四承录）——sg 现役机退役=OS 专机终态（§一目标一致 ✓）

**形 B（备）**：同 ap-southeast-1 区新机平移——零内网收益 vs 现状（HY 链仍跨区）——仅 sg 现役机退役面成立——不荐

**实例族候选形**（2C4G 级·cn-heyuan 区可售族须采购窗核）：入门通用族形（e/u/t 系 2vCPU4GiB 档）——**价格带=零编数如实注**：WebFetch 阿里云定价页被域策略拦（aliyun.com 不可达）·**禁凭记忆编价格**——精确价带候 sg 席组外部检索窗 or 采购窗实询（候选=族形+配置线·价格数候检索）

### dsh/claude 依赖位可达（硬底线）

- 新机装 claude CLI（TriModel/HY 形：npm i -g @anthropic-ai/claude-code·HY 2.1.337 先例同形）——公网 npm 可达=同云商新机标准出网 ✓
- 8460 代理（GLM 轨）与 dsh 依赖=迁移面随 MC_link 重指窗重指（§三.3）

## §B · 探针件② sg 现役机环境快照（迁移面基线卷·§三 补全）

### 8712 daemon

- pid=1106738（/opt/node22/bin/node dist/src/index.js·cwd=/srv/fleet/TriMMC）
- healthz=`{"ok":true,"service":"trimc","cron":{"enabled":true,"jobCount":15,"degraded":true,"consecutiveFailures":37}}`——**cron 降级面已知**（37 连败·与 Windows 拍 LP-06 同源）
- unit=trimmc.service（User=fleet·WorkingDirectory=/srv/fleet/TriMMC·ExecStart=/opt/node22/bin/node dist/src/index.js·**EnvironmentFile=/etc/trimmc/trimmc.env 在役**）

### 15 cron job 全谱（API 面 /internal/v1/cron/jobs 200·token server-side 零出机）

| # | job（前 8 位 id） | enabled | 迁移保全面 |
|---|---|---|---|
| 1 | 5a8e6eac config-sync-apply | true | nextRunAtMs+state 保全 |
| 2 | 55340a03 clock-skew-check | true | 同 |
| 3 | 09112290 orchestrate-tick | true | 同 |
| 4 | d0f87756 daily-progress-watcher | true | 同 |
| 5 | 7599aec6 github-reconcile | **false** | disabled 态保全 |
| 6 | e7a37e66 sg-watchlist-patrol | true | 同+名含 sg=迁移后语义核 |
| 7 | d684f621 sg-8460-probe | true | 同+8460 代理重指联动 |
| 8 | ae02593a bod-progress-report | true | 同 |
| 9 | 2608a629 n2-watchdog-sg | true | 同+名含 sg=语义核 |
| 10 | 167fea5e hub-watch-snapshot | true | 同 |
| 11 | a5c7c6f6 e14-heartbeat-timeout-observer-ARC | **false** | disabled 态保全 |
| 12 | b7591851 e15-window-reminder-scan-8712 | true | 同 |
| 13 | 4e6719fa e1-b2-8713-heartbeat-watch | true | 同+8713 对端面 |
| 14 | 4d6ef075 cos-decision-audit-0001 | true | 同 |
| 15 | 6f58fb10 oprec-sync-fade011 | **false** | disabled 态保全（fade011 CEO 通道面） |

- enabled=12+disabled=3（disabled 态同样保全——非删除面）
- **nextRunAtMs 面**：API 读数字段缺（字段名差 or 真缺·cron-state 卫生教训=保全面**迁移窗实勘**——API 导出全字段保存·非本探针阻塞面·如实注）

### tmux 14 席（花名册形）

m-duty-{cao,cfo,cho,cmo,coo,cos,cpo,cso,cto,fsd,pm,rdt,sde,ste}——**13 员工+COS=14** ✓——会话重建形照骨架 §三.2（上下文不迁·复活链三条件）

### env/EF 键谱（14 键·值面零出机）

`/etc/trimmc/trimmc.env`：TRIMC_NOTIFY_DUTY_TMUX_SOCK / TRIMC_NOTIFY_DUTY_TMUX / TRIMC_NOTIFY_DUTY_SEATS（值席通知面）/ TRIMC_TRIMODEL_API_URL（8460 代理指）/ TRIMC_HOST / TRIMC_PORT / TRIMC_RUNAS / TRIMC_BRIDGE_CWD / TRIMC_CONFIG_DIR（**空值实锚**）/ TRIMC_INTERNAL_TOKEN（**值面抽移项**）/ DEEPSEEK_BASE_URL / **DEEPSEEK_API_KEY（值面抽移项**）/ HOME / PATH

- **值面抽移项两键**：TRIMC_INTERNAL_TOKEN+DEEPSEEK_API_KEY（D-46 ssh 抽移零出机·tcos-env 直拉同形）
- **配置存储形实锚**：data/config-cache.json=**非 UTF-8 加密缓存形**（s3-backup 备份族并列）——daemon 内存面持有解密形——迁移面=**daemon 级 config 导出面**（API 形）·非文件拷贝形（缓存文件迁移无益——加密形键与 daemon 绑定面候迁移窗核）

### settings/env MC_link 面键清点（§三.3 MC_link 重指清单基线）

- sg 侧 settings.json=ANTHROPIC_* provider 族（10 键·GLM 轨形——**零 MC_link 键**——MC_link=链路对端配置面在**对端侧**：本机 TriMLC 8713 settings（8713→8712 指 sg IP）+TriRMC 8710 链面——**重指清单=对端全席清点**（骨架 §三.3 正形）——sg 侧本地键零改面
- 本机面已勘（QA 本机卷 a009612a8）：TriMLC 8713 mc_link=connected mc_peer=trimmc——重指窗=8713 settings 指 sg IP→新机 IP+TriRMC 面同族——**全键清单形候 v1.0 合入后 MC_link 重指卷专件**（§九.3）

## §C · 探针件③ 内网拓扑对表（§二/§三.4 联动核·形推演面——零购机零实测）

| 链 | 现役 | 形 A 后 | 判 |
|---|---|---|---|
| TriMMC↔TriRMC（HY 8710） | 跨区公网 206.7ms | **cn-heyuan 同区内网 <1ms** | ✓ 主链量级降 |
| TriMLC(本机)↔TriMMC | 本机↔sg 公网 | 本机↔cn-heyuan 公网 | ≈相当（RTT 候实测） |
| TCOS(sg 8714)↔TriMMC | sg 本机同机/同区 | **同区不变**（M-SG 保留） | ✓ 零影响 |
| TCOS(sg)↔TriRMC(HY) | 跨区公网（TM5 通道 A） | **不变**（M-SG 保留） | ✓ 零影响 |

- **8714 TCOS 白名单联动核**：现役 8714=127.0.0.1 环回绑（TM5 实锚·零收窄需求已录）——三源白名单=CTO 稿 §1.3 候裁面——**新机入拓扑联动面**：TriRMC 注册面（新机 IP 入 executor 对端表·候部署窗）+TriMLC/TriRMC MC_link 重指（§三.3 窗）——白名单三源 IP=TriRMC(HY)/本机/M-SG——**新机 cn-heyuan 不入 8714 白名单面**（8714 消费面=三机族·新机=TriMMC 位非 8714 消费方——零联动变更 ✓ 如实核毕）
- **安全组联动核**：新机（cn-heyuan）安全组=8712 对端放行面（本机 IP+M-SG IP+HY 内网段）——部署窗配置项（候裁面）

## §D · 量级与回滚（骨架 §五/§六 基线维持）

- 量级基线 1-2 天+MC_link 窗 0.5 天维持（探针无新增面——迁移面=daemon 状态保真+14 席重建+重指窗·链谱简单于 TCOS 迁移（单机单 daemon+席组））
- 回滚形 0.5 天维持（sg 旧态保留）

## §E · 候裁项更新（§九 对表）

1. 新机候选清单+探针窗=**本卷交付**（形 A 荐·价格带候检索窗）
2. 停机窗日+值席排班=候 COO（不变）
3. MC_link 重指清单全键清点形=基线已立（§B 末·专件候部署窗前铸）
4. phase-2 树开树时点=候 CEO 批本卷（不变）

—— 小布（SDE·m-sde）·现时刻锚见 commit 时戳（date 现查粘贴纪律·卷面零推算）·卷面时戳=commit 时戳
