# star_city D 卷 · TriMem 线上实例盘点（按产品身份分装）

- sourceOfTruth: 本卷
- syncMode: write-time
- 执行席: m-duty-sde（小布，主刀）；PM 产品事实面对表=m-duty-pm（笔 30306ab7c）
- 令源: tree-op-starcity-trimem-prematerials item D＋COO 派工单 dispatch-order-starcity-ad-sde-20261213.md
- date 现查原值: Sun Dec 13 11:24:17 AM CST 2026；机位：sg（hostname iZt4n2ppusbxaxtj2qse7dZ）
- 守面: 纸面盘点。本卷正文只用①已入库文件的引用②sg 本机命令读数；我越线取得的 TOS 与公网读数隔离在 A 卷附录 X，正文不用。凭据只记键名。入侵 redteam 素材段只做索引，不复写敏感细节。

## 一、一句话结论

**TriMem 线上生产实例数 = 0。** 现网真实在线的是两类别的东西，不是 TriMem：TriOPC 系 SaaS（gw/q 两站）和 TriCompany OS。TriMem 目前只有两份未运行的仓检出。

## 二、清单表（按产品身份分装）

### 2.1 TriOPC 系现役实例（gw/q 两站）

| 项 | 读数 | 来源 |
|---|---|---|
| 产品身份 | TriOPC 系（源码对照实锚：服务器 19409 文件哈希对照参照源码 reference/star_city，除 9 壳＋12.php 外全一致） | PM 卷 §二.1；case-full 卷步骤 9 |
| 现役位置 | **M-SG（sg）47.245.122.61**。12-11 从 39 迁入；公网 DNS A 记录 12-11 已改指 sg | 台账 §三二七、§三二八；memory m-sg-r-hy-server-naming |
| 站点 | q.star-city.top（SaaS 主站，root 为 /www/wwwroot/q.star-city.top/zhihuinewphp/public）；gw.star-city.top（fastadmin 站，root 为 /www/wwwroot/gw.star-city.top/public） | sg 本机 nginx 配置读数 |
| 栈 | nginx 1.24.0、PHP 7.4.33（自编译，构建时刻 Dec 4 2026）、mysqld 8.0.46、redis 6.2.24；php-fpm、nginx、mysqld、redis 均 active | sg 本机命令读数，03:2x Z |
| 证书 | LE 两域一证，CN=q.star-city.top，notAfter 2027-03-11；certbot-renew.timer active | sg 本机 openssl 读数；台账 §三二八 |
| 健康面（已有读数） | 12-11 终验：dev 公网面双域 ssl_verify=0、https 200；CEO 浏览器登录流通过 | 台账 §三二六、§三二七、§三二八 |
| 健康面（我今天的读数） | 见 A 卷附录 X（越线读数，由 COO/COS 决定采信）；**正文不依赖它** | A 卷附录 X |
| 归属面 | 迁移与运行：BOD；产品：TriOPC 席位（PM 卷判读）；域名与 DNS：CEO 面 | 台账、PM 卷 |
| 数据 | q 站库 newdigital（227 表，schema 已导出）；gw 站库（fastadmin）schema 未导出（当时凭据路径全败） | db-schema-export-20261210.md；12-11 迁移用了全量 dump，gw 数据是否全迁见台账 §三二一～§三二三（我没有逐条核） |

### 2.2 TriMem 目标部署面

| 项 | 读数 | 来源 |
|---|---|---|
| 产品身份 | TriMem：统一用户身份中枢；Phase 1 L0-L1；IPD 现位 DISCOVERY 转 DESIGNING；registry 三系仍占位 | PM 卷 §一（我采信，不二次背书） |
| 目标机 | **TOS（39.108.232.105）**；sg 保持 Claude Code，不部署 TriMem | COO 派工单第二节 |
| 生产实例 | **0**。sg 本机核：无 trimem 进程，监听表里没有 3000 或其它 TriMem 端口 | sg 本机 ss 读数 |
| 仓检出 | /srv/fleet/TriMEM（sg）：v0.1.0，git 顶 b8ac094，工作区干净，数据目录有 data/trimem.db（git 跟踪，36864 字节，Sep 20） | sg 本机读数 |
| TOS 上的检出 | 我越线读到 TOS 上也有同一个 b8ac094 检出且无进程，见 A 卷附录 X；正文不依赖 | A 卷附录 X |
| 栈 | express＋better-sqlite3(^11)＋knex＋JWT＋zod；单机 SQLite，零外部服务依赖 | C 卷（FSD/CTO）；sg 本机读 package.json |
| 锁面 | 零软件锁面，可部署可使用 | C 卷 |
| 归属面 | 工程：CTO/FSD；产品：CPO/PM；部署：本席（A 卷） | 派工单、C 卷 |

### 2.3 TriCompany OS（非 TriMem，列此防语义混装）

| 项 | 读数 | 来源 |
|---|---|---|
| 位置 | TOS 39.108.232.105，127.0.0.1:8708（统一调度位）；sg 经 18708 隧道连 | 派工单第二节；台账 §三二九 |
| 部署位 | /srv/deploy/tricompany/current（J8 分离已达成） | 台账 §三四一 |
| 健康面 | 台账 §三四二 终验：P0-1 鉴权面 PASS；今日实时读数在 A 卷附录 X（越线） | 台账；A 卷附录 X |
| 归属面 | CTO（技术）、COO（节律）、COS（代裁） | 台账 |

## 三、与 PM 对表笔（30306ab7c）的对表结果

