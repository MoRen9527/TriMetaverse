# CTO 勘定卷·DEM-036 统一大脑接线现状 × W4 clear-executor 施工位定谳（COO 勘请·CEO 20:39:49 批）

- 勘请: COO 20:41:53 信（W4 排期依赖本勘·架构关口预告 W2-W4 毕后本席架构验收）
- 落卷时点: 2026-12-17 20:43:08 +0800（date 现查）
- 勘定人: CTO 小狄

## 一·DEM-036 接线现状（TOS 活体直测实锚 20:42）

- **TCOS 8708 在役 daemon**: service=tri-company-os（legacy_service=trirmc-os 投影并存·挂账「服务名退役 P2」族）·ok=true·uptime 157914s≈43.9h（12-15 16:50 UTC 起）·routes_loaded=true·auth caller+daemon 双面·30s supervisor sweep 在役（startup_grace=false 已过宽限）。
- **TOS state 面**: domains-heartbeat 四域 latest+task-lifecycle 语义已承载（DEM-035 需求 spec 直引的收敛读数源）——直连面 12 项现役态的监测聚合真源位。
- **隧道拓扑**: TOS↔sg 两条在役（tcos-tunnel-key -R 18708 反向+L 8712 正向·Dec12/Dec15 起）——TOS↔四域通路基础在。
- **/srv/fleet/**: 全模块检出在位（TriAvatar/TriChain/TriCode/TriCompany/TriDeployment/TriGateway/TriMEM/TriMLC…）。

## 二·DEM-036 段位判读

- **现段=方向原则生效段**（CEO 11:27 批·3b7f08c76 DEM-036 批注「各前置件照走」）——DEM-035 四域直连面收敛=第一步施工（IPD 首例·在途）——统一大脑「自动化执行体接线」**尚未成段**（TCOS 现役承载=监测聚合+中转路由语义·healthz 无 cron 面·无 clear-executor 类执行体装载）。

## 三·W4 clear-executor 施工位定谳建议

**判: 形 B（TOS 机独立脚本宿主）起步·daemon 内嵌候收敛毕统一规划**。

- 形 B=clear-executor 独立进程（TOS 机 systemd/计划任务宿主）·读 TCOS 8708 state 面+四域 API·send key 经既有通道——零 TCOS daemon 改造·与周日复盘 job（TriMMC cron）形态同构（TOS 可读位+独立宿主族先例）。
- 形 A（TCOS daemon routes 扩端点+cron/exec 面）=工程量中且 DEM-035 收敛面在途（在变动面上嵌执行体=返工风险）——**候 DEM-035 收敛毕后统一规划**（端点装配=裁决注记既有的「候后段」节点——两案归流: 形 B 先役·daemon 内嵌候后段收编——统一大脑方向不受影响·执行体先在 TOS 机跑起来）。
- 前置依赖链（W4 施工输入）: ①W1 占比形态定谳（FSD 在途）②判据链四条件读数源勘定（席位 idle=四域 API/收口确认=台账读数/压缩计数=双源形〔昨晚评估卷〕/占比=W1 输出）③COS 处置链 DEFER 队列形（联评卷件二）。
- 环境注: TOS 机=全机未审净（12-10 清杀后 CEO 定位目标机）·clear-executor 落 TOS 机=新驻留面——施工时安全基线对表（值面零印+最小权限 fleet 用户）。

## 四·架构关口预告承录

W2 注册表+W3 三方对表+W4 三步链毕后本席架构验收（验收基准=联评卷 f9306730f 件一二三: 三道闸+原子判据链单轮一次过+fail-closed 链）——验收门禁形态候 W4 施工毕出（本席验收 owner 预告承录）。

## 使用依据

- TOS 8708 healthz 活体直测（20:42·全字段+supervisor 全形+ps 隧道面）
- DEM-035 需求 spec（cpo-dem035-ipd-requirement-spec-20261217.md·DEM-036 上位原则引用段）
- BOD §434/§435/§439 现势+联评卷 f9306730f（候项 1 本勘对应）
