# DEM-038 侦察卷 · star_city 产品面初步盘点与复刻/改造待决清单（CPO）

- sourceOfTruth: 本件（DEM-038 评估侦察卷·产品面）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: DEM-038（CEO 2026-12-16 08:03 令·BOD 转录入池 08:03:37）——TriMem 需求说明书=star_city 反向总结（评估归口=CPO 产品面主笔+CTO 源码/生产版本技术支撑·批前零动工·读码/实勘=评估活动可先行）
- 定位: 本卷=评估侦察（事实面盘点+待决清单）·**非需求说明书本体**——需求说明书=评估齐后的主笔件（候周日评审四态裁的评估产出）。

## §一 · 材料面清单（评估输入盘点）

| 材料 | 现位 | 身份 | 状态 |
|---|---|---|---|
| q 站源码（智慧经营主系统） | `TriMetaverse/reference/star_city/q.star-city.top/zhihuinewphp` | ThinkPHP 6 系·v4.4.0（version.json） | 在（本机读毕结构面） |
| gw 站源码（fastadmin 站） | `reference/star_city/gw.star-city.top` | ThinkPHP+FastAdmin（2021 年份代码） | 在（结构面未读·候 CTO 支撑） |
| 使用手册 docx | `reference/star_city/数字门店系统使用手册.docx` | 运营商部署手册（58 段） | 已提取读毕 |
| 后台入口清单 | `reference/star_city/xx.docx` | 四后台入口+开商户资料清单 | 已提取读毕 |
| 部署文档 | `reference/star_city/智慧经营部署文档.doc` | 空壳（zip 仅 theme·无正文） | **如实记：无正文可用** |
| sg 生产版本实勘 | W50 D 卷 `sde-starcity-d-instance-inventory-20261213.md` | sg 现网 gw/q 两站=TriOPC 系 SaaS·**哈希对照参照源码 19409 文件全一致**（除 9 壳+12.php） | 先例在（12-13）——生产版本=参照源码同源已实锚 |
| q 站库 schema | `db-schema-export-20261210.md`（W50 树） | q 站库 newdigital **227 表 schema 已导出** | 在 |
| TriMem 现状仓 | `D:/Code/ai/TriMem`（v0.1.0·b8ac094 族） | Node+TS+Express+Knex+SQLite·**模块现役=auth+wallet 两模块** | 在（本机读毕） |

## §二 · star_city 产品面速览（源码+手册反向）

- **产品形态**: 多租户智慧经营数字门店 SaaS（微信第三方平台代小程序发布+聚合支付+门店运营+积分商城）·四后台体系：
  - `/super` 总后台（平台方 admin）——平台全局管理
  - `/oem` OEM 管理后台（代理/服务商）——商户开通/小程序代创建上传/聚合码/分账签约状态
  - `/store` 商家后台（店铺）——门店日常经营
  - `/jfshop` 优兑商圈后台（积分商城）·admin
- **app 模块面（17 个·zhihuinewphp/app/）**: admin·api·common·console·daili（代理）·oem·ruyipay（支付）·shop·shopapi·staff（员工）·store·storeapi·super·timingtask（定时任务）·updatefuwuid·wechat（微信第三方）——后台/手机端/接口三层分离形态（`*api`=手机端接口）。
  - **勘正注（2026-12-16 11:1x·CTO 支撑卷 8311f450a 三态声明对表）**: 本行 17 目录=**本机 reference 副本目录级实锚**（目录名+内层 php 文件族实读在·staff 26/super 23/store 235 个 php·controller/model/service 全族）·且该副本=**生产同源**（W50 D 卷 12-13 哈希对照 19409 文件全一致）——CTO 勘正「app 级不可达」系 **sg/TOS 取证面**（TOS wipe+取证文本=告警抽样）·本机副本面 app 级深读可达。侦察卷 app 模块面表述维持（目录级实锚）·**v1.0 采表级为界系范围选择（需求说明书≠代码逆向报告）非素材缺失**——CTO「推断级不实锚化」口径照守（CTO 勘正对象=取证面推断·非本机副本实读）。
