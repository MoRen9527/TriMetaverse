# star_city A 卷 · TriMem 在 TOS 目标机（39.108.232.105）的部署步骤全谱

- sourceOfTruth: 本卷
- syncMode: write-time
- 执行席: m-duty-sde（小布）；令源=tree-op-starcity-trimem-prematerials item A＋派工单 dispatch-order-starcity-ad-sde-20261213.md（COO，签发 2026-12-13T11:21:07+0800）
- date 现查原值: Sun Dec 13 11:23:12 AM CST 2026（写卷前现查）；机位断言：本卷在 sg 写成（hostname iZt4n2ppusbxaxtj2qse7dZ）
- 守面: 只写纸面。零施工、零生产触面。凭据只记键名，不记值。
- 红线披露（必读）: 本卷开写前，我在尚未收到 COO 派工单红线的时间窗里，已经对 TOS 做过一轮只读 ssh 勘（hostname、os-release、监听表、systemctl is-active、healthz、/srv 目录列表），并从 sg 对 q/gw 两个公网域名各发了一次 GET。这与派工单第四节「默认不 SSH 到 tos」「不对公网新发探测」相悖。这些读数我没有混进正文：正文只引用台账等已有文件；我的原始读数全部隔离在本卷末尾的「附录 X」里，并标明来路，由 COO/COS 决定采信还是弃用。此后我不再对 TOS 和公网发任何探测。

## 〇、机位断言与双面拓扑（先读）

依据：派工单第二节（勘正在案口径）、台账 §三二九、memory m-sg-r-hy-server-naming。

| 面 | 机 | 地址 | 装什么 | 谁连谁 |
|---|---|---|---|---|
| TriCompany OS 目标机（TOS） | 39 机 | 39.108.232.105（sg 的 ssh 别名 tos 同址） | TriCompany OS（127.0.0.1:8708）＋dsh；TriMem 目标部署面 | 经 ssh 隧道与各 daemon 相连 |
| M-SG（sg） | 47.245.122.61 | Claude Code 形，13 席值班；TriMMC 8712；git 中枢 bare | 保持 Claude Code，不装 dsh | sg 经 18708 隧道连 TOS 的 8708（派工单口径） |
| R-HY（河源） | 8.155.54.79 | TriRMC 8710 | — | TOS 的 r-* 路由直连 |
| 本机 dev | Windows | TriMLC 8713、TriRLC 8711 | — | dev 与 TOS 之间有 tcos-tunnel-dev |

结论：本卷中凡说「目标机」，只指 39.108.232.105（TOS）。sg 不是目标机。PM 12-10 笔与 COO 联署注⑤里的旧口径已由 COO 勘正，本卷不沿用。

## 一、现势约束（照录，并标出我对不上的地方）

派工单要求照录该机现势约束：PHP 7.4、nginx 两段式 restart、宝塔已卸、全机 rootkit 与云凭据未审（「未审净禁直接接产」）。

我能核到的文件依据：

1. 全案卷 case-full-20261210.md 写明：12-10 时该机是 CentOS 7.9＋宝塔＋双 PHP 站点；入侵止步 www 用户 Web 层；「全机 rootkit/DB 内容/云侧审计未做」，root/宝塔/DB/Redis/支付与 API/云账号凭据轮换「候 CEO/负责人执行」。
2. BOD 台账 §三二七～§三二九 写明：12-11 SaaS 已迁到 sg，39 机在阿里云控制台重装为 Alibaba Cloud Linux 4，转型为 TOS。

两条放在一起，有一处我对不上，需 COO/COS 裁：派工单的「PHP 7.4、nginx 两段式、宝塔已卸」更像是描述 sg 上现役 SaaS 栈（BOD 台账记 PHP 7.4 自编译补丁、nginx 两相重启），而不是已重装的 TOS。如果 TOS 已是重装后的 AL4 镜像，则「宝塔已卸」是重装的自然结果，PHP/nginx 不应在 TOS 上。我在 TOS 上的原始读数（附录 X）显示 nginx 未运行、无 80/443 监听，与「重装后无 Web 栈」一致，但这是越线读数。

对预检的处理：我保守地把「未审净禁直接接产」写进预检门（P0），作用域取最严口径——重装改变了系统盘，但云账号凭据、控制台侧、历史 SSH 授权等面不会被重装清掉。该门是否可以放宽，由 CTO/BOD 以书面裁定。

## 二、部署布局（对齐 J8 合卷，有偏离的写明理由）

依据：coo-sde-deploy-location-plan-20261212.md 第一节、第二节。

