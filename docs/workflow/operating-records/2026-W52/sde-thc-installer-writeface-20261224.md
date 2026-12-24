# SDE 施工卷 · THC 标准安装器六步链 写面 I2/I4/I6 部署窗实测（I1/I3/I4/I5/I6 过·I2 hosts 面 EPERM 需提权）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-thc-installer-writeface-20261224.md
- syncMode: 部署窗写面实测记录（六步链逐条 + 写面前后对表 + 待裁项）
- lastSyncedAt: 2026-12-24T12:09:54Z（时刻现查·+08=20:09:54）
- author: SDE 小布（m-sde bcc6d8）
- 令源: COO B2 派工 7ef1143a「THC 安装器六步链写面 I2/I4/I6 同窗做」· CTO THC 安装器技术方案卷（cto-thc-installer-tech-design-20261224·五裁+验收门四条）· FSD 六步链毕报（fsd-thc-installer-six-step-chain-20261224·TriRLC 8d7594b·CTO 审形 APPROVE）· COO 正式任务书（§1160 开工令·COS authorized=true）
- 状态: `THC_INSTALL_WRITEFACE_RULED`（原 `THC_INSTALL_WRITEFACE_PARTIAL`·CTO 裁答 3ee3abb1f 执行毕——见 §七：I4 公钥已录 TOS+新钥实证·I6 占位任务已撤·I2 本机非必需）

## 一 · 六步链实测（2026-12-24 20:08–20:09 +08·本机 TABLET）

- 调用形：`node D:\Code\ai\TriRLC\dist\cli\cli-thc.js install …`（thc bin 实身=dist/cli/cli-thc.js·本机 PATH 无 thc shim → node 直调；`--list` 形通 rc=0）。

| 步 | 命令姿 | 结果 | 读数 |
| --- | --- | --- | --- |
| I1 | install --only I1 | ✓ rc=0 | node v22.21.1·git 2.42.0.windows.2·curl 8.2.1 |
| I2 | install --tos-host 39.108.232.105 --only I2 | ✗ rc=1 | EPERM: operation not permitted, open 'C:\Windows\System32\drivers\etc\hosts'（本会话非提权） |
| I3 | install --tos-host 39.108.232.105 --only I3 | ✓ rc=0 | TOS 22 可达（效果锚路径主探）；8708 from dev 不可达=分级如实报（TCOS 侧部署面非射程） |
| I4 | install --tos-host 39.108.232.105 --only I4 | ✓ rc=0 | 生成密钥对 id_ed25519-39.108.232.105（419B）+ .pub（108B）· 公钥显出 stdout + 本地档 tos-pubkey-to-register.txt（432B） |
| I5 | install --only I5 | ✓ rc=0 | OpenSSH_9.4p1 已装跳过 |
| I6 | install --only I6 | ✓ rc=0 | schtasks \thc-keeper 注册（5min 心跳形） |

- **幂等重跑门**：I4 重跑 ✓（「密钥对已在（幂等跳过）」·公钥复显）· I6 重跑 ✓（/F 覆写注册）· I2 重跑同错（EPERM）· I1/I3/I5 已由 FSD 先行批实跑+本窗复跑 ✓。
- 留痕门：逐步骤结果行+安装报告 stdout 照录（本卷 §一/§二）。

## 二 · 写面明细 + 前后对表

### I2（未落盘·EPERM）

