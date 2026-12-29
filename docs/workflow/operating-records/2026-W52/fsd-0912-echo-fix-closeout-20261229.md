# FSD 毕报卷·0.9.12 双行回显修（CEO 判①·勘①根因聚焦）

- sourceOfTruth: 本件=FSD 席 0.9.12 施工毕报（TriRLC 面 101ec99）——域标注：本件涉 TriRLC（thc CLI/TUI 面·主域）+TriMetaverse（毕报卷落位）两域
- syncMode: 落卷即毕报（推 dev 随录随呈 COS/CTO）
- lastSyncedAt: 2026-12-29T13:28:57Z（date 现查原值整串粘贴）
- 状态条：水位=中；末次活动时刻=本件签发时刻（transcript mtime 不可得，标注代之）
- 令文锚：0.9.12（CTO 派工·CEO 判①勘①根因聚焦实锚）·前线锚 0.9.11（d3915ea ACCEPTED）

## 一、干了什么（实现方案）

根因实锚（CTO 源码级勘定·本席实勘吻合）：`viewOf`/`viewOfFailure` 视图包装函数返回形**零 doc 字段透传**——callTos 返回 {exitCode, output, doc} 但视图重组丢 doc 承载→runMeetingAction send 返回 doc=undefined→TUI handler 预 seen 取值链断（mid=undefined→seen.add 跳过）→下拍 server 事件行照追加=双行实锚（CEO 观感「#CV-xxx·pending」回显行+裸文流内行吻合）。

两修落形：
1. **doc 透传照守**：viewOf/viewOfFailure 返回形补 `doc: r.doc`（:310/:315 两 return 行）——TUI 预 seen 取值面通（mid 非 undefined→seen.add 生效→下拍零追加）。
2. **回显行 pending 徽记简裁**：send 卡改「已发送→to·kind·HH:MM·#id」零 state 徽记（:480）——设计面判采（append-only 语义下状态真相=下拍 server 卡片行·零就地升级需求·自洽）。

## 二、关键代码路径

- `TriRLC/src/cli/thc-meeting.ts`：:310/:315 doc 透传+:480 简裁——TUI handler 预 seen 链零动（取值面自通）
- `TriRLC/test/thc-meeting.test.ts`：MT-SE1 新案（doc 透传链 mid 非 undefined+简裁形零 pending 字面+回显单行 regex）+MT-H1/H4/J6 三断言随简裁形（去 pending 徽记段）

## 三、自测结果（selftest）

- meeting 面=**47/47 pass**·tsc --noEmit RC 0
- 全量守门=**941 tests·936 pass/5 fail**——5 fail 逐字对既有族五名零新增红；941=940+1 净增（MT-SE1）对账合
- 发送后单行断言 ✓（doc 链通→预 seen 生效→下拍同 msg_id 零追加——TT-F2 组合语义+MT-SE1 真实 doc 链双层）
- 真链路活体（部署毕复验位照录）：发新信单行读数——CEO 复测锚上机面

## 四、技术债务标记

- **doc 透传面=视图包装统一形**（viewOfFailure 失败面 doc 亦透传——消费面 exitCode 守卫零涟漪·一致性形）
- **既有族 5 fail 照录**（SDE 清单在录·零新增）

## 五、使用依据

- 0.9.12 CTO 派工令（根因实锚源码级+施工序三步+断言族）·0.9.11 线（d3915ea）
- git 锚 TriRLC dev **101ec99**（base=36e5630 SDE 0.9.11 bump 并行链·d3915ea is-ancestor 在链）

## 六、next_agent 判断

候 CTO 门审→ACCEPTED 后 0.9.12 发版令（SDE bump 两域）·CEO 复测锚=发新信单行上机。
