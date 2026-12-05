# TriCompany-OS 常驻生产形态设计（CTO 牵头·呈 CEO 定）

## 元信息头

> 版本: `v1.0.0`（常驻形态设计·呈 CEO）
> version_approved_by: `pending（候 CEO 定）`
> cao_reviewed_by: 待核
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/version-governance-20261201/cto-tcos-persist-design-20261205.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-05T16:27:40+0800`（现查原值）

- 令源：CEO 六件序 ③（CTO 牵头设计·呈 CEO 定）。
- 现状：OS=`TriCompany-OS`（TCOS）·8714 端口·**影子形**（试验窗手工起停·现停）。

## §一 unit 形（推荐：独立 systemd unit）

```
# /etc/systemd/system/tcos.service
[Unit]
Description=TriCompany-OS (TCOS) — cyber-company runtime layer
After=network.target trirmc.service
Wants=trirmc.service

[Service]
Type=simple
User=fleet
WorkingDirectory=<REPO_PATH>
ExecStart=/usr/bin/node dist/src/os/server.js
Restart=on-failure
RestartSec=3
StandardOutput=journal
StandardError=journal
Environment=TCOS_PORT=8714
Environment=TCOS_TASK_JOURNAL=on
NoNewPrivileges=true
PrivateTmp=true

[Install]
WantedBy=multi-user.target
```

- **`<REPO_PATH>` 两档**：A 档迁移（六件序②）**前**=`/srv/fleet/TriRMC`；**后**=`/srv/fleet/TriCompany`——**设计按两档书写**·迁移窗时改 ExecStart 一处（回滚=改回）。
- **端口 8714**（与 daemon 8710/其它 8711-8713 隔离·矩阵已在册）。
- **用户=fleet**（非 root·最小权）；**NoNewPrivileges/PrivateTmp**=基线安全面。
- **开关**：Environment 为**基线默认**（task_journal=on）·`systemctl edit` drop-in 可覆（现制同形）。

## §二 影子→常驻切换门（三验+一步+回滚）

1. **起后三验**：①healthz 双字段（`service:tri-company-os`+legacy）②register executor 探针 200 ③审计链（audit journal 两事件落盘）。
2. **切门**：`systemctl enable --now tcos`（常驻开启）——**前置**=影子手工起法已停（port FREE 断言·防双起）。
3. **回滚**（单命令级）：`systemctl disable --now tcos`→手工影子起法恢复（=现态）——**unit 保留**（不删）。
4. **8710 零扰**：unit 独立·`After/Wants trirmc` 仅顺序依赖（不触 daemon 内部）——**daemon restart 与 tcos 互不影响**。

## §三 日志/守护/监控面

- **日志**：journald（`journalctl -u tcos`）——不自建日志文件（省 IO/轮转面）。
- **守护**：`Restart=on-failure`（崩溃自起）+`systemctl status` 面；**不做**watchdog 级（OS=编排侧·无状态关键路径·fail 可重建）。
- **监控**：8714 healthz 纳入 L1 探针（候 SDE 面·与 daemon 矩阵同表）。

## §四 双态并存（影子期）

- 常驻 unit 与手工影子起法**互斥**（同端口）——切门前置断言（port FREE）覆盖。
- 影子态保留=回滚面（回滚即回影子）。

## §五 候 CEO 定点

1. unit 名（`tcos.service` vs 其它）。
2. 常驻即启（enable）时机=候 CEO（可候 A 档迁移后统一起）。
3. 8714 入 L1 探针=候 SDE 矩阵表更新。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
