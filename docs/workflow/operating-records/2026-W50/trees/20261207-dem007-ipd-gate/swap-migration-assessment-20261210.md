---
sourceOfTruth: 本件（BOD 主笔·007 树附卷）
syncMode: write-time
lastSyncedAt: 2026-12-10 21:16:59 +0800
用途: SaaS→M-SG + TriCompany OS→39 双向换防的可行性与工作量定评（CEO 21:13 令）
---

# 双向换防评估（SaaS→M-SG·TriCompany OS→39.108.232.105）

## §一 · 两机底牌（21:1x 活体现探）

| 项 | M-SG (47.245.122.61) | 39.108.232.105 |
|---|---|---|
| OS | **Alibaba Cloud Linux 3**（Anolis8 族·glibc 新·kernel 5.10）=现代基底 | CentOS 7.9（**EOL**·glibc 2.17=现代 runtime 阻碍源） |
| Web 栈 | **无**（nginx/php/mysql/redis 全无·80/443/3306/6379 全空）=干净落位 | BT 系 nginx+php7.4(已补丁)+mysql+redis 在役 |
| disk | 40G·**13G 余**（SaaS 需 <3G·足） | 40G·**26G 余**（OS 栈+workspace ~7G·足） |
| runtime | node 18.20.8+claude 2.1.227 在役 | node/bun 无（wipe 后装新版无碍） |
| TriCompany OS 面 | TriMMC(8712)+14 tmux 值席+/srv/fleet 4.6G+/srv/git 1.1G+mailbox/watcher 状态+GLM 代理(8460·node 形)+fleet cron | dsh 目标位（CEO 12-10 定位令·未装） |
| SaaS 面 | 无 | q(258M)+gw(84M)·DB newdigital 9.1MB+fastadmin 0.7MB·**体量极小（<400MB 全迁）** |

## §二 · SaaS→M-SG：可行 ✅ 工作量 ≈ 1 个工作日

1. **Web 栈装建**（~2-3h）：Anolis8 上 nginx+mysql+redis 标准装；PHP 取二选一——**优先查 Anolis8/RHEL8 系发行版 php7.4 包是否已含官方回迁**（Snyk SNYK-RHEL8-PHP-21492951 实锚 RHEL8 有 7.4 回迁包=可能零编译）；无包则复用 /root/php74-build 的同一 patch 集编译（~1h·配方已验）。
2. **数据迁**（~1h）：代码 rsync（<400MB·跨区分钟级）；DB 全量 dump（现 39 root 凭据在手·fastadmin 也能全出了——比 schema 阶段多全数据）→ sg 导入；redis=缓存可清启。
3. **配置迁**（~1h）：vhost 双件+cron 6 条业务件+q .env/gw 配置（凭据重设=sg 侧 mysql 新值+排程）。
4. **冒烟+DNS**（~1h+owner 窗）：站点 200+业务 cron 触达验证；DNS *.star-city.top 改指 sg（**owner 面**·TTL 窗）；证书=certbot 迁移或先 http 跑对照。
- 风险缓解：SaaS 带入侵前科上编排机=**sg 侧隔离形**（独立 fpm pool 用户+open_basedir+disable_functions 沿用+PHP 已补丁+安全组只开 80/443+独立 redis db 号）——残余风险可收。

## §三 · TriCompany OS→39：可行 ✅ 工作量 ≈ 2-3 个工作日（先 39 wipe 重装）

1. **39 重装**（~2-4h）：CentOS7 EOL 是 OS 迁入的先决障碍（node18/bun glibc 需求）——**wipe→Anolis3（与 sg 同镜像）+加固基线**（事件清单：密钥对/sshd 禁密码/安全组 3306 收口/账目审计位）——**须 SaaS 先迁出**（=本换防的逻辑因）。
2. **runtime 装建**（~1h）：node18+/bun/claude 新 OS 原生无碍。
3. **git 拓扑**（~0.5h）：bare 1.1G rsync 迁 39（或决策=sg 留 git 服务位仅迁席位面——建议迁，权聚合）。
4. **TriMMC 重建+状态迁**（~2-3h）：daemon 装建+mailbox.json/watcher state/roster/token/.env 迁+8712 起+健康锚。
5. **席位农场**（~0.5-1 天·**最重件**）：14 席 fade SOP 快照（.fade/hub-snapshots/ 全量形）→39 重建→逐席回执验证（§三〇四 门踢形复用）；候低活窗。
6. **代理+通道重指**（~2h）：GLM 代理 8460 迁建+token 重指；BOD 本地 ssh 通道目标改 39；seat-wake cron/watcher 路径重指。
7. **监视+治理回写**（~2h）：chain-watch/liveness ssh 目标改指；**机位矩阵更新**（TriMMC 机位 sg→39=registry/纪律册/dual-controller-ports 记忆回写）；D-24 机位断言件刷新。

## §四 · 顺序与治理约束

- **硬顺序**：SaaS 迁出 → 39 wipe → OS 迁入（wipe 是先决——SaaS 不出不能抹机）。
- **N6 时序（charter §三.2 原定试点收口后换机）**：N6=SDK 构造在途·三实锚未跑。两解：**甲=OS 迁完再跑 N6 实锚（新机上跑·推荐·无冲突且锚更真）**；乙=候 N6 收尾再迁（原案·总时长+）。CEO 裁窗即选甲/乙。
- **窗形建议**：窗 1（~1 天）=SaaS 迁出+39 wipe；窗 2（~2-3 天）=OS 迁入+席位重建+验证。两窗间 39=空机待装（无业务损失）。
- **回滚形**：窗 1 回滚=DNS 回指 39（旧栈未拆前并行期保留）；窗 2 回滚=sg 全套原样保留至窗 2 验收毕（迁完不拆=双活过渡）。

## §五 · 残留清点（wipe 会抹掉的·先出/后重建）

- /root/.mysql-credentials-20261210（DB 新凭据·迁移时 sg 侧重设新值）
- /root/bt-backup-20261210（面板备份·迁 sg 或 39 新盘归档位）
- /root/php74-build（构建树+patch hash·配方已录台账 §三二一·可重建）
- /root/incident-quarantine-20261210（9 壳隔离·**证据件——迁移前收编入本机 evidence 或 39 新盘归档**）
- 业务 cron/证书/LE 账号材料（随 vhost 备份走）

—— BOD 评估·2026-12-10·两机底牌活体现探·非凭记忆
