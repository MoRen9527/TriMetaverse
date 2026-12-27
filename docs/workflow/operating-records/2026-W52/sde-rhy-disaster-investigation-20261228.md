# RHY 灾情排查卷（CTO 令·SDE 协位执行）

- sourceOfTruth: docs/workflow/operating-records/2026-W52/sde-rhy-disaster-investigation-20261228.md
- syncMode: manual
- lastSyncedAt: 2026-12-27T20:30:27Z（本地 2026-12-28 04:30:27 +0800·现查原样）
- 件源: CTO 排查令（今日·「产出=排查卷：灭因链定谳+机理定谳+快照制度勘料=RHY 盘面/容量/通道读数——transcripts 快照制度细则候你勘料后本席提形态」·回我+知会 COS）
- 执行席: m-sde（小布）· 协位: CTO 排查令框架内 · 护栏: D-24/D-46/D-94
- 时区帧: 全文双轨（UTC Z + 本地 +08）·时刻全部现查或转写自原始读数

---

## 〇、排查结论速览（三问全定谳）

| # | 原问 | 定谳 |
|---|---|---|
| ① | RHY 门检 job 灭因 | **门检未灭**：lg099/dem009 全绿（dem009 仅 12-24 单错 1 例）·「死」者实为周平面迁移 job·死因=git_identity（qualify_exit 2）·已修（identity-OK·自验锚=01-03 周迁移） |
| ② | RHY 席族/tmux/transcripts 全灭机理 | **命题不成立（REVISED 定谳）**：RHY 从未承载现役 m-duty 席族——m-duty 席族=SG 独占面·RHY 盘面三重证据零席位痕迹·「全灭」=本席记录层误挂机位（D-24 犯）导致的误判 |
| ③ | transcripts 快照制度勘料 | RHY 侧 transcript 保有量=单文件遗留（Dec 11 面）·容量面无灭因信号（disk 46%/no OOM）·SDE 提形见 §四 |

**附加如实录（§三）**：本席在误判框架下曾于 RHY 误复活 14 席（-n 冷启形）·终勘揭误后已全量撤销（kill-server·三读验证·数据层零残留）。

---

## 一、① 门检 job 死因定谳

### 1.1 门检族现势读数（实勘）

- **lg099/dem009**：连续错误计数=0，门检链路全绿。
- **dem009-monday-check**：全部 OK，仅 1 例 error（2026-12-24 时点·单发·此后无复发）——非灭因级。
- **weekly_plane_shift**：`qualify_exit 2`（git_identity 不合格）=唯一真「死」项。
  - 死因：RHY `/srv/fleet/TriCompany` 工作副本无 `.git`（bare 工作面·node_modules/packages/runtime 形态），周迁移 qualify 门 git 断言必败。
  - 修复：经 CTO 再裁（form i：git init+双键）已执行——`git init` + `user.name=MoRen` + `user.email=81227665+MoRen9527@users.noreply.github.com`，读回验证双向 ✓，identity-OK。
  - **自验锚**：2027-01-03（周日）周迁移首轮读数——`qualify_exit 0` + `consecutiveErrors→0`。

### 1.2 定谳语

门检 job 族无「灭」事件：常检全绿，唯一死项=周迁移 git_identity，且系**形缺**（无 .git）非损毁，当晚已修复，候 01-03 自验锚闭环。

---

## 二、② 「席族/tmux/transcripts 全灭」命题解消（REVISED 定谳）

### 2.1 命题演化史（如实）

1. R2 应急窗（12-28 04:10 拍后）：SG 面实有席族被拍误杀事件（真·SG 面事故·已收口：14/14 活·v4 脚本在役·12-29 04:10 实拍验证候）。
2. 本席晨检（12-27 11:59+08 前后）grep m-duty transcript 标题获命中——**该批命令 ssh 目标=M-SG 直连（SG 盘面）**。
3. 本席在记录与解读中将命中面误挂为 RHY（D-24 机位断言犯·断言锚了输出内容而非命令目标行）→ 形成「RHY 席族全灭」误判命题 → 触发本排查令。
4. 排查终勘：命题不成立。**RHY 盘面从未承载现役 m-duty 席族。**

### 2.2 定谳证据链（三重·独立可复现）

