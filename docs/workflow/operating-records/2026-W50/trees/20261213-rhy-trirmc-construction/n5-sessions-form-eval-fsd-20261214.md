# N5 卷·sessions 形勘定+移植评估（FSD·树二 N5·keeper 恒持 vs registry 快照）

- sourceOfTruth: 本卷（N5 防线域·sessions 形勘定+移植评估卷）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 勘定形: 源面码勘（TriRMC 移植面同源=T1③ e4c9f3c）

## 两形对照勘定

1. **keeper 形=恒持+快照混合形**（TriRMC seat-resident-keeper.ts 源面实锚）：
   - 恒持面：KEEPER_STARTED_AT 进程常量（L129）+`lastTurnAt Map`（L187·seat→末次 dispatch ISO 持续累积·B8② healthz 面）——进程内常驻态
   - 快照面：`seatsSnapshot()`（L199·每调用现算——roster 文件载入（loadRoster）+CIM 进程快照（L143·Windows 专形——CommandLine/CreationDate/WorkingSetSize 三字段·**非 win=null 如实**）+last_turn_at 恒持值投影=九字段行
   - 投影消费面：GET /seats 端点（L453-455·daemon healthz 拉取投影·writer_count CIM 双锚）
2. **registry 快照形**（app.ts 现役活面）：`/internal/v1/agents`=claude agents --json 每拍采集+buildRegistry 投影（registrySnapshot）——N2 复通活体实锚（count=15·r-duty-* 谱）

## 两形并存现势评估

1. **keeper 面=待起**（R2 常驻化窗铸·进程零拉起）——roster=文件形（roster.json 准入面·零进 roster 纪律=准入面照守）
2. **registry 面=现役活**（claude agents 采集·N2 count=15 实锚·probe 席张力面候窗读数）
3. **评估结论**：两形并存=功能分域形（keeper=健康防线面·roster 文件准入；registry=活体采集面·claude agents 真源）——**非互替形**（并注照守·R2 窗铸 keeper 后=双面活）

## CIM Linux 降级评估（移植面）

1. CIM=Windows 专形（WMI CIM_Processor——河源 Linux=null 如实降级形）——writer_count 双锚=Linux 面 null 形（writer_count 缺=degraded 汇总面影响候 R2 窗勘定）
2. Linux 替代源候选：/proc 扫描形（cmdline 匹配 claude 进程·CreationDate 换算 proc start 时戳——三重 AND 形同构）——候 R2 窗勘定（本笔零施工）

## 使用依据

- COO 树二开工令（N5·勘定+移植评估卷）+TriRMC seat-resident-keeper.ts 源面（T1③ e4c9f3c）+B8② 形（TriMLC dca3447 照）+N2 复通活体读数

—— 小全（FSD·m-fsd）·落卷时点锚=git commit 时戳
