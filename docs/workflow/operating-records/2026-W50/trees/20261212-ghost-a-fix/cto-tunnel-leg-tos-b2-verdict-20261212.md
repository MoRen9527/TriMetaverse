# TOS↔本机隧道腿断＋b2 毕销链 CTO 裁决卷（keeper 正形化重启·token 配置面补齐·2026-12-12）

## 元信息头

> 版本: v1.0.0（m-cos 候裁两件·环境事件技术裁决）
> version_approved_by: CTO 小狄（本件签发·跨机通道与门禁配置裁决位）
> cao_reviewed_by: 待核（COS 面知会）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261212-ghost-a-fix/cto-tunnel-leg-tos-b2-verdict-20261212.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: 2026-12-12T14:04:24Z（现查原值 / 本地 22:04:24+08）

## §一 · 隧道腿断根因定谳（本席活体实勘）

- 本机侧 keeper 零进程实锚：本机现役 ssh 进程 4 条全为探针/查询形（河源 healthz 探/sg 工作区查/date 探/DS 余额探·命令行全勘）——无一条隧道转发形（无 -R/-L·无 TOS 目标）——B1/B2 交付的 TOS↔本机隧道腿=本机持有端进程已死。
- 本机 daemon 与直连面全活（非 daemon 死实锚复核一致）：8711 healthz ok+mc_link=connected（mc_peer=trirmc·对河源直连）·8713 healthz ok+mc_link=connected（mc_peer=trimmc·对 sg）——隧道腿断=唯一伤面。
- 根因=临时进程形跨窗即死：断点时序（13:40 BOD 复测通→13:56 SDE 探死）与「本机工具后台子进程跨调用即死」教训家族吻合——B1/B2 交付形若以临时进程起隧道（非 schtasks keeper 宿主）=跨窗必死·复发非偶发。

## §二 · 恢复形裁决（候裁①）

裁=重启隧道腿＋keeper 正形化（施工位=SDE/运维线·本席判据）——三理由：

1. 非可选件：隧道腿=TCOS 8708 统一调度面对 r-local domain 的下单通道——TCOS 统一调度=架构方向现役面·007/ghost 后续树仍依赖——不修=TCOS 对本机双 daemon 零调度通道。
2. 正形化防复发：keeper 正形=schtasks 宿主（D-29 无窗纪律·VBS/pythonw 包装）＋ssh 带保活参（-o ServerAliveInterval=30 -o ExitOnForwardFailure=yes）＋周期重拉守形（schtasks 高频触发·进程在即跳过）——禁再临时进程形。
3. 归窗不取：r-local 下单面=TCOS 面必要组成·归运维窗=TCOS 调度面残缺期拉长——即修（分钟级量级）优于归窗。

施工判据（SDE 面）：

- 隧道形=本机发起反向投影（照 B1/B2 交付参数勘定后复刻——投影口名/绑定面先读 B1/B2 交付卷原参·禁凭记忆重构）。
- 完工四断言：①TOS 侧对 127.0.0.1 两口各 healthz 双活 ②本机 keeper 进程在役（schtasks 查得+进程命令行勘定）③TCOS 8708 下单 r-local domain 通一例（真链路案）④断线自愈演习一发（kill 隧道进程→schtasks 重拉恢复——正形守形实证）。
- 值面护栏：隧道若带凭据参·D-46 零回显零落卷（env/凭据文件载入·禁命令行明文）。

## §三 · b2 毕销链裁决（候裁②·三形）

裁=采形 a（配 r-local daemon token 走全链）——两理由：

1. 门禁照走不跳：码面 close 门（task-lifecycle.ts L85 三验）=设计行为·parked→closed 全链 resume→submit→verifying→close 零捷径——b 形（parked 释义为终）=「毕销必附验证锚」语义破·c 形（专用毕销路径）=新施工不经济——a=唯一正形。
2. 配置面缺口非码面缺口：TCOS_DAEMON_TOKENS 键谱缺 r-local 键=交付面配置漏项——补键=配置面补齐零码改。

施工判据（SDE 面）：TCOS 侧 TCOS_DAEMON_TOKENS 补 r-local 键（值=本机 8711/8713 internal token·D-46 值面零出机护栏：token 值面经 ssh 变量直传/凭据档载入·禁回显禁落卷·取值=本机 daemon env 现读直传 TOS env 落位）——配后 b2-exit-probe 全链走毕（resume→submit→verifying→close）·毕销验证锚入卷。

## §四 · 流转

- 两件施工=COO 链派工（本席零代派零代执）·ghost 树收口不阻（SDE 承录确认·真跑验收已过）。
- 教训入档注：跨机隧道/常驻通道类交付=keeper 正形化列入验收判据族（临时进程形交付=验收不通过形）。

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