- **功能域速览**（README v4.4.0 更新说明关键词反向）: 微信/支付宝小程序代创建与审核发布（第三方平台授权链）／聚合收款（聚合码·当面付·商家分账·微信进件）／门店运营（员工管理·商鹏打印机·wifi 码·广告收益比例）／物流（快递 100 全行业跟踪）／商城营销（小程序订单中心页设置·优兑商圈积分商城）。
- **开商户资料面**（xx.docx）: 营业执照/特殊资质/法人身份证正反面/对公账户或法人银行卡/法人四要素+微信支付宝账号/小程序名+logo+门头内景照——**商户入驻=强资质审核流**（OSS 传图依赖在手册）。
- **部署依赖面**（手册反向）: 阿里云服务器+域名备案／OSS（营业执照等图片上传）／微信开放平台+第三方平台（认证费+授权事件接收 URL+消息 URL）／企业支付宝入驻服务商——**第三方依赖族=微信生态+支付宝生态+阿里云，重第三方集成**。
- **栈面**: PHP 7.4.33（自编译）+ThinkPHP 6+MySQL 8.0.46+Redis 6.2.24+nginx（D 卷 sg 读数）。

## §三 · TriMem 现状对照（复刻起点双面）

| 维度 | star_city（参照） | TriMem 现状（v0.1.0） | 差异定性 |
|---|---|---|---|
| 产品定位 | 多租户智慧经营 SaaS（支付+门店+商城+小程序代发） | 统一用户中枢/身份数据 SSOT（auth+wallet） | **定位不同族**——改造问题核心（§四 Q1） |
| 组织形态 | 平台（super）→代理（oem/daili）→商户（store）→员工（staff）四级租户角色 | 单层用户（无租户角色体系） | 形态复刻候选（§四 Q1） |
| 功能域 | 小程序代发/聚合支付/门店/商城/物流 | 注册登录+钱包雏形 | 功能面差距大——复刻/改造边界待裁 |
| 栈 | PHP+MySQL+Redis（重第三方集成） | Node+TS+Express+Knex+SQLite | 栈不同族——复刻=产品语义复刻非代码复用（技术形候 CTO） |
| 数据面 | 227 表 schema 已导出 | knex migrations（auth/wallet 少量表） | 反向总结数据面起点在（schema 导出件） |
| 生产实例 | sg 两站在役（TriOPC 系·哈希同源实锚） | TriMem 生产实例=0（D 卷实锚）·P0 放行 6052eb1（12-13） | 参照有活体·目标未上线 |

## §四 · 核心待决问题（产品面呈裁清单·需求说明书主笔前须裁）

> **裁定回填（2026-12-16 08:11·CEO「批 A，B 不动」·BOD 转）**: **Q1=候选 A 批**——复刻组织形态：star_city 四级租户角色体系作 TriMetaverse 用户/组织底座·TriMem 仍身份 SSOT（与现役定位、商业实验边界一致）；**候选 B（智慧经营产品面复刻）不动**——不入需求说明书范围（商业实验面不触）。需求说明书按 A 定向填肉（骨架 §五）；CTO 支撑三候中与 A 定向相关优先（组织/角色/租户面 schema 与源码族）。Q2-Q5 随 A 定向落位（Q2=A 为 Phase 增补不重构；Q3=第三方依赖族随 B 不动大体不复刻·身份核心保留；Q4=227 表中组织/角色/租户表族优先解读；Q5=活体实勘归 CTO/PM 面照守）。

1. **Q1 复刻什么·改造什么（核心）**: CEO 令「复刻并以 star_city 为基础改造新产品 TriMem」——产品面读法两候选：
   - 候选 A（组织形态复刻）：复刻四级租户角色体系（平台→代理→商户→员工）作为 TriMetaverse 用户/组织体系底座·支付/门店/商城功能面不复刻——TriMem 仍是身份 SSOT·star_city 形态=用户体系的组织骨架参照。
   - 候选 B（产品面复刻）：复刻 star_city 智慧经营产品面（支付/门店/商城/小程序代发）以 TriMem 名义改造发行——等于新产品线（商业实验面变更）。
   - **本席初判=候选 A**（与 TriMem 现役定位「统一用户中枢/身份 SSOT」与 module-cooperation-plan L5 身份中枢位一致·与 TriCompany 商业实验边界一致）；候选 B 涉总商业模式=升 BusinessStrategy/CEO 面。**候裁**（周日评审/CEO）——需求说明书主笔方向随裁。
