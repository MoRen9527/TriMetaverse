# SDE 施工毕报卷 · DEM-037 W4 clear-executor 三步链（形 B=TOS 独立脚本宿主·CEO 20:39:49 批令施工面末件）

- sourceOfTruth: 本卷（W4 施工读数正身·2026-12-17 20:54:36+08 派工达起窗·现查 20:59:23+08·SDE 归口·架构验收候 CTO 关口）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 材料链: 勘定卷 21a3ec8d4（形 B 定谳）+联评卷 f9306730f（件一二三）+W1 定谳卷 45be819e0（DROP 替代形态+设计注四条）

## §一、施工位定形（v1 对象面如实划界）

- **形 B 承形**：TOS 独立脚本宿主（/srv/deploy/clear-executor/·systemd oneshot+timer·零 daemon 改造零在役面扰）
- **v1 对象面=TOS 本机承载会话（dsh v4 store·BOD 面 5 会话）**——四域席位扩面候 DEM-035 收敛归流（跨机 transcript 面非 TOS 可读·勘定卷「daemon 内嵌候收敛毕归流」承形）
- 回滚锚=独立进程卸载即回滚（unit disable+timer disable 现役态+脚本移除·daemon 零触）

## §二、要件六条逐条承形

| 要件 | 承形 |
|---|---|
| ①原子判据链四条件单轮一次过 | 一轮内快照定夺（idle/settle/N/ratio 四读齐→一次 verdict·禁分段行动）机械保障 ✓ |
| ②占比=替代形态 DROP 判据 | W1 四设计注全承：窗口径=三 input 面合计含 cache_read·POST 跨 attachment 行取最近 assistant·接缝型 PRE_UNAVAILABLE 跳过标记（防零值污染）·DROP 量级参考 87.3% 入注 |
| ③三步链 | 步1 归档=复制非移动 fail-closed（原名 session.v4.jsonl.zstd 保持·<sessionId>/ 归档区）+注册表登记（W2 机制复用）；步2 校验=单遍流式三查（存在→字节数≥原→sha256 全流等值·禁增量 hash·zstd 压缩形行数换字节尺寸如实注）；步3 clear=**gated stub**（--arm 后才发·发面=既有通道接线候 CTO 架构验收后启用·未验收态=意图行） |
| ④抓3 执行前复验 | TOS 机内 --resume 进程扫描白名单（纵深收口）·命中=中止 |
| ⑤DEFER 队列形 | 校验败→defer-queue.jsonl 留队列→COS 处置链人工接手（机械优先人工兜底）✓ |
| ⑥env 族跨机落位 | TCOS_COMPACT_CLEAR_THRESHOLD=3+TCOS_SUMMARY_RATIO_THRESHOLD=0.20 落 tcos.env（备份 bak-w4-clear-executor-<ts>·兜底三律配置化·脚本 env_threshold 读 env 优先/默认单点）✓ |

## §三、首跑读数（dry 真读数·5 会话全 hold=正确态）

| 会话 | lines | boundaries | idle | settle | 判 |
|---|---|---|---|---|---|
| 5b2829bf/b551715e/e4c5a278/49817beb/4c44ea37(BOD 1476 行) | 19-1476 | **0** | Y | Y | hold |

- settle=Y 修复录：首版读 bod-secret.env（无 CALLER 表）→改 tcos.env ceo token 机内提取→journal 在途面真查 ✓
- **双源第二源候勘挂账（核心发现）**：dsh v4 store **零 isCompactSummary/零 assistant usage 行**（边界与 usage 直读面不在 v4 形）——W1 卷「跨机/跨项目 transcript 结构同族性未勘」预言命中——判据链③④对 dsh v4 形=候双源第二源接线（勘定卷 双源形〔昨晚评估卷 a517eb4fe〕）——本窗如实划界不硬造
- unit 语法 systemd-analyze verify rc=0·timer disabled ✓（激活候 CTO 架构验收）

## §四、护栏三线对表

1. 跨机落位五护栏：落位≠生效（timer disabled·clear gated 双保险）✓·重启面四步（本轮零 daemon 触=零扰面）✓·值面零出机（transcript 内容零打印·token 机内提取）✓·fleet 属主（/srv/deploy/clear-executor fleet:755）✓·机位断言活体（TOS=勘定卷定谳位 ✓）
2. TOS 安全基线：新驻留面最小权限（User=fleet+UMask 0077）·值面零印·TOS 全机未审净注记随卷照录 ✓
3. 回滚锚：独立进程卸载即回滚·零 daemon 改造零在役面扰 ✓

## §五、CTO 关口移交面（架构验收）

- 验收基准=联评卷 f9306730f 件一二三（三道闸+原子判据链单轮一次过+fail-closed 链）+勘定卷 21a3ec8d4 形 B
- 交付物=clear-executor.py（/srv/deploy/clear-executor/ fleet 形）+unit/timer（disabled）+env 键族+本卷
- **验收后激活形**：①timer enable②--arm 发面接线（既有通道=relay WS ACP client 形候 TriCode 面）③dsh v4 双源第二源接线（判据链③④真值面）
- 挂账：dsh v4 双源第二源勘（核心）/域席扩面候 DEM-035 归流/发面 ACP client 候 TriCode

## §使用依据

- COO 派工（CEO 20:39:49 批令施工面末件·20:54）·三卷材料链（21a3ec8d4/f9306730f/45be819e0）·TOS 活体探针（dsh sessions 谱/session.v4 形/relay 18714 活性·值面零出机）
