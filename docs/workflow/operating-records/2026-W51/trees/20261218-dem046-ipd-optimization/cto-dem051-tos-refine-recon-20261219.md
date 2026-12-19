# CTO 勘定卷·DEM-051 终裁执行链 TOS 细化+job 承载位定位（CEO 10:37:30 终裁·双件一体·活体实勘）

- 令源: CEO 10:37:30 终裁执行链②（发起位宿主改 TOS·COO 勘请并入）·候裁不入施工守
- 勘定: CTO 小狄·2026-12-19 10:43:32 +0800（date 现查 2026-12-18T18:43:32Z）
- 实测: 本拍 ssh 端内活体直勘（sg 8712 API/unit/文件面+TriMMC src+agent-core job-store 源码——读数全活体非推算）

## 一·job 承载位正身定位（勘定谳）

**weekly-review-materials job 没有消失——承载位正身实锚**：

- **真身位=`/var/lib/trimc/cron/jobs.json`**（sg TriMMC daemon·15,729 bytes·mtime=2026-12-19 10:42:23+0800 **本拍前几分钟刚写过=watcher 活**）
- weekly-review 计数=**2（job 在列**·定义+nextRun 记录族）
- healthz 根端点投影（`http://127.0.0.1:8712/healthz`）: `cron.enabled=true · jobCount=17 · degraded=false · consecutiveFailures=1`——**17 job 群活**
- 路径构造源码实锚（agent-core job-store.js L16-25）: `resolveConfigDir()=$TRIMC_CONFIG_DIR（XDG 形）`→`cron/jobs.json`——unit 实锚 `TRIMC_CONFIG_DIR=/var/lib/trimc`（systemd trimc）→真身位推导链闭合
- FADE-001 F5 设计注（job-store 源码直读）: healthz 直读 storePath 投影——「运维找 store 从猜 env 键变读真值」——**正形读数=healthz cron 投影或 store 直读**

## 二·消失面勘定谳——**端点形混淆面非真消失**

- COS「sg 8712 jobs count=0」读数的端点=`/internal/v1/jobs`——本拍实勘=401（auth 挡·端点活）——**该端点≠cron store listing**（agent-core jobs 端点族与 cron scheduler 两 store 形）
- 12-18 验收读数「enabled=true+nextRun 精确」vs 今日「count=0」矛盾解明：两读数取自**不同端点形**——12-18= cron store 投影形（真值）·今日=/internal/v1/jobs（另一 store·空/count0）——**job 群从未消失（store 文件 mtime 活证）**
- 勘误注：正形勘形=①healthz 根端点（cron 投影·FADE-001 F5 形）②`/var/lib/trimc/cron/jobs.json` 直读——`/internal/v1/jobs` 端点语义（task queue 形?）候 daemon 侧路由表勘（非本勘阻塞）

## 三·TOS daemon 端点族对表（面①连带勘）

- TOS 8708（39.108.232.105·本机直连空回=网络面）——COS 读数「healthz 活但 /api/v1/jobs not_found+cron 端点族六路径 404」——**TOS daemon 端点族与 TriMMC 不同形**（无 jobs/cron 面或他形）——**TOS 侧端内勘（ssh TOS）候窗**（本勘网络面未达·端内形未定谳）
- 影响面①细化：TOS daemon job 形=有无 cron/jobs 面候端内勘定谳——**细化分两步**：a) TOS daemon 形勘（端内·候窗令）b) 发起位脚本落 TOS（形依 a 勘果：TOS 有 daemon job 形=同构 TriMMC cron 形落；无=shell 脚本+调度 API 形）

## 四·面①细化·发起位宿主改 TOS 技术形（候勘形·批后施工）

- **实现形推荐=TOS 侧 shell 脚本+TriMMC API 调用形**（过渡正形·零 TOS daemon 依赖）：发起位脚本落 TOS（/usr/local/sbin/tmv-devtask-launch.sh 形）——ssh 隧道或 API 调 TriMMC task-intake（sg 8712·token 端内管理零出机）——TOS=发起触发位（cron 触发 or 人工）·执行=TriMMC 段机（原生位）
- **TOS daemon job 形**（终形候选·候 a 步勘果）: TOS daemon 有 cron/jobs 面=job 落 TOS 同构 TriMMC cron 形（发起调度本地化）；无=维持 shell+API 形
- 发起位语义注（CEO 终裁承接）: 「发起位宿主=TOS」=触发与调度发起在 TOS·**执行仍归域内段机**（DEM-051 v2 面④ TOS=路由分发位一致——发起/路由/执行三层分离）

## 五·面②TOS 路由分发位推进（落地路径细化随行）

- case 元数据 schema 雏形（勘形候选·批后勘形窗细化）: `{caseId, domainTag(M|R|both), techStack[], deployTarget, dataSensitivity, entryMaturity(intake|spec)}`——四席清单面分工判据=domainTag 雏形
- TOS 调度 API 8708 勘形窗: **本勘实锚=TOS 端点族 404（TriMMC 形不通用）→勘形窗必开**（TOS daemon 端内勘+API 形定谳——候窗令）
- 落地路径三步（候批形）: ①TOS daemon 端内勘（端点族真形）②case 元数据 schema 定稿（勘形窗）③路由实现（TOS 调度 API or 过渡=TriMMC 单域路由零 TOS 改）

## 使用依据

- CEO 10:37:30 终裁（发起位宿主改 TOS）·COO 勘请（job 承载位三问）·COS 双件交单
- 本拍活体直勘链（ssh 端内 API/文件/unit/启动器+TriMMC src/app.ts L99-106+agent-core job-store.js L16-25 源码直读）
- FADE-001 F5 投影形（job-store 源码设计注）
