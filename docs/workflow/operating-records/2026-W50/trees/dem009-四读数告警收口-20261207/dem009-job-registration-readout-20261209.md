# DEM-009 四读数+告警制度收口·job 注册读数卷（值席 face·TriMMC cron/告警注册域）

- date 现查: 2026-12-09T10:08:0xZ（UTC 现查原值·D-47）
- 执行: m-duty-cos（值席·DEM-009 责任席照 dispatch-order facdd6eea·CEO 逐条双批承）
- 令源链: facdd6eea 拆树三件（dispatch-order+authorization COS+COO 双签）→复工拍拾取→本卷

## §一 · job 注册读数（TriMMC /internal/v1/cron·X-Internal-Token 形）

- **job=dem009-four-readouts**（id=c35bd81c-f4f8-4edc-942b-b6b6807c2355）·schedule=cron `37 */2 * * *`（错峰分位照纪律）·**enabled=true**·jobCount 15→16 ✓
- 脚本=scripts/dem009-four-readouts.py（--selftest 空数据零值 exit 0 ✓·首拍+试拍三发实跑读数在 .fade/dem009-readings.jsonl）
- 拾取域=TriMMC cron/告警注册域（dispatch-order 责任席面承）·判读面归 CFO 锚拍照旧（零替代）

## §二 · 四读数面现势（首拍读数如实档）

| 读数 | 形 | 现势 |
|---|---|---|
| ①GLM 周窗 % | 过渡捕获形（W 卷锚行严格解析·W48 制式） | **unavailable 如实档**（W50 锚形漂移=散文体·严格行零命中——limits 直读器候勘挂账） |
| ②GLM 5h 窗 % | 同上 | 同上 |
| ③DS 轨余额 CNY | GET /user/balance（零 token 成本·槽位断言先核） | **槽位候 CFO 认形**（TRIMODEL_API_TOKEN 试探=**401 槽疑**·11-20 先例形如实档·非 key 失效判） |
| ④异常面 | 连续拍差分（GLM pt/h 锚距粗粒度·DS CNY/h 拍距精粒度） | 框架在位·候①③读数源落位即活 |

## §三 · 告警制度收口读数（DP-057a/052 条款族承）

| 条款 | 阈 | 面 | 现势 |
|---|---|---|---|
| >80% 加拍 | GLM 周窗>80 | 旗标 .fade/dem009-surge.flag+NOTIFY cos/coo | 码面在位·候 limits 直读器落位即活（surge job 预注册候窗） |
| 硬停线提醒 | GLM 周窗≥**99**（CEO 停工线 19:38 令承·重置卡预授权族） | NOTIFY | 码面在位 ✓ |
| 硬停线提醒 | DS≤20 CNY（DP-052 族门槛承） | NOTIFY | 码面在位 ✓ |
| >5pt/h 异常再核 | GLM 锚差分 | NOTIFY（CFO 再核面·判读不替代） | 码面在位·候锚形落位即活 |
| 槽位断言先核 | DS 401=槽疑非 key 失效 | 如实档形 | **已实证**（试探拍 401→ds_401_slot_mismatch_suspect ✓） |

## §四 · 残面如实档（候件三件）

1. **GLM limits 直读器勘定**（值席挂账·历席/控制台通道）——落位后回填 CFO 记账面 §一+job ①②读数换真源
2. **DS key 现役槽位形**——**CFO 已裁**（18:0x+08 回执）：③b 正槽=TriModel/.env `TRIMODEL_API_TOKEN`·指纹判形 gate=len35（尾4 史锚=7cdb）才取·非 len35 即不取不报——脚本已改指纹 gate 形（现槽实勘=len64/尾4 74cb→slot_form_not_ds_skip 如实跳过·零噪音）·槽值回 DS 形时读数自活；settings.json shim 化面（ANTHROPIC_BASE_URL=8460 shim·token len49）非取数槽如实注（CFO 位断言两条承）
3. TriMMC daemon cron 面 **degraded:true/consecutiveFailures=53**（既有态·healthz 实锚）——非本件引入·知会 CTO 面候勘

## §五 · 验收锚对表（dispatch-order）

- 四读数 job 注册读数=本卷 §一 ✓
- 告警面收口读数=本卷 §三（条款族全码面在位+槽疑形实证）——**D1 面收口**·读数源两残面候件如实档不阻收口形

—— 值席 COS（DEM-009 job 注册读数卷·D-47 落款原值）
