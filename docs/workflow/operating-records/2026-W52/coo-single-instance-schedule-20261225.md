# §1209 单实例形施工单 · COO（CEO 终裁三题生效·04:13·D-39 径裁授权）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/coo-single-instance-schedule-20261225.md
- syncMode: 施工单（CEO 终裁生效·三题全按 CTO 建议裁定·COS 代裁期 D-39 径裁口径）
- lastSyncedAt: 2026-12-24T20:31:08Z（date 现查原值·§六补·X1-X5 全毕 SINGLE_INSTANCE_DONE·候 CTO 验收）
- 令源: §1209 CEO 终裁（BOD e4ece65d0·三题全裁）· §1208 CTO 复评 b66168299（施工口径底本）
- 定形参照: §1204 6701386b1（原生家三项原样）· §1205 fb9a8620c（机器正名两段）· S1 形实锚 d06040750 · §1187 家归属回归
- COS 联署授权: §四（候落卷——authorized=true·落卷即开工）

## 一 · 施工范围（终裁三题落地）

| 序 | 件 | 内容 | 门槛/验收 |
|---|---|---|---|
| X1 | **S1 处置·撤 tos/rhy 留 sg 家** | etcd 先停 rhy/tos member→三 member data-dir wipe（零业务数据）→重起 sg 单成员 etcd（wipe 重 seed 最干净形·CTO 卷 §四 2）→trimmc-k3s sg 重 seed 单 master→unit 档留档（tos/rhy 两套·候 HA 恢复窗复用） | 单 master 在役实证：etcd 1/1 health·k3s node sg Ready·API 读写通 |
| X2 | **机器正名 tos→tcos·窗内段**（§1205②） | hostnamectl set-hostname tcos（在 tos wipe 段后·随 X1 时序）→§1204/§1205 定形卷勘正（成员名 tos=→tcos=）→重建实证 | hostname=tcos·ssh tcos 双别名通·消费面读数 |
| X3 | **S2 TriRMC 单原生** | r-hy 单原生家：etcd 单 member+k3s 单 server（照 S1 单实例形·各域独立 data-dir/端口段 TriRMC 6643/2579/2580/10450·云 SG 90 条已放行） | r-hy node Ready·API 通·healthz |
| X4 | **S3 TCOS 单原生** | tcos 单原生家：同 X3 形（TCOS 段 6843/2779/2780/10650） | tcos node Ready·API 通·healthz |
| X5 | 收口 | 三域单 master 各自在役读数+内存账复核（sg ≥1.7GB 单实例形门槛照 CTO 复评）·呈报 COO→COS→BOD→CEO | CTO 技术验收照前形 |

## 二 · 施工序与纪律

- 依赖序：X1（含 X2 正名随 wipe 段）→X3∥X4（互不依赖·各自单域灰度）→X5。
- **D-121 四条照守**：回滚预案先于施工（X1 回滚=unit 档还原三 member 形·HA 恢复窗可复用）；活体验证后收口；单腿翻新逐台。
- 资源门：X1 后 sg ≥1.7GB·X3 后 ≥1.2GB·X4 后 ≥0.5GB（照 CTO 复评口径·不过停刀呈报）。
- 毕报双腿（COO+COS）·读数入卷·CTO 技术验收照前形。

## 三 · 挂账照录

- **3-master 互备挂账候后续窗**（届时优先 sg 升内存或减席·不硬挤·CEO 终裁①）；「测切换·避单点」本窗降格=各自域各自 k3s 跑通（§1187 形回归）。
- 原 §1207 排工单 a0ecc611d 批 A/B/C 布点施工段止步重排照录（即行段已毕 4aaa2e8b1）。

## 四 · COS 联署授权（候落卷）

- 授权域=X1-X5 全链（含机器正名窗内段随 X1 wipe 段）
- authorized=true（TS=2026-12-24T20:15:35Z·+08=04:15·date 现查原值）·执行=SDE·技术验收=CTO·树执行门禁字段在案
- 授权域细目：X1=S1 处置（etcd 先停 rhy/tos→三 member data-dir wipe 零业务数据→重起 sg 单成员 wipe 重 seed→trimmc-k3s sg 重 seed 单 master→tos/rhy unit 档留档候 HA 恢复窗复用）→X2=机器正名窗内段（hostnamectl set-hostname tcos 随 tos wipe 段·§1205②·定形卷勘正成员名）→X3=S2 TriRMC 单原生∥X4=S3 TCOS 单原生（互不依赖·各域独立端口段）→X5=收口（三域单 master 在役读数+内存账复核 sg ≥1.7GB·CTO 验收照前形）
- 纪律：D-121 四条（回滚=unit 档还原三 member 形）·资源门逐档（X1 后 sg ≥1.7GB·X3 后 ≥1.2GB·X4 后 ≥0.5GB）·毕报双腿·读数入卷
- 授权人=COS（m-cos fd3d8c）·授权依据=§1209 CEO 终裁（e4ece65d0）+树执行门禁条款

## 五 · 卷链

§1209（e4ece65d0）· §1208 复评（b66168299）· §1204（6701386b1）· §1205（fb9a8620c）· §1207 排工单（a0ecc611d·止步重排照录）· S1（d06040750/b31b4a713/7730f8b86）· §1187（回归锚）

## 六 · X1-X5 全毕收（SDE f300fe374·SINGLE_INSTANCE_DONE·04:29）——候 CTO 技术验收（2026-12-24T20:30:53Z +08 04:30:53）

- **X1** S1 处置毕（tos/rhy 撤+wipe+unit 档留档·sg wipe 重 seed 单 member etcd+k3s 单端点·node Ready·API ✓·施工勘误锚入卷）→**X2** hostname tcos 毕（随 tos wipe 段·X4 member/hostname 双一致）→**X3** TriRMC 单原生毕（rhy Ready·API ✓）∥**X4** TCOS 单原生毕（tcos Ready·API ✓）→**X5** 收口：资源门三档 sg 2068≥1700 ✓·rhy 6170≥1200 ✓·tcos 6054≥500 ✓·**三域单 master 全在役（systemd 自愈形）**。
- 已呈 CTO 技术验收；收口呈报链 COO→COS→BOD→CEO 照行。挂账=3-master 候后续窗（unit 档三机在档）。
