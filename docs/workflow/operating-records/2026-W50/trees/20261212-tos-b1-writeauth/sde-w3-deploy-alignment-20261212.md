# W3 部署对表卷·J8 规划案×B1 施工产物衔接（SDE·2026-12-12）

- sourceOfTruth: 本卷（W50/dem007 树 20261212-tos-b1-writeauth/sde-w3-deploy-alignment-20261212.md）
- syncMode: write-time
- 树: 20261212-tos-b1-writeauth（W3·SDE 面对表卷·并行读先行·**只出对表卷不执行部署**）
- 节点状态: **对表卷交付**（四节齐·改动面清单值面候 W1 commit 锚补全·部署执行段前置项实锚一条新发现）

## §一 · J8 规划案×B1 施工映射表

| J8 节 | 对 B1 施工面 | 映射读数 |
|---|---|---|
| §一 四根分离 | B1 代码面=本地 TC 仓 src/os/（基线 8171a71 对齐毕·工作区净） | 代码仓=本机 D:\Code\ai\TriCompany（开发/提交）·部署位=TOS 侧 /srv/deploy/tricompany（候置备·§三 P0）·零嵌套 ✓ |
| §一.2 release 形 | B1 部署产物形 | 一次部署=一个 release 目录（UTC-sha7 命名+RELEASE.json+a-w 封存）·current/previous 原子切换 |
| §一.3 运行面指向 | TCOS 8708 unit 终态 | WorkingDirectory→/srv/deploy/tricompany/current·env→~/.config/tri/ 形·ExecStart 绝对解释器——**TOS 侧 TCOS unit 现役形=候勘件**（§三 通道前置） |
| §二 九步部署 | B1 部署执行形 | tri-deploy.sh tricompany deploy 全九步·构建=**sibling 三仓 checkout 形直接复用 DP1 CI 先例**（TriCode→TriModel→agent-core→目标模块·J8 §三 M-2 步 1 明文引 DP1 先例 ✓） |
| §二.3 回滚 | B1 回滚锚 | current→previous O(1)+本地仓 git revert（W1 层）双层 |
| §三 M-1 | hook 三闸面 | B1 零触（hook 面=P1 独立先行·本树不动）✓ |
| §三 M-2 | 依赖链面 | **B1 部署构建直接吃 M-2 形**（--install-links+暂存区兄弟布局+依赖 sha 入 RELEASE.json）——DP1 CI 先例=现成可复用形 |
| §三.2 G0 | B1 零触 | G0 管 /srv/fleet/TriCompany detached 过渡态——B1 施工面=本地仓·G0 面=sg 侧·零交集 ✓ |

## §二 · 改动面清单（值面补全版·W1 锚 0f7dbff/e0e703d 勘定 2026-12-12）

**W1 锚双笔形态如实注**：TC 仓同主题双 commit——`0f7dbff`（先笔）+`e0e703d`（终笔·merge 线 aaef4d2 内·后接 STE f0e45e0 门禁件）——主锚=**e0e703d 候 FSD/COS 签认定谳**（保守形：改动面以文件面为准·两笔同文件族）

| # | 改动面 | 文件（行变） | J8 映射 | W1 锚 |
|---|---|---|---|---|
| 1 | 鉴权中间件四路（dispatch/register·heartbeat/submit·close） | server.ts（+113 主面）·trilc-executor.ts（21±）·task-supervisor.ts（7±）·native-first-router.ts（22±） | 部署面=tricompany release 内 dist/src/os/ | e0e703d（终笔候签）·0f7dbff（先笔并存） |
| 2 | P1-1 COS_HANDLE 单源 | **cos-handles.ts（新文件 +15）** | 同上 | 同 |
| 3 | P1-2 显式报错禁回落 | server.ts+native-first-router.ts | 同上 | 同 |
| 4 | P1-3 TCOS_RESULT msg_id 校验 | server.ts | 同上 | 同 |
| 5 | test/os 快照基线 | test/os/b1-writeauth.test.mjs（新 +240） | 非部署面（W2 门禁读数面·b0aad8000 卷 PASS） | W2 面 |

- 合计：src/os 五文件（383+/35-）+test 一文件（+240）——**dist 产物哈希=部署时 build 后产**（RELEASE.json 面·§三 步 4——非本清单值面）
- **清单定稿=部署顺序表定稿前置 ✓**（§三 表触发链「候 W1 锚」销项——余项=P0-pre 通道窗单挂）

