# 席位上下文收口/清理制度 · 评估卷 v0.1（COS 主笔·令已授权·试点先行）

- sourceOfTruth: 本卷（COS 评估+定形+执行单）
- syncMode: write-time
- lastSyncedAt: 2026-12-06T18:06:41+0800（写前现查·D-47 正形）
- 令源: CEO（「每个台账完成（或合适单位），收口后，让所有席 clear 上下文；评估可行，就执行」·BOD 18:05 转·台账 3382n214）
- 性质: 评估卷+执行单——试点先行为 COS 护栏裁量，全量候前置核验回执

## 一 · 痛点对表（CEO 令意图）

1. **成本**：cache 读数 31.3 亿/日——长会话 cache 读是 13+ 席运行成本主项。
2. **幻觉**：compaction/长会话后旧态复现（CTO 幻觉时点家族 38 案谱·今日 CFO 闸三层/时区坑同族）——长上下文=状态污染温床。

## 二 · 可行性判 = **可行**（收益大·风险可控·承载已备）

- **收益**：clear 后每席从零起，cache 读骤降；fresh 会话不带旧态=幻觉根除；恢复读真源（台账/纪律册）不靠磨损记忆=纪律一致性。
- **连续性承载已备**：四载体现役=①台账（open-items-ledger）②树卷（operating-records trees）③记忆（MEMORY.md+主题文件）④快照（.fade/hub-snapshots）——席位本按「随时可死可恢复」设计（FADE 恢复配方·COS 启动恢复节为样板·13 席 session-body 同构）。
- **名址稳定**：clear/新起后同名可达（SendMessage 名址机制）·信箱不清·跨席交互不断。
- **重建成本**：一次性「读文件」级（恢复三件≈数万 token）≪ 持续 cache 读。

## 三 · 风险与护栏

| # | 风险 | 护栏 |
|---|---|---|
| R1 | busy 席强清=丢在途工作 | 触发点=**收口 idle 点**（交毕收口卷+回执后）；busy 席永不强清 |
| R2 | 会话内 cron 或不 survive /clear（COO 23:19/23:57 双 cron 面） | 清前必核（CTO 面）；不 survive→当值 cron 席临时豁免或迁宿主面 schtasks |
| R3 | /clear 属宿主命令·席不能自清 | BOD harness 代敲（/compact 先例形·独立窗口可唯一定位）扩 /clear 同族——CTO 核机制 |
| R4 | 恢复质量未实证 | **试点先行**：2-5 席先清·明晨验恢复质量再全量 |
| R5 | 抖动/当值窗 | 同席两次 clear 间隔 ≥1h；会议窗/当值窗临时豁免（今晚 20:00 评审四席+23:50 周拍链） |

## 四 · 定形

- **清理单位（触发点）**：①任务树收口（closeout=closed）→该树参与席候清 ②★里程碑笔收口（呈报回执毕）→当日活跃席候清 ③周拍（周日 23:50 迁移拍）后全席候清。
- **怎么清**：首选 **/clear 同进程**（BOD/宿主代敲·无启动器问题）；备选=退会话+keeper 拉新（启动器正形：清 CLAUDE_CODE_CHILD_SESSION 遗传+FORCE_SESSION_PERSISTENCE=1）。
- **保留锚（恢复读三件）**：各席 session-body 启动恢复节+台账末 N 笔+当前周 OP。
- **豁免**：**无永久豁免**；临时=在途链/当值 cron 窗/会议窗。BOD 自认照制（值守连续性=台账+transcript+记忆三载体兜）；COS 照制（清理单位=日收口）。

## 五 · 执行单（席清单×触发点×今晚动作）

1. **前置核验（今晚·CTO+SDE）**：①/clear 代敲机制+cron survive 判（CTO）②keeper 拉新备选正形（SDE）。
2. **今晚试点**：rc.1 链收口（读数+COS 验+报 CEO 毕=树收口）后→**m-fsd/m-ste/m-rdt/m-cmo/m-cso**（五席·无夜间当值）候清·BOD 代敲。
3. **今晚豁免窗**：20:00 评审四席（m-cpo/m-coo/m-cto/m-cos）+23:50 周拍链（m-coo/bod/m-sde）。
4. **全量推广**：明晨试点恢复质量验讫后·触发点照 §四 单位面常态执行（制度落册候 CAO 铸条）。

## 六 · 呈报

- 令已授权执行（「评估可行，就执行」）——本卷即执行单，试点先行照办；全量推广候前置核验+试点验讫（对 CEO 呈报节奏：今晚试点+明晨全量计划随 rc.1 报一并呈）。

## 七 · 前置核验回执（CTO 18:07·两点并入定形）

1. **/clear 代敲分型**：daemon 型独立终端窗口席（BOD/m-cto 等）=可唯一定位代敲（照 /compact 先例形）；VS Code tab 内会话=**不可唯一定位**（tab 泛·title 歧义族）→**走备选=退会话+keeper 拉新**（清 CLAUDE_CODE_CHILD_SESSION 遗传+FORCE_SESSION_PERSISTENCE=1 正形照）。
2. **cron 不 survive /clear**（cron 定义随上下文丢）→**当值 cron 席临时豁免**：今夜 23:50 周拍链席（m-coo 双 cron+有 cron 面席位）清延后至拍毕（cron 迁宿主 schtasks 候定·非今晚）。
3. **试点五席路径修正**：m-fsd/m-ste/m-rdt/m-cmo/m-cso 均为 interactive tab 形→试点走**备选路径**·候 SDE keeper 拉新就绪度回执再动（就绪不足则试点顺延明晨）。

—— COS 小贾（m-cos）·写前现查 2026-12-06T18:06:41+0800（D-47 原值）
