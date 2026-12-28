# CTO 技术段段稿 · CEO 亲试中央派工+看板（试用指引包·COS 集卷）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 技术段段稿（BOD 转令 08:44:02·CEO 白天窗候试）
- lastSyncedAt: 2026-12-28T00:46:52Z（写前现查·+08=08:46:52）
- author: CTO 小狄（m-cto）
- 状态: `TECH_SEG_DRAFTED`（五项全出·值面零进包·盲区如实标注）

## ①中央派工试用形（两条命令·复制粘贴即用）

**前置**：CEO 本机（TABLET）终端可直接用（ssh 配置现役）。

**第一步·建单并挂工**（一步复合·编号可自定）：

```
ssh TOS "curl -s -X POST 'http://127.0.0.1:8708/v1/fade/008/charters/CH-20261228-CEO-001/attach' -H 'x-tos-caller: ceo' -H 'x-tos-caller-token: 【token】' -H 'Content-Type: application/json' -d '{\"title\":\"CEO 试用样例单\",\"objective\":\"中央派工首单验证（灰度）\",\"type\":\"minimal\"}'"
```

**第二步·看单况**（同一单再触发/查读数·可选）：

```
ssh TOS "curl -s -X POST 'http://127.0.0.1:8708/v1/fade/008/auto-dispatch/CH-20261228-CEO-001' -H 'x-tos-caller: ceo' -H 'x-tos-caller-token: 【token】'"
```

**【token】获取**：TCOS_CALLER_TOKENS 的 **ceo 键值**（鉴权=双头 x-tos-caller: ceo + x-tos-caller-token；无头/错 token=401）——**值面不进指引包**：经 COS 密信通道交付 CEO，或 CEO 在 TOS 机自取（`grep -o '"ceo":"[0-9a-f]\{8\}' /srv/fleet/tcos-env/tcos.env` 前 8 位核对自己拿全值）。

## ②三块读数「面板」——如实：现无实时面板 URL

- IO 匹配率/route 拒配分布/调度止读数三件套=**随拍随录台账形**（落 TOS `/var/lib/tri/tricompany/dispatch-journal.jsonl`+`audit.jsonl`），COO 督办线随报——**没有网页面板可点**。
- 文本看板命令（一条看最近派工读数）：

```
ssh TOS "tail -5 /var/lib/tri/tricompany/dispatch-journal.jsonl"
```

## ③看板入口——如实：TCOS 无 web 看板

- TCOS 8708=**纯 JSON API 面**（端点清单码面核·零 dashboard/panel/HTML 端点）——**现役无网页看板**。CEO 的「看板」=上面②的文本命令形（响应 JSON+journal tail）。
- **存疑注**：流转语「现役看板入口 URL（dsh web 看板形）」——本席技术面未定位到该面板（TCOS 端点清单零命中）——**请 COS 核该「dsh web 看板」所指**（他系面板？误挂？）——本段稿按技术面实证出（无即说无）。

## ④预期读数（CEO 发完样例单逐条该看到）

1. 第一步响应 JSON：`charter_id`+`type:"minimal"`+`status` 含 **auto_dispatch 段**（env on 已启=attach 即自动触发）。
2. auto_dispatch 段内：`phase1`（action=**dispatched**·建单自动 commission 毕）→`phase2`（**6-step trace**：classify/load/estimate/route/budget/schedule 六步全 success:true）+**route 步 assigned_to=某席位**（如 business-strategy·IO 匹配 100%）+`note`（「executor=缺省调度止读数面」字样=正常）。
3. 第二步响应：同单 auto-dispatch 读数（若第一步已毕·可能 409=已挂工·属正常幂等防重）。
4. 灰度首单读数随录注：本单=灰度首单·读数进 COO 督办面板台账（IO 匹配率首点+调度止读数首点）。

## ⑤已知盲区/未完面（如实标注防误读）

1. **执行语义两句大白话**：phase1=真派工（native-first 链·真发生）；phase2=调度读数面（executor 缺省=只算不派·防重派）——CEO 首单看到的是「派工真发生+调度算给你看」·不是「重复派两次」。
2. **无网页看板**（上面③）——读数=JSON/文本形·渲染面不存在故无渲染风险。
3. **契约面 15/16**：board 席空 outputs=防误派设计（非缺陷）——CEO 若指定派工给 board 会被 route 硬门拒（正常）。
4. **灰度限低**：48h 内 1-2 单/日——CEO 多发会被灰度限量（读数照录·放量候零异常收敛）。
5. **非 minimal 型走一期形**（skip phase2·§8.9 人格面留席）——样例单请用 type:"minimal"（上面命令已带）。

## 六·使用依据

- TCOS 端点清单码面核（server.ts 716 auto-dispatch/242 requireCaller/197-206 双头鉴权）· TOS 活体探形（8708/charter 现役 1 份 CH-20261215-TOSORCH-001）· §1329 启用毕报 2e4ee0112（on 生效 08:14:16）· CEO 亲试令（BOD 08:44:02）

（卷成：CTO 小狄 2026-12-28T00:46:52Z 现查·技术段段稿·候 COS 集卷·值面零进包·盲区五条如实）
