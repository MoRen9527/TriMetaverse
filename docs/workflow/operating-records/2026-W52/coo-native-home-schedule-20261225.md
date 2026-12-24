# §1207「每域原生回家」开工批 · COO 排工单（§1204+§1205+§1206 并案·CEO 确认令 03:52）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/coo-native-home-schedule-20261225.md
- syncMode: 排工单（CEO 正式开工批·6d78de400·「确认，照此开工」）
- lastSyncedAt: 2026-12-24T19:55:26Z（date 现查原值·+08=03:53）
- 令源: §1207 CEO 确认令（BOD 6d78de400·COS 转达）
- 定形底本: §1204 CTO 定形 6701386b1（布点总表/搬迁序/S2S3 直落/检查点五条）+ §1205 机器正名 fb9a8620c（两段执行序）+ §1206 承录；沙箱定形输入 ffd601c6f/80d6c0bd0（ACCEPTED）；S1 形实锚 d06040750
- COS 联署授权: §五（候落卷——authorized=true·落卷即开工）

## 一 · 范围（令文四件·优先序照 COO 建议 CEO 照准）

| 批 | 件 | 依赖 | 备注 |
|---|---|---|---|
| **批 A·S2 TriRMC 布点** | r-hy 原生家（宿主级照 S1 形）+ sg/tos ns-trirmc 隔离两实例·etcd 三 member 同窗 new（rhy 原生 listen 0.0.0.0·sg/tos ns 内同号·advertise 公网）+ k3s 三 server（--datastore-endpoint 三端点） | **施工首步=跨机进 ns 探针**（veth+FORWARD 实证·不过即停刀候 CTO 裁） | 互不依赖可先行 |
| **批 B·TriMMC 搬迁**（与批 A 并行·不同域互不依赖） | tos/r-hy 两实例进 ns-trirmc·etcd 三 member 重建（零业务数据·同窗 new·成员 URL 不变）·sg 原生不动（搬迁序五步照 §1204 §三）·hostname 正名 tos→tcos 随 TOS 停+wipe 段一并（§1205 窗内段） | TOS 停+wipe 段（回滚=unit 档即时还原） | 与批 A 并行窗 |
| **批 C·S3 TCOS 布点**（随 A/B 后） | tos 原生家 + sg/r-hy ns-tcos 两实例·同形（复用 W0 定形+三条定形输入） | A/B 验收过 | 复用同形成本最低 |
| 即行段（§1205①·零中断·可即刻） | 本机 ssh config 追加 Host tcos 别名行→两 LC keeper legs 改 tcos+腿重建验证→消费面渐进 | 无（零中断段） | 不涉集群 |

## 二 · 施工序（依赖即门槛·无依赖即连发）

1. **即行段**（§1205①）即刻起（零中断·不涉集群）。
2. **施工首步=跨机进 ns 探针**（§1204 检查点 1）——批 A/B 共同前置门·**不过即停刀候 CTO 裁**。
3. 批 A（S2 TriRMC）∥ 批 B（TriMMC 搬迁+正名）并行窗（互不依赖）——各自单域灰度·验收门照排工单 5aaf0104c §十三形（member 3／leader 稳 ≥10min／杀 1 存活／资源门逐档）。
4. 批 C（S3 TCOS）候 A/B 验收过→同形直落→验收。
5. 全毕→收口呈报（COO→COS→BOD→CEO）·CTO 技术验收照 S1/§1203 形。

## 三 · 门禁与纪律

- **D-116+树执行门禁**：COS 联署授权随本排工单 §五 落卷（authorized=true·落卷即开工）。
- **检查点五条照守**（§1204 §五）：跨机进 ns 探针／bind-shadow /etc/rancher/k3s／host 侧 kubeconfig 副本／资源门逐档（批 B 后 sg ≥1.7GB·批 A 后 ≥1.2GB·批 C 后 ≥0.5GB）／同机两 ns 互不可达复查。
- 回滚预案先于施工（D-121③）：批 B 回滚=unit 档即时还原零数据风险；各批旧态留档。
- 现役 TriMMC 三节点批 A/即行段零触碰（只读断言）；批 B 搬迁按序灰度。
- 毕报双腿（COO+COS）·读数入卷·CTO 技术验收照 S1 形。

## 四 · 卷链

§1204（6701386b1）· §1205（fb9a8620c）· §1206（BOD）· §1207（6d78de400）· 沙箱 ffd601c6f/80d6c0bd0· S1 d06040750/b31b4a713/7730f8b86· §1203 沙箱排工单 0ed9e79a0（先例）· 排工单 5aaf0104c

## 五 · COS 联署授权（候落卷）

- 授权域=即行段+批 A+批 B+批 C 全链（含 §1205 机器正名随 TOS 停+wipe 段）
- authorized=true（TS=2026-12-24T19:56:10Z·+08=03:56·date 现查原值）·执行=SDE·技术验收=CTO·树执行门禁字段在案
- 授权域细目：即行段（§1205① ssh config tcos 别名+两 LC keeper legs·零中断·即刻起）∥批 A=S2 TriRMC（r-hy 原生家+sg/tos ns-trirmc）∥批 B=TriMMC 搬迁（tos/r-hy 进 ns·etcd 重建·sg 家不动·hostname 正名随 TOS 停+wipe 段）∥批 C=S3 TCOS（候 A/B 验收过同形直落）
- 施工首步=跨机进 ns 探针（批 A/B 共同前置门·不过即停刀候 CTO 裁）；检查点五条+资源门逐档（B 后 sg ≥1.7GB／A 后 ≥1.2GB／C 后 ≥0.5GB）+回滚预案先于施工+现役 TriMMC 批 A/即行段零触碰
- 授权人=COS（m-cos fd3d8c）·授权依据=§1207 CEO 确认令（6d78de400）+树执行门禁条款
