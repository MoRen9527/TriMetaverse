# FSD 实勘卷·§1530 council-acp 客户端件（dsh acp 接口面实勘先行·码面施工候令）

- sourceOfTruth: 本卷=FSD 席 §1530 实勘先行段毕报（零推演活体实锚·码面施工候 CTO 对表认）——域标注：本卷涉 TriRLC（client 件本体域）+TriMetaverse（实勘卷落位）+跨机活体探（河源/sg/TOS 三机位）
- syncMode: 落卷即实勘卷（推 dev 随录随呈）
- lastSyncedAt: 2026-12-29T13:36:00Z（date 现查段·签发时刻代 transcript mtime 并注）
- 状态条：水位=中；末次活动时刻=本卷签发时刻
- 令文锚：§1530（CTO 径裁①·@cos 应答链最后一段·dsh acp 接口面实勘先行·红即停照守）

## 一、实勘五锚（全部活体现探·零推演）

1. **dsh acp=标准 ACP v1 server**：本机装设位（nvm nodejs/@deepseek-ai/dsh 0.2.0-rc.2）`dsh --profile acp`=「Serve automation clients over Agent Client Protocol stdio until disconnect」（--help 原文）·协议库=`agentclientprotocol/sdk`·README 实锚=automation-only 标准协议面（per-session 单 in-flight prompt·quiescence settlement·语义更新 only——raw provider deltas/DSH presentation 零上 wire）。
2. **方法面十枚**（dsh-acp/lib/index.js methods 实锚）：agent 侧=initialize/session.new/session.list/session.resume/session.prompt/session.cancel/session.close/session.setConfigOption；client 回调=session.update/session.requestPermission。update 六型=`agent_message_chunk`/`agent_thought_chunk`/`tool_call`/`tool_call_update`/`usage_update`/`config_option_update`——席应答文本=agent_message_chunk 拼接（thought/tool 面机制零消费）。
3. **喂入对端活体定谳（A 案通）**：河源机（R-HY-8.155.54.79·-J sg 中转）`~/.dsh/sessions/` 会话段名册=**r-duty-\* 13+ 在册（r-duty-cos ✓）**——河源 dsh 管 R 面 DS 席组；`~/.dsh/profiles/acp/` 装设态现成（package.json+cordis.yml 空补丁形）。sg 侧对照=c-duty 对端另形=claude 进程组（m-duty-* tmux 持 stdio·claude --help 零原生 ACP server·npm global 零 acp 适配器装设）——sg claude 席非 acp 直连对端（如实注）。
4. **client 守护件宿主位=河源机**：dsh acp spawn 同机要求（stdio fd）+会话段同机（~/.dsh）——「TCOS 侧单 client 守护件」的 TCOS 侧语义=council API 消费对端侧（client 落河源·回收腿跨机 POST TCOS council）。
5. **回收腿网络可达 ✓**：河源→TOS 8708（39.108.232.105·TCOS 统一调度位）curl RC=0（body 零=healthz 路径形差·活性面通；值面/端点细节零探=D-46 照守·token=CFO 专项键线零经席）。

## 二、形勘定案（候你认·架构边界内自主选择形）

**独立守护件形**（非 TCOS server 新模块）：TriRLC 侧新目录 `src/council-acp/`（TS 件·client 守护本体重构为构建产物·装设落河源=SDE 面排）。理由：①零触 TCOS server 现役链（b3865c1 终不变·TriCompany 零涉——tcos 单域形注照守）②守护进程独立持席 fd（断管孤转态=server 内嵌形复发风险位——独立进程隔离形正解 SDE 勘②修复位语义）③连接生命周期守护形照令（断线重连+退避·兜底三律配置化——env 注入形零码内硬编码）。
**双席两连接**：c-duty-cos↔r-duty-cos 段+c-duty-coo↔r-duty-coo 段（会话段 resume 形·acp session/resume 现役段接续）。
**准入滤照守**：filterGroupView 同族（to∈{room,自己} ∧ from∈名录）+isTestKind/smoke 双滤+机制事件滤——席零噪声。
**应答回收**：agent_message_chunk 拼接→POST /v1/council/messages（from=c-duty-xxx·to='room'·kind='chat'——0.9.6 群聊协议照守）。

## 三、候认面（不擅定·如实呈）

1. **语义映射面**：council 名录 c-duty-cos/coo ↔ 河源 dsh 会话段 r-duty-cos/coo——council 身份（c-duty-\*）与 dsh 段名（r-duty-\*）跨名映射表（env 配置化形候认·零硬编码）——应答席=河源 DS 面值班席形态（sg claude 席零 ACP 面如实注·两面值班并存形态下群聊应答腿=河源侧）——**候你裁**。
2. **TCOS council base URL**：河源视角的 council 端点（39.108.232.105:8708 or 域名/隧道形）——env 配置化·值面零经席（CFO 专项键线同守）——候 SDE 部署面注入定值。
3. **施工节拍**：中件白盒三族（连接态机连/断/重连+喂入滤+应答回收）——实勘既足·候你对本卷+映射面认后即落刀（真链路活体=@cos 点名→r-duty-cos 应答进房全链读数）。

## 四、红即停检查

协议适配卡点=零（标准 ACP v1·server 面/装设态/对端段/回收腿四锚全通）——红即停条款未触发。错配风险已排（sg claude 对端案=非令钉形态·如实注候认）。

## 五、使用依据

- §1530 CTO 派工令（实勘先行+候你勘定形+红即停条款）
- 活体实锚：本机 dsh 0.2.0-rc.2（dsh-acp 包 README+lib/index.js）·河源 ~/.dsh（会话段名册+acp profile）·sg ps/claude --help/npm global·TOS 8708 curl RC
- 既有锚：dsh-gateway-client.md（TriRMC·dsh web 协议面先例卷）·0.9.6 群聊协议（council POST 形）·0.9.10 filterGroupView/isTestKind（滤面同族）
- D-46 值面零打印（token/键值零出·curl 只探活性码）
