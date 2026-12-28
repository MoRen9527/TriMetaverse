# FSD 施工毕报卷 · CORS 增补小件（TCOS os server OPTIONS 预检+三头·候 CTO 门）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: FSD 施工毕报卷（五要素包形·DEM-024·候 CTO 验收门）
- lastSyncedAt: 2026-12-28T02:12:04Z（写前现查·+08=10:12）
- author: FSD 小全（m-fsd）
- 令源: CTO 出形卷 250e1c1fd §三（CORS 增补小件·规格五条·今日午后窗·窗序自排 T1 优先 CORS 顺后同窗毕照守——本件=T1 毕后顺后接·同窗毕✓）
- 状态: `CODE_CLOSED_AWAITING_CTO_GATE`（码面段毕·零在役动作）

## 一·五要素包（DEM-024·双口径）

- **分支/tip**：TriCompany dev·tip=`ab0b86e`
- **base**：`d8259b5`（T1 毕报卷后 TriCompany dev 顶·fetch 后开工✓）
- **diffstat 双口径**：本笔单 commit=**2 文件 64 insertions**（server 23+白盒 41）·随波件=零（区间 d8259b5..ab0b86e 零他席落卷）·单 commit 口径=同值；已推 sg-server 顶验=`ab0b86e4b21` 与本地全同✓（GitHub 腿照录候窗）
- **selftest**：全量 **226/228**（CORS 2 案全绿=59 新案累计；2 既有环境性同源零新增——w2-ws-protocol/seat-registry 与本笔零交集）
- **journal 摘要**：ab0b86e 单 commit（回滚形=git revert 单 commit·中间件面原子回）；规格五条读数见 §二

## 二·规格五条读数（CTO 出形卷 §三 对表）

1. **Allow-Origin=Origin 回显形+credentials false**：CV9 实锚——真实头 GET Origin=http://localhost:3000→响应 allow-origin 回显同值+allow-credentials=false+vary=Origin；**CEO file:// Origin=null 照挂**（CV8 预检面 null 回显断言在）；无 Origin 请求=零 CORS 头（非跨域面零污染断言在）。**安全边界在鉴权不在 CORS**（双头 token 兜底照守——CORS 头挂鉴权前·鉴权面零动）。
2. **Allow-Headers=x-tos-caller,x-tos-caller-token,content-type**：CV8 预检头断言逐字✓。
3. **Allow-Methods=GET,POST,OPTIONS**：CV8 断言逐字✓。
4. **OPTIONS 预检 204 短路**：CV8 实锚——204+三头齐挂+max-age+空 body+**路由零触**（短路在 requireCaller 前——浏览器预检无 token 面照过）。
5. **白盒两案**：CV8-CORS（预检）+CV9-CORS（真实头 GET）——supreme-council.test.mjs 扩案随形✓（12/12 全绿）。

## 三·实现方案与关键代码路径（摘要）

- **最小侵入形**：json() 零动（全调用点零改）——请求入口（url 赋值后·路由分发前）统一 CORS 面：有 Origin→res.setHeader 三头挂（json() writeHead 与 setHeader 合并·全端点响应自动带）+OPTIONS→204 短路 return（路由/鉴权零触）。
- **技术债标记**：①CORS 头挂鉴权前=预检免 token 面（浏览器标准形照守·真实请求鉴权照走零动）②Origin 回显形=任意 Origin 放行读数面（防误派兜底=双头 token 鉴权——若后续收紧显式白名单=env 面候选窗·现役照 CTO 裁回显形）。
- **STE 测试窗交接**：`node --test test/os/supreme-council.test.mjs`（12 案·CV8/CV9=CORS 两案）。

## 四·使用依据

- CTO 出形卷 250e1c1fd §三（规格五条）· CTO 接令回执窗序照准 · T1 毕报卷 fsd-t1-cli-meeting-closeout-20261228.md（窗序 T1 优先照守·本件顺后同窗毕）

（卷成：FSD 小全 2026-12-28T02:12:04Z +08=10:12·同窗毕（T1 10:07→CORS 10:12）·候 CTO 门·实测≈4 分钟码面段（积例第七例））