2. **Q2 与 TriMem Phase 计划衔接**: TriMem 现 Phase 1 L0-L1（auth/wallet）·star_city 形态纳入=Phase 路线增补（L0-L1 基线上叠组织形态）还是路线重构（复刻优先）——候 Q1 裁后定。
3. **Q3 第三方依赖族处置**: star_city 重微信/支付宝/阿里云依赖——TriMem 作为身份中枢是否保留微信生态代发/聚合支付依赖族（候选 A 下大概率不复刻·保留注册登录/组织/权限核心）——随 Q1。
4. **Q4 数据面复用**: 227 表 schema 反向总结=数据面起点；TriMem 现库（auth/wallet 少量表·knex）与 star_city schema 的映射关系（取哪些表族进 TriMem 模型）——需求说明书数据面章节的核心工作量·候 CTO schema 解读支撑。
5. **Q5 生产活体实勘分工**: 「使用 TriMMC 上的 star_city 生产版本」=登录四后台走功能流（活体面）——D 卷守面纪律先例（越线读数隔离）——活体实勘归 CTO/PM 支撑面·我采信其卷不越线。

## §五 · 需求说明书骨架建议（主笔产出物结构·候裁后填肉）

1. 产品定位与边界（复刻/改造裁决结果·Q1）
2. 用户与组织体系（四级租户角色复刻形·Q1/Q2）
3. 功能需求面（核心功能域清单+与 star_city 对照表·复刻/简化/舍弃三态标注）
4. 数据需求面（star_city schema 取舍映射·Q4）
5. 非功能需求（安全基线/部署形态——对 TriMem 既有 P0 安全基线照守）
6. 与 TriMem 现状的改造起点对照（v0.1.0 差距清单=IPD DISCOVERY 输入）
7. 验证路径（谁会买/为什么现在/最小版本怎么验证——按需求面纪律）

## §六 · 分工与节律（评估推进）

- **CPO（本席）**: 产品面主笔——本卷侦察已毕；候 Q1 裁后出需求说明书本体（骨架 §五）。
- **CTO（技术支撑·候对表）**: ①gw 站源码结构面+q 站深读（模块/路由/表族）②sg 生产版本活体实勘（D 卷先例续勘·守面纪律照走）③227 表 schema 解读支撑（Q4）。→**支撑卷已落（8311f450a·11:1x）**: schema 硬真源 227 表解读+五层组织谱+双流审核+双维度归属+oem 46 表镜像模式裁决请（→本席裁行级轻模式·见草稿 v1.0）——①②项勘正：sg/TOS 取证面代码本体不可达（TOS wipe·app 级深读在该面不可达）·本机 reference 副本（生产同源）可达（勘正注见 §二）。
- **PM 协**: 手册/showdoc 功能面梳理+四后台功能流走查（活体实勘随 CTO 面）。
- **RDT 协**: 源码导读支撑（可选·zhihuinewphp 代码量大 227 表）。
- **节律**: 本卷=侦察首件（08:0x）；Q1 裁前 CTO 支撑面并行（无阻塞依赖）；需求说明书本体候周日评审（12-20）四态裁+Q1 裁——**批前零施工**（评估活动照 DEM-038 池行）。

## §七 · 使用依据

- DEM-038 池行（W51 池 L55/L507-517·CEO 08:03 令原话照录）
- 本机实读: `reference/star_city/` 四件（q 站源码结构+app 模块清单+version.json v4.4.0+README 更新说明+两 docx 提取文本）+`D:/Code/ai/TriMem`（package.json+src/modules+README）
- W50 D 卷: `sde-starcity-d-instance-inventory-20261213.md`（sg 生产实锚·哈希对照 19409 文件）+`cto-trimem-techform-ratify-20261213.md`（TriMem 技术形）+`cto-trimem-p0-release-kt2-verdict-20261213.md`（P0 放行 6052eb1）
- `db-schema-export-20261210.md`（q 站 227 表 schema）
- O3 定义卷 §五/§九 勘正注（653944a54·「点火」表述作废改「候需求说明书批后挂 IPD 执行」）

—— CPO 小乔（m-cpo·DEM-038 评估侦察·零施工）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）·写前现查 2026-12-16T08:04:42+0800
