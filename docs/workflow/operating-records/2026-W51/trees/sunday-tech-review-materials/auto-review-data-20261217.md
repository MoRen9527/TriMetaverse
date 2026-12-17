# 周日复盘材料·数据版（auto-review-data·2026-12-17）

- 生成时点: 2026-12-17 11:43:09+0800·生成器: TriMMC scripts/review/weekly-review-materials-generator.mjs（CEO 口谕 12-17·BOD 排程·周日 09:00 cron）
- 当前周: 2026-W51·四主题段结构照设计卷 §三（CPO 维度对表版）
- 采集失败计数: 6（失败形态设计内·部分产出优于零产出）

## 主题一·IPD 段（DEM-035 IPD 状态账·入口件族·回滑原语）
- 采集时点: 2026-12-17 11:43:09+0800·来源: operating-records 文件读＋TriCompany 仓 git 读（sg 工作副本）
- DEM-035 提及文件数: 19（最近 3 件: charter-ceo1217-IPD-dem035-tos-direct.md / cto-ipd-fade-tos-merge-verdict-20261215.md / window-ledger.md）
- 最近提及件摘行: | 1559 | 2026-12-17T03:21:14Z（+8=11:21） | **ceo-1217 交单采录+G0/G1 分流终裁+派工面开**——COS 交单（11:19·BOD 施工令 CE ⏐ | 1561 | 2026-12-17T03:25:15Z（+8=11:25） | **DEM-035 IPD 面交单采录+DISCOVERY 挂载窗排终裁**——COS 交单（11:24·CPO 承
- 入口件 需求说明书（docs/product/REQUIREMENTS.md）: 在位·mtime 2026-12-12 17:00:17+0800
- 入口件 批次规划（docs/product/STATE.md）: 在位·mtime 2026-12-12 17:00:17+0800
- 入口件 PROJECT（docs/product/PROJECT.md）: 在位·mtime 2026-12-12 17:00:17+0800
- charter 族计数（charter-staging 项）: 6
- 回滑原语 stage-order: 在码 4 文件
- TriCompany 检出顶（sg）: 8171a71 docs(tcos): M4.5 卷勘——heredoc 反引号吞段修复（改自研 trirlc chat CLI）

## 主题二·FADE 段（四域 cron 清单·carry-over·watchdog/keeper）
- 采集时点: 2026-12-17 11:43:09+0800·来源: 四域 daemon /internal/v1/cron 活体＋sg 文件面
- MMC·sg 8712: 17 jobs
  - config-sync-apply [every 900000ms] enabled=true last=ok consErr=0 next=12-17 03:45Z
  - clock-skew-check [every 3600000ms] enabled=true last=ok consErr=0 next=12-17 04:37Z
  - orchestrate-tick [13,43 * * * *] enabled=true last=ok consErr=0 next=12-17 03:48Z
  - daily-progress-watcher [5,15,25,35,45,55 * * * *] enabled=true last=ok consErr=0 next=12-17 03:50Z
  - github-reconcile [7 9 * * *] enabled=false last=error consErr=1 next=12-09 01:07Z
  - sg-watchlist-patrol [*/5 * * * *] enabled=true last=ok consErr=0 next=12-17 03:45Z
  - sg-8460-probe [every 21600000ms] enabled=true last=ok consErr=0 next=12-17 05:36Z
  - bod-progress-report [every 1800000ms] enabled=true last=ok consErr=0 next=12-17 04:08Z
  - n2-watchdog-sg [every 600000ms] enabled=true last=ok consErr=0 next=12-17 03:45Z
  - hub-watch-snapshot [every 600000ms] enabled=true last=ok consErr=0 next=12-17 03:45Z
  - e14-heartbeat-timeout-observer-ARCHIVED-20261020-superseded-by-e1-b2-spec-LG-085 [every 300000ms] enabled=false last=ok consErr=0 next=10-16 19:24Z
  - e15-window-reminder-scan-8712 [every 300000ms] enabled=true last=ok consErr=0 next=12-17 03:45Z
  - e1-b2-8713-heartbeat-watch [every 900000ms] enabled=true last=ok consErr=0 next=12-17 03:45Z
  - cos-decision-audit-0001 [1 0 * * *] enabled=true last=ok consErr=0 next=12-17 16:01Z
  - oprec-sync-fade011 [every 3600000ms] enabled=true last=ok consErr=0 next=12-17 04:37Z
  - dem009-four-readouts [37 */2 * * *] enabled=true last=ok consErr=0 next=12-17 04:42Z
  - weekly-review-materials [0 9 * * 0] enabled=true last=? consErr=0 next=12-20 01:00Z（周目录依赖族）