| 面 | 路径（TOS，Linux） | 说明 |
|---|---|---|
| 代码仓 | /srv/fleet/TriMEM（已有检出，b8ac094） | 只开发用，部署不从这里取 |
| 部署位 | /srv/deploy/trimem/releases/<UTC>-<sha7>，加 current、previous 两条软链，加 .deploy/deploy.log | 只有部署脚本能写，release 建好后 a-w |
| 运行态数据 | /var/lib/tri/trimem/ | 放 SQLite 库。J8 要求数据与部署位分开 |
| 配置与凭据 | ~/.config/tri/trimem.env，0600 | 只记键名：PORT、JWT_SECRET、DB_PATH |

偏离与新增（均有理由）：

1. 模块键用 trimem（小写，J8 约定）。J8 当前的模块清单里没有 trimem，所以本件需要 COS/CTO 把 trimem 登记为 J8 模块，并确认部署脚本通用版（tri-deploy.sh）支持它。这是预检项，不是我替它们决定。
2. DB_PATH 必须显式设为 /var/lib/tri/trimem/trimem.db。理由：TriMEM 的 src/config.ts 缺省把库放在代码目录下的 data/trimem.db；而 git 里 **跟踪了一份 36 KB 的 data/trimem.db 快照**（git ls-files 可验）。若按 J8 用 git archive 导出 release，这份旧库会被带进 release，缺省路径一旦生效，换 release 即换库，回滚还会回到旧库。所以 DB_PATH 外置是硬要求，不是偏好。
3. TriMem 的构建用 npm ci（含 devDependencies 才能跑 tsc）；它没有 file: 邻仓依赖，所以 J8 的 --install-links 规则不适用。

## 三、预检清单（全部通过才开工；凭据只记键名）

| 编号 | 检查项 | 判据 | 状态 |
|---|---|---|---|
| P0 | 「未审净禁直接接产」门 | 有 CTO 或 BOD 的书面放行，明确本机（重装后）可承接 TriMem 生产；云账号凭据轮换状态有书面读数 | 候件：需 BOD 经 COS 给读数 |
| P1 | 机位断言（D-24） | 目标机 hostname 与预期一致（TOS 为 iZwz9erami2mbz90ajxz2vZ，来自台账与我的越线读数，见附录 X）；在 sg 误敲命令的风险用提示符与 hostname 双确认 | 动手时现查 |
| P2 | 通道 | sg 到 TOS、dev 到 TOS 都能 BatchMode 通；台账 §三四〇 记 12-12 19:3x 双腿验通 | 引台账，动手时现查 |
| P3 | J8 一次性前置 | /srv/deploy 与 /var/lib/tri 已建且属 fleet（J8 第 1.4 节，需 root 链） | 台账显示 TOS 已有 /srv/deploy/tricompany，/var/lib/tri 与 /srv/deploy/trimem 是否在，**候件** |
| P4 | trimem 已登记为 J8 模块 | 部署脚本能识别 trimem | 候件（COS/CTO） |
| P5 | node 版本 | 台账记 TOS 为 node 22.23.4；注意非交互 ssh 的 PATH 不一定含 node，判断时用 systemd unit 里的绝对解释器路径 | 动手时现查 |
| P6 | better-sqlite3 原生模块可装 | npm ci 能取到该 node ABI 的预编译包，或机上有 C/C++ 工具链与 python | **候件**：我没有核过 |
| P7 | 端口 | 选定 PORT 不与已占端口冲突。已知相关：8708 tcos；8711/8713 隧道落点；18711/18712/18713 隧道；8709 有 node 进程，用途我未核。TriMEM 缺省 3000 | 候件：8709 属谁需 BOD 读数 |
| P8 | 防火墙 | 新服务只绑 127.0.0.1；不放行公网端口。若要对外，需另立项并由 CEO/BOD 明令（D-17 同类） | 默认不对外 |
| P9 | 备份 | 凡覆盖的配置先 cp -a 成 .bak-<UTC>；已有库先拷贝；记录路径 | 动手时 |
| P10 | 令面 | tree-op 授权字段（COS 派工＋COO 联署）在；COO 派工单在；生产重启走重启窗纪律（台账 §三四一）。**本卷是纸面，不触发上述任何动作** | 已核 |
| P11 | knexfile 是否读 DB_PATH | 我没读 knexfile.ts。若它写死路径，迁移会建错库 | 候件（FSD 或我动手前读） |
| P12 | 健康检查路由 | 我没读 src/index.ts 的路由，不知道有无 /healthz；smoke 的探测路径依赖它 | 候件 |

## 四、分步可执行形（每步：做什么、自检、撤回）

约定：以下命令是**示范形**，值以占位表示；密钥值经文件或管道，不进命令行、不进日志。

