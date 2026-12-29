# FSD 毕报卷·0.9.13 三件并批（部署终验缺陷转裁·两域）

- sourceOfTruth: 本件=FSD 席 0.9.13 三件并批毕报（件一件三=TriRLC 7093a0b·件二=TriCompany 7d00b66——两域 commit 链）——域标注：TriRLC（council-acp+TUI 面）+TriCompany（council server 面）+TriMetaverse（毕报卷落位）三域
- syncMode: 落卷即毕报（推 dev 随录随呈 COS/CTO）
- lastSyncedAt: 2026-12-29T14:36:58Z（date 现查原值整串粘贴）
- 状态条：水位=中；末次活动时刻=本件签发时刻（transcript mtime 不可得，标注代之）
- 令文锚：0.9.13（CTO 派工两件+派工补并件三·部署终验缺陷转裁）·前线锚 §1530（edc3a79 ACCEPTED+SDE 排程面令）

## 一、干了什么（实现方案）

三件落刀（两域 commit 链）：

1. **件一·knownSeats 注入（TriRLC·563b 零应答根因销证）**：`filterFeedView` knownSeats 白名单扩=**council 缺省名录正形**（DEFAULT_KNOWN_SEATS import 自 thc-meeting——CLI 面同源零第二事实源）+**TCOS_CALLER_TOKENS JSON env 键名面**（`parseCallerSeatNames` 新函数——席名白名单扩 m-cos/m-cto 等 TOS 席名·**值面零消费零进 log** D-46 照守·非法 JSON 零炸降级缺省名录兜底照守）。定谳如实注：此前「m-cos 零入=照守行为非缺陷」判读随 563b 活体推翻（m-cos 发信零应答=业务通路断）——CTO 裁采照落。
2. **件二·refs 透传（TriCompany server 面·reply_to 全 None→线程关联通）**：**双层丢点实锚修**——①server.ts 扇出腿载荷投影 `refs_json: null` 硬置（腿入参面 :782）→`msg.refs_json ?? null` 照传；②supreme-council.ts `createSgNotifyLeg` wire body 五字段白名单零 refs（wire 层 :160-167）→`refs_json` 透传补（收端零消费照存零破）——council-acp 回信形 refs.reply_to 线程关联通。
3. **件三·❯ 提示符重绘修（TriRLC TUI 面·CEO 手测观察③输入阻断级）**：源码级实锚定谳吻合（draw() 两追加点 :166 成员变更行/:185 增量块 out 后 **rl.prompt() 重绘零调**——out 覆写 readline prompt 后零重绘=❯ 消失）→两 out 点补 `rl.prompt()` 重绘（输入面不断流·应答后可继续输入）。

**SDE main.ts 薄壳复认 PASS**（跨域代补先例 87cfbd1 形·河源 dist/council-acp/main.js 活体逐行）：①入口唯一零逻辑增量 ✓ ②config env 真源缺省 process.env 照守 ✓ ③常驻语义（daemon 内建 Promise 常驻·薄壳 await 阻退——ExecStart 39ms 静默退根因修 ✓）④零新依赖 ✓——河源双守护进程活体（dist/council-acp/main.js×2 c-duty-cos/coo 两 unit ✓）。SDE commit 补笔推 sg 候（零 commit 现态——补笔后卷随改如实注）。

## 二、关键代码路径

- `TriRLC/src/council-acp/daemon.ts`：parseCallerSeatNames 新增+resolveCouncilAcpConfig callerSeatNames 键+runCouncilPollOnce knownSeats 注入形
- `TriRLC/src/cli/thc-meeting-tui.ts`：draw() 两追加点 rl.prompt() 重绘
- `TriCompany/src/os/server.ts`：扇出腿载荷 refs_json 照传
- `TriCompany/src/os/supreme-council.ts`：leg wire body refs_json 透传
- 白盒：CA-D1/D2+TT-H1（TriRLC）+0.9.13 refs 回读集成案（TriCompany·mock notify HTTP 捕腿载荷）

## 三、自测结果（selftest）

- TriRLC：council-acp 9/9·TUI 21/21·**全量 951 面 946 pass/5 fail**（既有族五名逐字对齐零新增红·951=948+3 净增 CA-D1/D2+TT-H1 对账合）·tsc RC 0
- TriCompany：supreme 面 **19/19**（含 refs 回读新案）·os 面 191/192——M1 案（desired projection 计数分立）=零触面既有形态如实注候 SDE 清单对照·tsc+build RC 0
- 真链路活体：563b 零应答销证=部署面复验位（m-cos 形信→r-duty 席应答）·CEO 复测锚=@cos 应答全链+m-cos 形信通路+应答后可继续输入

## 四、0.9.13 bump 域判读（毕报定谳·候 CTO 认）

**两域双 bump 形**：①TriRLC=件一件三（council-acp+TUI 面·CLI 版本线 0.9.12→0.9.13·河源部署组成面=SDE 侧装设非版本域）②TriCompany=件二（council server 面·tcos 单域 bump）——两域各 bump 0.9.13·互不跨域。候 SDE 面随令。

## 五、技术债务标记

- **knownSeats=缺省名录正形+caller 键名面**（council-members.json 端点直读仍候 CPO 注入窗·零漂移如实注）
- **SDE main.ts 薄壳=已毕**（勘正 2026-12-29T14:38:15Z·TriRLC 3d8416e 薄壳铸+推齐顶对表绿——本席 7093a0b push 输出 3d8416e..7093a0b 自证链直通零 rebase 面·复认 PASS 卷在）
- **TriCompany M1 案**（projection 计数分立）=零触面既有形态·候 SDE 清单对照定谳（零新增如实注）
- **既有族 5 fail（TriRLC）照录**·TriCompany M1 单案照录

## 六、使用依据

- 0.9.13 CTO 派工两件+派工补并件三（缺陷转裁·CEO 手测观察③）·SDE 技术知会两缺陷细节（sde-098 卷 9afe092ea）
- 河源活体（ps 双守护+dist main.js 全文+src/council-acp/ 三文件）
- 0.9.6 缺省名录/0.9.10 滤面族/0.9.12 kind 双滤（同源照守）·§1514 env-file 教训（值面零命令行）
- git 锚：TriRLC dev **7093a0b**·TriCompany dev **7d00b66**（双腿推毕·ls-remote 验真）

## 七、next_agent 判断

候 CTO 门审（两域 commit 链+域判读认）→ACCEPTED 后 SDE bump 两域+河源部署再推装（件一 daemon 重启+件三 TUI 推装）→CEO 复测锚三线（@cos 应答全链+m-cos 形信通路+应答后输入面）。
