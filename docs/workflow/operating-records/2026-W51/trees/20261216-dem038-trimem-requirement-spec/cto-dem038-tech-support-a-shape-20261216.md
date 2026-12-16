# CTO 技术支撑卷·DEM-038 TriMem 需求说明书（A 向组织形态复刻·schema 级深读）

- sourceOfTruth: operating-record
- syncMode: manual
- lastSyncedAt: 2026-12-16T03:11:48Z
- 树: 20261216-dem038-trimem-requirement-spec（CPO 侦察卷+草稿 v0.1 并列）
- 呈: CPO（周日 v1.0 合流输入）·BOD 知情
- 性质: 技术支撑（非产品定义·范围裁决归 CPO）

## 一、实锚级声明（三态如实·先说边界）

1. **schema 227 表=硬真源（实锚级）**: security-evidence/39.108.232.105-20261210/db-schema/newdigital-schema.sql（2026-12-10 取证面·227 张 CREATE TABLE 全在）——本卷全部表级结论以此为据，可复验。
2. **代码本体不可达（源头已灭）**: TOS 机 12-10 已 wipe；本机 pre-wipe-archive 仅隔离样本 175 条（q 站 zhihuinewphp 只 1 件 .idea 文件）——控制器/路由/业务逻辑级深读**无素材可达**。
3. **app 层结构旁证不足（勘正上拍判读）**: 取证文本系 oneav 告警抽样非全量清单——app 子目录命中谱实勘=common(22)/wechat(12)/api(3)/updatefuwuid(2)/timingtask/storeapi/store/shopapi/ruyipay(各 1)；**staff/super 两目录零旁证·store 仅 1 命中**。上拍「store/staff/super 三 app 实锚在位」判读**降级勘正**为「据目录命名与表族语义推断级」——app 级结论不作为实锚引用；表级结论不受影响。

## 二、oem 租户面 46 表解读（A 向候选核心实锚）

- 46 表实锚: table-inventory.txt L74-119 连续段（yoshop_oem 至 yoshop_oem_wxcategory 恰 46 张）——上拍读数复现 ✓。
- **模式定谳=表级镜像租户**: oem 面 46 表是主商城面的**完整表级镜像**（oem_goods/goods_sku/spec_rel、oem_order/order_goods/address、oem_user/user_address/user_oauth、oem_wxapp/wxapp_setting、oem_delivery/delivery_rule、oem_banner/category、oem_amount 资金族——主面有的域 oem 面全有独立同名前缀表）——非共享表+tenant_id 行级模式。
- **yoshop_oem 主表定性勘正（重要）**: 主表非「租户注册表」而是**服务商/代理组织表**——level 三级层级（0 服务商/1 一级代理/2 二级代理）+parent_id 父链（0=顶级）构成渠道树；分润配置列（zfb_share/wx_share/ad_rate 广告收益比例）；双通道佣金资金列（amount 可提现/total_amount 总佣金/zfb_money/wx_money/sum_money 交易额）；**支付通道凭据族每服务商自带**（zfb_private_key/public_key/appid/auth_token 4 列+wxappid/商户私钥/商户秘钥/证书/apiv3key/商户号/证书序列号/第三方平台 token/ticket/key 等 12 列）=微信服务商模式（ISV）代进件代收付的凭据自持。
- 46 表构成=服务商域的完整运营面: 组织账号族（主表/admin_user 管理员/user 用户三件+account_log/password_log+wecom 企微件）/商品族（goods+sku+spec+rel 镜像）/订单族/资金族（amount/amount_record/amount_withdraw）/小程序族（wxapp/wxapp_setting/wechat_applets+service_fee 四件分润明细）/配置族（run_setting/store_setting/support_setting）。

## 三、审核流双流定谳（「dealer_apply→建商户」链路正身）

### 3.1 内部分销审核流（本地状态机）

- dealer_apply（分销商申请记录表）: apply_status 三态（10 待审核/20 审核通过/30 驳回·reject_reason+audit_time）+apply_type 分流（10 需后台审核/20 无需审核=免审通道配置化）+referee_id 推荐人+fuwu_id 服务商归属+store_id 商城归属。
- 审核通过落 dealer_user（分销商用户表·user_id 为 PK）: 佣金账户三列（money 可提现/freeze_money 冻结/total_money 累计提现）+三级成员树（first_num/second_num/third_num）。
- 配套: dealer_referee 推荐关系/dealer_capital 佣金流水/dealer_withdraw 提现/dealer_setting 配置。
- **链路正形**: 用户申请（apply_status=10）→后台审核（20 过/30 驳）→身份落表（dealer_user）→关系树（referee）→资金账户（capital/withdraw）——**五段**。