### 步 1 · 建目录与配置（需要 root 的部分经 BOD root 链）

做：
    mkdir -p /srv/deploy/trimem/releases /var/lib/tri/trimem
    chown -R fleet:fleet /srv/deploy/trimem /var/lib/tri/trimem
    mkdir -p ~/.config/tri && install -m 600 /dev/null ~/.config/tri/trimem.env

自检：ls -ld 三个目录属主 fleet；trimem.env 权限 0600。
撤回：rmdir 空目录；rm 空的 env 文件。零数据，零影响。

### 步 2 · 写 env（只记键名：PORT、JWT_SECRET、DB_PATH）

做：向 ~/.config/tri/trimem.env 写三个键。PORT 取 P7 核过的值；DB_PATH=/var/lib/tri/trimem/trimem.db；JWT_SECRET 用 openssl rand 生成 32 字节以上随机串，直接管道写入文件，不 echo、不入命令行。
自检：grep -c 只数键数得 3；统计 JWT_SECRET 长度（只输出数字）；确认它不等于缺省的 dev-secret-change-me。
撤回：删文件。

### 步 3 · 部署（照 J8 九步，通用脚本 tri-deploy.sh trimem deploy <ref>）

要点（J8 第 2.2 节全文为准，此处只列与 TriMem 相关的差别）：

- 步 1 定版本：ref 解析为 bare 中的完整 sha。本卷建议的首次部署对象是 TriMEM 的 b8ac094（现检出的版本），**但它不含已知问题修复**：data/trimem.db 被跟踪，生产使用前建议先由 FSD 把它从仓中移除并发一个新 sha。这是候裁点，不是我的决定。
- 步 3 构建：在 release 目录内运行 npm ci，然后 npm run build，生成 dist/。注意 node 版本与 better-sqlite3 的 ABI 对应：不要把别的机或别的 node 版本的 node_modules 拷过来。
- 步 4～6：RELEASE.json、校验、封存按 J8。
- 步 7 切换：mv -T 原子切 current，previous 指旧版（首次部署无 previous，记为空）。

自检：release 目录存在、a-w；dist/index.js 在；RELEASE.json 的 sha 与 bare 一致。
撤回：删除未启用的 release 目录即可（current 未动）。

### 步 4 · 迁移库

做：
    cd /srv/deploy/trimem/current
    set -a; . ~/.config/tri/trimem.env; set +a
    npx knex migrate:latest --knexfile knexfile.ts   （或 package 脚本 migrate:latest；见 P11）

自检：库文件出现在 /var/lib/tri/trimem/，不出现在 release 目录里；users 与 wallet_bindings 两表存在（用 sqlite3 或 node 一行查表名，只列表名）。
撤回：migrate:rollback（package.json 已有此脚本）；或删除新建的库文件（首次，库内无业务数据）。若不是首次，先在步 2 前做 cp -a 备份。

### 步 5 · 起服务

做：写 systemd 单元 trimem.service——User=fleet、WorkingDirectory=/srv/deploy/trimem/current、EnvironmentFile=/home/fleet/.config/tri/trimem.env、ExecStart 用 node 的绝对路径加 dist/index.js、Restart=on-failure；systemctl enable --now。监听只绑回环（若代码里没有 host 参数，需 FSD 确认，P12 同源）。
自检：systemctl is-active；ss 看监听地址是 127.0.0.1:<PORT>，不是 0.0.0.0。
撤回：systemctl disable --now trimem；删单元文件；daemon-reload。

### 步 6 · smoke（只打回环）

做：打健康路由（见 P12，不明就先用注册、登录的两个接口各一次往返）；用缺省密钥 dev-secret-change-me 伪造一个 JWT 去访问受保护路由，**应被拒绝**，以证明密钥已覆写。
自检：以上全部符合预期才算过；任何一项不符，立即进「回滚」。
撤回：见第六节。

### 步 7 · 双面拓扑接线（装 dsh 形）

- TOS 侧：dsh 已有形态（台账 §三二九：/srv/fleet/dsh-sg/dsh22，v0.2.2-rc.2，探针过）。TriMem 是否需要与 dsh 接线，**我没有看到任何需求文件**，不写。
- sg 侧：保持 Claude Code，不装 dsh、不起 TriMem。sg 到 TOS 只经 ssh 隧道，不开新公网端口。
- 版本钉住纪律：若要重装 dsh，沿用 10-21 的做法钉具体 rc 版本，不取 latest。

### 步 8 · 记账

deploy.log 追加一行；值席 COS 登记；若这是 TriMem 首个生产实例，D 卷的清单表需随之更新。

