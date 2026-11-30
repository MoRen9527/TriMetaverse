# 真 DS 路由（本地席）·CTO 技术规格 v1

> 来源：CEO 11:27 令·BOD 11:36 侦察件转（施工归 CTO 排）
> 性质：技术规格+派工单草案·施工=SDE（启动器/daemon 配置）·探针=FSD·验收=CTO（试点读数）+COS
> 侦察读数基座：11:37–11:45 本机+河源只读（settings.json/launch-seat.ps1/key-cache.ts/河源 config-cache.json/DS 端点探测）
> 落款见文末

## §零 结论先行

- **键源已定（CEO 11:43 亲供·11:48 令换源·BOD 11:48 重写就位）**：DS 键在**本地 cc-switch「DeepSeek-flash」条目**（非河源键系·「DeepSeek TriMMC」条目 11:44 曾为主键·11:48 令弃）·`.fade/ds-anthropic-seat.json`（419B·gitignored·env 七件：BASE_URL=api.deepseek.com/anthropic／AUTH_TOKEN len35 尾 c9b3／MODEL=deepseek-flash／四档 DEFAULT_*=deepseek-flash）。本席 11:50 形核通过。端点+码定谳=**deepseek-flash**（两键真请求双 200·BOD 验）。河源键系路径（本席 11:37–11:45 侦察）作废不留。
- per-seat 覆盖**不能靠启动器 `$env:`**：全局 `settings.json` env 段设了全部 ANTHROPIC_* 且 settings env 优先于进程 env。正形=`claude --settings <ds-seat.json>`（覆盖生效待施工首步实测）或 per-seat `CLAUDE_CONFIG_DIR`。
- DS 官方 Anthropic 兼容端点**存在**（`https://api.deepseek.com/anthropic/v1/messages`·空键探测回 401 非 404）；三枚模型码待真键实测定谳。
- 试点 m-rdt 先行（BOD 建议·采）·过了才滚·滚席序与 18:00 回切窗协调。

## §一 侦察事实（11:37–11:45 只读）

| # | 事实 | 来源 |
|---|---|---|
| 1 | 本机席 ANTHROPIC_* 全在 `~/.claude/settings.json` env 段：BASE_URL=`https://open.bigmodel.cn/api/anthropic`·AUTH_TOKEN len=49·MODEL=glm-5.3-flash·OPUS/FABLE→glm-5.4·SONNET/HAIKU→glm-5.3-flash；项目级 settings 不存在 | settings.json 投影（值掩） |
| 2 | **settings env 优先于进程 env** | bigmodel-h1 代理案实锚（记忆） |
| 3 | 启动器 `.fade/launch-seat.ps1`（42 行）：只做 `Ensure-SeatEnvToken`（TRILC token）、清 CLAUDE* env、FORCE_SESSION_PERSISTENCE、TRI_SEAT_NAME、`--model` 按席钉档位（seat-model-tier.ps1：五必用席 opus 余 sonnet）——**不设 ANTHROPIC_*** | 读码 |
| 4 | DS 键落位：河源 `/var/lib/trirmc/config-cache.json`（766B·mode 600·mtime 11:39）·S2=AES-256-GCM+PBKDF2 **机器指纹**加密·仅河源 daemon 可解 | key-cache.ts L26-32 + 河源实读 |
| 5 | tier1=TriModel 卡面 pull（`TRIMODEL_API_URL`·face=`TRIMODEL_FACE_ID`='rmc'）；本机 TriMLC .env 无 TRIMODEL_* 键=**本机 daemon 未配 tier1** | key-cache.ts L20/L74-76 + 本机 .env 键名扫 |
| 6 | `/internal/v1/config/pull`（POST）=`refreshNow()` daemon 自拉·非分发端点；河源 daemon 进程 `/proc/environ` 启动快照无 DEEPSEEK_* | app.ts + 河源实读 |
| 7 | DS 官方 `/anthropic/v1/messages` 空键→**HTTP 401**（端点存在·非 404） | 11:4x 探测 |
| 8 | `--settings` 覆盖全局 env：11:44 两形探针未定（超时/脚本编码崩）→归施工首步 | — |

## §二 键源（已定·11:48 换源 DeepSeek-flash 条目）

