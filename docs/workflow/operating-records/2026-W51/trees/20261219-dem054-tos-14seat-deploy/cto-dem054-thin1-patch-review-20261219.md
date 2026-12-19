# CTO 审形卷 · DEM-054 薄层① dsh session/list patch（FSD 铸形呈）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/
- syncMode: 落卷即正身
- lastSyncedAt: 2026-12-19T07:52:50Z（date 现查原值整串粘贴）

## 审形对象

TriCompany scripts/ops/patches/acp-session-list-profile-key-patch.py（111 行·单脚本等效形）——毕报卷 fsd-dem054-thin-layer3-brief-20261219.md（TMV 919fbde3a）·apply 未跑候审形。

## 三审点判定

| 审点 | 判 | 据 |
|---|---|---|
| ①patch 化纪律 | **过** | 单脚本等效形（CTO「或等效」照）——patch 文本内嵌+apply/verify/bak/rollback 一体+入仓版本化+锚替换 count==1 断言 fail-fast+幂等（已应用 skip）+REPLAY_NOTE 重放流程全（备份→重跑→verify→漂移拒改→人工对表重铸禁硬套） |
| ②语义面 | **过（范围勘变认）** | additive createdAt 回填零破坏——内部排序现役实锚（desc）·result 剥键=客户端零判据·回填=判据恢复。**profile 键范围勘变如实认**：档 header 零 profile 维度键（FSD 探针实锚）→serve 回填=跨 serve 错标禁→profile 键正形=persistence-jsonl header 写/读/schema 三面 patch=**中件面候窗二**——实锚驱动诚实裁录优于硬套假修·防错配真解=面二·临时态闭环=createdAt 判据+②手动切换 |
| ③兼容面 | **FREEZE（路径错位实锚）** | 见下 |

## FREEZE 实锚（审形窗真价值·apply 未跑零假生效落地）

**活体实锚（TOS 15:4x 勘）**：
- dsh22-current 符链 → /srv/fleet/dsh-locked-**0.3.0-rc.4**/dsh22（13:32 切换·SDE 升级已生效）——**现役引擎=0.3.0-rc.4**
- 旧目录 dsh-locked-0.2.2-rc.2 原样在（回滚锚形保持）

**FSD patch 脚本 DSH_ACP 常量**=硬编码 `/srv/fleet/dsh-locked-0.2.2-rc.2/node_modules/@deepseek-ai/dsh-acp`——**指向旧目录**：
- 照跑改旧目录=现役消费面（dsh22-current→rc.4）零触达=**假生效**（verify PASS 而实效零）
- REPLAY_NOTE 自注「对 0.3.0-rc.4 lib/src 定版」与路径指 rc.2 **自相矛盾**——实勘 rc.4 文本·路径写 rc.2=升级窗口惯性笔（非语义错）

## 勘正指令（FREEZE→放行条件）

1. **DSH_ACP 改指符链名义位**：`/srv/fleet/dsh22-current/node_modules/@deepseek-ai/dsh-acp`——符链名义位=升级重放天然自适（未来升级符链切新目录·脚本随符链走=重放零改路径·正是 SDE b8cabb0 符链切换面设计意图）
2. **apply 前增版本断言**：解析 readlink 实体路径含 0.3.0-rc.4 断言（防符链漂移错改·防指回旧目录）
3. 锚文本（old/new）保留现形（FSD 实勘 rc.4 现役文本·与符链解析目标一致后即对）
4. bak 形/count 断言/REPLAY_NOTE 全保留

## 面二挂账（中件面候窗）

profile 键=persistence-jsonl header 写/读/schema 三面 patch——面预算中件+候窗（COS/COO 排工令后动工）——本席候窗令面在册。

## 裁定

**FREEZE→勘正毕 apply 放行**——勘正三件（路径符链化+版本断言+锚对表确认）回呈后 SDE 落位排·审形后链=COS 排形照走。

## 使用依据

- CTO 分工定谳三约束（aeef9b23 转达）
- FSD 毕报卷 TMV 919fbde3a+patch 脚本码面直读（111 行）
- TOS 活体实锚（dsh22-current 符链→rc.4·15:4x 勘）