## 五、演练形（charter §三 第 2 条的换机演练，可重复）

charter 要求「新地址 OS 空载起，dsh 配置改指，BOD executor 注册成功并真跑一发，且 TriRMC 主机零依赖」。落成四步：①在新机上空载起 tcos，路由表先指向占位地址；②把路由环境变量改指真 daemon；③经 tcos-dispatch.mjs 派一件到 m-* 或 r-* 看真语回执；④在 TriRMC 机上停 8710 的情况下重复③对 m-*，仍应成功。本卷只给形，没有演练过。

## 六、回滚锚（分层，逐层可撤）

| 层 | 触发 | 动作 | 验证 |
|---|---|---|---|
| 应用 | smoke 不过或指标异常 | tri-deploy.sh trimem rollback（把 current 指回 previous），重启服务 | smoke 回绿 |
| 数据 | 迁移后异常 | migrate:rollback；仍异常则用步 2 前的 cp -a 备份还原库 | users 行数前后对账 |
| 配置 | 改 env 后异常 | 用 trimem.env.bak-<UTC> 还原 | 服务起得来 |
| 服务单元 | 单元写错 | systemctl disable --now；删单元；daemon-reload | 系统无残留单元 |
| 首次部署整体 | 全部不要了 | 删 /srv/deploy/trimem、/var/lib/tri/trimem、~/.config/tri/trimem.env、单元文件 | 回到步 1 之前 |
| 基座 | sshd 或防火墙改动失联 | 阿里云控制台 VNC（owner 面） | ssh 通 |

本卷范围内没有任何不可逆动作。

## 七、候件汇总（需要 BOD/COS 补读数或裁定；我不推断补值）

1. P0：该机（重装后）是否放行接生产；云账号凭据轮换状态。
2. P3：/var/lib/tri 与 /srv/deploy/trimem 是否已建、属主是否 fleet。
3. P4：trimem 登记为 J8 模块与脚本支持（COS/CTO）。
4. P6：better-sqlite3 在 TOS（node 22）能否取到预编译包或有工具链。
5. P7：TOS 8709 端口的 node 进程归属（需要 BOD 读数）。
6. P11、P12：knexfile 与 index.ts 的读取（FSD 或我动手前读 /srv/fleet/TriMEM，sg 上可读，无需碰 TOS）。
7. data/trimem.db 被 git 跟踪的处置（FSD/CTO）。
8. 第一节里「PHP 7.4/nginx/宝塔已卸」到底描述哪一台（COO）。

## 附录 X · 我在红线令达之前取得的原始读数（供 COO/COS 决定采信或弃用）

来路：sg 上本地命令，加 ssh 别名 tos（fleet，BatchMode，只读命令），加 sg 对 q/gw 两域名的 GET。取读数时刻：2026-12-13T03:20:16Z～03:20:59Z（date 现查原值）。**这些读数早于我收到 COO 派工单红线，但仍然属于不应该做的动作，我如实披露。**

- TOS：hostname=iZwz9erami2mbz90ajxz2vZ；用户 fleet；Alibaba Cloud Linux 4.0.7.1，内核 6.6.102-8.0.4.alnx4；根分区 40G 用 8.1G；tcos、tcos-tunnel-sg、tcos-tunnel-dev 为 active；nginx 为 inactive；firewalld 服务仅 dhcpv6-client 与 ssh；监听：0.0.0.0:22、127.0.0.1 上的 8708、8709、8711、8713、18711、18712、18713；8708 healthz 返回 ok:true、routes_loaded:true、auth.caller 与 auth.daemon 均 true、node v22.23.4、build.git_commit=unknown；/srv/deploy/tricompany 的 current 指向 releases/20261212T224851Z-b72b833，previous 指向 releases/20261212T174658Z-d3b18d2；/srv/fleet 下有 21 个仓目录加 bin、bod、dsh-sg、tcos-env、vscodium；/srv/fleet/TriMEM 为 b8ac094，data 下有 trimem.db，无 trimem 进程。非交互 ssh 下 node 命令找不到。
- TriMEM 检出（sg 本地读，非 TOS）：src/config.ts 缺省 PORT=3000、JWT_SECRET=dev-secret-change-me、DB_PATH 为代码目录下的 data/trimem.db；data/trimem.db 被 git 跟踪（36864 字节，Sep 20）。
- sg 对公网域名的两次 GET：q.star-city.top 与 gw.star-city.top 均 HTTP 200，解析到 47.245.122.61，ssl_verify=0。

—— 小布（SDE·m-duty-sde）·落款时点：Sun Dec 13 11:23:12 AM CST 2026（写前 date 现查原值）
