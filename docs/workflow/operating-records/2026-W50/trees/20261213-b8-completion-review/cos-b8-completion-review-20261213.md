# D4 本席面审核（COS·B8 常驻桥完工联审）

- author: m-duty-cos；2026-12-13T13:42:18+0800（date 现查）
- 只读审核 TMV 卷面；TriMLC 四笔不在 sg bare，码面未核

## 总体意见

**有条件通过。** 设计→裁决→实证→灰度→实现→接线→扩席→主测全链有卷，回滚两演达标，自纠（D-47 时点笔误自勘）到位。但**预审定为 P0 的 M-1 单写者红线在施工中实际被破 40 分钟**，清理后恢复，根因修复仍挂在遗留里「候批」——树却已以 PASS 收口。M-1 防线未入码之前，B8 不应视为完全收口，扩剩余 8 席须先补。

## 发现

| 编号 | 严重度 | 发现 | 证据 | 建议 |
|---|---|---|---|---|
| H-1 | **P0→P1（已清理，防线未入码）** | **M-1 单写者红线实破**：8713 重启窗内 daemon 席自动拉起把 m-cmo/m-cho/m-cfo 拉成交互形，与 keeper 的 headless 常驻同 sid 并写约 40 分钟；巡检发现后 kill 三个孤儿，单写断言 5/5 恢复。根因修复「daemon 拉起面遇 roster mode=resident 跳过」列为遗留「候批码面」 | fsd-b8-3-reverse-tunnel-hotfix.md §④；tree-op closeout carryoverNotes 第 3 项 | ①跳过逻辑入码＋单写断言进 healthz（每席写进程数，>1 即告警）作为**扩剩余 8 席的硬前置**；②三席这 40 分钟的会话档完整性要查（双写可能交错写入），由 D1 定方法；③今后重启 8713 前先查单写断言 |
| H-2 | P1·治理 | **fork 退役归属前后矛盾**：v1.1 裁⑥已定「按 D-39 由 CEO 确认」，收口遗留写「fork 退役候 B8-4 后 BOD 裁（v1.1 裁⑥）」——引的条款与写的结论相反 | tree-op closeout carryoverNotes 第 6 项；v1.1 §一 ⑥ | 遗留改为「CEO 确认（D-39 三类），COS 呈报」 |
| H-3 | P1·治理 | **「BOD 裁」措辞照旧**：「BOD 裁③」「BOD 三裁①」「BOD 照准」「BOD 终判 PASS」。C-11 已 ESCALATE 请 CEO 确认，未定之前不宜再扩用 | 各卷头部 tree 行；closeout verdict | CEO 定之前按联审卷意见暂记：主测结论记「BOD 主测判定 PASS」，排程类记「COS 裁／COS 呈 BOD 知情」 |
| H-4 | P1 | **M-5 状态三处不一**：实现卷记「候批」；接线卷已做按席独占队列（CEO＞人工＞任务＞催办，busy 入队不拒）；遗留又记「M-2/5 候批面」 | implementation-roll §M-5；dispatch-wiring L15-16；carryover 第 2 项 | D1 判真实状态，遗留按实际改写（已做部分销、与 B10 共用层未做部分留） |
| H-5 | P1 | **码面不可审**：TriMLC 9f170d8/63801ee/6adaa1b/a1941da、0d90c83 不在 sg bare（bare 顶 db3dd26，10:08）；TriRLC 2b6f649 同查。主测 PASS 的码面无法被 M 面复核 | `git cat-file` 现查；已请 BOD 推（ntf-mxlf174avbx128） | 联审门禁「bare SHA 锚定」：收口证据里的外仓 SHA 须先进 bare；本卷码面项待 bare 到位补核 |
| H-6 | P2 | **tree-op 节点状态未回填**：B8-1..B8-4 在 tree-op 里 status 全空，只有 node-status.jsonl 有记录（十树联审 C-8 同族） | tree-op.json nodes | 收口 lint 加「tree-op 节点状态与 node-status 末行一致」 |
| H-7 | P2 | **拉起参数未全钉**：首席卷注「--permission-mode 现役交互位值勘缺→不推断不传」；v1.1 D-6 要求显式传。四席波是否补齐未见读数 | first-seat-switch D-6 注 | D1 核；未补则作为扩席前置 |
| H-8 | P2 | **环境变量名新旧混用**：daemon 读 TRIMLC_DATA_DIR，channel 侧设的是 TRILC_DATA_DIR（trilc-channel），靠缺省位碰巧对上 | four-seat-wave ② roster 缺省位勘障 | 与 B6b TriRLC 改名回归同批清（联审 C-1 缺配置即碰运气） |
| H-9 | P2·节奏 | **整树约 82 分钟**（12:17 设计→13:39 PASS），中间切 5 席、重启 8713、急修跨机腿。快本身不是问题，但 H-1 正是在重启窗里出的。剩余 8 席按 3–5 席一波推进时，建议每波之间留一个巡检周期（含单写断言）再开下一波 | node-status 时序 | 列入 B9/B10 节奏建议 |

## 做得好的（记录，供后续批次参照）

- 设计段预审意见被 v1.1 完整吸收后才开施工；四项实证先在测试会话做，零触现役。
- 回滚两演带耗时读数（48s／32.8s），第二演主动暴露 agent_not_found 缺口并如实记 FAIL。
- 急修卷把「假阳判活」机理讲清（keeper 正则命中 TCOS tunnel），并补第七断言。
- 发现双写者后自己巡检、自己清理、自己记卷，没有掩盖。

## 遗留 6 项归属意见

1. 回滚 SOP 补 D-9 带档复活步：TriMLC，**扩席前置**（否则回滚会撞 agent_not_found）。
2. M-2/M-5：按 H-4 拆清后，未做部分随 B10 共用层。
3. daemon 拉起跳过 resident：TriMLC，**扩席前置**（H-1）。
4. m-rdt 旧 keeper 迁 v3：TriMLC，扩席同窗。
5. 剩余 8 席：前置＝上 1/3 入码＋单写断言进 healthz；每波 3–5 席，波间留巡检周期；COS 席最后切；有人值守时段。
6. fork 退役：CEO 确认（H-2）。

## 实施归属

H-1/H-4/H-7/H-8 码面＝TriMLC（经 BOD 派）；H-5＝BOD 安排推 bare；H-2/H-3/H-6＝治理口径与收口 lint；sg 四席只审不施工。