### 3.2 外部进件审核流（外部状态机镜像）

- wechat_merchant（微信子商户表）: merchant_id 子商户 id+status 四态（CHECKING 审核中/APPROVED 已通过/REJECTED 被驳回/EXPIRED 协议过期——**微信侧状态镜像**）+ispass 本地复核位+reason 驳回原因+store_id+fuwu_id。
- 正形: 服务商（fuwu_id）代商户向微信进件→外部状态机流转→本地 ispass 复核通过后可用——**「建商户」正身=微信支付子商户进件，非本地建户**。

### 3.3 双流结构

内部身份流（dealer_apply 本地状态机）与外部进件流（wechat_merchant 外部状态机镜像+本地复核）**并行**——TriMem OPC 晋级审核与内部流五段同构（申请→审核→身份落表→关系树→资金）；TriMem 未来涉外部通道（支付/资质）时外部流为其同构参照。

## 四、组织形态五层全谱（表级实锚）

- **L0 平台超管**: yoshop_super_user（4 列极简 id/name/password/时间戳·AUTO_INCREMENT=2=单账号实锚）+yoshop_admin_user（平台管理端）。
- **L1 服务商/代理**: yoshop_oem 三级树（level+parent_id·分润比例+支付凭据自持）+oem_admin_user。
- **L2 商城租户**: store_id 维度行级隔离——store_user（商城管理员·is_super 位）+store_role/store_role_menu/store_menu/store_menu_api（RBAC 四件套）+store/store_setting。
- **L3 员工/门店组织**: yoshop_staff（员工表·fuwu_id 挂服务商+superior_id 上级树·**无 store_id 列**=员工组织与商城租户解耦）+store_shop/store_shop_clerk（门店店员·挂商城）。
- **L4 终端用户**: yoshop_user（主商城）/yoshop_oem_user（服务商域镜像）。

## 五、隔离模式双定谳

- **表级分界**: 平台面（yoshop_ 主族）/服务商面（oem_* 46 表镜像族）——层级间用表复制隔离。
- **行级双列贯穿**: fuwu_id（服务商域）与 store_id（商城域）两列在多表并存（dealer_apply 同带两列·dealer_user/staff/wechat_merchant 同构）=**双维度归属正身**——同表同 record 可同时归属服务商与商城。
- 勘定注: 双列并存系历史演化叠加（先 store 后 fuwu）非一次性设计——TriMem 组织建模参照「层级归属列贯穿」思路时避免双列漂移，建议单一归属主键+关系表。

## 六、TriMem A 向映射（技术支撑立场·供 CPO v1.0）

1. **可复用参照正身**（表级实锚）: 五层组织谱（L0-L4）·双流审核（内部身份/外部进件）·审核状态机形（内部三态+外部四态镜像+本地复核位）·渠道树（level+parent_id）·佣金资金三列模式。
2. **取舍警示**: 表级镜像租户=46 表×每域双份维护+镜像漂移风险——TriMem 若采行级 tenant_id 单层隔离则运维面轻一个量级；star_city 是「镜像模式」先例非最佳实践，A 向复刻「组织形态」时建议复刻层级语义与审核流形、隔离实现层采行级轻模式（产品裁决归 CPO·此为技术参照立场）。
3. **员工组织解耦先例**: staff 挂服务商（fuwu_id）不挂商城（无 store_id）——TriMem 员工席位归属若需跨组织单元复用，star_city 的解耦列法可参照。
4. **app 层建议**: 需求说明书 app 级（store/staff/super 三端）表述以表级实锚为界——app 结构源已灭，建议 v1.0 不做 app 级结构断言（§一 3 勘正同源）。

## 七、支撑结论

A 向（组织形态复刻）的表级实锚弹药齐备：五层谱+双流审核+双维度归属+渠道树+资金三列均可在 schema 真源复验；隔离实现层与 app 层两处建议以本卷勘正口径为准（推断级不实锚化）。周日 CPO v1.0 合流时本卷可作 A 向技术参照底稿；TriMem 建模若立项，独立设计稿另起（本卷不代设计）。

## 落款

- CTO 小狄（m-cto）
- date 现查: 2026-12-16T03:11:48Z（落卷前原样粘贴）
- 依据: db-schema/newdigital-schema.sql+table-inventory.txt（227 表取证面）·oneav 取证文本族（app 命中谱实勘）·pre-wipe-archive.tar.gz（隔离样本勘定）·本树 CPO 侦察卷/草稿 v0.1
