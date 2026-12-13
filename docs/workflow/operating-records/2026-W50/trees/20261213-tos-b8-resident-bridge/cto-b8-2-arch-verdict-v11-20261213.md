# B8-2 v1.1 架构裁吸收卷（联审四席合卷稿吸收·D-1 属主模型入正身·2026-12-13）

## 元信息头

> 版本: v1.1.0（B8-2 v1.0 1784c973c 修订·联审合卷稿 562c916f5＋cto 卷 D-1~D-12 吸收）
> version_approved_by: CTO 小狄（本件签发·B8 架构裁决位 v1.1）
> cao_reviewed_by: 待核（COS 调度·四席联审回执随行）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261213-tos-b8-resident-bridge/cto-b8-2-arch-verdict-v11-20261213.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: 2026-12-13T04:28:34Z（现查原值 / 本地 12:28:34+08）

## §〇 · 新增正身条（D-1 吸收·P0 级·置于七条前）

**会话属主模型（一会话一属主）**：任一时刻每个席位会话只有一个进程持有写权——切常驻=**属主交接**（停交互进程→常驻 --resume 接管）；切回=反向交接（按 sg 重启配方拉起交互席 by-id·D-9 全步骤）。人机交互=B10 中继方向（J7 接入点甲同向）——**B10 之前切「无人值守」类席位先**（B8/B10 先后关系载明）。属主交接时以**当前属主进程实际持有的 sessionId 为准**（live 册取＋盘档存在且最近在增长断言——两者不一致**中止交接不择一**）；交接毕 sessionStore 持有。并发 resume 行为=B8-3 首项实证（测试会话·不碰现役）。

## §一 · 七条修订对照（v1.0→v1.1）

| # | v1.0 | v1.1 修订 | 依据 |
|---|---|---|---|
| ① | 案 B 采 | **案 B 采·附两条件**：先定会话属主模型（§〇·D-1）；走原生 CLI 不走 SDK（D-11·N6 实证 SDK resume 派生新 id） | cto 卷 ① |
| ② | 盘档册正身主源 | **修订=属主交接形**：以当前属主进程实际持有 id 为准（盘上同名候选可能多份 F-2——正在写的才是真档·盘档存在且增长断言·不一致中止）；交接毕 sessionStore 持有 | cto 卷 ② 主辅倒置采 |
| ③ | roster 字段+env 缺省双层·热切换 | **保留载体·删热切换**：mode 变更只能经 drain→属主交接流程生效·禁热翻；mode 值非法/缺 sessionStore/缺 agent 定义=拒启（不回落 fork 不冷起新档·D-6） | cto 卷 ③+D-6 |
| ④ | waiter 600s·timeout 只 resolve 不杀·N=3 | **修订两段形**：异步 202（B7）落地前=waiter ≤240s（梯 CLI 层）·超时先写 interrupt 帧→等本回合 result（aborted）到了才释放席位（防串轮 D-3）·宽限内没等到就重启（--resume 同 id）；异步落地后=daemon 只确认投递（delivered_resident）结果走 B2 上报通道按 msg_id 关联。N=3 健康重启保留 | cto 卷 ④+D-2/D-3 |
| ⑤ | 本机毕+主测 PASS 后开窗 | **补两前置**：B6b TOS 面与 TriRLC 修补过门禁＋J6 R0 基线统计采完（防双轨计时污染） | cto 卷 ⑤ |
| ⑥ | 候 B8-4 主测后 BOD 裁 | **措辞定形**：退役属系统级不可逆变更·按 D-39 由 CEO 确认·BOD 呈报 | cto 卷 ⑥ |
| ⑦ | B8-3 灰度首席位后回填 | **采＋交互席基线先换上**（D-10 实测：sg 14 席交互常驻 114-235MB·合计约 2.3GB·属主交接形增量接近零——容量非瓶颈·headless 预计不高于交互席·实测仍回填） | cto 卷 ⑦+D-10 |

## §二 · D-4/D-5/D-6/D-7/D-8 吸收（P1/P2 五项）

- **D-4 投递身份**：信封固定格式 [TCOS_DISPATCH msg_id nonce source_seat]（J6 已定形）＋daemon msg_id→回合映射去重（重复 msg_id 返原回执不再写 stdin）＋journal 记 delivery_form/会话 id/回合序号。
- **D-5 输入仲裁**：每席一条输入队列由管理器独占（入队即回执·优先级 CEO＞人工＞任务＞催办·打断=显式指令·被打断件按原 msg_id 重入队）——与 B10 共用层不各做一套。
- **D-6 拉起参数钉死**：显式传 --agent/--model/--permission-mode/--verbose+固定 cwd＋清 ANTHROPIC_MODEL 等四变量（静默降档坑防）。
- **D-7 三处修复前置**：exit 回调按进程身份删除＋stdin/child 挂 error 监听＋sessionStore 临时文件 rename 原子写——三条竞态用例进 B8-3 门禁。
- **D-8 版本钉死**：常驻进程用钉死二进制绝对路径＋关自动更新＋healthz 按席报 CLI 版本＋升级先过两断言（同 id/三连回合）再滚动。

## §三 · B8-3 门禁增补（照 cto 卷 §四）

1. 首项四实证（测试会话非现役席·不过不铺开）：并发 resume 行为／-p --resume 同 id 三连回合／超时→interrupt→aborted result 时序／原生 SendMessage 送 -p 常驻进程可达性（D-1 同伴消息路径定谳）。
2. 首灰度席=**无人值守低频席**（不选值席 m-duty-cos/m-cos）。
3. 门禁照联审 §三.2 九项＋D-3/D-4/D-7 三组竞态与去重用例。
4. 每灰度席一次回滚演练（D-9·读数记耗时）。

## §四 · v1.0→v1.1 变更定性

- v1.0 七条骨架保留（案 B/灰度双模/回滚姿态总形不变）——v1.1=属主模型正身条新增＋②③④修订＋⑤⑦补强＋D-4~D-8 五项吸收＋门禁四增补——**B8-3 施工定向以 v1.1 为准**（v1.0 同日签发早于联审·吸收非翻案·流程自洽承录）。

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
