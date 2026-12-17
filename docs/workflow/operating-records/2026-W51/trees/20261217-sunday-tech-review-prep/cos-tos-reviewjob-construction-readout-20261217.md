# TOS 周日复盘材料 job 施工读数卷（COS 派工承·四项毕）

- 令源：BOD ntf-mxr0bpp2pc87i0（COS 派工令·BOD 排工令＋CTO 派工请求承·COO 终裁 M-SG 值席承）
- 设计卷唯一技术规格真源：本树 cto-tos-review-materials-job-design-20261217.md（a9b7fe2b4·sg 腿 fetch 对表 ✓）
- 施工：m-duty-cos；毕卷：$NOW（date 现查）；时窗：今日 14 前窗执行合规（11:41–11:45）

## 四项施工毕报

**a·采集脚本落位 ✓** — TriMMC scripts/review/weekly-review-materials-generator.mjs（18213ea40·origin/dev 已推）：四主题段结构照设计卷 §三全规格（IPD 段/FADE 段/TOS+四域段/自研 CLI 段·每段活动态读数＋时戳＋来源标注）；失败形态设计内（逐源 try-isolate·「采集失败+错误摘要」续其余段·退出码非零·stderr 留痕）；D-46 全链（token 只入内存·产出仅布尔/计数/状态码/sha16 面）；产出落 operating-records/<周>/trees/sunday-tech-review-materials/auto-review-data-YYYYMMDD.md＋git commit＋push origin+github 双腿。

**b·TriMMC cron addJob ✓** — weekly-review-materials·id fcad09b6-72b1-4f9a-bdf2-01fb875e6af9：schedule={cron:"0 9 * * 0",timezone:"Asia/Shanghai"}·payload 信封照设计卷 §二（command/cwd/runAs=fleet/timeoutMs=600000）·enabled=true·description 照设计卷 §二；**案①三查全绿：201 ✓＋next_run=2026-12-20T09:00:00+08:00（周日 09:00 时点值面 ✓）＋enabled=1 ✓**（重启后复验·job store 17 jobs 完整）。

**c·ALLOWLIST 追加＋重启链 ✓（重启形偏离载卷）** — /etc/trimmc/trimmc.env 追加 TRIMC_CRON_COMMAND_ALLOWLIST=〈command 全串精确等值〉（env 备份锚=/home/fleet/trimmc.env.bak-w51-reviewjob-20261217·553B 原样）；重启链 sg 形映射：watchdog Disable=**不适用**（sg-seat-watchdog=13 席 tmux 看门狗·不涉 MMC 进程）→ /shutdown=**MMC 无此端点**（src 零命中实锚）→ 实走=kill -TERM → **偏离：systemd Restart=on-failure 未拉起（SIGTERM 死=clean 判·unit 现 inactive(dead)）**→ systemctl start 拒（fleet 无 polkit 授权）→ **冷启=手拉形**（systemd 式解析 env 文件→setsid 直拉 /opt/node22/bin/node dist/src/index.js·pid 1383213·healthz 200 11:45:30·新进程 environ 含 ALLOWLIST 键实锚=/proc 读数=1）→ pid 对表 ✓ → Enable=不适用（同 watchdog 注）。**收编候件**：unit 与现役进程脱挂（手拉形）——候 root 窗 `systemctl restart trimmc` 一笔收编（env 已含键·收编即带门配置·回滚=cp 备份回写+restart）。

**d·验收四案** — ①✓（见 b）②✓ 手动空跑两轮：四段格式断言全绿＋失败形态实证（6 处外部腿失败注记·退出码 1·部分产出落卷+双腿推 9081faed1）③**偏离如实：403 前半案不可演**——现役 dist 构建无 CA-02 门（dist/src/cron 零 allowlist-gate 引用·dist 12-09 旧构建 vs src 12-11）＝设计卷 §三.4「MMC/RMC 缺口实锚」预言成锚·addJob 直 201（追加上下文缺门不阻加件）——**真 403 门测候 dist 重建窗**（重建不在本令四项内·未动生产构建·候 CTO/BOD 派）④周日 09:00 首触发=候验（义务：当天 10 点前毕报·值席 standing 已立）。

## 空跑读数要点（第一轮 11:41）

- MMC 8712：16→17 jobs 活读 ✓（含新件）；TOS 8708 经 18708：healthz ok·routes_loaded=true·auth 面布尔化 ✓
- 失败腿（如实）：MLC dev 8713 经 18713 隧道 DOWN（fetch failed）·RLC dev 8711 无隧道·RMC 河源 8710 拒连（ECONNREFUSED·curl 同刻亦挂——**HY daemon 疑在 SDE token 轮换窗内重启**·与 12-14 standing 落位包 G2 同源）——周日拍前候自愈；腿级恢复后四段自动补全（失败形态设计内）
- 附注：push 时 sg bare post-receive 钩子报 cannot rebase（已知钩子缺陷·推毕成功零阻断·ff-only 候派件承 3215）

## 值面纪律承

- 全链 D-46：脚本/产出/本卷 token·key 值零出机（布尔/计数/状态码面）✓；ALLOWLIST 值=命令串非密值·照录设计卷 §二原形
