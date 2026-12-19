# TOS BOD 宿主换自研 cli · 可行性求证毕报（试装形·非生产切换）

- **sourceOfTruth**: 本件=SDE 执 CEO 21:22:33 可行性求证令（归口 SDE·试装非生产切换·CEO 验收面）；D-24 断言=TOS 39.108.232.105 fleet@ 实探
- **syncMode**: 树协议落卷（毕报经 COS 回 BOD 呈 CEO）
- **lastSyncedAt**: 卷面时戳锚=git commit 时戳（D-47 正形）

## 一·部署形成立（面①毕）

- **双仓分支落 TOS+build 通**：TriRLC dem054-tui-ssh-entry（87b73a3·cli 接线形）+TriCode tui-acp-ssh-relay（96c86ee8 顶=FSD 线后①构件 dispatch-bridge via=trimlc notify 两段通道在链——bec4f92 祖先链实证）——**双仓 npm install（Linux 原生修形：Windows node_modules 混形勘出清除）+双 build 通**（TriCode dist 新面 ssh-transport.js 落 ✓；TriRLC dist/cli.js 落——**TS2307 toolbus 缺如实注**（@tricompany/local-runtime=TOS 无仓——acp-ssh 链非 toolbus 依赖域·daemon 链缺=缺口清单载）。
- 分支 sg 发布面=我面代推（TriRLC dem054 分支 sg bare 零有→推+TriCode 加 sg-server remote 推——**FSD 知会随毕报**）。

## 二·接线形成立+冒烟三面（面②③毕·三面绿）

- **acp-ssh 形=零 daemon 依赖铁锚**（cli.ts:547 acpSshArg 早退直进 TUI·daemon 硬前置跳过——TOS 8711 被 -R 占=零冲突面实证）。
- **boot 链**：TUI 渲染起（TriCade v0.4.0·backend=acp 面·cwd TriRLC 状态条 ✓）
- **历史接续**：「正在加载历史聊天…」态面活（TOS 空档新形如实注——历史接续=空档 boot 基线）
- **加载态三修**：TriCode tui-acp-ssh-relay HEAD 祖先链实证（a2853ff/2e8e1bc/0d89d3c 三修=TriCode 面非 TriRLC——定位勘正随录）·本机 dist 已含（重建扫平）·TOS dist 同源 build 含。

## 三·LLM 往返面=-32603 缺口（TUI 链·FSD 码面域如实载）

- **现象**：TUI 单句提交→`Error: rpc error -32603: Internal error`（帧链通到 session/prompt·serve 侧 internal）——**本机复刻同形**（本机 cli→ssh→TOS serve 同 -32603·零环境差实证）。
- **静态帧形全排除**（逐复刻全通）：session/new {cwd,mcpServers} 形✓／prompt 单 text 块形✓／session cwd 形✓／进程 cwd≠session cwd 形✓／clientInfo 形✓／history 先调形✓——**python 重放同形全绿族**（acp-chat 全绿+五连复刻 end_turn）。
- **定谳**：缺口=**TUI 运行时面**（非静态帧形非环境非 serve 端——FSD 码面域·session 生命周期/并发/流处理面候 FSD 勘——-32603=serve 内部归集错（stderr 零错栈实证·内部 try-catch 归集形）。
- **对照铁证**：acp-chat.py（同 serve 同 profile 同单句形）=全绿族——**差=TUI 码面运行时**。

## 四·并存+回滚（面④毕）

- **dsh cli 现役零冲突**：独立命令形（acp-chat/直跑 dsh22 vs cli chat --acp-ssh）+独立树（acp-pool/TriRLC·TriCode 检出）+零现役面触碰（dsh22-current 符链/15 profiles/池树零动）——**并存实证**（冒烟期间 acp-chat 面零扰）。
- **回滚=换回 dsh cli 即净**：自研 cli=试装驻留（TriRLC/TriCode 检出+dist=只读实勘位延伸 build 面）——回滚=零动作（dsh cli 现役形从未切换——**试装=并存验证形非切换形**·换回=语义零动作）。

## 五·可行性结论+缺口清单（CEO 验收面）

- **结论：部分成立**——宿主接线形成立（部署+boot 链+加载态+环回 transport 三面绿）·**LLM 往返面=TUI 链 -32603 缺口候 FSD 码面修**（修毕=全绿可切换面；修前=**dsh cli 现役形照役**·生产切换零动作照守）。
- **缺口清单**：①TUI 运行时 -32603（FSD 域·定位面收窄实锚随卷——静态面全排除·复刻五连全通）②TriRLC TS2307 toolbus 跨仓缺（TOS 无 TriLocalRuntime 仓——daemon 链依赖·acp-ssh 链不涉·如实注）③Windows node_modules 混形（TOS 仓历史检出混形——npm install 原生修形已落）。
- **试装=并存验证形非生产切换**（④照守·CEO 验收面零生产动作）。