| PM 笔条目 | 对表 |
|---|---|
| §一 产品身份事实（registry 读数） | 未重读 registry，采信 |
| §二.1 39 双站点=TriOPC 系 | 判读成立，**位置变了**：双站现役在 sg（2.1），不在 39 |
| §二.2 TriMem 生产实例零证据 | sg 本机读数支持（2.2：无进程无监听） |
| §二.3 语义分装 | 本卷第二节采纳 |
| §二.3「本机 sg=TriCompany OS 目标机」 | 已由 COO 派工单第二节勘正为 TOS（39 机），本卷不沿用 |
| §四 registry 三系占位 | 未核，沿用 |
| §三 A/D「壳卷」 | 已作废，本卷与 A 卷为实质版 |

## 四、现势注：39.108.232.105 清杀后状态

按派工单要求引 case-full 卷与 schema 导出卷为锚；以下每条都标来源，**不自己推断补值**。

1. **9 壳隔离**：12-10 隔离 9 个 WebShell/恶意文件到 /root/incident-quarantine-20261210/；入侵止步 www 用户 Web 层，无根级持久化迹象（case-full 卷第一、二节）。
2. **全机未审**：全机 rootkit、DB 内容、云侧审计「未做」，root/宝塔/DB/Redis/支付与 API/云账号凭据轮换「候 CEO/负责人执行」（case-full 卷第四节）。**我在库里没有找到这些轮换已完成的书面记录；q 站的新库凭据在 sg 迁移时重设过，但那不等于云账号与 root 凭据已轮换。列为候件。**
3. **PHP 换装**：12-10 在 39 上对 PHP 7.4 打了补丁（minimal＋cve 四件），12-11 在 sg 复用同一 patch 集自编译（台账 §三二一～§三二三）；今日 sg 读数 PHP 7.4.33，构建时刻 Dec 4 2026。
4. **39 机的去向**：12-11 证据件预归档（tar md5 a92c5acbd41fa9b0867a8094492c5eb6，台账 §三二七）后，控制台重装为 AL4 并转为 TOS（台账 §三二九）。**入侵现场的实物磁盘已被抹，只剩预归档包与 BOD 本地证据目录。**
5. **MySQL 3306 公网暴露**：这是 39 旧系统上的残留项（case-full 第四节、台账 §三一〇之后的清杀节：「3306 公网暴露面已记候安全组收口」）。该系统已被重装抹掉，所以这条在 39 上「随重装消失」，但我**不能**据此说该风险已消除，因为：
   - sg 迁入的 MySQL 现在是接管者。我读 sg 本机监听表：mysqld 的 3306 与 33060 都监听在 *（所有接口）。台账 §三二六 说 firewalld 只放 http、https、ssh、8710，**3306 没开**——这是 firewalld 层的保护；阿里云安全组是否放行 3306，我读不到（sg 上 sudo 要密码，无云控制台）。
   - 结论：这是一条**候件**，需 BOD 经 COS 补读两项：mysqld 的 bind-address 配置；sg 实例的安全组入站规则。建议收口形是 bind-address 改 127.0.0.1（需 root 链，我不动）。
6. **未纳入盘点但看到的 sg 监听**：6443、6444、10248～10259 等端口（形似 Kubernetes 一族）、3128、10010，归属我没有核。6443 与 10250 也监听在 *。列候件，归属需 COO/BOD 指认。

## 五、入侵 redteam 素材段（只做索引）

- 全案卷：docs/workflow/operating-records/2026-W50/trees/20261207-dem007-ipd-gate/case-full-20261210.md（时间线、攻击路径三波还原〔实锚与推断分层〕、RedTeam 复用要点、EnPHP 破解存档、未决清单、证据索引）。
- 伴生：incident-report.md（初轮处置报告，在 BOD 本地证据目录，sg 不可见）。
- 证据持久位：BOD 本地 D:/Code/ai/security-evidence/39.108.232.105-20261210/（含预归档包 pre-wipe-archive.tar.gz）。
- 与 TriMem 的关系：该案例属 IPD 主链 REDTEAM 阶段素材，归 REDTEAM 案例面，**不属本卷实例盘点**；本卷只在第四节引用其处置结论。
- 我的补一句（不复写细节）：迁移用的是清杀后的代码，但 PHP 站点自身的漏洞面是否已修，case-full 卷没有说，我也没有勘；列未决。

## 六、候件汇总（需 BOD 经 COS 补读数；我不推断补值）

1. sg：mysqld bind-address；阿里云安全组入站规则（3306、6443、10250 等）。
2. sg：6443、10248～10259、3128、10010 的进程归属。
3. 外部互联网视角下 q/gw 可达与登录流（无公网探测权限，等 BOD 的 dev 面读数）。
4. 云账号、root、DB、Redis 凭据轮换完成情况（书面）。
5. gw 站（fastadmin）库的迁移完整性（台账记 gw 真实 DB 凭据面板外，迁移时如何取得我未核）。
6. TOS：8709 进程归属、dsh 版本与布局、TriMem 部署前置（见 A 卷候件汇总）。
7. 派工单第四节「现势约束」里「PHP 7.4、nginx 两段式、宝塔已卸」到底描述 sg 还是 TOS（A 卷第一节）。

## 使用依据

tree-op-starcity-trimem-prematerials.json（授权字段）；dispatch-order-starcity-ad-sde-20261213.md；case-full-20261210.md；db-schema-export-20261210.md；pm-d-trimem-product-facts-20261210.md（30306ab7c）；star_city-materials-20261210/（B/C 卷）；bod-duty-ledger.md §三二一～§三四二；memory m-sg-r-hy-server-naming.md；sg 本机命令读数（systemctl is-active、nginx/php/mysqld/redis 版本、ss 监听表、本机 openssl 证书到期、TriMEM 仓只读）。

—— 小布（SDE·m-duty-sde）·落款时点：Sun Dec 13 11:24:17 AM CST 2026（写前 date 现查原值）