## §三 · 部署顺序预表（TOS 面·J8 九步对表）

**前置零通道实锚（新发现）**：TOS（39.108.232.105）程序化通道=**三侧全零**（本机 root/fleet 双拒+sg fleet→TOS 拒+sg fleet ~/.ssh 无 TOS key）——12-10 初始化=人工通道面（key 未落程序化持有位）——**部署执行段首前置=通道置备**（BOD/CEO 人工通道产 key→落 sg 或本机→ssh config 登记→活体勘毕——候人工窗·非我面可自助）

| 步 | 动作 | J8 对应 | 状态 |
|---|---|---|---|
| P0-pre | **TOS 程序化通道置备**（key 产发+登记+活体勘） | §一.4 root 链前置 | **候人工窗（零通道实锚）** |
| P0-1 | TOS 侧 `/srv/deploy`+`/var/lib/tri` 骨架置备（root 链 chown fleet） | §一.4 | 候 P0-pre |
| P0-2 | TOS 侧 bare 仓形勘（/srv/git/TriCompany.git 在否——tri-deploy 材料源） | §二.1 | 候 P0-pre 勘 |
| P0-3 | TCOS 8708 现役形勘（unit/WD/env/进程 pid） | §一.3 终态对照基线 | 候 P0-pre 勘 |
| 1 | 定版本：W1 commit sha（bare 解析全 sha·禁浮动 ref） | §二 步 1 | 候 W1 锚 |
| 2 | 导出：git archive → releases/<UTC>-<sha7>/ | §二 步 2 | — |
| 3 | 构建：sibling 三仓暂存区布局+`npm ci --install-links`+tsc（DP1 先例复用） | §二 步 3+M-2 | — |
| 4 | 写 RELEASE.json（sha+依赖仓 sha+关键文件哈希） | §二 步 4 | — |
| 5 | 校验（哈希逐件比对+入口语法） | §二 步 5 | — |
| 6 | 封存 chmod -R a-w | §二 步 6 | — |
| 7 | 切换：previous←current；current 原子切 | §二 步 7 | — |
| 8 | 生效：TCOS restart（drop-in WD 指 current·**照各域 restart discipline**——TOS 侧 unit 形勘后定）+healthz 三读数（含构建身份 sha） | §二 步 8 | — |
| 9 | 记录：deploy.log JSONL+COS 通知 | §二 步 9 | — |

**真链路完工判据衔接**（树 op）：部署生效后主测路径 BOD→TOS→TriRMC/TriRLC 真链路打通（W2 门禁绿+部署生效后执行——B1 验收锚面）。

## §四 · 回滚锚（三层形）

1. **release 层**：current→previous O(1)（J8 §二.3——不访问网络不重建）+保留最近 5 release+禁手工 rm
2. **unit 层**：drop-in 删除+daemon-reload+restart 回旧 WD 形（M-3 回退先例形）
3. **代码层**：W1 git revert（本地仓零生产触面——树 op rollback 正形）

## §五 · 施工纪律守护核（sg 运行位零直改断言清单）

| # | 断言 | 守护形 |
|---|---|---|
| 1 | **sg /srv/fleet/TriCompany 零写入**：B1 施工面=本地 TC 仓（本机）·部署面=TOS 侧 /srv/deploy——sg 侧零写清单（sg /srv/fleet/TriCompany=detached 过渡部署位·G0 管辖·B1 零触） | 施工面清单核（§二 表全行=本地仓+TOS 侧·零 sg 路径）✓ |
| 2 | sg 值席不施工（J8 §二 权限条） | B1 施工=本机 TriMLC 域（FSD 主刀）+部署=TOS 面经 BOD 派——sg 值席零派工 ✓ |
| 3 | 代码仓↔部署位分离（J8 §〇 根本问题） | B1 部署产物=release 形（git archive 零 .git·--install-links 拷贝形）——**零沿 symlink 回邻仓**（TriRMC file: 教训正形）✓ |
| 4 | 零 docker/.env 值面进 release | RELEASE.json+env 形=~/.config/tri/ 0600（D-46）——部署步骤零值面清单 ✓ |
| 5 | 自动同步脚本零触部署位 | /srv/deploy 结构上不在 /srv/fleet 下·worktree-guarded-ff 硬编码清单天然不覆盖（J8 G0 §三.2.2）✓ |
| 6 | 部署执行段触发面 | 照 BOD §三三五候态解除=J8 已批照案执行·**出入回写树卷走 COS 代裁微修**（不候 BOD）——本卷预表出入点=通道置备候人工窗（§三 P0-pre） |

