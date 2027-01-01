# SDE 推装记录 0930：TABLET thc 0.9.34（工④ wss 工厂+工⑤ 卡形）一次装+直连 101 双锚

> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W53/sde-0930-thc0934-wssfactory-direct101-20270102.md
> syncMode: 部署收口记录（静态归档·不回写）
> lastSyncedAt: 2027-01-02T01:40:16+08:00

- 执行席：SDE（m-sde）
- 令链：FSD 工④⑤交接（01:35·CTO 双 ACCEPTED·tip=e140e73）→ BOD 推装令（01:36·三行随件+cert 副本 BOD 已预置）
- 窗时刻：01:35 受令 → 01:40 推装+双锚收针（约 5min）
- 版本谱一次装：0.9.31 渲染修形线 / 0.9.32 thc seat / 0.9.33 wss 建连工厂（7d274e8·undici 显式 dispatcher）/ 0.9.34 卡片形（e140e73·● 符号态+缩进卡）——CTO 裁阶梯装无必要

## 推装面（TABLET=本机宿主 TABLET-0BGCRCP5）

- 工件身份链：HEAD=e140e73（01:33:30）·src 脏差=0（非 bak 行）·dist 全族 01:31:30=commit 前纯构建·pkg=0.9.34·stage 快照（/d/Code/ai/.sde-worktrees/stage-thc-0934-e140e73/·149 文件）先于安装
- **依赖漂移捕获（本窗关键判据）**：0.9.33 新增 `"undici": "6.29.2"`——overlay 拷贝不足，全局包补 undici：npm 自装（deps={} 自含零传递依赖·单目录落位 trirlc/node_modules/undici·既有 file: junction 族零动）
- 安装差量：overlay dist+pkg+README（147 文件 dist）+undici 落位
- 回滚锚：trirlc.bak-0.9.32-20270102（pkg 0.9.32+README+dist 147 文件）+undici 单目录摘除即回 0.9.32 形
- 过渡窗注记（如实）：overlay 后 undici 落位前 thc 全命令砖化（thc-meeting.js 顶层 import undici·ERR_MODULE_NOT_FOUND）——窗内数分钟·零进程在跑·无消费面影响

## 完工探针（BOD 三项全在）

- `thc --version`=**0.9.34** ✓（解砖后首读数）
- renderChunkFinal 接线探针=在装（thc-meeting-tui.js=2 处/thc-meeting.js=1 处）✓
- wss 工厂分支探针=词面在装（undici|dispatcher：tui=2 处/meeting=9 处）+ **装后真件直调双面**（见下）
- 旁证族：thc seat --list 动作集读数照常（0.9.32 线无损）·stage↔installed diff 全等 ·require.resolve('undici') 自 cli 语境命中

## 工④ 三行增配

- ①cert 副本：BOD 已预置 D:\Code\ai\.thc-seat\wss-cert.pem——本席 sha256 对表 TCOS 真源（baafa9c7…双侧逐字节等）→ **核验后沿用零重拷**
- ②THC_TUI_WSS_CA=D:\Code\ai\.thc-seat\wss-cert.pem → registry User env 落位 ✓（新壳生效·D-03 env 快照族照守）
- ③TUI 重启窗=CEO supreme 复测窗（BOD 知会 CEO 形·本窗零进程在跑实探）

## 双终验锚读数（真机直连·装后真件 createMeetingWebSocket 直调）

- **FACE-A（wss+CA 真机直连）**：`wss://39.108.232.105:8709/v1/council/ws?caller=tui&token=<表值>`+caPath=cert → **OPENED（101-equivalent·undici dispatcher 分支）** → 4.5s 保持帧观察（frames=0·council ws=事件推送形静默属正常）→ 主动断线止 **code=1000 wasClean=true** ✓
- **FACE-B（零 CA fail-closed 面）**：同 URL 零 caPath → 一次性可读注（`[tcos] wss 面零 CA 配置…自签证书必拒`）+ onerror non-101 拒 ✓（工厂三岔分支 ws/wss+CA/wss 零 CA 全验证）
- token 值面纪律：经 ssh 通道直落本地档（caller-tokens-tcos.envline·1034B），会话面零出值，探针机内内存读 ✓
- 探针勘误（如实入档）：首打双面同倒——工厂吃 `opts.caPath` 参数、`THC_TUI_WSS_CA` env 读取在 TUI 层（tui→opts 传参形）；裸调工厂=必落零 CA 分支。修 caPath 显式传参后 FACE-A 过锚——**工艺注记：直调工厂探针须传 opts.caPath，env 形仅 TUI 运行时生效**

## 候窗面（BOD 知会 CEO 三窗复测）

1. wss 直连 101 锚（本席探针已过·CEO TUI 实窗复测=1006 应转 101 观感）
2. 工⑤卡片观感手测（● 三态+缩进卡·TD-F7 取舍候观感调）
3. thc seat 全链调用侧（0.9.32 窗须知沿用：新壳+token 档 D:\Code\ai\.thc-seat\seat-tokens.json）

## 使用依据

- FSD 工④⑤交接（01:35）+BOD 推装令（01:36·三行随件+§1692 cert 预置）
- TriRLC 7d274e8/e140e73 commit 谱+dist/cli/thc-meeting.js 工厂段词面（659-698 行实读）
- 前窗基线：sde-0929 三件一窗记录（0.9.32 在装形+TCOS 8709 三确认绿+SG 已开活探 OPEN）
- 纪律：D-03/D-13/D-46/D-94·restart-window-completion-criteria·D-47 时间闸（首写 lastSyncedAt 推算值被闸拦·现查真值粘贴重写——闸面工作实证）
