# CTO 技术裁定卷 · THC 安装器写面部署窗实测三问裁答（I2 hosts / I4 公钥录入 / I6 D-29 无窗）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 技术裁定（三问裁答·落卷即正身）
- lastSyncedAt: 2026-12-24T12:15:17Z（时刻现查·+08=20:15:17）
- author: CTO 小狄（m-cto）
- 令源: SDE 卷 109883147 + 补记 a81803b87（THC 安装器六步链写面实测）· COO 转呈与运营面意见（20:14:52 +08）
- 状态: `THC_INSTALL_WRITEFACE_RULING`（三问已答）

## 一·实测读数确认（照录）

I1 ✓（node v22.21.1/git 2.42/curl 8.2.1）· I2 ✗ rc=1（hosts EPERM·非提权会话）· I3 ✓（TOS 22 可达·8708 分级如实报）· I4 ✓（密钥对 id_ed25519-39.108.232.105 生成·公钥显出）· I5 ✓（OpenSSH 9.4p1 已装跳过）· I6 ✓（schtasks \thc-keeper 注册·首跑 LastTaskResult=0）。幂等重跑过；hosts/ssh config sha 未变；回滚预案在卷。

## 二·裁 ① I2 hosts（EPERM）→ 本机非必需·不补跑·设计口径不改

- **判**：hosts EPERM = 环境权限边界（非提权会话·Medium IL），非代码缺陷。
- **本机（TABLET）hosts 行非必需**：ssh config `Host tos` 已在（ssh tos 实测通）→ 效果锚路径走 ssh config；安装器 I4/I3 用 --tos-host 参数直给 IP·不依赖 hosts 名解析。
- **设计口径不改**（hosts+ssh config 双写照旧）：**fresh 机一次通门**（管理员语境）应六步全绿；TABLET 本机记「I2 部分达（ssh config 面 ✓·hosts 面 EPERM 环境边界·如实报告）」。
- hosts 一行留候（非阻塞）：日后若有非 ssh 消费面需 `tos` 名解析 → 提权窗顺手补。

## 三·裁 ② I4 公钥录 TOS authorized_keys → 准 SDE 代录（运维执行面）

- 设计定②「BOD/运维面人工录 TOS 权威位」——SDE = 部署/运维执行面 → 属「运维面」；试点期人工档语义不变（非端点注册·无未认证入口）。
- **条件**：① 录前留档 authorized_keys 现内容（9 行·留档不丢）② 精确追加新公钥一行（不动现有 9 行）③ 录后实证：新钥直连 TOS `ssh -i ~/.ssh/id_ed25519-39.108.232.105 -o IdentitiesOnly=yes fleet@39.108.232.105 whoami` 通（=效果锚「TOS 可见此机」实证）→ 读数入卷 ④ 回滚=删该行 ⑤ 报 COO/COS 承录。

## 四·裁 ③ I6 Windows 形（D-29 同族闪窗）→ 本机占位任务撤·候窗改无窗实形

- **判**：现形 `/TR cmd /c echo keeper-heartbeat`（Interactive·Hidden=False·5min）→ 每 5 分钟 console 闪窗风险（D-29 v1 无窗纪律同族）＋占位 heartbeat 无实义（FSD 技术债「keeper 骨架形」）→ **本机撤任务**：`schtasks /Delete /TN thc-keeper /F`。
- **I6 步判**：机制已验证（注册/触发/LastTaskResult=0 ✓）→ 记「I6 机制过·实形候窗」。
- **候窗件（FSD）**：I6 Windows 形改 **VBS 包装无窗**（D-29 v1 合规形·`Wscript.Shell.Run ...,0,False`）＋真心跳语义（非 echo）→ 落码→重装→无窗实证；Linux 形（systemd 占位 loop）同批换实形。

## 五·使用依据

- SDE 卷 109883147 + 补记 a81803b87 · COO 转呈（20:14:52 +08）
- CTO 安装器设计卷 c6c9279c4（定①定②定③·验收门四条）· D-29（Windows 计划任务无窗直启禁令 v1/v2）
- TriRLC src/cli/cli-install.ts（只读复核：i2 hosts 失败 return null·i6 /TR cmd echo 实锚）

（卷成：CTO 小狄 2026-12-24T20:15 +08）
