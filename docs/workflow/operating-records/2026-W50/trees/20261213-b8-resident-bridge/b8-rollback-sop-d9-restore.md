# B8 常驻席回滚 SOP·D-9 带档复活步正形（W2-0③ 门禁修复线·FSD 供形·实演 SDE 线）

- sourceOfTruth: 本卷（B8 门禁修复线③·回滚 SOP 补 D-9 带档复活步正形完整形）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源: BOD 门禁修复令（CTO D5 v2 六条余项+COO 补条③）·D2-10 承办分工（单席实演记耗时=SDE 线·本卷=正形供形+实演配合）
- D-9 正形参照: resume-by-title 跨项目目录同名歧义纪律（fork 标题污染→重启断链教训族·带档复活=按 id 形）

## 回滚 SOP 正形·完整四步（常驻席回滚 keeper→fork 交互形）

**前置锚**：roster=seats-mresidents.json（TRIMLC_DATA_DIR 面）·sessionStore=roster seats[].sessionId（keeper 属主持有面）·零数据丢形=sessionId 保持原值零改。

### 步① 翻 mode（roster 面原子写形）

- seats-mresidents.json 目标席 `mode: "resident"→"fork"`（**D-7 用例3 原子写形照守**：tmp+rename 零半写窗·禁 writeFileSync 直写）。
- **sessionId 字段零动**（带档复活前提——会话 id 保持 keeper 交接面原值）。

### 步② 停常驻（keeper 席面优雅停）

- keeper SIGTERM 优雅停（O9 形：stdin end→journal/log flush→退·禁硬杀丢档）——或单席停=keeper /deliver 面零投递+目标席进程 SIGTERM（stdin end 先形）。
- 验停：进程零残留（pid 活体探·端口面零监听）——**停后验窗=port FREE**（TriRLC daemon 重启纪律同源）。

### 步③ D-9 按 id 带档复活（fork 交互形拉起）

- `claude --resume <sessionId>` **按 id 形**（D-9 正形——**禁按 title 形**：resume-by-title 跨项目目录同名歧义=弹选择器根因实锚·fork 派生标题污染族教训承）。
- 拉起 cwd=roster entry.cwd（D-6 固定 cwd 面）·--permission-mode 照 roster entry 显式面（缺省不传照 D-6）。

### 步④ 三验（回滚完成判据）

1. **验同 sid**：复活会话 sessionId==步① 保留原值（--resume 按 id 面自证·零新档）。
2. **验单写**：writer_count==1（healthz seats 九字段面〔B8② dca3447·CIM 双锚判据〕或 CIM 手查三重 AND 形）——双写=M-1 红线破面立回。
3. **验一发真任务**：真任务一发到席（fork 面·非 keeper 链）——result 到=交互形活性实锚（零真任务零完成判据照 restart-window-completion-criteria 纪律）。

## 实演配合注（D2-10）

- 单席实演记耗时=SDE 线承办（本卷供形·实演窗候 SDE 节律）——实演读数（四步耗时/坑面）回填本卷附段候实演毕。
- 回退锚形照 BOD 窗令八项检查单（D2-3）——本 SOP=回滚路径正形·窗令主测面另列。

### 【实演读数回填·2026-12-13T13:24Z 面（M-6 前提②③窗·SDE）】

- 标的=m-cso·**总耗时≈35s**（步①原子写 6s+步②已停态 0+步③既有窗 cmdline 实锚 0+步④三验含真任务 24s 回执）
- 全四步从零走形候真死席窗标的（盘面预演态适配面·adapted 注=步② SIGTERM 动作面/步③新拉面盘面无标的·判据面全实锚）
- 读数卷=trees/20261213-b8-resident-bridge/briefs/sde-rollback-drill-mcso-20261213.md（43b25cb9a）

## 使用依据

- BOD 门禁修复令③+CTO D5 v2+D-9 resume-by-id 纪律（resume-title 跨项目歧义教训族）+D-7 用例3 原子写形+O9 优雅停形+B8② healthz 九字段（TriMLC dca3447）+D2-10/D2-3 承

—— 小全（FSD·m-fsd）·落卷时点锚=git commit 时戳（date 现查 2026-12-13T13:03:06Z·零手打）