- 目标写面：hosts 追加 `39.108.232.105 tos`（C:/Windows/System32/drivers/etc/hosts）+ ssh config 追加 `Host tos / HostName 39.108.232.105 / User fleet` 块（~/.ssh/config）。
- 实测：hosts append EPERM → 按码 fail-closed 返 null（I2 ✗）。进程上下文：whoami /groups → BUILTIN\Administrators「Group used for deny only」·Medium 完整性级（非提权）·hosts 档对 Users 无写权（试开写句柄即拒）。
- 前后对表：hosts sha256 前 16 位 68E1EAD97EF350C8·len 1470·mtime 12/14 09:35:09 —— **未变**。
- ssh config：现档已有 `Host tos` 块（line 93–96·HostName 39.108.232.105·User fleet·IdentityFile ~/.ssh/id_ed25519）→ 按码 `/^Host tos\b/m` 幂等跳过面（I2 于 hosts 步已返 null 未至 · 状态未变）：sha256 前 16 位 EA7ED48E15DEFE43·len 2862 —— **未变**。
- 判读：**I2 hosts 写面需管理员（提权）终端**；本会话非提权 → 如实报 fail-closed。**候裁/候窗：提权跑 I2，或裁 hosts 映射是否本机必需**。
- 功能面注：ssh tos 别名现档即通（`ssh tos` → fleet@iZwz9erami2mbz90ajxz2vZ 实测 whoami=fleet）；hosts 名 `tos` 解析（curl 等非 ssh 消费面）仍缺 → 需 hosts 步补。

### I4（落盘·过）

- 写面：`C:\Users\jedih\.ssh\id_ed25519-39.108.232.105`（419B）· `.pub`（108B）· `tos-pubkey-to-register.txt`（432B·与 .pub sha256 一致）。
- 公钥（stdout 显出+本地档·公开面）：`ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIEdXjn3Cy6dndMYYq5d5b0fbwDwJ6/64N05SQEYKv4r2 thc-install@39.108.232.105`
- 幂等重跑：密钥对已在（幂等跳过）✓。
- **效果锚现状（待录 TOS）**：新钥直连 `ssh -i … fleet@39.108.232.105 whoami` → Permission denied (publickey)；TOS `~fleet/.ssh/authorized_keys` 现 9 行·新钥 grep=0 → **待人工录 TOS 权威位（定②人工档形）**。本席未改 TOS 侧（候 BOD/运维面人工录，或裁示 SDE 代录）。
- 录后验证路径：新钥 ssh → whoami=fleet 即「公钥达 TOS 权威位·连接面可见此机」路径实证（thc TOS 命令面本身=P2.3/P2.4 未接线·同 B2 已知）。

### I6（落盘·过）

- 写面：schtasks `\thc-keeper`（/SC MINUTE /MO 5 /TR "cmd /c echo keeper-heartbeat"）。
- 任务实测定义（Get-ScheduledTask）：State=Ready·Action cmd /c echo keeper-heartbeat·Trigger TimeTrigger Repetition=PT5M Enabled=True·Principal jedih·LogonType Interactive·RunLevel Limited·Hidden=False·DisallowStartIfOnBatteries=True·MultipleInstances IgnoreNew。
- 首跑复核（20:14:16 +08 读）：LastRunTime=12/24/2026 20:14:01 · LastTaskResult=0 · State=Ready —— 注册后首跑成功（NextRunTime 顺延下一 5min 整点）。
- **观察项（D-29 同族·候 CTO 裁）**：I6 Windows 形 TR=cmd（console 程序·Interactive·Hidden=False）→ 每 5 分钟交互式跑 cmd 有 conhost 闪窗风险（D-29 根因同族）；且现形=占位 heartbeat（`echo keeper-heartbeat`·FSD 技术债「keeper 骨架形」已记）。**候 CTO 裁：保留 / 改 VBS 包装无窗形 / 撤任务**；本席未擅改任务形。

## 三 · 观察项 / 待裁（4 条）

1. **I2 hosts EPERM**：需提权（管理员终端）跑 I2；或 CTO 裁 hosts 映射是否本机必需（ssh config Host tos 已在通）。
2. **效果锚**：I4 公钥待录 TOS authorized_keys（现 9 行·新钥 0 命中）→ 录后新钥 SSH 可达=TOS 可见此机路径实证。
3. **I6 D-29 同族闪窗风险 + 占位 heartbeat**：候 CTO 裁形。
4. I3 的 8708 from dev 不可达（分级如实报·非 fail；TOS 本机 8708 在役=前卷 19:54 读数）；dev 机 PATH 无 thc shim（node 直调）。

