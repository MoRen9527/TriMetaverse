# a 形域名接活制 ProxyCommand 坑谱四则（ssh config 域别名垫层）

- sourceOfTruth: TriMetaverse/docs/memory/domain-mesh-proxycommand-pitfalls.md（auto-memory 随仓镜像）
- syncMode: auto-mirror
- lastSyncedAt: 2026-12-28T07:15:48Z（本地 2026-12-28 15:15:48 +0800·现查原样）

**坑①（跨引）**：heredoc 语境嵌套 ssh 吞脚本 stdin——见 [嵌套 ssh 吞 stdin 陷](nested-ssh-stdin-devour-trap.md)（独立成档·毒级）。

**坑②环内 exec 继承管道 EOF**：`while read; done < <(awk …)` 环内 `exec ssh -W`（ProxyCommand 传输）→exec 继承 fd0=**awk 管道（EOF）**→carrier 瞬闭（外层「Connection closed by UNKNOWN port 65535」）；手动 /dev/null 测形掩蔽此坑（banner 过后 EOF 同灭）。**正形=选活结果存变量 break 出环·exec 放环外**（fd0 回归外层管道）。

**坑③目标 Host 块 IdentitiesOnly 压默认 key**：target=raw host 落进既有 `Host 8.155.54.79` 块（IdentitiesOnly yes+专属 IdentityFile）→**默认 key 从未被提议**（Offering 序列无它）→server 侧 key 在档也拒。**正形=target 用 config 别名**（key/user 随别名走·已证活链）或验 Offering 序列（`ssh -v` grep Offering）后再断 key 面。

**坑④验身内层探针偷食传输管道 fd**：ProxyCommand 子进程内做 D-24 hostname 探（再 spawn 一层 ssh）——内层 ssh 继承 fd0/1=传输管道→**握手字节被偷食/污染**→外层握手即闭。**正形=内层探针 `</dev/null 2>>log` 全隔离**；终段 exec 才接管 fd0/1。

**同构铁律段**（随脚本正身）：fd0/fd1=传输管道神圣——内层探针全隔离+exec 环外。正身=`scripts/ssh-domain-mesh/domain-pick.sh` v4（0c0130534）·机侧 ~/.ssh/domain-pick.sh 同文。

**验收录**：三远程域 `ssh <domain> hostname` 回环 GREEN（tcos/trimmc/trirmc·CTO 轻验活体复现✓）·D-24 显式验身工具三域 PASS。
