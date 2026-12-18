# DEM-041 B1 整批毕报终发·令三对表+令四挂账勘（FSD）

> 窗令: COO 令三+令四并窗（CEO 18:08:58 口谕·18:10 交单·18 后窗合规）| 卷签: date 现查见 commit
> 交付锚: TriRLC `dem041-b1-dual-write` 顶 aa1ceb6（码面）+本卷（对表+勘定终形）| 树: 20261218-dem041-session-log-align

## 一、令三·双写一致性对表（验收锚①全绿）

- **gate on 重启链毕**（雷钉四步照守：pid 6340==6340 对表→shutdown token 门 HTTP 200→PORT_FREE→CLI start --port 8711 冷启 pid 46332 healthz ok）——TRILC_PORT User 块残留撤（令四破案面·详见 §二）+ENABLE=1 User 块落（双保险=CLI --port 参数压）。
- **jsonl 落位大爆发实锚**：session-logs/D--Code-ai-trirlc-repo/ 31 文件（heartbeat 会话族每拍一会话一文件·jsonl per-session 形照设计）——**gate on 全链通实锚**（daemon→Sink 桥→writer→append 全通）。
- **验收锚①=全绿**（抽样最新会话 hb_default-heartbeat_mxst11g6 四面对表）：
  | 对照面 | jsonl | sqlite | 等值 |
  |---|---|---|---|
  | user content | 'Periodic heartbeat check...' | 同串 | **✓** |
  | assistant content | 'Heartbeat completed' | 同串 | **✓** |
  | status 事件↔sessions.status | completed | completed | **✓** |
  | message_count↔消息事件数 | 2 | 2 | **✓** |
- 事件形完整：session_meta(created)→user→assistant→session_meta(status)——append-only 序保真。
- **验收锚②=writer 面自证绿**（jsonl 可解析+事件序完整）——「被读取链消费」面=批 2 建读取链后复验（如实注）。
- **落位首验观察项 a=定谳 dataDir 主面**（AppData/Local/trirlc/session-logs——per-project .tricompany-cognition 零触·条款不触发 ✓）。
- slug 形如实注：D--Code-ai-trirlc-repo（daemon cwd 实值=trirlc-repo 目录派生——分桶=cwd 派生照设计·daemon cwd 面=CLI start fork 形实值如实载）。

## 二、令四·8713 两挂账勘毕（进程身份四勘形照守）

1. **TRILC_PORT User 块残留疑=实锚破案**：User 块 TRILC_PORT=**8713**（残留直读命中）——发 3 crash 机理=Start-Process 子进程 env 合成含 User 块→TRILC_PORT=8713 压缺省→daemon 起错口撞 TriMLC→EADDRINUSE crash——**残留已撤**（清根·缺省 8711 零行为变化）+CLI --port 8711 参数双保险——发 2/发 3 差异面=会话链 env 快照时点差（如实注推定限界·核心机理已实锚）。
2. **8713 占位方身份四勘形**：healthz=**service=trimlc**（活体实锚·禁推定毕）+LISTEN pid 27644+parent 24984=**cmd.exe ALIVE**（TriMLC keeper=cmd 包装形·cmd/bin 面零读=CIM 权限面如实注）。
3. **watchdog 旁证缺位勘**：TriRLC CLI start 形=零 watchdog 面（TriMLC=cmd keeper 形对照）——旁证面缺位=TriRLC keeper 形候统一窗（非阻塞·照录）。

## 三、批 1 走线终态

- **码面段毕**（aa1ceb6·第 1 发）+**试跑 face 对表毕**（本卷·验收锚①全绿+②自证绿）——**批 1 整批毕**。
- **批 2 施工门=开**（批 1 验收锚全绿·依赖序照任务书——全链回归批候派/续走）。
- 残留技术债标记：①cron 链 jsonl 断点（本窗 cron 会话 jsonl 零落·heartbeat 链通——链差面候勘〔cron 会话=cli 子进程账疑·批 2 面〕）②heartbeat 高频拍文件堆积（jsonl per-session 形 31 文件/拍窗——滚动清理面=批 4 归档联动）③8713 谜残留面（TRILC_PORT 撤后复发观察·勘窗随批 2 面自然覆盖）。

## 使用依据

- 窗令 COO 令三+令四并窗（CEO 18:08:58 口谕）·任务书 charter-dem041-B1-dual-write-trial.md·认裁卷 e6c27fdb6·T1 卷 f26b0798f·精勘卷 115552266·第 1/2 发毕报卷

next_agent: COO（批 2 排工面）+BOD/CEO（双达终发转呈）。
