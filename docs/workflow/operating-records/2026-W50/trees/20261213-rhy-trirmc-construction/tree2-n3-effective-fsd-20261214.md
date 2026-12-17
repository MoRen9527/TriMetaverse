# 窗令两件施工卷（FSD·件① N3 seats 生效 restart+件② TRIMODEL_HOST 回退·COS 承 BOD 尾窗准窗令 03:00+08·窗点 03:05-03:35）

- sourceOfTruth: 本卷（树二 N3 生效 faces 窗·雷钉四步+回退锚照守·两件共窗顺序触）
- syncMode: write-time
- lastSyncedAt: 2026-12-13T19:07:35Z（+0800 2026-12-14 03:07:35）
- 施工形: restart 激活+sed 单行配置回退（回退锚双在）

## 主测基线承（BOD 02:58 独立实测·激活前态如实录）

- 基线①：healthz ok True 但 cron degraded:True+seats-field False=激活 pending 态（bin 落位未 restart·非施工缺陷）——**对表毕 ✓**（restart 前复断言同形实锚）
- 基线②：TOS dispatch r-duty-sde=escalated（bridge_fallback→escalated）——**escalated 真读数非本窗判据·随卷载转 COO/CTO 细勘线**（照守）

## 件① N3 seats 生效 restart（毕·分界翻转实测）

1. 雷钉步①：现役态断言（pid 1201776+healthz ok True+cron_degraded True+seats=None=基线① 对表 ✓）。
2. 步② restart：新 pid=**1208790**·active·ActiveEnter=2026-12-14 03:06:28 CST——回滚锚=bak-20261214-n3-seats（bin 面·restart 回退=窗令面）。
3. 步③ 生效三读数：
   - **seats 段活实锚**：seats_degraded=**False 显形**+seats=None（keeper 待起 R2 窗正常形）——旧 bin 字段缺 vs 新 bin 字段在值显=**落位≠生效分界翻转实测毕**
   - cron degraded=True+consecutiveFailures=14 残=候 2026-12-20 第 15 试自然清（restart 不清 store 持面=正常形照 N6 卷）
   - native 形态=registry **200** 活（token 纯值 64 复探·首探 401=sed 取值键残误面自领·复探正形毕）
4. keeper 面=零拉起照守（R2 常驻化窗候·零进 roster 照守）

## 件② TRIMODEL_HOST 127.0.0.1 回退（毕·3333 同族加固·三断言全绿）

1. 值源双位勘毕：api-token.env 键名面（TRIMODEL_API_TOKEN/GLM_API_KEY/GLM_ANTHROPIC_BASE_URL/TRIMODEL_ADMIN_TOKEN/ANTHROPIC_API_KEY/ANTHROPIC_BASE_URL/TRIRMC_ALARM 系）**零 TRIMODEL_HOST 键**=Environment 行单点值源（File 压面零涉）。
2. 步① bak 锚：**trimodel.service.bak-20261214-f2-host**（656B）。
3. 步② sed 改毕：L14 Environment=TRIMODEL_HOST=127.0.0.1（旧行计数 0）+daemon-reload+restart——新 pid=**1209128**·active。
4. 步③ 生效三断言全绿：
   - ss=**127.0.0.1:3333 监听** ✓（0.0.0.0→127.0.0.1 bind 翻转实锚）
   - 外网=CLOSED/FILTERED（TCP 拒+models_ext exit 7 HTTP=000）✓
   - HTTP 活=v1/models 200（keys 消费面零断——TriRMC 回环活·消费谱全本机形承 CTO 判读）
5. **loopback-only 设计前提修复实锚**（routes.js 码注「P1: no auth, loopback-only」前提与部署背离面闭——CTO 判读四段④收口形）

## 复测随毕（BOD 面即入复测·三读数）

- ①seats 投影=段活（seats_degraded=False 显形+seats=None keeper 待起）
- ②cron degraded=残 True+consecutiveFailures=14（候 12-20 拍自然清）
- ③native 形态=registry 200 活（token 面 fail-closed 照守）

## 使用依据

- COS 窗令转派（BOD 尾窗准窗令 2026-12-14 03:00+08·D-23 v3 三判据核达·窗点 03:05-03:35）+树二 N3 卷+件① T3 回退形照（TRIMODEL 同族）+CTO 判读（02:49:39Z 落款·TRIMODEL_HOST 回退采·消费谱全本机形）+雷钉四步+D-47 信面时点=本文头 date 现查原值承

—— 小全（FSD·m-fsd）·落卷读数=2026-12-13T19:07:35Z（+0800 2026-12-14 03:07:35）