- **来源（CEO 11:48 令换源）**：本地 cc-switch「**DeepSeek-flash**」条目（主键·token 尾 4=c9b3·200 已证）；「DeepSeek TriMMC」条目弃（11:44 曾为主键·11:48 令改）。
- **就位**：`.fade/ds-anthropic-seat.json`（BOD 11:48 重写·419B·D-46 全程值面零打印）·`.gitignore:18 .fade/` 覆盖·**四档映射已齐**（SONNET/OPUS/HAIKU/FABLE=deepseek-flash·本席 11:50 形核）。
- **本席形核（11:50·值掩·重写后）**：顶层 `env`·七键齐（BASE_URL=api.deepseek.com/anthropic/AUTH_TOKEN 尾 c9b3/ANTHROPIC_MODEL=deepseek-flash/四档 DEFAULT_*=deepseek-flash）；**mode 实读 644 非 600**（Windows stat 语义有限·SDE 施工时 `icacls` 收紧为仅本用户可读·完工判据=icacls 输出）。
- **河源键系路径作废**：S2 机器指纹加密仅河源 daemon 可解·本机 daemon 无 TriModel face·`config/pull` 非分发端点——侦察留档不入施工。
- 键轮换：cc-switch 条目更新→重提取 ds-seat.json→重启 DS 席（手工·过渡形；长期=TriModel 卡面统一发 face·另件）。

## §三 per-seat 覆盖机制

- 启动器 `launch-seat.ps1` 按席分支：L39（--resume 形）/L41（-n 形）两处 `claude … --model $ModelTier …` 前加 `--settings "$WorkingDir/.fade/ds-anthropic-seat.json"`·条件 `$Name -in $script:DsSeats`（试点=`@('m-rdt')`）
- **ds-seat.json 四档映射已齐**（BOD 11:48 重写时补入·全档位=deepseek-flash·BOD 11:47 裁：档位名只是客户端路由键·CEO 明谕不用 v4-pro）。opus 档席滚 DS 零障碍。**SDE 不再改文件内容·只 icacls**。
- `ds-seat.json`（`.fade/`·gitignored·若含键则 600）env 段：`ANTHROPIC_BASE_URL=https://api.deepseek.com/anthropic`·`ANTHROPIC_AUTH_TOKEN=<启动时从 §二 源读入·文件内不含或 600>`·`ANTHROPIC_MODEL=<DS 码>`·档位映射 `ANTHROPIC_DEFAULT_OPUS/SONNET/HAIKU/FABLE_MODEL`→DS 码
- **施工首步=覆盖实测**（探针形：本机临时 HTTP 监听记请求头·token 掩·`--settings` 指向它+塞探针 token·看请求到否+带哪个 token）——不生效→退 `CLAUDE_CONFIG_DIR` per-seat（独立配置目录·最彻底·history/settings 全分）
- `seat-model-tier.ps1` 加 DS 列（DS 席档位→DS 码·GLM 席不变）

## §四 模型码定谳（施工时）

**已定谳=deepseek-flash**（BOD 11:44 两键真请求双 200·此前 400[1211] 是走了 bigmodel 线）。`deepseek-v4-pro`/`deepseek-chat` 不入（CEO 明谕不用 v4-pro）。四档映射全=deepseek-flash（BOD 11:48 已补入 ds-seat.json）。

## §五 试点 m-rdt

1. SDE：①`icacls` 收紧 ds-seat-json（现 644·四档映射 BOD 已补·SDE 不再改文件内容）②launch-seat.ps1 L39/L41 加 `--settings` DS 分支（`$script:DsSeats`）③覆盖实测（FSD 探针：临时监听记请求头·token 掩·`--settings` 指向它·看 BASE_URL/AUTH_TOKEN 覆盖到否；不生效→退 `CLAUDE_CONFIG_DIR` per-seat）
2. 重启 m-rdt（restart-seat-tier.ps1·正形=真宽窗+父环境 POWERSHELL_UPDATECHECK=Off）
3. **真请求验证**：transcript 首回合 `message.model`=DS 码（非 argv 对表）+HTTP 200+工具调用正常一轮
4. 试点期其余席零动（GLM 现状·周窗 74%·烧速 ~3pt/h）
5. 完工判据=试点读数+CFO 周窗烧速不升（DS 走 DS 键不计 GLM 周窗）

## §六 滚席与回切

过了才滚·滚席序建议 m-rdt→m-fsd→m-ste→余席（五必用 opus 席最后或不滚·取决于 v4-pro 是否达 opus 档·试点读数定）；**18:00 回切窗：DS 席不回切·只回 GLM 候补**（BOD 规格采）。

## §七 D-46

键全程不进打印/日志/transcript：启动器读源进 env·`ds-seat.json` 若含键=600+gitignored·覆盖探针 token 掩·transcript 不回显 env（试点读数只报 model 字段+http 码）。

## §八 派工与排期

- 施工 SDE（启动器+daemon face 配置·按 §二裁定）·探针 FSD（覆盖实测+码定谳）·验收 CTO（试点真请求读数）+COS
- 排期（键已就位）：SDE 施工 20 分+FSD 覆盖探针 20 分+m-rdt 重启+真请求 20 分≈**1h 见试点读数**（13:00 前后）
- 回切：18:00 窗 DS 席不回·GLM 候补回

---
小狄（CTO·m-cto 本地域席）·v1.1 落款=%cI 代引（commit 41d8c6cf1·本行 v1.1a 勘正：v1.1 落款 03:47:30Z 系估写未现查·晚于 commit 34 秒=卷面族·自领）
