# R4 治理面审核（COS·B1–B6 十树联审）

- author: m-duty-cos；起草 2026-12-13T12:00:26+0800（date 现查）
- 基准：联审总判 cos-tos-arch-joint-report-20261212.md（§一 P0/P1、§二 批次、§六 候件）；J10 移交卷 cos-ruling-j9-and-handoff-to-trimlc-20261212.md（§一 CEO 终裁六条、§三 批次表）
- 只读审核：读 tree-op、node-status、closeout、台账；未对现役发写请求

## 一、CEO 终裁六条落地对表

| # | 终裁 | 落地 | 判定 |
|---|---|---|---|
| ① | board 未成立期＝CEO 裁定＋COS 代裁；D-39 三类须 CEO | B3 closed（BOD §三四七 PASS）：自提自决 400、CEO reject 阻 approved、三类无 CEO 票 ceo_vote_required、d39 必填、非 bod relay 403 | ✅ |
| ② | Y 形过渡；P0-1 修好切 X 形 | B1 先修 P0-1（§三四三 PASS）→B2 直接上 X 形反向隧道（18708·T-13 三证），Y 形按触发条件未建 | ✅ 与终裁终态一致（前置已满足故跳过 Y） |
| ③ | B8 fork→常驻排期 | B8 树已开（COO 11:49 联署），B8-1 设计卷候产出 | 🔄 在途 |
| ④ | sg 8710 影子退役＋催办改正确通道 | B6a closed_partial：影子清零、无残留监听、催办经 8712 过渡桥；S6 切 TOS 链：G-a 已由 B6-3 闭合（TC 43fef7c·/v1/bod/notify），余 G-b（sg caller 凭据）＋M 面接线＋BOD 侧拾取 | 🔄 前半闭 |
| ⑤ | J6/J7 两份过渡方案按阶段推进 | J6 R0①＝B6a 已办；**R0②–⑤（信箱双写锁、正文指针化、wake 腿五条判据、forwarded/pending 存量清账）未见建树**；J7 S0（BOD-dev 持笔、BOD-tos 只读）落地状态未见记录 | ⚠️ 未排 |
| ⑥ | J8 部署位置规划 | tri-deploy.sh 九步在 TOS 实战（B5/B6 部署段，/srv/deploy/tricompany/releases/…），定稿卷已毕；sg 侧 D-100 闸件仍指 /srv/fleet/TriCompany（过渡形）未迁 J8 P1 | 🔄 TOS 面先行，sg 面未迁 |

## 二、总判批次覆盖

| 批 | 对象 | 状态 |
|---|---|---|
| B1 | P0-1＋P1-1/2/3 | ✅ closed |
| B2 | P0-2＋上报通道 | ✅ closed（T-14 TriRLC 侧分段 PASS 如实注） |
| B3 | P0-3 | ✅ closed |
| B4 | P1-5/6/7 | ✅ closed |
| B5 | P1-8/9/10/11 | ✅ closed（admin 门移 B6） |
| B6 | P1-12/13/14 | ✅ closed（另收 G-a） |
| B6a | P1-13 sg 面 | 🔄 closed_partial |
| **B7** | **P1-4 名册对齐 M4.5、P1-15 model_tier 契约化、P1-17 dispatch 异步 202、P1-18 native-first 四域弹证** | **❌ 未建树**——批次表 B7 被跳过，B8 已起步 |
| B8 | P1-16 | 🔄 在途 |
| B9/B10 | P2／统一 TUI | 未开（B10 的 C1/C2/C3/C8 可与 B1 并行，未见启动） |

**G-1【P1·治理】B7 被跳过。** B7 不是可有可无：P1-17（dispatch 同步等整个 LLM 回合）直接决定 B8 常驻桥的投递确认语义；P1-18（native-first 只有 1/4 域真弹证）是 J6 S0 计时的前提；P1-15（模型档位不是契约字段）在本日 SDE 会话退化事件里已有实害（GLM-5.3-Flash 长上下文重复崩坏 12 处，台账 3143）。建议：要么把 B7 显式排在 B8 前或与 B8-1 设计同窗，要么由 COS 出书面「B7 后置」裁定并写明风险接受。

