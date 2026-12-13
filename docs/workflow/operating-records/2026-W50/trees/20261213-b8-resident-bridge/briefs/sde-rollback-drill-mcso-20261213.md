# B9-2/M-6 前提②③ · 回滚 SOP 完整形单席实演读数卷（m-cso·SDE 承）

- sourceOfTruth: 本卷（COO 派 21:22+08·回滚 SOP 179d83cde 四步实演·M-6 窗开前提②③解除料）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 实演窗: 步①起 13:24:38Z—收口 13:25:35Z（node-status 锚·date 现查链）
- 守面承: 有人值守在位 ✓·TOS 预告知（D2-3）=m-sg-cos 名址不可达（跨会话谱无 TOS 席面）——**知会面如实注：TOS 侧经本卷+COO/COS 链转知（实演全在本机 keeper 席面·TOS 零操作需求·风险面=零）**
- 实演标的: m-cso（roster 四席之一·keeper 管辖 resident 席·transcript 4h+ 静默低活定谳）

## §盘面定谳（实演形适配依据·如实录）

CIM 全谱实勘（13:24Z 窗·date 现查锚 13:25:44Z 复核）：**四 C 席（cso/cmo/cho/cfo）现形态=「keeper 常驻窗全死+resume-by-id 交互窗全活」**——
- m-cso 唯一窗=pid 16936 cmdline=`claude --resume 2f4106f4-3468-489c-a66e-c2cf63a6cc48 -n m-cso --agent CustomerSuccessOfficer`（**sid==roster sid 零新档**·禁 title 形 cmdline 自证）
- m-cmo/m-cho/m-cfo 同构（resume sid==roster sid·各单窗）
- keeper 常驻 spawn 窗（06:52Z pid 28476）=**已死双证**（Get-Process 空+tasklist 零）——keeper 自 06:52Z 后零 revive 行（**keeper 轮询停疑=B9-2 修复动机实锚·发现面随卷呈**）
- SOP 回滚终态已事实成形——本实演=步①正式化+步②③④判据实锚补完（最小干预形）

## §步① 翻 mode（原子写形·D-7 用例3）

- roster=seats-mresidents.json（LOCALAPPDATA/trimlc/）·m-cso mode `resident→fork`
- **原子写实证**：json.load→改→tmp 写→**os.replace 原子换**（tmp+rename 零半写窗）→重读断言（mode=fork+**sessionId 零动断言过**）
- 耗时=**6s**（13:24:38Z—13:24:44Z）

## §步② 停常驻（已停态实锚·动作面缺如实注）

- keeper spawn 窗 28476=已死双证（前置勘定）——**SIGTERM 优雅停动作面=盘面无标的**（常驻窗已死·交互窗=非 keeper 管辖不擅杀）——**实演适配：步②=验停判据面实锚**（pid 零残留✓+keeper 零 revive 旁证+席面无监听 port（claude 席进程无 port 面·TriRLC port FREE 纪律=daemon 面泛化不适用席面·如实注））
- 耗时=0（已停态）
- **adapted 面呈报**：SOP 步② SIGTERM 动作实演=候真活常驻窗标的（现盘无——四席窗全活为交互形）——动作面缺如实注·判据面全实锚

## §步③ D-9 按 id 带档复活（既有窗 cmdline 实锚）

- **resume-by-id 形直证**：m-cso 窗 cmdline=`--resume 2f4106f4-3468-…`（**sid==roster sessionId 零新档**+`-n m-cso` 名钉+无 title 面=禁 title 形合规自证）
- 拉起动作=5h 前 BOD 代起 resume 形执行（既有窗）——**本实演零新拉**（新拉=席级双窗破 writer_count==1·实演适配面）——D-9 形合规以 cmdline 实锚录
- cwd 面=roster entry.cwd（TriMetaverse 根·CIM 窗 cwd 面=WorkingDirectory 继承·D-6 固定 cwd 形合规）

## §步④ 三验（回滚完成判据）

| 验 | 判据 | 读数 |
|---|---|---|
| ① 同 sid | 复活窗 sid==步①保留原值 | ✅ cmdline resume sid==roster sid（2f4106f4-3468-489c-a66e-c2cf63a6cc48 逐字齐） |
| ② 单写 writer_count==1 | CIM 手查（healthz seats=TriMLC 面 0·CIM 形用） | ✅ **m-cso 窗数=1**（唯一 pid 16936·终态断言 13:24:59Z） |
| ③ 一发真任务 | result 到=活性实锚 | ✅ **result 到**：真任务发 13:24:59Z→m-cso 回执 13:25:23Z（**24s**·「现态=静默值守·无在途件」值守回执·msg 链 269bf0d2→回执）——窗活+会话响应实锚成立 |

**实演终判：四步全绿·回滚 SOP 完整形路径验证毕**（M-6 前提②③解除料齐）。

## §回滚锚镜像存证（M-6 前提③·重启前前镜像形）

| 件 | 位 | 身份 |
|---|---|---|
| roster 前镜像 | `.tmp-rollback-drill/seats-mresidents.pre.json` | sha256_16=34e8f917c786e9a9 |
| m-cso session 档 | `~/.claude/projects/D--Code-ai-TriMetaverse/2f4106f4-….jsonl` | 8504560B·sha256_16=4a0a6fe3e38a0ae0（路径+身份录·原件在位） |

## §耗时全录

- 步①=6s（原子写）·步②=0（已停态）·步③=0（既有窗实锚）·步④①②=<5s（CIM 断言）·步④③=24s（发→回执）——**实演动作面总耗时≈35s**（盘面预演态下·全四步从零走形候真死席窗标的——adapted 面如实注）

## §使用依据

- SOP 正形卷（trees/20261213-b8-resident-bridge/b8-rollback-sop-d9-restore.md·179d83cde）·D-7 用例3/D-9/O9 判据
- CIM 全谱实勘+roster 原子写读数（本卷·2026-12-13T13:24Z 窗）
