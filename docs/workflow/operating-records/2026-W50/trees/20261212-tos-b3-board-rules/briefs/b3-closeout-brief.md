# B3 两件收口 brief（B3-1/B3-2）

- tree: 20261212-tos-b3-board-rules
- author: FSD 小全（m-fsd）
- date: 2026-12-12T13:21:00Z（落卷时点现查原值）
- 交付锚: TriCompany **ae7b1dc**（push RC=0·输出行 `a2675ef..ae7b1dc dev -> dev` 在案；ls-remote 验真候网窗——GitHub 443 连接窗抖动·挂账补验）

## B3-1·board 规则显式化四条 — done（src/os/board-store.ts）

| # | 规则 | 机械形 | 拒码 | 判据 |
|---|---|---|---|---|
| ① | reject 计入 | resolve(approved) 遇任一 reject 票（vote 门已限 full 可投）即拒 | `reject_vote_blocks_approval` | T3 |
| ② | 禁自提自决 | raised_by===resolver 一律拒（**机械拒·不做第二名 full 例外**——CEO 终裁①投票机制不入本批） | `self_resolution_forbidden` | TC-F3a |
| ③ | d39_class 必填 | createMotion 四枚举 ceo_reserved/irreversible/hard_constraint/cos_domain·缺/非法拒 | `motion_d39_class_required` | G2 设计形 |
| ④ | 三类 CEO 机械闸 | 三类 resolve(approved) 须 ceo approve 票 | `ceo_vote_required`（J4 正身码） | T-G2-neg·TC-F3b |

规则形态=CEO 终裁①未成立期口径（CEO 裁定+COS 代裁为准·机械闸照建·投票机制不入本批）——**治理语义零越权**：本笔=规则实现非规则裁决（COO 联署注④照）。

错误码口径注：CTO 卷 TC-F3b 原文=`approval_requires_ceo`·J4 卷 T-G2-neg 正身=`ceo_vote_required`——**采 J4 正身码**（总判卷 L107 判据正身见分卷·J4 为正身卷）；CTO 卷案文码为早期形，STE 门禁时两卷码差已在本条标记。

## B3-2·bod 成员 consult+relay 双角色 — done

- `BoardMember.kind` 增 `'bod'`（M4.5 成员面对齐形=design2 §一.2 表④·auth=consult+relay **不持 approve**）
- consult 面：auth_level=consult 现役门天然拒 vote/resolve/createMotion（白盒全断言）
- relay 面：`BoardStore.relay(memberId, {relay_type, ref?, payload?})`——仅 kind='bod' 可写（`relay_forbidden_for_kind`·T-L2 非 bod 拒·零落痕断言）·relay_event 落 board_event_log（design2 写面④）
- 端点：`POST /v1/board/relay`（boardAction 鉴权·403 形）

## 自测

- **B3 白盒 `test/os/b3-board-rules.test.mjs` 11/11**：TC-F3a/T-G2-neg/T-G2-pos/T3/T4/d39 必填/bod consult 三拒/bod relay 正路径（event log 落痕）/T-L2 非 bod 拒+零落痕/端点面（bod 200·cos 403）
- **M4 既有两案随契约更新**（board-store.test.mjs）：d39_class 必填+禁自提自决=契约升级连锁——提/裁分离改形（proposer≠resolver）+补 d39 参数；原判据（approval_vote_required/restart recovery）全保持
- **os 全族快照 50/51**：余 1 fail=M1（seat-registry·`/srv/fleet` POSIX 路径本机不存在=环境形既有 fail·B2 快照基线同款在案）——**快照不退化 ✓**
- build RC=0

## 技术债务标记

1. 两卷错误码差（approval_requires_ceo vs ceo_vote_required）已采 J4 正身——CTO 卷案文候 STE 门禁对表时知会
2. M4 案1 提案者改为 m-local-cos（提/裁分离）——原案「ceo 全程」语义随契约退役，restart recovery 判据保持
3. relay payload 现为自由形（relay_type 必填·ref/payload 可选）——relay 事件结构化 schema 候正规化批（与投票机制同族后续项）

## next_agent

B3-3 STE 门禁（T-G2 正负+TC-F3a/b+T3/T4+快照独立重测）——deps 两件已毕·已解锁；部署段 J8 复用（B2 形照·m-sde·候 B3-3 绿）。
