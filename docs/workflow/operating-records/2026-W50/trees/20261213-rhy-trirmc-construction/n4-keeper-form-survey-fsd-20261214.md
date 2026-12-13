# N4 卷·R 面常驻化 keeper 形移植勘定（FSD·树二 N4·零击实锚+施工候裁单）

- sourceOfTruth: 本卷（N4 防线域·TriRLC CLI seat-sessions 形勘定·先勘定后施工候裁形照守）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 勘定形: 源面码勘（零施工·施工面候 COS 裁勿直改照守）

## 勘定实锚

1. **TriRLC CLI 零 seat-sessions 形（零击实锚）**：TriRLC src/cli.ts grep `seat-sessions|seat_sessions`=零命中——TriRLC CLI 面**不存在** seat-sessions 命令形（B8 门禁余项勘定结论=TriRLC CLI 零此形）。
2. **TriMLC keeper 形已移植 TriRMC 源面（T1③ 在链）**：TriRMC src/orchestration/seat-resident-keeper.ts+resident-dispatch.ts=T1③（e4c9f3c）双文件自足面复制（TriMLC dca3447 形照·rosterPath 键适配 TRIRMC_DATA_DIR·缺省 /srv/fleet/TriRMC/data 河源布局形）——**源面在·bin 落位=N3 已毕**（de7be47f 含 seats 段）。
3. **keeper 进程面=零拉起**（R2 常驻化窗候）——healthz seats 段=keeper 不可达=null 形（fail-soft 零阻主面·T1③ 形照）——活体读数=候 restart+keeper 拉起后验。

## 施工候裁单（候 COS 裁·本笔零施工）

1. **R2 常驻化窗面**：keeper 进程拉起形（systemd 单元/keeper 启动器）=R2 窗 agenda 候排——拉起=现役 daemon 面涉（雷钉面）——候窗令。
2. **TriRLC CLI seat-sessions 候铸形**：TriRLC CLI 面补 seat-sessions 命令（B8 门禁余项收口形）——候 COS 裁（本面零直改照守）。
3. **writer_count CIM Linux 降级面**（N5 交叉注）：河源=Linux——CIM 快照=null 如实降级（Windows 专形）——Linux 替代源（/proc 扫描/psproc 形）候 R2 窗勘定。

## 使用依据

- COO 树二开工令（N4·先勘定后施工候裁形）+TriRLC src/cli.ts 零击勘+T1③ 移植源面+TriMLC dca3447 形照

—— 小全（FSD·m-fsd）·落卷时点锚=git commit 时戳