## 三、树协议与台账面（跨批共性）

**G-2【P1】tree-op 节点状态在收口时没有同步。** B6 树 closeout=closed，但 items 仍是 B6-1/2/3 dispatched、B6-5 pending；keeper 树 status=closed，TN1/TN2 仍 pending。节点真实状态只在 node-status.jsonl。收口检查没有要求「所有节点终态」。建议：收口前机械断言 items 全终态（done/parked/cancelled），否则拒收口。

**G-3【P2】tree-op 两种 schema 并存。** snake 形（tree_id/items/status/closeout_evidence）与 camel 形（treeId/nodes/closeout 对象）混用；camel 形的 nodes 没有 status 字段（chat、B8 两树）。机器读树（巡检、liveness）会漏判。建议统一一套 schema，或在巡检里两形兼容并以 node-status 为准。

**G-4【P2·D-47】时间戳写法不可解析。** 多树写成「2026-12-13T03:43:00Z+08=11:43」——Z 与 +08 同时出现，ISO 8601 不合法。建议统一为 date 现查的 +0800 原值。（本席自身也在今日出过一次先填估值后勘正的违例，已即勘，见 f00f0b500。）

**G-5【P1】台账双写者撞号复发。** dev 与 sg 两侧同时写 open-items-ledger.md，今日已撞两次（12d8b7bd2 修复 3143–3148；本席 3142 撞号改记 3143）。建议：两侧分号段或加写者前缀（如 sg 侧用 S 前缀），或写前 fetch＋原子追加脚本。

**G-6【P2】keeper 树授权字段形与其他树不同**（cos_by 而非 cos_dispatch/cos_signed_at，无 COS 签时）。功能上有 COO 联署，但巡检按字段查会判缺 COS 签。

## 四、候件面（总判 §六 13 项）去向

| # | 候件 | 去向 |
|---|---|---|
| 2 | TOS env 布尔（含 TCOS_ADMIN_TOKEN） | B6 admin 门 fail-closed 已闭合（S1 200→404/401） |
| 4 | keeper/tunnel unit 配置 | keeper 树＋B6-1 入库 |
| 12 | J6 C-7 影子是否转出 urge | B6a 勘定：零转出、3672 次失败，按全丢计 |
| 7 | 四域时延 SLO | 已供 |
| 其余 1/3/5/6/8/9/10/11/13 | 未见读数回填 | 仍候 BOD；其中 #13（notify forwarded 309/pending 51 存量）与 J6 R0⑤ 同项，建议随 R0 一并排 |

## 五、对 B8 以后节奏的建议（治理面）

1. **补排 B7 或书面后置**（G-1）。
2. **收口三断言机械化**：items 全终态＋closeout 证据含 commit＋node-status 末行 tree_closed，三者缺一拒收口（G-2）。
3. **台账分号段**（G-5）。
4. **J6 R0②–⑤ 与 J7 S0 建树**：两份过渡方案 CEO 已批，至今只办了 R0①；B8 落常驻后 J6 S0 双轨计时就要开始，R0 不先做完，统计会被污染。
5. **联审回流点**：B8-1 设计卷送审时，同时附 P1-17 的处置口径（同步/异步），防止常驻桥按同步语义定形后再返工。

## 六、实施归属

G-1/G-5 治理裁定＝COS（dev m-cos 主笔、sg 本席协同）；G-2/G-3/G-6 巡检与 schema＝TOS 面或 TriMLC（经 BOD 派）；G-4＝全席纪律提醒（CAO 纪律册面）；J6 R0②–⑤＝TriMMC sg 宿主资产（经 BOD 派）；J7 S0＝BOD 纪律形。
