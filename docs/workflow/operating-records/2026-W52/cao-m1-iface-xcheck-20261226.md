# M1 接口对表读数卷（CAO 侧·D2-D3 对表提前启动·§1243 b）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W52/cao-m1-iface-xcheck-20261226.md
- **syncMode**: manual-on-change
- **lastSyncedAt**: 2026-12-26T11:42:00+08
- **owner**: CAO（小行）·M1 定形两卷对表（判据③ CAO 侧件）
- **对表对象**: CAO 制度卷 9154b9949（+§5.1 补 c33d5ab84）↔ CTO 技术定形卷 c178a69f0（cto-m1-tech-shaping-20261226.md）

## §一 四接口位逐项对表

| 接口位 | CAO 制度面条款 | CTO 技术面件 | 对表结论 |
|---|---|---|---|
| ①名录 schema | §三流程 SOP（名录=唯一信任锚·四流程·fail-closed） | 件2：authorized-seats.json·anchor 段（CEO 批语原件归档）·chain_address 预留 null·status=active/revoked 行级 append-only·变更签名者∈CHO+CAO 联签集 | **零冲突**——anchor 段=我「初始信任锚=CEO 批语」技术承接；行级 append-only=我「撤销行保留不删行」语义一致 |
| ②签名 commit 形 | §二五类关键件表（签核席/时点/验签方/失败处置）·豁免面 | 件3：显式 -S 零全局 config（实例粒度 `<seat>@<host>`·多席共用工作区签名身份隔离）·机械件不签·verify-commit 验证形 | **零冲突**——实例粒度登记与名录行键一致；五类件与签名对象面一一对表齐 |
| ③闸三断言形 | §二验签 SOP 三断言（名录可读/签名∈名录/账本链完整·fail-closed） | 件4：signature-gate-hook 伪代码级规格·三断言照承·M1 只定形不实施·实施前置=CEO 裁+显式呈报纪律 | **零冲突**——断言逻辑逐字对表一致；拒收形引我 §二失败处置 |
| ④验签工具链形 | §二验签 SOP（引用前置三断言） | 件4b：verify-seat-sig.sh 规格·三断言 JSON 输出 verdict trusted/untrusted·零新增依赖 | **零冲突**——输出形与消费面 SOP 用法对齐 |

## §二 链无关抽象对表（终裁④）

- 三层模型承接（件6）：L1=名录 seat 字段（D-13 正名）·L2=名录行（联签可变）·L3=v1 git——与 CAO §一三层模型逐层对表**一致**。
- L3 三要素映射：append-only=git 对象链·凭证可验=verify-commit·信任锚唯一=名录单文件——三要素齐·git 满足 L3 合格性（我 §一抽象接口判据技术验证通过）。
- chain_address：字段位+null 语义已定（件2）·映射格式 v2 候定——与我「预留≠承诺·锚定融合期启用」一致；**预留接口≠承诺建链**（终裁④原义·两卷同语）。

## §三 词汇映射零冲突判据（件6 尾）

映射表五对（签名=commit -S 验证链/账本=git 仓/名录=authorized-seats.json/验签=三断言+verify-commit/信任锚=名录 anchor 段）——制度面抽象词与技术面实现词一一对应·**零冲突成立**（判据过·判据③ CAO 侧对表毕）。

## §四 M2 挂窗项清单（对表发现的候窗细则·不阻合卷）

1. **联署双签 commit 形**（件3 挂窗）：「两席各 -S 一次 commit」vs「双行过渡形」——M2 试点定细则（授权字段件/COS+COO 联署实操时定）；
2. **卷内签名段（ssh-keygen -Y sign）**：v2 候扩（跨账本携带场景·M4 收口评估）——与我 §五接口清单「候 CTO 定」位对齐；
3. **双宿主 hooks 位同步形态**（件4）：.claude/hooks/ 与 .github/hooks/ 实施时定（M2/M3 窗）。

## §五 对表结论与 M1 判据现势

- **对表结论：四接口位全答·词汇映射零冲突·一处细则挂 M2 窗（不阻合卷）**——M1 验收四判据现势：①制度面定形毕（9154b9949+§5.1 c33d5ab84）✓ ②技术面 schema 定形毕（c178a69f0 件1-4+4b+6）✓ ③两卷对表零冲突（**本卷=CAO 侧对表件·COS 集卷审候 D5**）✓(CAO 侧) ④M2 试点任务书草案成文（CTO 卷已注 D5-D7 窗产出·试点三席建议 TABLET m-cos/m-cto/m-sde）候窗。
- 判据④齐=四判据全齐→M1 收口呈 CEO（候 D5 合卷窗 COS 集卷审后随窗办）。

## Sources

- CAO 制度卷 9154b9949/c33d5ab84（§一~六+§5.1）·CTO 技术定形卷 c178a69f0（件1-4+4b+6）
- M1 任务书 483145176（DUAL_COUNTERSIGNED·双联署齐 985a69e9b）·§1243 终裁③④·COS 知会 f103a2467

—— CAO 小行（date 现查 2026-12-26T11:42:00+08）
