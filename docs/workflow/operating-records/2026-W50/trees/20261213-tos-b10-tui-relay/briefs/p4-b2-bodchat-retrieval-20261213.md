# P4 · 候件 B-2 取回（SDE 读数卷）

- sourceOfTruth: 本卷（B10-3 工序单 §一 P4·SDE 施工读数正身）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源: B10-3 工序单 P4（owner=m-sde·verify=取回读数+入库锚）·M-4 裁（CTO B10-2 v1.1 §二）·候件 B-2 正身=cto-cpo-tui-unify-assessment-20261212.md §六读数表 B-2 行
- B-2 原题: 「bod-chat 怎么接 BOD：经 8709 HTTP、直连 dsh 进程、tmux，还是直接写会话/board_event_log」

## B-2 定谳：bod-chat=经 8709 HTTP 中转形（零直连 dsh·零 tmux·零会话写面）

现勘 TOS `/srv/fleet/bin/bod-chat`（722 行 Python 单文件·2026-12-13T07:26:07Z—07:27:25Z 窗读·date 现查双锚）：

| 候选路径 | 勘定 | 证据（源码锚） |
|---|---|---|
| **经 8709 HTTP** | ✅ **主链即此** | L28 `URL='http://127.0.0.1:8709/v1/bod/stream'`；ask() L553-560：POST payload `{message, timeoutMs:300000, sessionId}`＋`Accept: text/event-stream`＋`X-BOD-Token` 头；SSE 事件族（status/thinking/tool_call/tool_result/text/final/error/done）流式读 |
| 直连 dsh 进程 | ❌ 无 | 唯一 `subprocess.Popen`（L428）=`/usr/bin/zstd -dc <transcript>`——**历史回放解压读面**，非 spawn dsh |
| tmux | ❌ 无 | 全文 grep 零命中 |
| 直接写会话/board_event_log | ❌ 无 | 全文写面 grep：`append` 命中全为 Rich UI 渲染面（title/body/docs/line.append）；`/home/fleet/.dsh/sessions` 目录仅**只读**（discover_sessions L299/transcript_for L306/投影缓存 L312——会话列表与历史回放） |

- **写路径单点收口**：bod-chat 对 BOD 会话的一切写入唯一入口=8709 `POST /v1/bod/stream`（→ tcos-bod 服务 node pid 19362 listener·unit tcos-bod.service——服务内一跳接 dsh，不在 bod-chat 源内）。
- 鉴权面：`X-BOD-Token: credentials()`——凭据源=L27 `ENV='/srv/fleet/bod/bod-secret.env'` 键 `BOD_HTTP_TOKEN`（**值面零出机·D-46**）。
- 会话形：`sessionId` 由 payload 携带（缺省 env `BOD_SESSION_ID`/TUI 选择 `/home/fleet/.dsh/sessions` 已有会话）——「持久会话」标签（L630）＝服务侧会话复用，bod-chat 侧零 resume 直操。

## B-1 顺手读数（同表依赖行·取回窗一并录）

- 源码位：`/srv/fleet/bin/bod-chat` 主位＋`/home/fleet/.local/bin/bod-chat` 副本——**md5 同件** `3db99a7f46792a4be117aa11af55126e`；历史备份 `/srv/fleet/bin/bod-chat.bak-pre-sse-20261211`（迭代锚：12-11 SSE 改形前）。
- 版本：**无内嵌版本字段**——迭代锚=备份件名（如实录·不虚构版本号）。
- 依赖：Python3 标准库（json/re/subprocess/sys/time/urllib/datetime/pathlib）＋`rich`（box/console/markdown/panel/rule/syntax/text·importable 即满足）＋外部 bin `/usr/bin/zstd`＋curses（TUI 选会话）。

## M-4 设计落点（读数含义·非裁决）

- bod-chat 过渡期「直写=第二写者」风险面：**现勘不存在散布写面**——唯一写入口已收口在 8709 服务面。B10 中继接管后过渡形=改 URL 指向（L28 常量一处）或 8709 服务侧改路由，**无需 bod-chat 侧散布改写**。
- 「bod-chat 若直写须经中继或只读」——现形已属「经服务面中转」族；是否算「经中继」的最终定性归 CTO/COS（本卷只供读数料）。

## 入库锚

- 本卷=取回读数入库位（树卷 briefs/）；读数窗=2026-12-13T07:26:07Z 后至 07:27:25Z 前（date 现查双锚）；零改码零写面零 daemon 触碰（全程只读勘定）。

## 使用依据

- cto-cpo-tui-unify-assessment-20261212.md §六 B-1..B-6 读数表＋§五 bod-chat 行（候件 B-2 正身）
- CTO B10-2 v1.1 §二 M-4 行；B10-1 预审意见卷 M-4 行
- TOS 现勘：/srv/fleet/bin/bod-chat 源码（722 行）＋ss/ps 现探＋md5 双位对表
