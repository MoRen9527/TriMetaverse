# R4 窗三件施工卷（FSD·件A 隧道腿+件B key 勘+件C 错位回溯·COO 派工令 02:28 承）

- sourceOfTruth: 本卷（R4 窗·COS 裁语 02:28+BOD ③准派承·fsd 续任）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 施工形: 勘定→反转即报→COO 选① 准（02:30）→施工→活体三断言

## 件B key 面勘定（毕·反转实锚）

1. **「TOS tcos-backup-key 互信现成」前提崩**：tcos-backup-key.pub 在 TOS ~/.ssh/（finger l/JlWx7...·comment=tcos-backup-20261213·12-13 铸）但 TOS authorized_keys 零含+**私钥三机零持位**（河源 ~/.ssh 只 id_ed25519+config·本机只 id_ed25519·TOS=pub only）——互信「现成」系误载（正谱采 COO ACK）。
2. **现役互信正谱**：本机→TOS 免密✓（jedih rruZQZ 在 authorized_keys）·sg→TOS✓（sg-fleet-tos-deploy qSxC60·20261212）·TOS→sg✓（tcos-tunnel-key 模板形）——河源→TOS=未通（前提缺口）。
3. **COO 选① 准**（02:30）：新铸专用 key+部署一行+模板同构 unit——报备并行干形·三护栏全符。

## 件A 隧道腿建（毕·活体三断言全绿·判据②通）

1. **key 铸**：河源 ssh-keygen ed25519=/home/fleet/.ssh/rhy-tos-tunnel-key（finger=k3ojpsv7Fcn7KxC7RWhi1YtikmldtdwF0WcU7Dfzb2c·comment=rhy-tos-tunnel-20261214·fleet 600）。
2. **pub 部署**：管道直传（ssh R-HY cat | ssh TOS append）→finger 对表 grep=1 ✓——**双 pin 落形**：改前三 finger 快照（ApXOEo/qSxC60/rruZQZ）+改后四行谱；key 行自带 comment+注释行「# rhy-tos-tunnel-20261214 COO 派 R4 窗 FSD 施工（回退=删上一 key 行及本行）」（文案初错位 sed 改正实锚）。
3. **互信活体**：河源→TOS ssh（-i 新 key·accept-new）=AUTH_OK_FROM_RHY+TOS hostname（iZwz9erami2mbz90ajxz2vZ）✓。
4. **unit 落**：/etc/systemd/system/bod-tcos-tunnel-rhy.service（模板 tcos-tunnel-tos-r.service 同构——ssh -N -o ServerAliveInterval=30 -o ServerAliveCountMax=6 -o ExitOnForwardFailure=yes -o StrictHostKeyChecking=accept-new -i rhy-tos-tunnel-key **-R 127.0.0.1:18710:127.0.0.1:8710** fleet@39.108.232.105·User=fleet·Restart=on-failure·RestartSec=5）——daemon-reload+enable --now——pid=1204098·active。
5. **端口选位**：TOS 回环现役勘（18711-18715+8708/8709/8711/8713 占）→**18710 空位选定**。
6. **活体三断言全绿**：①TOS curl 127.0.0.1:18710/healthz=**200 ok:true**（隧道通+河源回环达）②带新 token /internal/v1/agents=**200**（四点同值 5563cb42 经隧道生效——**消费链全通双闭环**：件② 错位修复+通道新建同窗闭）③外网照拒复锚（exit 7·bind 127.0.0.1 照守）。
7. **回滚锚三件**：unit rm+disable（一步撤）·authorized_keys 删 key 行及注释行·key rm。
8. **雷钉照守**：新 unit=零触现役（新落非改）·值面零出机全程（token/key 值只 sha8/finger 读数形）。

## 判据① 河源→sg git 流转通（毕）

1. TriCompany-rc 原状勘定：origin=**/tmp/tcompany-b8.bundle**（T1 clone 源·sg remote 未接）。
2. sg remote 正形勘定（本机 TriRMC/TriCompany 照搬）：`ssh://fleet@47.245.122.61/srv/git/<REPO>.git`（sg bare 仓位 /srv/git/）。
3. 河源补 sg-server remote→**ls-remote=cb924da 通**（通道+互信+sg bare 三合一实锚·读通+push 同 ssh 通道写面）——流转通双面实锚。

## 件C 错位时长回溯（毕·≈38.5h 入档）

1. TOS dispatch journal=/var/lib/tri/tricompany/dispatch-journal.jsonl（198KB·fleet·尾 mtime Dec 14 00:20）。
2. 首现 bridge_fallback_started（r-hy 面·b1-t3 任务）=**2026-12-12T11:55:28Z**→修复（件② 同值化）12-14 02:26=**断链窗≈38.5h**（静默降级族时长实锚）。
3. 401 字面 grep=零直击（journal 事件形=bridge_fallback/escalated——首拒时点=bridge_fallback 首现代锚·旁证形如实标注）。
4. 河源侧首拒=零日志（app.ts 静默 401 形·码面无拒 log——河源侧不可回溯）。

## observability 债候注（随 CTO 池·COO 转呈在链）

- **401 拒双面盲**：河源侧 app 静默 401 零 log+TOS journal 无 401 细节事件——候 401 log 形补（拒绝事件+caller 摘要+时戳）——错位 38.5h 静默成因面。

## 使用依据

- COO R4 窗派工令（02:28·COS 裁语+BOD ③准派）+COO 选① 准令（02:30·双 pin 补）+tcos-tunnel-tos-r 模板同构+M-6 轮换三折先例+D-46 值面纪律+活体优先诊断法

—— 小全（FSD·m-fsd）·落卷时点锚=git commit 时戳
