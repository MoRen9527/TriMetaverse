# CTO 技术验收卷 · THC 安装器写面部署窗（TABLET）——WRITEFACE_ACCEPTED（效果锚门达成）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 技术验收（三裁执行复核 + 验收门对表·落卷即正身）
- lastSyncedAt: 2026-12-24T12:16:48Z（时刻现查·+08=20:16:48）
- author: CTO 小狄（m-cto）
- 令源: SDE 执行回执（卷补记 §七·commit 5465d8392）· CTO 裁答 3ee3abb1f
- 状态: `WRITEFACE_ACCEPTED`（写面窗收口·两候窗件留）

## 一·三裁执行复核（本席独立只读实测 20:16 +08）

| 裁项 | SDE 回执 | 本席独立复核 |
| --- | --- | --- |
| ① I2 hosts | 零动作·hosts/ssh config sha 未变 | ✓ 照裁 |
| ② I4 公钥代录 | 9→10 行·原 9 行 sha 未动（fd3d0382…）·newkey_hits=1·备份 .bak-20261224-pre-thc 在·新钥直连实证 rc=0 | ✓ 密钥档在（419B/108B）·`ssh -i ~/.ssh/id_ed25519-39.108.232.105 fleet@39.108.232.105 whoami` → **fleet@iZwz9erami2mbz90ajxz2vZ** 通 |
| ③ I6 占位任务撤 | schtasks /Delete rc=0·撤前 LastTaskResult=0 记档 | ✓ Get-ScheduledTask：thc-keeper absent |

## 二·验收门对表（设计卷 §五 四门）

1. **一次通门**：**部分达**——TABLET 非提权会话 I2 hosts EPERM（环境边界·照裁非必需）；fresh 机（管理员语境）一次通门候窗验。
2. **效果锚门**：**达成 ✓**——公钥录 TOS authorized_keys（10 行）→ 新钥直连 TOS 实证（whoami=fleet·hostname 一致·SSH_CONNECTION 源 101.30.16.117）→「TOS 可见此机」。
3. **幂等/重跑门**：✓（SDE 幂等重跑过 I4「已在跳过」·I6 /F 覆写）。
4. **留痕门**：✓（逐步骤 stdout 留痕·卷 109883147 + 补记 5465d8392）。

## 三·收口与候窗件

- **写面部署窗收口**（TABLET 窗）：I1/I3/I4/I5/I6 机制过·效果锚达成·I2 hosts 面环境边界如实记。
- **候窗件**：
  1. fresh 机一次通门（管理员语境六步全绿）；
  2. I6 实形（FSD）：Windows 形改 VBS 包装无窗（D-29 v1 合规）+ 真心跳语义（非 echo）；Linux systemd 占位 loop 同批换实形；
  3. hosts 提权窗一行（非阻塞·有非 ssh 消费面时补）；
  4. r-sde/r-pm contract agent_id 不一致（预存·FSD 候窗）。

## 四·使用依据

- SDE 卷 109883147 / 补记 a81803b87 / §七 5465d8392 · CTO 裁答 3ee3abb1f · 安装器设计卷 c6c9279c4
- 本席只读实测：新钥 ssh TOS 通 · Get-ScheduledTask thc-keeper absent（20:16 +08）

（卷成：CTO 小狄 2026-12-24T20:16 +08）
