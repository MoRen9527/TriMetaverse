# TUI 先行接通·宿主 CLI 接线毕报（实连命令行面）·FSD 主执

> 批令: CEO 13:48:21 宿主接线拍照批（COS 路由）| 码面基: bec4f92（TriCode 包面·第 1 发）| 卷签: 2026-12-19T05:53:20Z（+8 13:53:20·现查原值粘贴）
> 交付锚: TriRLC `dem054-tui-ssh-entry` 顶 **87b73a3**（41 行——cli.ts 七点接线）+TriCode bec4f92（包面·上发）+**两 dist 已构建**（TriCode=SDE 重构建·TriRLC=本窗 build RC=0——**发布形=即用态**）

## 一、实连命令行（CEO 照抄跑形）

```powershell
# CEO 本机 PowerShell（TriRLC 检出位）:
cd D:\Code\ai\TriRLC
node dist/cli.js chat --acp-ssh full-stack-developer@39.108.232.105
# 或试验席形:
node dist/cli.js chat --acp-ssh board@39.108.232.105
```

- **形=<seat>@<host> 双段**（seat=acp profile 席名〔acp-<seat>〕·host=TOS ip 或 ssh config 别名·user 缺省 fleet）。
- **多轮对话**=TUI 内直接连发（同 serve 进程多轮——真 LLM 往返）。
- **跨进程续话**=TUI 内 session/list 自管入口（ACP 面段落 resume 由 dsh 自管现役形·app.tsx 注实锚）——进程退出后重跑同命令+session/list 选旧会话→session/resume 接回（原 sessionId 续话——SDE 铁证形：进程1「灯塔」→kill→进程2 resume→答「灯塔」）。

## 二、接线面（TriRLC cli.ts 七点·41 行）

1. flags 分支 `--acp-ssh <seat>@<host>`（ssh 直跑传输形·零 relay daemon 面）
2. **零参 fail-closed 拒启**（终验正效：`[trirlc] --acp-ssh 拒启：参数形=<seat>@<host> 双段必填...`——兜底三律）
3. 单段拒启（bad-arg 形终验正效·双段校验）
4. 负路径：acp-ssh+resume 并给拒（--acp 同族·会话属主=serve 自管）
5. parse 返回类型+dispatch 解构面全接线
6. cmdChat 早出分支（seat@host 拆段→startChatTui acpSsh 形）
7. startChatTui 签名 acpSsh 参+startOpts `backend:'acp-ssh'` 形

## 三、自测终读数

- **tsc 零错**（两轮修形后：parse 返回类型+dispatch 解构补面）+**build RC=0**（dist/cli.js 新形·发布即用态）
- 拒启两形终验正效（零参/单段 fail-closed）
- 白盒+t4b 套回归（上发读数承·零扰）
- 真连链路活体证（上发实锚承：initialize 握手活体回）

## 四、T4b 窗关系照守

本件=relay 客户端面提前施工（CEO mid-turn 令·拍照批）——T4b 其余面（全席深探循环化等）照窗不挤——**gated 解封注**：T4b 码面（bec4f92 含 display-history/replay-rejoin gated 件）已在包面随构建——解封批令已达（CEO minimal 批令 11:08）——执行面=SDE 排工照守。

## 使用依据

- CEO 批令（13:48 宿主接线拍照批·COS 路由）·SDE 接缝规格单+许可面确认·b10 现役形（cli.ts chat flags/负路径/兜底三律先例全同构）·bec4f92 包面（第 1 发）

next_agent: CEO（实连验收照命令行）+COS（转 BOD+CEO 双达）。