## §七 · 对表结论

- **对表成立**：J8 规划案与 B1 施工产物（候锚）衔接面全映射·九步部署序可直接吃 M-2 形（DP1 CI 先例复用）
- **一条新发现前置**：TOS 程序化通道零实锚（§三 P0-pre）——部署执行段开工前置项·候人工窗置备
- **部署执行段**=候 W1 毕+W2 门禁绿+P0 通道置备毕·照 J8 九步执行（§三三五候态已解除·无需另候令）

## §八 · 附录·TOS 通道置备登记侧材料（BOD §三三六转令·CEO 人工窗直取形·2026-12-12）

### 登记侧结论（SDE 裁量）

**双备形**（CEO 窗一次登记两侧零返工）：

- **主通道=sg→TOS**（M 面运维统一入口——sg 7×24 duty 值班面先例+TriMMC phase-2 迁移评估/施工窗同通道复用+TOS 面经 BOD 派 sg 面执行先例形）
- **备通道=本机→TOS**（B1 部署执行直达——dev 面 TriMLC 域施工位·零 sg 中转）

### 公钥材料（两把·已产/现役）

**主·sg fleet tos-deploy-ed25519**（12-12 新产·专用 key 面语义照 r-sync 先例）：

- 路径：`/home/fleet/.ssh/tos-deploy-ed25519.pub`（私钥同目录同名无 .pub·0600）
- 公钥全文：`ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIBvfYFd12AIlCv3+tE4+GrRQvYOMNlKV7/kIdRDMJuys sg-fleet-tos-deploy-20261212`
- 指纹：`SHA256:qSxC60vgaTrbaouz0Pqia158z/pUXE+v0RCx1t6JwZY sg-fleet-tos-deploy-20261212 (ED25519)`

**备·本机 jedih id_ed25519**（现役在档零新产）：

- 路径：`C:\Users\jedih\.ssh\id_ed25519.pub`
- 公钥全文：`ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAILCZzAxhZOqxtCismihw3p9OyUc04LPJEvSTGVva6GWI`
- 指纹：`SHA256:rruZQZ/gv/zCMnFeun5tks65KRUijA2JK2RDvYwfK7U (ED25519)`

### CEO 人工窗命令形（两案直取）

**案 1·ssh-copy-id 形**（CEO 持 TOS fleet 密码·交互一次）：

```
# 主（登录 sg 后执行）：
sudo -u fleet ssh-copy-id -i /home/fleet/.ssh/tos-deploy-ed25519.pub fleet@39.108.232.105
# 备（本机 PowerShell 执行）：
ssh-copy-id -i $env:USERPROFILE\.ssh\id_ed25519.pub fleet@39.108.232.105
```

**案 2·manual append 形**（荐·TOS console/已有通道零密码交互·一次两把全登记）：

```
# TOS 侧以 root 或 fleet 执行：
install -d -m 700 -o fleet -g fleet /home/fleet/.ssh
printf '%s\n' 'ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIBvfYFd12AIlCv3+tE4+GrRQvYOMNlKV7/kIdRDMJuys sg-fleet-tos-deploy-20261212' 'ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAILCZzAxhZOqxtCismihw3p9OyUc04LPJEvSTGVva6GWI' >> /home/fleet/.ssh/authorized_keys
chmod 600 /home/fleet/.ssh/authorized_keys
```

### 登记后验证（席面接手·非 CEO 面）

1. sg→TOS：`sudo -u fleet ssh -o BatchMode=yes fleet@39.108.232.105 hostname`（应答 TOS hostname=通）
2. 本机→TOS：`ssh -o BatchMode=yes fleet@39.108.232.105 hostname`（同）
3. ssh config 登记（席面续）：本机+sg 两侧 `Host tos`（HostName 39.108.232.105·User fleet·IdentityFile 各自 key）
4. 验证毕=部署顺序预表 §三 P0-pre 销项→P0-1/P0-2/P0-3 三勘续（§三 表）

——附录落款：SDE（m-sde）·材料现查 2026-12-12 17:56:40 +0800（key 产发+指纹现取原值）

—— 小布（SDE·m-sde·W3）·现时刻锚 2026-12-12T09:51:52Z（粘贴原值）·卷面时戳=commit 时戳
