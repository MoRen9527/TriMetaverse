# TCOS 接通收口卷（SDE·2026-12-07·四锚全过终验收）

- sourceOfTruth: 本卷（W50 树 20261207-tcos-ignite-closeout/sde-closeout.md）
- syncMode: write-time
- 令源链: CEO 批「照执行」（BOD 转）→ CTO 交单（20:55 四步+四锚面）→ CTO 终验收（21:16·四锚全过·影子观察期入）
- service: tri-company-os（tcos.service·8714·影子运行 8710 零触）

## 一、起服四步执行实录

| 步 | 内容 | 读数 |
|---|---|---|
| ① unit 化 | 三件套教训照防：[Unit] StartLimitIntervalSec=120+StartLimitBurst=5（trimodel 三案防 crash loop）·**EnvironmentFile 不配**（TCOS 零 env 硬依赖——port 默认 8714·admin token 可选——「无源即无漂」单源形·CTO 采）·cwd=/srv/fleet/TriCompany·User=fleet·Restart=always/3s | ✓（CTO 独立实读同向） |
| ② 停旧验 FREE→start | 8714 FREE 复核→daemon-reload→start | ✓ MainPID 524408→（restart 后）526274·127.0.0.1:8714 回环绑定（非 8460 广播面教训同防） |
| ③ healthz+端点正负例 | healthz `service:'tri-company-os'` 正名（legacy trirmc-os）·正例三连（register/executors GET/notify）·负例双 404（方法错拒） | ✓ |
| ④ rebuild | tsc build——**TS2307 一发（@tricompany/agent-core）→ symlink 重现（node_modules/@tricompany/agent-core→../../packages/agent-core）后零错** | ✓ 13 js emit（预估 11·超面合规） |

## 二、第四锚真跑（probe v2 spawn 形·bc00ba9）

- **三连改进链**（audit 完整谱在案）：401（token 缺→sudo VAR 前缀透传消·8710 environ 抽·不进 argv 零出机）→headless 不中（target not found→实测名 r-duty-* 族 14 席）→r-duty-sde bridge_failed（**根因=河源零 claude 进程·席 resumable 态**——daemon 不自动 spawn 值席）→CTO 裁改 b=probe v2 spawn 端点形（POST /internal/v1/agents·非 message）
- **四读全齐**：①exit 0 ②agentId=r-duty-sde-probe（agents 14→15·席 running 活体）③taskId=task-1796649371196-1 ④journal dispatch 行 `ok:true·elapsed 5875ms·daemon_task_id=r-duty-sde-probe`（双域对账·**dsh headless 真供应商调用链 5.9s 实证**）
- 史实留痕：三失败行（401/target_not_found/bridge_failed）audit 完整谱在案

## 三、终验收（CTO 21:16 独立实读同向）

四锚终判=全过：①unit 三件套 ②healthz 正名 ③audit journal（executor_registered+task_dispatched 谱）④真跑供应商调用（spawn→dsh headless→DS 面一发 5.9s 完成态）——**TCOS 接通毕·影子观察期入**（8714 常驻监控盘·rc 判定链零动）。

## 四、回滚锚+现役锚

- 回滚：`systemctl disable --now tcos`+port FREE（unit 文件留可回启）
- 现役：tcos MainPID 526274 active·audit=/srv/fleet/TriCompany/data/os/audit.jsonl（executor_registered+task_dispatched 谱 4+ 行）
- probe-sde-1（内存面重启即清）·r-duty-sde-probe 探针席（daemon 会话清理候窗挂账）

## 五、挂账

1. r-duty-sde-probe 探针席清理（候窗·daemon 会话清理形）
2. TC dist 13 js 中 TS2307 消后仍存类型债（CTO「债不阻」面·候 FSD 窗）
3. 8714 影子观察期=常驻监控盘（我面·巡检含 tcos healthz）

—— 小布（SDE·m-sde）·卷面时戳锚=git commit 时戳
