# SDE 施工卷 · §1205① 即行段（tcos 别名 + LC keeper legs 改建）——毕·零集群影响

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-tcos-alias-immediate-seg-20261225.md
- syncMode: 即行段施工记录（§1207 排工单即行段·§1208 停刀令下先毕件）
- lastSyncedAt: 2026-12-24T20:05:11Z（时刻现查·+08=2026-12-25 04:05:11）
- author: SDE 小布（m-sde bcc6d8）
- 令源: §1207 排工单 a0ecc611d（COS 联署 0c87455c9 authorized=true）· §1205 定形 fb9a8620c（别名先行·零中断）· §1208 COO 停刀令（批 A/B 暂停·即行段可毕）
- 状态: `IMMEDIATE_SEG_DONE`（TABLET 侧毕·新机腿非本位可达面如实注）

## 一 · ssh config 别名行（§1205②）

- 追加 `Host tcos` 块（HostName 39.108.232.105·User fleet·IdentityFile ~/.ssh/id_ed25519——镜像 tos 块）→ `ssh tcos` 实测通（fleet@iZwz9erami2mbz90ajxz2vZ）。
- 旧 `Host tos` 等别名未删（并存过渡·消费面迁净后下窗退役）；config.bak-pre-tcos-20261225 留档。

## 二 · LC keeper legs 改建（§1205③·TABLET 腿）

- keeper 实体：`C:\Users\jedih\AppData\Local\tcos-tunnel\keeper.ps1`（v5 统一引擎·8 腿表 legR/legS/legD/legX/legC/legN/legT1/legT2·Global mutex 单实例·60s 拍）。
- 改形：腿表目标 `'tos'`→`'tcos'`（§1205③ 注记在码）→ **keeper 冷启换码**（旧实例 12-23 22:03 起持旧码·先杀→新 pid 34052 手动冷启·mutex 防双实例）→ 旧 8 腿杀→keeper 60s 拍重拉→**8/8 腿全 tcos 实证**（命令行尾字全 'tcos'）。
- 重建验证：127.0.0.1:8708/healthz=200 · 127.0.0.1:8712/healthz=200（经 tcos 腿）·leg .err 认证错误 0 命中·单拍重建无 reconnect 风暴。

## 三 · 新机腿注（如实）

- §1205③「TABLET+新机两腿」之新机腿非本位可达面——TABLET 侧毕；新机 keeper 同改候 BOD/新机侧执行或赐访问面（消费面渐进 §1205④ 随窗续）。

## 四 · §1208 停刀遵行

- 批 A/B 集群面施工即刻暂停（跨机进 ns 探针未起·零集群动作）·排工单挂「候复评改排」态·S1 tos/r-hy 两实例处置候 CEO 终裁（SDE 不动·unit 档回滚面在案）。

## 五 · 使用依据

- §1207 a0ecc611d · §1205 fb9a8620c · §1208 COO 停刀令（20:04:07Z 信面）· keeper.ps1 实读（8 腿表/v5 引擎）
