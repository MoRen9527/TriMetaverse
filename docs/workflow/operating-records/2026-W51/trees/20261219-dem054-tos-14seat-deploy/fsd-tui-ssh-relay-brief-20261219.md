# TUI 先行接通毕报（码面+链路活体证）·FSD 主执

> 令源: CEO 13:39 mid-turn 令（COS 路由·TUI 先行接通 relay 客户端面提前施工）| 配合面: SDE 直对（接缝规格单+许可面确认）
> 交付锚: TriCode `tui-acp-ssh-relay` 顶 **bec4f92**（4 文件 153 行）| 卷签: 2026-12-19T05:45:34Z（+8 13:45:34·现查原值粘贴）
> 验收形: CEO 实连 TUI 多轮对话真 LLM 往返（跨进程续话成立）——**码面毕+链路活体证·实连面候宿主接线拍**

## 一、客户端形定谳=ssh 直跑传输形（零服务面部署）

- 链路: 本机 TUI → `ssh fleet@TOS "cd /srv/fleet && /srv/fleet/dsh22-current --profile acp-<seat>"` → serve（stdio 行协议·ssh 子进程 stdin/stdout 天然穿透）。
- **relay daemon 化三扩形不采**（SDE 三扩形候选·零采理由: ssh 直跑=零 relay daemon/零端点服务/零 fleet 侧部署增量——SDE 拉起面零扩）。
- 许可面: authorized_keys 零 command= 限制（SDE 活体勘定·本 session 施工即此通道数百次实锚）+CEO 侧同机同 key 同通道（零新增授权面）。

## 二、码面交付（TriCode 四件）

| 件 | 内容 |
|---|---|
| ssh-transport.ts | SshTransport（C3 AcpTransport 实现形·WebSocketTransport 同族）——start/writeLine/dispose/abortSession/running/stderrTail 4KB 环形——生命周期=客户端连接（客户端断=serve 退·一会话一进程照守） |
| render.tsx | backend 扩 `'acp-ssh'` 形+options.acpSsh 参数（host/user/seat/remoteDsh/remoteCwd/sshBin/extraArgs） |
| app.tsx | acpSshMode 接线三点（props 解构/sshTransport useMemo mount 一次形/useAcpSession transport 注入+active 三形面）——bodTransport 同构先例 |
| 白盒 3 案 | 命令串形（cd /srv/fleet && dsh22 --profile acp-<seat>·SDE 接缝③最稳形）/构造缺省形/非 running throw |

## 三、自测+链路活体证

- 白盒 3/3 绿+tsc 零错+t4b 套回归零扰。
- **真连联调探 PASS**：本机 ssh 直跑 initialize 帧握手 → **活体回**（protocolVersion=1·agentCapabilities·sessionCapabilities resume 在册·authMethods=[] 内网形）——**本机→TOS 链路全通实锚**。
- 跨进程续话=acp-client sessionResume 帧 **直合** SDE 帧序（sessionId/cwd/mcpServers 空数组形——SDE 铁证形：进程1 记暗号→kill→进程2 resume→答暗号 session.v4 档）。

## 四、CEO 实连面（候宿主 CLI 接线拍）

- 码面=TriCode 包面（startTUI options acpSsh+backend acp-ssh 形全备）——**宿主 CLI 参数面**（CEO 跑 TUI 的宿主入口——TOS TUI 部署形/本机 v2 面）接线=联调下一拍（宿主形勘后接——CEO 实连=acp-ssh 形 host=TOS seat=席名跑 TUI 即实连）。
- 实连验收双案：①多轮对话真 LLM 往返 ②跨进程续话（resume 面=sessionResume 帧·acp-client 现形）。

## 使用依据

- CEO mid-turn 令（COS 路由 13:39）·SDE 接缝规格单（全料活体实锚·帧序全录·跨进程续话铁证）·SDE 许可面确认（authorized_keys 勘定）·b10 现役形（acp-client 515 行 C3 抽象+useAcpSession 链+bodTransport 先例）

next_agent: CEO（实连验收·宿主接线拍候排）+SDE（链路活体证共享面）+COS（转 BOD+CEO 双达）。
