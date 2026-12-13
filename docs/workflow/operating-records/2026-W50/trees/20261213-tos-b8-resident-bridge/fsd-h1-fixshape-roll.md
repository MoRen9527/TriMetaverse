# H-1 修形施工卷（甲形 carry-over 三钉+丙守卫随包·部署窗雷钉四步+probe 五连绿窗毕）

- **tree**: 20261213-tos-b8-resident-bridge（CTO 终裁 334bd83d8 甲形主修·施工+窗段 2026-12-13T14:17-14:54+08·落卷时点见尾戳）
- **operator**: FSD（小全·m-fsd）
- **码锚**: TriMLC **27ee48e**（+192/−8·build rc=0·13/13 案全绿）

## §一 · 码面（甲形主修+丙守卫随包·照裁三钉）

- **甲形（裁钉 1·2·3 照守）**：checkAndRevive **revive 完成确认后**（start ok+procs.has 面）——旧 dispatcher `drainForMigration()`（current 标 interrupted(process-exit) 同 msg_id·队列按原序提）→`dispatchers.delete`→`buildDispatcher` 新绑（pidOf 面）→`ingestMigrated`（**同 msg_id 重入队照 D1 原形**·journal migrate 逐条）——**exit→revive 窗口内投递不丢不拒**（旧 dispatcher 收面照旧·revive 后迁移）。
- **丙形守卫双层**：dispatch 面 pid 对表重建主守卫（G-4 收养/keeper 重启窗路径·journal+events pid-mismatch rebuild 面）+pump 写前 pid-mismatch 纵深（journal+件回队首候重建路径）。
- **语义面修两笔（施工实锚）**：①resolve 面 interrupted 分支零 map.set（未答件零回执——迁移重入队同 msg_id 零挡·D1 语义保真）②PendingTurn timer 字段+drain clearTimeout（event loop 挂 240s 实锚修·D-H1-2 面）。
- **迁移用例门三案（G-1 照守）**：D-H1-1 迁移面（旧队列件迁新+journal migrate）/D-H1-2 current 重入队（interrupted+accepted 面）/D-H1-3 丙守卫重建（pid mismatch→重建+migrated 行）——**13/13 案全绿**（文件行 cleanup 伪影如实注·案级全绿为准）。
- 回归：TriMLC 807/813（6 fail=既有六族·7→6 非增·REQ-018 转绿如实载）+TriRLC 731/733（2 fail=QA stub 族既有零涉）。

## §二 · 部署窗雷钉四步（K-1 双写高危窗照守·窗 ~30s 级）

| 步 | 读数 |
|---|---|
| 1. 窗前 pid 清点 | m-rdt=7288 ✓·**四席 pid 读数缺（agents 命令偶发空出面·如实录基线缺**——窗内现值补录（活体重探面） |
| 2. 窗内值守停投 | 投递零发（秒级窗） |
| 3. 拉起前杀净断言 | keeper node 23820 kill+四席 headless kill（pid 面已死「没找到」=**keeper 死带子随动实锚面勘正**（G-4 判读面活体勘——零残留断言=四席零行零进程 **PASS**） |
| 4. 新 keeper 拉起+单写断言 | v3 任务 Start→四席 **同 sid resume**（cso 28476/cmo 19552/cho 16740/cfo 27652·**每席 1 pid 单写 ✓**）·m-rdt=7288 零触对照 ✓ |

**窗面勘正如实**：①agents 命令偶发空出面（窗前基线读数缺·活体重探补录形）②「Windows 父退不带走子」G-4 判读=**keeper node（pyw 包装面）杀带 claude 子随动实测**（四席 pid kill 面没找到+进程谱 0——判读面活体勘差异如实载·K-1 窗险=低走形仍照守）。

## §三 · probe 五连绿（窗毕判据）+probe 三读数（cso 悬置解除锚）

- **五席五连绿**：四席 daemon 202 `delivered_resident:true`×4→**result WAVE2-OK×4**（cso 14s 回·cmo 人格面自然语含 WAVE2）+m-rdt 旧链 fork probe **RDT-PROBE-OK 23s**——**窗毕 ✓**。
- **probe 三读数（cso 悬置解除锚·修前=绑死 23996 零 result）**：①HTTP 202 accepted ✓ ②journal sent 行（06:53:01.971Z）✓ ③**新进程 stdin 流面实证=result WAVE2-OK 到（06:53:15.659Z·session_id=2f4106f4=新 proc 28476 域对表）**——**黑洞消实锚** ✓。
- **挂件复验=零**（全谱终态面·含 cfo 值席双件自然收口行）。

## §四 · TOS face 000 分界勘定形（随卷候段·非本批施工面）

照裁卷 §三三步实勘单如实转录：TOS 侧 8708 监听面/云面安全组 8708 入方向 sg 出口段（**最可能=安全组白名单差集**·判读预置照纳）/路由面（18708 隧道腿 vs 公网面核实）——TOS 机/sg 侧操作归 BOD 域·判据候派实勘读数定形。

—— 小全（FSD·m-fsd·H-1 修形主刀）·落卷时点=2026-12-13T14:54:46+0800（date 现查原值）
