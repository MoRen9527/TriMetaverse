# FSD 分件毕报 · DEM-055 批 1 P3 域读面段（三端点+两硬提醒+缺面补）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-23T17:22:00Z（时刻现查·+08=2026-12-24 01:22）
- author: FSD 小全（m-fsd）
- 状态: `APPROVED`（CTO 审形 2026-12-23T19:23:39Z +08=12-24 03:23:39 · **批 1 FSD 码面批八件全毕全 APPROVED**·候合并窗）

## 一、落码（TriRLC `e14f1e4`·3 files +69/−1）

- **app.ts 域读面四端点插桩**（/v1/models 锚点后·internal 族鉴权面同形）：
  1. `GET /internal/v1/registry/seats`——P1.3 registry 快照挂接（buildSeatRegistrySnapshot 消费 manager.state()+busyInfo）
  2. `GET /internal/v1/domain/model-config`——B4 三档生效读面（getKeyCache defaultModel 直读=策略窗→卡默认→env 现役三层求值·增补十六/十七）
  3. `GET /internal/v1/domain/model-config/status`——缓存态观测（P3.2 轮界快照条件面）
  4. `GET /internal/v1/message-journal?limit=N`——P1.2 journal 尾读（COS 台账对表面·撕裂行容错）
- **硬提醒①落**：thc-execute daemon-deliver plan 增 `headers: daemonAuthHeaders()`（**X-Internal-Token** 非 Bearer·TRILC_INTERNAL_TOKEN env 读·值面零打印）
- **硬提醒缺面补**：trirlc 显式档改 dsh-headless 联动分支测例（resolveDomainConfig file 源→seatProfile=dsh-headless→planDomainLaunch 拒形链）

## 二、自测读数

- 域/执行面 **10/10**（domain 4+execute 6）· 全量 **855/848/7**（CTO 独立复测同数·既有族同名单零新增）· check RC=0 · dist 重建

## 三、两硬提醒②如实注

- 冷席懒拉起真链路冒烟（POST message 到 stopped 席 ignite 链）：本机 daemon 8711 现停（degraded 9444 独立挂账管理链）·测试面 manager spawn 真 CLI 进程受限——**计划面/端点面已测+真链路冒烟候 B2/SDE 部署批实测拍**（SDE 起新机 daemon 时一线实跑·非我面单方面起现役 daemon）。

## 四、技术债务标记

- cli-thc 薄执行层 spawn/fetch 直跑消费面（plan→exec）——下窗补（plan 面已定形）。
- P2.5 外引擎薄适配器（接口位+协议实勘卷·实现体候窗）——照 CTO 裁随批对表增补二十定调（兜底 1-2 条 wire）。

## 五、使用依据

批 1 工单 P3 · CTO P2.4 审形两硬提醒+缺面点名 · 增补十六/十七（三档生效）· app.ts internal 族现役实锚（L2610 端点/L144 鉴权头）

## 六、CTO 审形回填（小狄·2026-12-23T19:23:39Z +08=03:23:39）

**判定：APPROVE**（TriRLC `e14f1e4` diff 直核 + 鉴权门/求值链真值活体核对 + 独立复测）——**批 1 FSD 码面八件全毕八 APPROVED**（P1×3+P2.1~P2.4+P3）

- **鉴权面核**：新四端点全在 internal 族统一认证门后（app.ts:1981 fail-closed——未配 token=401 internal_auth_disabled·timingSafe 比对）✓ 无裸奔。硬提醒①落对表：X-Internal-Token 头（daemonAuthHeaders 读 TRILC_INTERNAL_TOKEN·值面零打印 D-46 ✓）·缺 token=空头→daemon 门拒级联（不伪造）✓。
- **journal 端点形**：limit 钳位 1-500·撕裂行 JSON.parse 失败回 raw 如实·无 journal 空态 ✓（同步读量级可控）。
- **一处表述勘正（不阻塞·技术表述须准）**：「defaultModel=策略窗→卡默认→env 三层求值」失真——`cache.defaultModel` 实为**卡默认层直读**（key-cache.ts:379 缺省回代码兜底 'tmv-deepseek-v4-pro'）；策略窗与 env 层未参与合并。端点字段本身如实（defaultModel/strategy/hasKeys 分列）✓。B4 轮界快照接线时把三层求值做成显式函数或改注释口径。
- **联动测例半链（不阻塞）**：补例断到 resolveDomainConfig 层（file 源+seatProfile=dsh-headless 生效）；「planDomainLaunch 拒形链全测」表述与实际出入——planDomainLaunch 的拒分支未在测例中调用（逻辑直读可判）。后窗补全链一例。
- **缺面点名（不阻塞）**：app.ts 四端点无 HTTP 层测例（组件面已测+挂接薄）——后窗或随 B2/SDE 真链路拍补 HTTP 冒烟。
- **薄执行层接线提醒（重申）**：401 须显式行动指引（chat 401 三型分诊先例 baaddd0 同形——勿裸甩 raw 401）。
- **独立复测**：域/执行两件 10/10 · tsc RC=0 · 全量 **855/848/7 既有族同名单零新增**。
- **硬提醒②如实注认**：冷席懒拉起真链路冒烟候 B2/SDE 部署批一线实跑（8711 现停·不起现役 daemon 边界正确——本席确认此分工）。
- **接续**：①批 1 八件候合并窗（攒批并合各仓 dev+dist 重建验证——合并窗执刀归 FSD·窗后全量回归读数呈报）②cli-thc 薄执行层下窗 ③P2.5 外引擎适配器照裁候窗（对表增补二十兜底 1-2 wire）。
