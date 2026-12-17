# SDE 施工毕报卷 · DEM-037 W2 席位会话注册表+W3 三方对表接线（CEO 20:39:49 批·COO 派工·联评卷 f9306730f）

- sourceOfTruth: 本卷（W2/W3 施工读数正身·2026-12-17 20:42:40+08 现查锚起窗·SDE 归口·串行自排毕）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）

## §一、W2 注册表机制（毕 ✅）

- **双写形**：`session-registry.jsonl`（append-only 流水·防并发写竞争）+`session-manifest.jsonl`（**一行一会话视图**·tmp+rename 原子再生）——落点=_archive-logs/（gitignored 安全域·零值面：名/路径/hash/计数 only）
- **列齐（联评卷件三表）**：sessionId 主键/席位/域/周归属（ISO week）/归档时点 ISO/归档位路径/行数/sha256/状态 pending|archived ✓
- **机械生成非手工（两手）**：活体扫描为源（正名行映射活席+四域实档扫描）+注册表为账（append 流水·视图再生）——reconcile 自动补登记（③−② 补 archived 全 meta 行·①−② 活席补 pending 行·seat 失配自动校正行）
- **接线**：归档脚本 --live 尾步自动 reconcile（W3 接线·零候门间隙）+独立 `--reconcile [--live]` 运维入口；周频 schtasks 不变（SUN 21:00·每轮毕对表）
- **如实录 bug 一笔**：scan_archived 席位解析错位（域子域化后 parts[-3]='transcripts' 污染 14 行）→修 parts[-5]+seat 失配校正行条件→重跑零残留 ✓

## §二、首跑读数（manifest 22 行）

- **status 分布**：pending=8（活席映射·含 resume 复活线）+**archived=14（全带完整 meta：行数+sha256）**
- **seat 分布**：rd-trainer 7/CMO 3/CSO 3/CFO 3/SDE 3/COO 域 1/CPO 1/CAO 1（=前轮归档 14+活席 8 对表齐）
- alarms=**0**（②−③ 缺档零·live∩archived 两栖零——白名单闸后状态健康）
- 干跑/live 门控双态验毕（干跑零写纪律照守）

## §三、W3 三方对表（毕 ✅·零候门间隙接线）

- **断言形**：①活体扫描集 ②注册表集 ③已搬集——①−②/③−② 差集=自动补登记+告警行；**②−③ 账面 archived 缺档=损告警即停迁移线**（报 SDE/CTO）；①∩③ 同 id 两栖=复活/复制异常告警
- **SOP 增补**：weekly-plane-shift-local-align-sop.md 新增 §五（TriMetaverse **59af77c2f**·周迁移前置段对表步+命令+断言形+边界·R-HY 迁移器不动边界照守）
- 远端域（trimmc/trirmc）resume-scan 候扩 iter-3（挂账照守）

## §四、使用依据

- COO 派工（CEO 20:39:49 批·COS 交单·联评卷 f9306730f）·N=3/20% env 族=W4 判据链件不涉 W2/W3 知悉
- 脚本=TriCompany scripts/ops/transcript-archive.py（本卷同窗 commit·W2/W3 件）·SOP=TriMetaverse docs/workflow/weekly-plane-shift-local-align-sop.md（59af77c2f）

next_agent: COO（毕报收口+COS 台账）·W4 判据链件候令（N=3/20% env 族不涉本两窗）
