# DP-20261130-011 探针卷·真 DS 路由前置——--settings 覆盖实测（FSD 小全）

- sourceOfTruth: 本件（trees/ds-routing-pilot-20261130/dp011-probe-readout-20261130T040359ZZ.md·技术面探针读数）
- syncMode: write-time
- lastSyncedAt: 2026-11-30T04:03:59Z（写前现查·D-47 双值形：本地 2026-11-30T12:03:59+0800）
- 令源: CEO 11-27 令「真 DS 路由」·CTO 规格 TMV 59951825c/a0d2fc079·COS 派工 11-30 11:49（+纠正 11:51：造临时 settings 照 BOD 七键形·含密值不进打印）
- 席: FSD 小全（m-fsd·本地开发区）

## 结论先行

**--settings 能覆盖全局 settings env 的 ANTHROPIC_BASE_URL/ANTHROPIC_AUTH_TOKEN/ANTHROPIC_API_KEY 三键（实测成立）**；不持久化（对照跑零新请求+rc=0 走全局）；备形 CLAUDE_CONFIG_DIR 亦成立。DS 路由可用 --settings 形（BOD 七键 ds-anthropic-seat.json→per-seat `--settings` 即生效）。

## 探针方法

- 本机临时 HTTP 监听 127.0.0.1:18911（node http·记录 method/url/请求头；**D-46：token 只记掩码+长度·零原值零落盘**；响应 401 立断）
- 临时项目 %TEMP%\dp011-probe\project（隔离 cwd·零现役 settings/钩子）
- 探针件 settings-probe.json：env 三键指监听+探针 token（**探针值非真值**·BOD 七键形造：BASE_URL/AUTH_TOKEN/API_KEY/MODEL）
- `claude -p --settings ../settings-probe.json --output-format json`（timeout 60-90s·401 后 claude 重试属正常·读数=请求头）

## 读数表（掩码形·只报 model 字段/http 码/掩码）

| # | 探针 | 监听收到 | 判读 |
|---|---|---|---|
| A | --settings（BASE_URL→18911·AUTH_TOKEN=探针 41 字） | POST /v1/messages?beta=true·**authorization=Bearer…cdef(len=41)=探针 token**·x_api_key=4cb055…0cEs(len=49)=全局真 GLM key | **BASE_URL+AUTH_TOKEN 覆盖成立**；x_api_key 双发未覆盖（全局 API_KEY 仍在头） |
| B 对照 | 不带 --settings | 监听零新请求（03:56:03 一条=A 被杀后的孤儿重试·非对照）·rc=0 走全局成功 | **--settings 不持久化** ✓ |
| C | --settings env 三键含 ANTHROPIC_API_KEY=探针 35 字 | POST·**x_api_key=dp011-…3210(len=35)=探针值**·authorization=Bearer…cdef | **API_KEY 亦覆盖成立**（DS 端点若校验 x-api-key 需七键含此键——BOD 键形已含 ✓） |
| D 备形 | CLAUDE_CONFIG_DIR=独立目录（其内 settings.json 同形·AUTH_TOKEN=37 字探针值） | POST·**authorization=Bearer…eeff(len=37)=cfg-d 值** | **备形成立**：per-seat 独立配置目录+settings.json 同样覆盖 |

## 判读（DS 路由落地）

- **--settings 形可用**：per-seat launcher `--settings ds-anthropic-seat.json`（七键·BASE_URL=DS 端点/AUTH_TOKEN=DS key/API_KEY=DS key/MODEL 四档=deepseek-flash）→ claude 全部出站请求指 DS·三键全覆盖（含 x-api_key 双发面的 API_KEY）
- **CLAUDE_CONFIG_DIR 备形亦可**（独立配置目录整目录隔离）——二形取一；--settings 形改面小（launcher 一参数）建议主形
- 残余待验（候真 DS 端点）：DS 网关对 Bearer vs x-api-key 的优先序（双发时端点取哪个）——BOD seat json 七键含 API_KEY 即双发面齐
- 注意（如实）：**--settings env 不覆盖时 x_api_key 泄真 GLM key 到自定义端点的风险**——DS 端点为自家可信面·风险可接受；若端点三方须先置空 API_KEY

## 未验面（如实）

- 监听响应 401 后 claude 重试链最长观察到 ~80s（9 连 POST）——DS 真端点 200 形下无重试问题（单请求即成功）
- 交互式 TUI 会话未跑（-p 无头形与 TUI 走同 settings 加载链·risk 低）
