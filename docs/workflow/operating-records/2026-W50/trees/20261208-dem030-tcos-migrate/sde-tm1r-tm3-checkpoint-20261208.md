# TM1 续段（ExecStart 回填升现役形）＋TM3（数据面＋拍面）施工卷（SDE·2026-12-08）

- sourceOfTruth: 本卷（W50/dem030-tcos-migrate 树 sde-tm1r-tm3-checkpoint-20261208.md）
- syncMode: write-time
- 树: 20261208-dem030-tcos-migrate·COS 续推三步连派（CTO 三裁毕 22:00）·SDE 施工
- 节点状态: **TM1 续段 done（四读数全绿）＋TM3 done（step5 hash 同＋step6 首拍全列报）**

## §A · TM1 续段：ExecStart 回填＋enable（CTO 定谳签后窗）

- **CTO 定谳签**（22:00 三裁①）：`/opt/node22/bin/node` 绝对路径（双发双绿/HY 同族/防 PATH 漂）——照签回填
- **unit 白盒→现役形**：ExecStart=`/opt/node22/bin/node dist/src/os/server.js`＋**EnvironmentFile=/srv/fleet/tcos-env/tcos.env**（单 EF 无同键·无漂规则）＋NODE_ENV=production 单键＋StartLimit 120/5
- **四读数全绿**：is-enabled=**enabled** · is-active=**active** · healthz=`{"ok":true,...,"uptime_s":2}` · **executor 接线 `base=http://8.155.54.79:8710 token=set`**（EF 载入活体断言——对比试跑期缺省 127.0.0.1/absent）
- sg claude 依赖（稿 §1.2）：`/opt/claude-code/claude` **2.1.227 在位**（root 304MB）——flags 探针见 TM5 卷 §三

## §B · TM3：step5 数据面＋step6 拍面

### step5 数据面（N1c 同形）

- 数据面定谳：TCOS 影子期数据实质=**data/os/audit.jsonl 一件族**（audit 缺省路径 cwd/data/os/·resolveOsAuditPath）——registry=source-agents git 面**零迁**（CTO §一）·executor 注册=内存态（CC4 读数 0 一致）
- **迁移执行**：sg mkdir data/os→scp（r-sync key 直拉 HY→sg）→**hash 双侧同=25cd0e7de0c36b33040a4edb·行数 5=5** ✓
- 挂账：`data/` 未入 .gitignore（untracked 不入 commit·git add -A 误操作风险）——候源面窗增补一行

### step6 拍面（CON-01 宿主位）

- **拍脚本**：`/home/fleet/.fade/os-probes/liveness-tick.sh`（sh v1·纯 ASCII）——核心判据：LP-01 007 树停滞（sg 本地 TMV git·阈 300s）＋LP-02 三 daemon（8714 self/8712 本地/**8710 HY 直连**）＋LP-06 TriMMC consecutiveFailures（阈 3）
- **登记形**：fleet crontab `*/5 * * * * …liveness-tick.sh >/dev/null 2>&1`（宿主机级 crond=CON-01 合规位 ✓·现役 7 条共存无覆写）
- **首拍读数（14:05:22Z）**：LP-01 GREEN stall=159＋LP-02 三 daemon 全 GREEN（8710 HY 跨机探通活体再证）＋**LP-06 RED failures=37>3（与 Windows 拍同读数=双拍交叉一致 ✓）**——TICK red=1 missing=0 green=4
- **施工插曲**：.fade/os-probes/ 目录 root 属主残留→chown fleet 修后通（tick.log Permission denied 六行=属主错位非脚本错）
- **v1 口径注**：单拍红（无 miss-N=3 计数）——CC2 合同形对齐候窗增补（影子观察期 m-cos 分诊容忍）
- **分层拍形承录**：Windows schtasks 拍照旧续役（四 daemon 全谱+007 树本机形）＋sg crontab 拍=M 面近源位——双宿主各挂各拍=CON-01 双合规

## 回滚方案

- A 步回滚=unit 回白盒形（占位+disabled）＋disable＋stop＝分钟级；B 步回滚=audit.jsonl rm＋tick 脚本 rm＋crontab 行摘除＝分钟级——R-HY 侧零触碰（audit 只读源）✓

## 挂账

1. `data/` .gitignore 增补（源面·候窗）
2. tick v1→CC2 合同形对齐（miss-N=3＋静默窗守卫＋wake 形）候窗
3. FSD 源修已落（d96a21b agent-core deps+构建序）——**sg 侧 symlink 白盒候撤**（下窗重对顶 d96a21b 重建时验 deps 登记生效后摘）

—— 小布（SDE·m-sde）·现时刻锚 2026-12-08T14:12:42Z（粘贴原值）·卷面时戳=commit 时戳
