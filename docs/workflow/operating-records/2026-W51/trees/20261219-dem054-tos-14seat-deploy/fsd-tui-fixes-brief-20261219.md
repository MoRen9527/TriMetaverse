# TUI 双小件毕报（实连快修+shift+enter）·FSD

> 两令面: ①CEO 实连报错 bug 快修令（COS 14:10·BOD 诊断形）②shift+enter 换行口谕（COS 14:25 小件快修形）
> 交付锚: TriCode `tui-acp-ssh-relay` 顶 **f1f591b**（cwd 快修）+**7291e9d**（shift+enter kitty enable）——dist 新面同步毕（junction 链照·TriRLC 面零重 build）

## 一、快修笔 f1f591b·session cwd 跨机映射（实连 -32602）

- **根因**：useAcpSession boot 段 cwd=process.cwd() 硬取——本机 Windows 客户端路径传 session/new/resume——TOS 侧校验拒（BOD 诊断机理对表成立承）。
- **修形**：options cwd 覆盖注入+acp-ssh 面缺省 **/srv/fleet**（host 侧路径·DEM-054 统一起点定谳形照·BOD 诊断「host 侧路径」向采）+SshTransportOptions cwd 字段（session params 面/remoteCwd=serve cd 面两义分立注记）。
- tsc 0+白盒回归绿+build OK（junction 链照 TriRLC 面零重 build）。

## 二、shift+enter 笔 7291e9d·kitty 协议 enable 序列

- **根因实锚**：kitty 键帧全链 parse 面**已备**（CSI_U_RE+decodeModifier+useCursorInput L91 key.shift 判别分支现役——multi-line split 面 L65 现形）——**唯一缺=enable 序列零发出**（终端不进 kitty 模式→shift+enter 发 \r 同形→key.shift 永不活）。
- **修形**：InputPipeline start 发 **CSI > 1u**（flags=1 disambiguate·支持终端 WT 1.22+ shift+enter CSI u 形 shift 判活——不支持终端零变化零破坏）+stop 配对 **CSI < u** 恢复（配对形）。
- 旁证面：MODIFY_OTHER_KEYS_RE 双协议备（Ghostty/tmux/xterm 形·ssh 面 TERM sniff miss 注现役已考虑）。
- 终读数：tsc 0+白盒回归绿+build OK。

## 三、CEO 实连命令行（两案验形）

```powershell
cd D:\Code\ai\TriRLC
node dist/cli.js chat --acp-ssh board@39.108.232.105
```

- **-32602 面验**：多轮对话真 LLM 往返（session/new cwd=/srv/fleet host 侧形——报错消）。
- **shift+enter 面验**：输入框 shift+enter=换行（多行输入）·Enter=发送照守——**WT 1.22+ 形生效**（kitty 协议支持·旧终端形零变化如实注）。
- **跨进程续话面**：TUI 内 session/list 自管入口→resume 接回（原 sessionId 续话）。

## 使用依据

- CEO 实连报错（COS 路由 14:10·BOD 诊断形）+shift+enter 口谕（COS 14:25）·SDE 接缝规格单·b10 现役形（useCursorInput L91 shift 判别+parse-keypress CSI_U_RE 全链）

next_agent: CEO（重连验收双案）+COS（双达转呈）。
