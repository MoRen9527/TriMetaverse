# SDE 施工收口卷 · 三令（河源直连删绕行+归档周频并周迁移前置+TUI 分析文档）（CEO 2026-12-16 23:19:45 口谕·BOD 三令）

- sourceOfTruth: 本卷（①②施工读数正身+③呈阅卷指针·2026-12-16 23:21:45+08 施工窗起·date 现查原值）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）

## §一、①河源直连实勘+删绕行（毕 ✅）

- **实勘**：R-HY 直连 5/5 全 PASS（15s 隔频连批·零限流零超时——历史限 IP 教训=高频连触发；现役用量=日 cron 1-2 连+偶发运维，低于触发频率两数量级）→ **直连形在役**
- **删谱 4 处 -J 形全删**（先实勘后删照令）：①transcript-archive.py trirmc argv（-J root@M-SG 删·直连 R-HY-8.155.54.79）②liveness-probes.ps1 L94 远程 healthz 探针（-J sg-ecs-server 删·rmc/mmc 双目标均直连形）③liveness-probes.ps1 L140 LP-04 DS 余额探针（直连 R-HY）④check-seat-dispatchable.ps1 L15（直连 R-HY）
- **不涉面如实注**：R4 隧道（bod-tcos-tunnel-rhy·daemon 口反向隧道非 ssh jump）+bod-dsh-tunnel keeper——非 -J 绕行形·照役不动
- **自检链**：PS Parser parse OK×2+py_compile OK+**直连形功能实证**（check-seat-dispatchable -SelfTest 全链走直连·河源 registry 真读：NEG1 name_not_registered=registry 可达 ✓·NEG2 resumable 态读数 ✓）+残留 -J grep 零 ✓
- **commit**：TriCompany dev=66b1fc3 后续笔（本卷同窗推）

## §二、②归档频次改每周+并入周迁移前置（毕 ✅）

- **排程改形**：TCOS-TranscriptArchive 日频（04:30）→**周频 SUN 21:00**（Next Run=2026-12-20 21:00·Ready Enabled·PowerShell 通道注册绕 MSYS 坑）——周迁移=周日 23:50 河源 TriRMC cron，归档前置位留 2.75h 缓冲
- **周期语义**：周归档捕获前周死会话（restart 23:50 杀席→transcript 停增→次周 SUN 21:00 归档·age≥8h 阈值自然满足）；两段式 notice（24h 通知期）与周频兼容（notice 周内到期·同 run 或次 run 归档）
- **周迁移前置序列表（定形·两类）**：

| 序 | 件 | 类 | 执行形 |
|---|---|---|---|
| 1 | transcript 四域归档 | 自动 | TCOS-TranscriptArchive（SUN 21:00·SDE 脚本·notice/veto 流转自辖） |
| 2 | 需求池评审 | 自动+CEO 手动 | 需求池单备妥→CEO 逐条过（时点=前置段内 CEO 排） |
| … | 后续周件候补位 | （各席提报经 COS→CEO 批入列） | 序列表随批扩 |

## §三、③TUI per-seat 分析文档（毕 ✅·呈 CEO·批前零动工）

- 呈阅卷=同树 `sde-tui-perseat-analysis-ceo-20261216.md`（四块①通道②relay 泛化③TUI 连接形④TOS 启席面·各含现势/依赖/工作量估/路线建议/风险）
- 总路线建议=**①A 客户端化+②relay 泛化+③TUI 接线+④TOS 不启席**·分两窗（窗1=③TUI 接线 1-2 天·窗2=②relay 泛化 2-4 天走 CTO 窗裁+灰度）
- 实勘新证：bod-relay=**active+enabled（M-6 已激活）**·tcos-bod 8709=inactive 退役 standby·CEO TUI=TriRLC cli.js chat --bod→ws 18714 relay（bod-chat=bash wrapper·python 复刻件已归档）·attach 后端活体六断言 PASS 在档

## §使用依据

- BOD 三令（CEO 23:19:45 口谕）·R-HY 直连 5 连实勘+SelfTest 活体·b10 卷族四件+relay-server.ts 源面·TOS 活体探针（23:25 窗）
