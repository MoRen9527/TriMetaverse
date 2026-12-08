# TM6 收口配合读数包·TCOS 迁移树收口（SDE·2026-12-09）

- sourceOfTruth: 本卷（W50/dem030-tcos-migrate 树 sde-tm6-closeout-readout-20261209.md）
- syncMode: write-time
- 树: 20261208-dem030-tcos-migrate（COS 收口面·TM6 收口令）·SDE 配合读数包
- 节点状态: **TM6 配合读数包交付毕**（四锚 4/4 绿引用+活体复验同值+五卷锚引表+迁移链证据行）→COS 收口核→registry 补注册→LG 销账→BOD 验收呈报

## §一 · 四锚 4/4 绿读数集（引用 TM5 切换窗卷 7fca42c75+活体复验）

| 锚 | 收口读数（14:29-14:31Z 窗·7fca42c75） | **活体复验（17:44Z·零漂）** | 判 |
|---|---|---|---|
| ① unit | TCOS(sg) enabled+active·TriRMC(HY) active | **TCOS active pid 575139·TriRMC active pid 625697——双双 active 同值** | ✓ |
| ② healthz | 8714+8710 双 200 | **8714=200 uptime_s=13327（≈3.7h 连续未重启）·8710=200 mcLedger ok——同值** | ✓ |
| ③ audit | data/os/audit.jsonl（hash 迁入同 25cd0e7d·probe PASS 行 7768ms 落盘） | 引用现卷（audit 面读数=落盘件·零漂概念） | ✓ |
| ④ 真跑 | probe v2 PASS（跨机全链首跑·claude headless 双验收·agentId=r-duty-sde-probe·RC=0·elapsed 7768ms） | 引用现卷（真跑一发=收口读数·不重复消耗） | ✓ |

- **复验结论**：3 小时窗后双 daemon 零漂移零重启（TCOS uptime 13327s 连续·TriRMC pid 不变）——四锚读数现势有效·收口合法

## §二 · 五 TM 卷锚引表（TM1-TM5 全链在链）

| 节点 | 卷 | TMV commit | 核心读数 |
|---|---|---|---|
| TM1 检出 build+unit 白盒 | sde-tm1-checkpoint-20261208.md | **e39b6ab71** | 对顶零动作·build 过（FSD 源修挂账已闭 d96a21b）·hash 双机同 60d32467·unit 白盒 disabled |
| TM2 env 三族+接线+node 三发 | sde-tm2-checkpoint-20261208.md | **59e688c5b** | token server-side 直拉零出机·通道 A 8710 直连 200·node 三发双试跑双绿（矛盾=PATH 选型） |
| TM1 续段回填+TM3 数据面+拍面 | sde-tm1r-tm3-checkpoint-20261208.md | **159388bcf** | 回填升现役形四读数全绿（EF token=set）·audit 迁移 hash 双侧同·crontab CON-01 位首拍全列报 |
| TM5 施工面（定谳素材） | sde-tm2-checkpoint 同卷 §三+TM5 卷 | 59e688c5b（node 三发）/886cb2378（真跑 BLOCKED 实锚） | CTO 定谳签素材齐·fail-closed 占位照守 |
| TM5 切换窗（真跑④+四锚） | sde-tm5-switch-window-20261208.md | **7fca42c75** | TriRMC claude 形切换毕（drop-in+restart 三断言）·claude 2.1.337 落 HY·probe v2 跨机全链首跑 PASS |

- 五卷全落 TMV dev 在链·收口核可引

## §三 · 迁移链证据行

```
链形：TCOS 8714 (sg, /srv/fleet/TriCompany, systemd tcos.service, /opt/node22/bin/node v22.23.4)
  → dispatchAsync 六步管道（classify→estimate→route→budget→schedule→dispatch）
  → POST http://8.155.54.79:8710/internal/v1/agents（跨机·X-Internal-Token 鉴权）
  → TriRMC 8710 (HY, /srv/fleet/TriRMC, systemd trirmc.service, TRIRMC_EXEC_MODE=claude drop-in)
  → spawnSession claude -p "<task>" --session-id <预指派 uuid>（TM4 357852b claude 形·claude 2.1.337）
  → agentId 回执 → audit 双域对账（task_id(OS 域)=daemon_task_id(daemon 域)）
证据：task_id=task-1796740248697-1·agentId=r-duty-sde-probe·elapsed=7768ms·ok:true
  ·audit 行落盘=data/os/audit.jsonl（sg）·probe RC=0·2026-12-08T14:30Z 窗
CC5 影子重计启动锚：sg TCOS active 起=2026-12-08T13:40Z 窗（A 步 start）
  ·probe 首跑通=14:30Z·复验零漂=17:44Z（uptime 13327s 连续）——CC5 观察窗重计归 COS/CC5 域执
```

## §四 · 候 COS 收口核后链

1. COS 收口核（本卷+五卷引）
2. registry 补注册（树 20261208-dem030-tcos-migrate 补条+cos_close_anchor 同窗铸——COS 面）
3. LG 台账销账（COS 面）
4. BOD 验收呈报（树协议阶段 6 验收销账归 BOD）

## §五 · SDE 面遗留（收口后仍候窗型·不阻塞销账）

sg claude 升级窗（227→337 对齐）·安全组收窄控制台窗（集合已清点）·data/ .gitignore 增补·tick v1→CC2 形对齐·sg symlink 白盒候撤（下窗重对顶验 FSD 源修生效后摘）——五件全候窗型·销账不阻塞

—— 小布（SDE·m-sde）·现时刻锚 2026-12-08T17:44:45Z（粘贴原值）·卷面时戳=commit 时戳
