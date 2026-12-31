# FSD 0.9.23 patch 双修毕报（fsd-1622-hotfix·红检级速回）

- 时刻面：2026-12-31 午窗（UTC+8）·令源=CTO 红检急修令（§1622·根因 BOD 卷定谳承接）
- tip=91c3d18（bump 0.9.22→0.9.23 随窗·origin GitHub+sg-server 双腿推成验真 ls-remote——GitHub 本拍零断连）

## 双修实现（daemon.ts+41/-5·~70 行照令域）

- **急修 A=seen 持久化**：loadSeen/persistSeen 基元（落盘 JSON restart 载入·SEEN_PERSIST_MAX=4000 cap FIFO 防无限涨·非法/缺文件零载零炸降级）——poll onSeenAdd 回调（**add 即持久化**·崩安最大化·200 重放=200 小写可容 io 如实注）+ws 通道 add 即 persist——deps.seenPath 注入缝（白盒直测形·缺省 os.tmpdir()/council-acp-<feedSeat>-seen.json）
- **急修 B=bootAt 时间戳窗**：runCouncilPollOnce 候选滤加 created_at>bootAt（ISO 字典序=时序·历史零重放独立止血面）——零 created_at 件照入（真新件后到必带）·缺省零滤（现役测试案零破）
- **A+B 双保险**（兜底单调可探照令）：A 持久化 2s 窗零面=B 独立堵死·堵件零 seen 记（cap 节约形·真 daemon 恒传 bootAt 零现如实注）

## 门禁三断言读数

1. **restart→零重放断言 ✓**：CA-J3（历史 200 面全谱构造+seen 基线载入+bootAt 窗→零喂零 prompt——A+B 组合堵死实锚）
2. **seen 持久化断言 ✓**：CA-J2（roundtrip+cap FIFO 旧头裁尾留+非法/缺文件降级+onSeenAdd add 即回调面）
3. **现役链零回归+全量 ✓**：CA-J1（bootAt 两态+缺省面语义实锚）·council-acp 族 **22/22**·全量 **983 面 978/5**（既有族五名恒态零新增·净增 CA-J 三案）·tsc RC 0

## 技术债务标记

- seen 持久化=即写形（io 写放大 200×~120KB 突发可容·批写节流候选窗）
- bootAt 堵件零 seen 记=cap 节约形（真 daemon 恒传零现·缺省面语义 CA-J1 实锚）
- 持久化文件=os.tmpdir()（tmp 清理面=seen 基线重建→bootAt 窗兜底·零功能损失如实注）

## 候令面

- CTO 门审（patch 红检即发形）·SDE 推装随令（0.9.23 dist 构件=91c3d18·TABLET 位+TCOS daemon 面）·restart 后零重放活体验收=推装毕 daemon restart 读数随窗