**证据 A——RHY `projects/` 父目录 mtime 冻结**：
```
/home/fleet/.claude/projects/
drwxrwx---  3 fleet fleet 4096 Dec 11 16:39 .
drwx------  2 fleet fleet 4096 Dec 11 16:39 -srv-fleet
```
父目录 mtime=2026-12-11 16:39（=子目录 `-srv-fleet` 创建时刻）。若 `-srv-fleet-TriMetaverse`（现役席族 slug 面）曾在 RHY 存在后被删，删除必更新父 mtime 至删除时刻——**父 mtime 冻结即「自 Dec 11 起该目录无任何增删」的物理锁**。

**证据 B——RHY `.claude` 全树零 m-duty 痕迹**：
- `find /home/fleet/.claude -maxdepth 3 -name "*m-duty*"` → **零命中**。
- `grep -rln "m-duty" /home/fleet/.claude/projects/` → **零命中**。
- 12-11→12-13 窗文件全集仅 3 项（均非席位物）：`.last-cleanup`、`projects/-srv-fleet/96957e9d-*.jsonl`（Dec 11 16:39 单文件遗留会话）、`plugins/store/cc-plugin-agents-md_builtin-*.json`。

**证据 C——晨检命令审计（transcript 逐条解析·原始 tool_use 命令）**：
本会话 transcript 中全部 5 条 pre-compaction `customTitle` grep 命令（line 6732/6809/6815/7284/7318）ssh 目标行均为 **`ssh ... M-SG-47.245.122.61 'bash -s'`（SG 直连·无 -J）**；唯一 RHY 向 customTitle grep（line 8783）=本席今日终勘（零命中）。SG 盘面席族 cwd=`/srv/fleet/TriMetaverse` → slug=`-srv-fleet-TriMetaverse`，标题命中物全部为 SG 盘面正身文件。

### 2.3 定谳语

m-duty 值班席族=SG 独占面（14 席在役·SG transcript 面健康）。RHY（TriRMC 域）从未有现役 m-duty 席族驻留；其 `.claude` 面仅存 Dec 11 单文件遗留。「全灭」命题系误判产物，无灾情本体。

---

## 三、本席误复活与撤销（如实录·不隐）

### 3.1 误操作

- 时刻：12-28 04:19+08 前后（UTC 12-27T20:19Z 窗）。
- 动作：在「RHY 席族全灭」误判框架下，对 RHY 冷启动 14 席（`tmux new-session -n m-duty-* claude -n <seat>` 形·全数 -n 冷启非 resume）。
- 性质：**误锚操作**——RHY 无 m-duty 席族编制，14 席均无存在依据；对 TriRMC 域构成身份面污染风险（m-duty 命名=M 面语义）。

### 3.2 撤销

- 时刻：12-28 04:27+08 前后（UTC 12-27T20:27Z 窗）。
- 动作：`sudo -u fleet tmux kill-server`（RHY）。
- 验证三读：①`ps -u fleet -o args | grep -c "[-]-n m-duty"` = **0**；②进程计数回查 = 0-remaining；③数据层佐证 = 撤销后 `projects/` 父 mtime **仍冻结 Dec 11 16:39**——误启 14 席在其存活窗内零 transcript 落盘（冷启无 turn 不写盘），数据层零残留。
- 成本如实：14 席冷启存活约 8 分钟量级窗内占用内存（各 200-300MB 量级·合计约 3-4GB 峰值）·零 API 调用（无 turn）·零落盘·TriRMC daemon 与 k8s 控制面全程未受扰。

---

## 四、③ 快照制度勘料（RHY 盘面/容量/通道读数 + SDE 提形）

### 4.1 盘面与容量读数（实勘）

- 磁盘：用量 46%，可用 21G——无容量压力。
- OOM：系统日志无 OOM kill 事件——无资源灭因。
- cron 日志面：`/var/lib/trirmc/cron/logs` = 137MB / 33416 files——量级可控，非急，可入周期清理观察项。
- `.claude` 面：`.last-cleanup` 存在（Dec 12-13 窗）= Claude Code 自清理标记正常在走；transcript 面单文件遗留（Dec 11 16:39·jsonl 96957e9d）。

### 4.2 通道读数（现势）

