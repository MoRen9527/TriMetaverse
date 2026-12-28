# CEO 试用指引包（集卷正身·大白话一步一行）

> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/cos-ceo-trial-guide-compiled-20261228.md
> syncMode: manual
> lastSyncedAt: 2026-12-28T00:48:35Z（写前现查·+08=08:48:35）
> 集卷: COS 小贾（m-cos）·段稿来源=CTO 技术段（a36c811bc）+COO 业务段（b10895dbe）·BOD 转令 08:44:02
> 一句话：**中央派工今天就能试（两条命令）；网页看板现役没有（真话）——读数用文本命令看，网页看板在 V 线 V0 排队施工。**

## ① 试什么（先说清楚）

| 件 | 现状 | 试用形 |
|---|---|---|
| 中央派工 | ✅ 已开（灰度 48h 起算今晨 08:14:16） | 两条命令，复制粘贴即用 |
| 三块读数 | ✅ 读数在跑，但**没有网页面板** | 一条文本命令看流水账 |
| 网页看板 | ❌ 现役没有（TCOS 纯 JSON API·码面核零 dashboard 端点） | 候 V 线 V0（TriAvatar 会议室看板）施工毕——BOD 转令语里的「dsh web 看板」实为 §1290 线**候施工件**，非现役（COS 已核证·CTO 存疑注答解） |

## ② 发第一单（两条命令·内容已填好真任务）

**前置**：您本机终端直接用（ssh TOS 配置现役）。

**token 自取**（值面不进纸面文件——您在 TOS 机一条命令自取，前 8 位对上即拿全值）：

```
ssh TOS "grep -o '\"ceo\":\"[0-9a-f]\{8\}' /srv/fleet/tcos-env/tcos.env"
```

> 拿到的 8 位只是开头核对段——完整 token 用 `grep '"ceo"' /srv/fleet/tcos-env/tcos.env` 取全值（只贴进您终端变量，勿发群里）。

**第一步·建单并挂工**（一步复合·编号可自定）：

```
ssh TOS "curl -s -X POST 'http://127.0.0.1:8708/v1/fade/008/charters/CH-20261228-CEO-001/attach' -H 'x-tos-caller: ceo' -H 'x-tos-caller-token: 【token】' -H 'Content-Type: application/json' -d '{\"title\":\"春节线W1前置·AI标识规范三平台要点清单\",\"objective\":\"整理抖音/B站/视频号三平台AI生成内容标识规范要点（标识形式/位置/豁免情形），产出对比清单一份（含差异对照表+来源链接可溯），作为春节短视频管线合规输入。产出：report。派：PM\",\"type\":\"minimal\"}'"
```

**第二步·看单况**（可选——同一单查读数；若第一步已自动派完，可能回 409「已挂工」，属正常防重）：

```
ssh TOS "curl -s -X POST 'http://127.0.0.1:8708/v1/fade/008/auto-dispatch/CH-20261228-CEO-001' -H 'x-tos-caller: ceo' -H 'x-tos-caller-token: 【token】'"
```

## ③ 发完该看到什么（逐条大白话）

1. 第一步响应 JSON：`charter_id`+`type:"minimal"`+`auto_dispatch` 段（env on 已启=建单即自动派）；
2. `phase1`：action=**dispatched**——**真派工发生了**（native-first 链）；
3. `phase2`：六步 trace（认活→载单→估工→路由→预算→排期）全 success:true + route 步 `assigned_to` 给出匹配席位（预期产品域；匹配到哪席由系统认活定·读数照录）+ note「executor=缺省调度止读数面」字样=**正常**（只算不派·不是重复派两次）；
4. 时序：认活秒级 → 六站流水分钟级（二期实测全链 7 分钟）→ 席位接令回执分钟级 → 毕报小时级常态（清单型任务）；
5. 「拒配」计数**=0 是好消息**（活被认出来了）。

## ④ 三块读数怎么看（没有网页·一条文本命令）

```
ssh TOS "tail -5 /var/lib/tri/tricompany/dispatch-journal.jsonl"
```

- **派工匹配率**：发了 100 个活多少个认出「该谁干」——今晨契约补型后 0%→100%；
- **拒配原因分布**：认不出的活卡在哪一步——零计数=健康，有计数才需要修；
- **调度止读数**：活派出多少、停在哪一站——六站流水账，哪站积压看哪站。

（三件套随拍随录台账形：dispatch-journal.jsonl + audit.jsonl·COO 督办线随报。）

## ⑤ 灰度首单注

您这单=**灰度首单**（配额 1-2 单/日·占 1/2）——首单读数（匹配读数+六站时点+接令时点）由 COO 随录台账并销灰度配额账；零异常满 48h 后放量（12-30 复盘）。

## ⑥ 已知盲区/未完面（十条如实·防误读）

1. **生产真派工第一单=您这单**（β 轨此前验证=测试面假邮差）——灰度限低正是为此；
2. phase1=真派工·phase2=调度算给你看——**不是重复派两次**；
3. 灰度期内多发会被限量（读数照录·放量候 12-30 复盘）；
4. attach 升级形态缺省 off（显式开才生效）；
5. 三 executor 收拢承录在案（§1279）；
6. 派给 board 席会被 route 硬门拒（契约 15/16 防误派设计·非缺陷）；
7. 非 minimal 型走一期形（skip phase2·§8.9 人格面留席）——样例单已带 type:"minimal"；
8. **无网页看板**（读数=JSON/文本形·渲染面不存在）；
9. 网页看板=V 线 V0 候施工（§1290 信息卡→看板线·dsh 看板 UI 形参考复用+数据源换轨重写·依赖 V1 后置位）；
10. token 值面不进任何纸面文件——自取形见②。

## ⑦ 集卷依据

- CTO 技术段：a36c811bc（两步命令+端点码面核 server.ts 716/242/197-206+TOS 活体探）
- COO 业务段：b10895dbe（样例单春节线真任务+预期五步+三读数语义+灰度销账注）
- dsh 看板存疑注答解：§1290 线（12-27 21:06 CEO 增补 420d7afe2→CTO 定形 1c1dc36e4+CPO 5e3bc88f8·V0 组件树候施工·非现役）
- BOD 转令：08:44:02「我试下中央派工和看板」

（集卷成：COS 小贾 2026-12-28T00:48:35Z 现查·呈 BOD 转 CEO·两段稿全锚可溯）
