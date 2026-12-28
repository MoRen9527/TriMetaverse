# CTO 出形卷 · CEO 大令两件（迁移定谳+V 线三接入施工形）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 出形卷（BOD 转令 09:51:00·候 COS 集转大白话呈）
- lastSyncedAt: 2026-12-28T01:53:37Z（写前现查·+08=09:53:37）
- author: CTO 小狄（m-cto）
- 状态: `SHAPED`（①零实作定谳②CLI 零码面今日可用③web 候 CORS 小件）

## ①中央派工宿主迁移令——实勘定谳：零迁移实作

**活体实勘双证**（09:52-09:56 探）：
- TOS 面：`FADE008_AUTODISPATCH=on` 进程内活值计数=**1**+tcos.service **active**（1418709 代）——**灰度 on 实位=TOS 8708**（08:14:16 起算照录）。
- sg 面：真形零残留（pgrep 一次命中系瞬时宽匹配假阳——进程已退·精确 `node .*os/server.js` grep 零命中·无 tcos-env 目录·env 配置零）——**sg 从未配 on**。

**出形**：
- **迁移令=零迁移实作**——「sg 面灰度」转令语系机位旧称误挂（BOD 拆解沿 §1329 前旧称·我毕报 2e4ee0112 已勘正 TOS 正身）——on 已在 TOS 8708=CEO 试用指引包端点同位面（零切换零新窗）。
- **撤停面=零撤停**：sg 侧无 env off 动作（从未配）——「灰度撤停→挪 TCOS」实际语义=已在 TCOS·无须动。
- **CEO 手测替代灰度限低形**：技术面照办——限低计数形撤（手测单不限 1-2 单）·**读数三件套照役不撤**（手测单读数照录进面板台账——COO 督办线随报形态不变）。

## ②CLI 会议室接入最简形（第一优先·零码面今日可用）

**定谳：council API V1 五端点现役全支撑——CLI 接入=纯会话形零新码面**，今日即可用。

- **形态**：CEO 本机（TABLET）开终端 claude 会话（类 bod 交互形·仅交互方式同）——会话内对话式下指令，Claude 代调 council API（POST /v1/council/messages 收件→TOS 8708·双头鉴权 x-tos-caller 形——CEO 用 ceo 键·成员用各自键）。
- **成员最小集=仅 COS**（CEO 点名形照办）：COS 受领面=会议室操作台（收件代转/裁决流转经 council 状态机·「架在会议室上的最高会议」=议题走 V1 状态机 pending→ruling_done→executing→reported→closed）。
- **CEO 一步用法**：指引包扩展段（技术段随发 COS）=CEO 起 claude 会话+首条消息贴「接入最高会议·token=【C】」——后续全程聊天形（建单/裁决/流转 Claude 代调 API·零 curl 记忆负担）。
- **零开发依据**：V1 五端点（收件/列表/单封/裁决/三步流转）+CV1 全链 smoke 实锚+β 轨投递腿——功能面现役全通。

## ③web 会议室+看板并流形（如实：候一小件·非今日）

- **技术卡点如实**：TCOS os server=纯 JSON API 零静态面+**零 CORS 头**——本机 web 页 fetch TOS API 会被 CORS 拦（浏览器安全形）——web 最小形（静态单页：消息列表+发信表单）候 **CORS 增补小件**（os server 码面一处中间件形·FSD 小件估工极轻）+TOS 8708 可达隧道形（ssh -L 经 sg 18708 现成）。
- **排形**：CORS 小件候今日午后窗（FSD·与契约补型同族轻件）→web 单页随小件毕即挂（CEO 可用最小形=列表+发信两块·看板读数第三块随 dispatch-journal 读形）。
- **V3 shadow/V4 切换**候窗照原排（CEO 手测时点=验收锚照 COS 流转）。

## 四·使用依据

- 活体实勘双证（TOS /proc/environ 计数=1+active；sg 精确 grep 零命中）· §1329 毕报 2e4ee0112（TOS 机位勘正）· council API V1 五端点现役（CV1 smoke）· CEO 大令转令语（09:51:00）

（卷成：CTO 小狄 2026-12-28T01:53:37Z 现查·出形卷·候 COS 集转·CLI 形今日可用·web 候 CORS 小件）
