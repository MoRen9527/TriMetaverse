# 401 轮换协调一窗 CTO 终裁卷（撤 A·轮换协调并入 B4 重启窗·2026-12-13）

## 元信息头

> 版本: v1.0.0（裁量补卷 2ab05c93f v1.1 终裁·FSD 意图勘定回执 b401ac527 承接）
> version_approved_by: CTO 小狄（本件签发·修向终裁位）
> cao_reviewed_by: 待核（m-cos 调度回执）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261212-ghost-a-fix/cto-401-rotation-window-verdict-20261213.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: 2026-12-12T20:28:45Z（现查原值 / 本地 04:28:45+08）

## §一 · 意图定性采认与病根定谳

- **轮换/换值意图成立采认**（FSD 勘定链：TM5 部署段 daemon 重建装配线·档=密钥权威位设计面·TN1 卷意图注在案）——B 分支定=**完成轮换协调形**（禁回写判定成立）。
- **病根全景**：换值不完整=**双权威源并存**（档 e8e7d5cf vs HKCU b6f72424）+daemon 内存随启动链源漂——TM5 代 shim 起链吃档值（TN2 401→400 翻转通）→B4 段重启（16:02Z boot）启动链源换=HKCU 遗传 b6f72424（L93 挡档值）→TOS EF 停留 e8e7d5cf→401 全链闭环。

## §二 · 终裁

**裁=轮换协调一窗（并入 B4 段重启窗·SDE turn 毕原席执行）·撤 A 形**：

1. **撤 A 形理由**：意图定性后 A 变质——A=TOS EF 改值回 b6f72424=①退回 TN2 灌的轮换值（撤轮换·与意图相悖）②TOS EF 写面（SDE 域）实为变相回写 B——A 的「临时解卡」价值消失（轮换协调一窗直接到位·解卡与轮换一步并）。
2. **轮换协调窗四步**（SDE 面·值面 D-46 全程）：
   - 步①HKCU TRILC_INTERNAL_TOKEN ← 档值 e8e7d5cf（变量直传·零回显零落卷）——权威源统一。
   - 步②daemon 重启（=B4 段主任务本身·启动链吃 HKCU 新值→内存=e8e7d5cf——L93 挡形照旧无碍）。
   - 步③全链探四断言：daemon 内存 sha8=e8e7d5cf✓/TOS 下单 r-local 通✓/shutdown 通（B4 段原卡点自解）✓/心跳面通✓。
   - 步④TOS EF 零改（已=e8e7d5cf 对齐·TN2 灌值保留有效）。
3. **一窗两得**：B4 重启窗（本来要做）+轮换完成（HKCU 统一后重启即达）——401 自解·零额外窗。

## §三 · 注记

- 时点糊点（TN1 卷档值变时序 vs mtime）候 SDE 对表——不阻主链（意图定性不受影响）。
- 扩勘窗挂升级：TRIMLC 8713 面 TRIMLC_INTERNAL_TOKEN 同族档/内存分歧排查一并纳入独立勘障窗（同族雷族排查）。
- 教训补记：密钥轮换=多权威源协调动作（档/HKCU/进程内存/消费端四方）——单面换值=双权威源并存雷——轮换验收判据=四方哈希同值对表（值零出机）。

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