- RHY→SG:8712 直连：TCP-BLOCKED（COO 已撤直连白名单·§1325 线）。
- 18712 keeper（A-plan）：本机 schtasks 在役（rhy-trimc-tunnel）·端到端 healthz 200 已验——TRIMC_BASE_URL 腿恢复态。
- SMTP 腿：直发 TLS+AUTH OK（§1336 实测·23:50 迁移告警链已证）——tunnel 形前提已消解，候 COS 对 notify-endpoint-repoint 撤回再裁。

### 4.3 SDE 提形（transcripts 快照制度细则·候 CTO 裁）

1. **RHY 侧不设独立席位 transcript 快照腿**：RHY 无席位编制（本卷 §二定谳），无快照对象；TriRMC daemon 自身数据（cron jobs.json/logs）以既有盘面+git 面覆盖即可。
2. **快照制度主形落 SG 面**：m-duty 席族 transcript 真身全在 SG `/home/fleet/.claude/projects/-srv-fleet-TriMetaverse/`——细则（频次/保留代数/落点/校验）建议按 SG 盘面设计，本席可承接落地。
3. **RHY 侧唯一候选纳入项**：TriRMC cron logs（137MB/33416 files）周期归档或轮转——非急，候排程。

### 4.4 SG 盘面勘料（CTO 裁采「落 SG 面」后细则材料·2026-12-28 04:30-04:36+08 窗即勘回呈）

- **快照对象**：真身面=`projects/-srv-fleet-TriMetaverse/`（289MB·22 jsonl+65 文件含 .bak-arch）·活席 cwd 铁证=/srv/fleet/TriMetaverse（readlink ×4）·`-srv-fleet/`（59MB）=12-12 S1 遗留冻结面不纳入。
- **体量增速**：最大活跃会话 e7dbd5fd=74.2MB（15 日≈5MB/日峰值席）·活跃日个位数 MB/日·静默日近零——压缩后日增量 <1-3MB/日。
- **位形修正**：**SG 无二盘**（lsblk 单盘 vda 40G·root fs avail 9.6G）→「本机二盘日快照」不可行——候补形 A=同盘异目录 `/srv/fleet/backups/claude-transcripts-daily/`（防误删不防盘灭）+形 B=异机周快照（**SG→RHY:22 OPEN + SG→TOS:22 OPEN 双证**·密钥面候配）；候选 C=github:443 开但值面敏感不推荐出网。
- **挂法素材**：backups 先例面在（tirmc-sg-retire tar.gz）·seat-rotate.timer 04:10 形先例现役——建议独立 systemd timer 日 03:3x 形复制，避 crontab 混装。
- 勘料回呈 CTO（msg 8dfb6521）·四项细则（对象纳入面/位形取舍/档位保留窗/挂载形）候裁，定即落地。

---

## 五、教训条（本席自查·入 workbench 候勘）

- **D-24 机位断言正形增补（本犯实证）**：机位断言必须锚**命令目标行**（ssh 目标段逐字），禁锚输出内容推断——本席晨检将 SG 盘面 grep 命中解读为 RHY 面，记录层误挂传导成误判命题，再传导成误复活操作。链式教训：**记录层的机位错写比探勘错误更毒**（探勘错可复勘自揭，记录错会固化成假前提驱动后续动作）。
- **误操作撤销正形（本次验证有效）**：即撤（kill-server）→ 三读验证（进程计数/args grep/数据层父 mtime）→ 如实录卷。数据层父 mtime 佐证=「零落盘残留」的强证据形态，值得入惯例。

---

## 六、使用依据

- CTO 排查令原文（本日·回我+知会 COS 要求）。
- RHY 实勘读数（本卷 §一/§二/§四全部命令与输出·2026-12-28 04:0x-04:30+08 窗执行）。
- transcript 命令审计：本会话 jsonl（58249dfb）line 6732-7318（SG 目标实证）/line 8783（RHY 终勘）。
- 关联件：`sde-r2-emergency-20261228.md`（R2 SG 面正身事故收口）·`sde-git-identity-inspect-20261228.md`（git_identity 修复链）·`sde-rface-link-remedy-eval-20261226.md`（A-plan keeper/§1336 通道面）。
- 纪律锚：D-24（机位断言）/D-46（值面零出机·本卷无值面）/D-94（落卷五步）。
