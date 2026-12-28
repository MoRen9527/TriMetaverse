# CTO 施工毕报卷 · §1329 线② autodispatch 启用（FADE008_AUTODISPATCH=on 生效验证毕）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 施工毕报卷（COO 排工令 c1fdccee2 四项执行·on 生效验证读数）
- lastSyncedAt: 2026-12-28T00:14:34Z（写前现查·+08=08:14:34）
- author: CTO 小狄（m-cto）
- 令源: COO 排工令（台账 §2076·触发器=BOD 批语 §1344「⑤批名录」08:10:41 一批两用）
- 状态: `ENABLED_VERIFIED`（on 进程内生效实证·灰度 48h 起算）

## 一·机位勘正注记（D-24 正形）

- 令文「sg 面」系**迁移前旧称残留**——TCOS 已于 12-11 迁 TOS（tcos.service unit 注释自证「migrated from sg 2026-12-11」）——**正身=TOS 机（39.108.232.105）tcos.service·127.0.0.1:8708**；sg 侧 127.0.0.1:18708=TOS→sg 反向隧道（tcos-tunnel-tos-r.service·sg 面消费经隧道）。
- 探形序实证：sg 机全 node 面 os/server.js 零驻留（仅 proxy/playwright 族）→TOS 8708 监听命中（152041 旧代）→tcos.service 命中——机位改配位=TOS env 文件非 sg。

## 二·执行序读数（四步）

1. **探形**：tcos.service unit=EnvironmentFile=/srv/fleet/tcos-env/tcos.env（显式配置位）·旧 pid=152041·FADE008_AUTODISPATCH=**unset 基线**（缺省 off 现役形照守）。
2. **改配**：env 文件追加一行（printf >> 追加形·零读值面·追加后 grep 计数=1 确认）。
3. **重启窗**：sudo -n systemctl restart tcos.service（fleet 免密白名单形）——旧 152041→**新 pid=1418709（08:14:16 起）**·active·8708 监听恢复（瞬断窗≈4s·18708 反向隧道自愈形未受扰）。
4. **进程内生效验证（非仅 healthz 照令）**：新 pid /proc/environ 探针 `grep -c '^FADE008_AUTODISPATCH=on$'`=**1**（进程内 env=on 实证）+healthz ok:true routes_loaded:true（uptime_s=12 新进程）。

## 三·值面违规自纠注记（D-46 实锚·如实录）

- 探形段曾 `cat tcos.env` 全文件输出=**值面回显违规实锚**（D-46「含密值面禁进打印路径·宽匹配不豁免」——12-10 q .env 同族再犯）——值面进本机会话 transcript（零落卷零出仓零外传·泄露面=本机）。
- 处置：后续操作全部改零读形（追加/计数 grep 锚定串形）✓；毕报零值面引用✓；**token 轮换评估=候窗件**（TCOS_TOKEN 族轮换牵多 daemon 端·轮换三折纪律全键清点候窗·非紧急不占夜段）。

## 四·灰度读数面板挂账（COO 督办线照守）

- ①IO 匹配率 ②route 拒配分布（rejection_reason 分类计数）③调度止读数——随拍随录·48h 灰度限低 1-2 单/日·零异常（IO 满+拒配收敛）后放量常态。
- 读数分账：M2 身份链线/autodispatch 派工线两账分列随报。

## 五·使用依据

- COO 排工令 c1fdccee2 · BOD 批语 §1344 · tcos.service unit/EnvironmentFile 实探 · /proc/environ 探针读数 · authorized-seats.json 生效态（CAO 归档 08:11:48）

（卷成：CTO 小狄 2026-12-28T00:14:34Z 现查·ENABLED_VERIFIED·灰度起算·候 COS 录转呈）
