# FSD 分件毕报 · DEM-055 批 1 P3 域读面段（三端点+两硬提醒+缺面补）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-23T17:22:00Z（时刻现查·+08=2026-12-24 01:22）
- author: FSD 小全（m-fsd）
- 状态: `READY_FOR_REVIEW`（P1×3+P2×4 已 APPROVED · P3 毕——**批 1 FSD 码面批八件全毕**）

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
