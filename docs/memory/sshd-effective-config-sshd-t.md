# sshd 生效配置必 sshd -T 实锚（config.d 首值胜覆写主文件）

- sourceOfTruth: TriMetaverse/docs/memory/sshd-effective-config-sshd-t.md（auto-memory 随仓镜像）
- syncMode: auto-mirror
- lastSyncedAt: 2026-12-28T04:49:37Z（本地 2026-12-28 12:49:37 +0800·现查原样）

**教训一句**：sshd 生效配置≠主文件文本——`sshd_config` 的 `Include sshd_config.d/*.conf` 在前=**drop-in 首值胜**（OpenSSH 多数关键字首匹配即得）；改了主文件不等于改了生效值。

**实证链**（2026-12-28 TOS ClientAlive 裁执行）：主文件 grep=15·`sshd -T`=30——真源=`/etc/ssh/sshd_config.d/60-keepalive.conf`（Include 在 15 行先位）·改主文件后 -T 仍 30=改正源（drop-in）方生效 300。

**正形**：
- 任何 sshd 行为断言/变更验收=`sudo sshd -T | grep <key>` 生效值实锚（文件面 grep 只算编辑记录）。
- 改值先勘真源链：`grep -n "^Include" sshd_config`+`grep -rn <key> sshd_config.d/`——改对文件再 reload。
- reload 面：`sshd -t` 先测+`systemctl reload sshd`（零瞬断·在役连接不受扰）。

**锚**：TOS sshd ClientAlive 300/3 裁执行（2026-12-28·CTO 裁·双备份 @/srv/fleet/backups/）。
