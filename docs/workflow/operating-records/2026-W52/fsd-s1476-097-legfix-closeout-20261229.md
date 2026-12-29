# FSD 毕报卷·0.9.7 roomFanout 腿修两点（假 sent 审计失真在役即修·CTO 派工令 19:18）

- **门裁终态**：CTO **ACCEPTED✓**（2026-12-29 19:20·三轴快验毕：构成逐位/ok 校验抽勘实锚（非 ok=failed 摘录正形·「两消费面齐益」修形认）/白盒 17/17 独立复跑全绿）·:17 即时落认收——**0.9.7 发版令出（单域判读）**：bump 0.9.6→0.9.7·构件=TriCompany 52161ab 单仓·**推装域=tcos 单域**（TriRLC/TABLET 零涉·纯 server 面件）·tcos server ff+判据⑤复验读数（名册扩毕后扇出真腿读数转呈）·D-30 照守·本线收口
- **交付锚**：TriCompany dev `52161ab`（52161ab…ab·base=3a15bdd·3 文件 +45/−1·已推 sg-server 顶验 ✓）·TriRLC :17 注释勘正=**已随 84cde7a 落**（0.9.6 验收附令即时形·非 0.9.7 待办——毕报注明）

## 两点落形

1. **sent 判定补 ok 校验**（createSgNotifyLeg 现役件修——β 轨 async 腿+roomFanout 扇出腿两消费面齐益）：POST 非 ok=failed 如实留痕（错误面摘录 `POST notify 400: …` 形——原形 400 也走 json 解析→message_id undefined→status='sent' 假 sent·审计失真比零投递更毒判照录）
2. **扇出腿复用 β 轨真腿形**：server.ts roomFanout 腿补 mailboxQueryUrl/timeoutMs 透传（照 async 腿 L778 形——回查+message_id 照守·零第二腿实现）

## 白盒三案（17/17 绿）

- 非 ok（400）→failed+错误面摘录断言（假 sent 零失真判据）
- ok 形→sent 照役（message_id=MSG-OK·零回归断言）
- 回查形（mailboxQueryUrl 配→两拍回查在箱→delivered·message_id 照守——真腿形零第二腿断言）
- **mock helper 补 ok/status/text 面**（fetch 返回形升级——现役零 status 案照旧兼容零扰·trial 7/7 零扰恒态）

## 发版节拍

0.9.7 bump 候验收毕即发（TriCompany 面·TriRLC 零涉——:17 注释已随 84cde7a 在 0.9.6 链）·毕报三件照旧（commit 锚+selftest 读数+零新增红断言=17/17+7/7 恒态）

## 使用依据

CTO 0.9.7 派工令（两点+白盒三案+:17 注释附令）·β 轨真腿现役形（createSgNotifyLeg 回查/message_id 照守·CV8 细锚案族参照）·§1489 判⑤扇出读数线（审计零失真判据）