- MLC·dev 8713（经 18713 隧道）: 采集失败（status=ERR·fetch failed）
- RMC·河源 8710（通道 A）: 采集失败（status=ERR·fetch failed）
- RLC·dev 8711: 采集失败（status=ERR·fetch failed）
- carry-over 现势位（2026-W51）: 本周零 carry-over 件名命中
- sg 席位 watchdog: crontab 在役=true·停止标志=未设
- dev keeper（TriMLC 面守护）: 经 18713 不可达则无法本位直读（见上 MLC 行读数）

## 主题三·TOS＋四域段（8708 healthz·端点·直连面·TD-024）
- 采集时点: 2026-12-17 11:43:09+0800·来源: sg 127.0.0.1:18708 隧道（TOS 主动反向腿）＋operating-records 文件读
- TOS 8708 healthz: ok=true·service=tri-company-os·port=8708·routes_loaded=true
- auth 面键名谱（值零出机）: caller,daemon＝布尔面只记 non-empty=2/2
- 探 /v1/health: status=404
- 探 /v1/domains/heartbeat: status=200·keys=ok,count,domains
- 探 /v1/domains: status=404
- TD-024 最近台账/OP 摘行:
  - /srv/fleet/TriMetaverse/docs/memory/open-items-ledger.md:2027:| tick | 2026-12-15T16:56:14Z+08 | 巡检 00:55：全 idle 除 fsd/ste busy（TD-024 P2 施工+STE 面在途）·
  - /srv/fleet/TriMetaverse/docs/memory/open-items-ledger.md:2028:| tick | 2026-12-15T17:09:45Z+08 | **TD-024 全毕终态落账**（CTO 落账令 01:08·STE 门④⑤ PASS 卷 b23bc1
  - /srv/fleet/TriMetaverse/docs/memory/open-items-ledger.md:2152:| TD-027 入账 | 2026-12-16T06:11:07Z+08 | TD-027 入账毕（BOD 转达令·CEO 14:09:39 口谕）：mc 链路连接端点机器绑
- 直连面 12 项现势摘行:
  - /srv/fleet/TriMetaverse/docs/workflow/operating-records/2026-W51/company-demand-pool.md:471:- **验证三问**: 谁会买=CEO（「有了 TOS 四域不需要直连」之问
  - /srv/fleet/TriMetaverse/docs/workflow/operating-records/2026-W51/company-demand-pool.md:479:—— CPO 小乔（m-cpo·DEM-035 登记·TOS 四域直连面评估

## 主题四·自研 CLI 段（四 daemon healthz·版本顶·ALLOWLIST 态·agent-core 时差）
- 采集时点: 2026-12-17 11:43:09+0800·来源: daemon 活体＋sg 仓检出 git 读＋env 键名面
- MMC·sg 8712 healthz: ok=true·degraded=undefined
- RMC·河源 8710 healthz: 不可达（status=0·fetch failed）→采集失败
- MLC·dev 8713 healthz: 不可达（status=0·fetch failed）→采集失败
- RLC·dev 8711 healthz: 不可达（status=0·fetch failed）→采集失败
- TOS·8708（18708） healthz: ok=true·degraded=undefined
- TriRLC 检出顶（sg 工作副本）: 25a6850 2026-10-23 fix(regr-20261020-001): Read tool offset 越 EOF 显式化——越界返回 EOF system-reminder（废止静默
- TriMLC 检出顶（sg 工作副本）: 2bf1919 2026-10-04 fix(config): loadOne family 早退+paths 逐字段守卫——TS2322×4 消解
- TriMMC 检出顶（sg 工作副本）: 42f1040 2026-12-11 feat(trimmc): 支持 per-message timeoutMs 长任务投递
- TriRMC 检出顶（sg 工作副本）: 1ebcf0c 2026-12-10 fix(N6 随件): 回退触发③白盒断言随 verifier 路径具名（sdk_query_error 形·fail-visible 同源）@m-duty-fs
- MMC ALLOWLIST 态（/etc/trimmc/trimmc.env）: UNSET（门全拒形·所有 HTTP addJob 403）
- TriRLC CA-02 门文件: 缺（缺口实锚）
- TriMLC CA-02 门文件: 缺（缺口实锚）
- TriMMC CA-02 门文件: 在码（有门）
- TriRMC CA-02 门文件: 在码（有门）
- agent-core（TriRLC）version: 0.9.0
- dist: 缺

---
使用依据: CEO 口谕 2026-12-17 11:30:05·设计卷 cto-tos-review-materials-job-design-20261217.md §三·D-46 值面零出机