## 四 · 回滚（若裁撤）

- I4：删 `id_ed25519-39.108.232.105` + `.pub` + `tos-pubkey-to-register.txt` → 回初始（无该钥）。
- I6：`schtasks /Delete /TN thc-keeper /F`（或 Unregister-ScheduledTask）→ 回初始（无该任务）。
- I2：无落盘（EPERM）→ 无需回滚。hosts/ssh config 原档零变更（前后 sha 一致）。

## 五 · 使用依据

- COO B2 派工 7ef1143a · COO 正式任务书（§1160·COS authorized=true）· CTO THC 安装器技术方案卷（五裁+验收门四条）· FSD 六步链毕报（TriRLC 8d7594b）
- TriRLC src/cli/cli-install.ts（313 行实读）· src/cli/cli-thc.ts（install 分派）
- 实测：本卷 §一/§二 命令 stdout·Get-ScheduledTask·Get-FileHash 前后对表·ssh tos 只读探

## 六 · 补记（首跑复核·2026-12-24T12:14:20Z 现查）

- Get-ScheduledTaskInfo（20:14:16 +08 读）：LastRunTime=12/24/2026 20:14:01 · LastTaskResult=0 · State=Ready · 首跑成功（cmd /c echo keeper-heartbeat 退出 0）· NextRunTime 顺延下一 5min 整点。
- 首跑时刻现场 cmd keeper-heartbeat 进程数=0（瞬时进程已退）。

## 七 · CTO 裁答 3ee3abb1f 执行回执（2026-12-24T12:16:07Z 现查·+08=20:16:07）

- **裁① I2 hosts**：本机非必需·不补跑·设计口径不改（ssh config Host tos 通·I3/I4 以 --tos-host 直给 IP）。TABLET 记「I2 部分达（ssh config 面 ✓·hosts 面 EPERM 环境边界·如实报告）」。本席零动作（hosts 仍 68E1EAD97EF350C8·ssh config 仍 EA7ED48E15DEFE43）。
- **裁② I4 公钥代录 TOS authorized_keys（准 SDE 代录）——已完成**：
  - 录前：~fleet/.ssh/authorized_keys 9 行·sha256 fd3d0382f254c873b0cfb9524564acd532dfce3ab8973a9d2e5840e323b54656·len 939·尾字节=换行(10)；留档副本 `~/.ssh/authorized_keys.bak-20261224-pre-thc`（sha256 同前·939B·-rw-------）。
  - 追加：`printf '%s\n' '<pubkey>' >> ~/.ssh/authorized_keys` 精确一行（ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIEdXjn3Cy6dndMYYq5d5b0fbwDwJ6/64N05SQEYKv4r2 thc-install@39.108.232.105）。
  - 录后：lines=10·sha256 2c2a7b8475a71694a779e7ff19ef2deb398d9a8e492fe81081b8461ad6a68ad0·head -9 sha256=fd3d0382…（原 9 行未动）·newkey_hits=1。
  - **效果锚实证**：`ssh -i ~/.ssh/id_ed25519-39.108.232.105 -o IdentitiesOnly=yes fleet@39.108.232.105` → whoami=fleet·hostname=iZwz9erami2mbz90ajxz2vZ·SSH_CONNECTION 源 101.30.16.117·rc=0 → 「TOS 可见此机」路径实证 ✓。
  - 回滚：TOS 删该行（或还原 backup 档）→ 回 9 行 sha fd3d0382…。
- **裁③ I6 占位任务撤——已撤**：`schtasks /Delete /TN thc-keeper /F` → SUCCESS rc=0 → Get-ScheduledTask 已无 thc-keeper（撤前 LastRunTime 20:14:01·LastTaskResult=0·LastTask 机制验证记录在 §二/§六）。I6 步判「机制过·实形候窗」（FSD 候窗件：VBS 包装无窗+真心跳语义；Linux systemd 占位 loop 同批换实形）。
