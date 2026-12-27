# SG transcripts 快照制度施工收口（五要素包·CTO 四项细则落地）

- sourceOfTruth: docs/workflow/operating-records/2026-W52/sde-transcripts-snapshot-deploy-20261228.md
- syncMode: manual
- lastSyncedAt: 2026-12-27T20:44:23Z（本地 2026-12-28 04:44:23 +0800·现查原样）
- 件源: CTO 四项细则裁（今日·「定即落地照你承接·施工毕报五要素包回我+知会 COS」）
- 脚本正身: `scripts/transcripts-snapshot-daily.sh` + `scripts/transcripts-snapshot-weekly.sh`（c15755ec4→1bf41d1ad→06e983c25·D-30 先源后部·机侧 git show 取正身落位）
- 执行席: m-sde · 施工位: sg（A/B 腿宿主）+ rhy（B 腿收端）· 时区帧双轨

## 五要素包

### ① 对象/落点

- 快照对象=`/home/fleet/.claude/projects/-srv-fleet-TriMetaverse/`（唯一现役真身面·活席 cwd 铁证）；`-srv-fleet/`（12-12 冻结遗留）不纳入（照裁）。
- A 腿落点=sg `/srv/fleet/backups/claude-transcripts-daily/` 下按日建目录（实拍例=2026-12-28）；B 腿落点=rhy `/srv/fleet/backups/sg-transcripts-weekly/` 下按周建目录（实拍例=2026-12-28）。
- 留痕=双腿各自 jsonl（snapshot-log.jsonl / weekly-log.jsonl·字段 ts/leg/day/rc/files/bytes/dur_s/note）。

### ② 位形与频次

- A=同盘异目录 rsync 日全镜像（--delete 对齐拍点切面）·systemd timer 日 03:35（Persistent）。
- B=rsync -az 周全量异机推（SG→RHY:22）·systemd timer 周日 04:30（Persistent·避周日 23:50 周迁移拍窗）。
- 通道安全：专用 ed25519 key（指纹 256 SHA256:Yrs+jBKL…BSTs·私钥零出机）·rhy authorized_keys 单行 restricted（`from="47.245.122.61",no-pty,no-agent-forwarding,no-port-forwarding,no-X11-forwarding`·authorized_keys 3→4 行）·StrictHostKeyChecking=yes+keyscan 预置。收端=rhy 非 TOS（照裁·TOS 未审净不出机）。

### ③ 档位与保留窗实读

- A rotate=保留 7 份（单份实测 301937943B≈288MB→7 份≈2.0GB 内·SG root fs avail 9.6G 轻载 ✓）。
- B rotate=保留 4 份（单份实测 301798679B≈288MB→4 份≈1.15GB·rhy df 实读 47% 用/20G free ✓）。

### ④ 挂载形

- sg `/etc/systemd/system/transcripts-snapshot-{daily,weekly}.{service,timer}` 四件（oneshot·User=fleet·TimeoutStartSec 1800/3600）·daemon-reload+enable --now 双 timer ✓。
- 首拍失败一次属主预置修正实录：`/srv/fleet/backups/claude-transcripts-daily/` 与 weekly 基座根属→chown fleet:fleet（fail-fast trap 正确触发后修复重跑）。

### ⑤ 首拍验证读数（双语境+独立对账）

- A 腿：manual 拍 rc=0 files=65 bytes=301937943；systemd 语境探针（systemctl start）第二拍 rc=0；对表源面 65/65 files（字节差 12288=活写漂移·拍点切面与事后读数时差）；jsonl 双行留痕 ✓。
- B 腿：首拍 rc=0 rhy_files=65 rhy_bytes=301798679 dur_s=99；rhy 侧独立对账（-J 链不复用 B 通道）=2026-12-28 目录在·289M ✓。
- timer 面：A next=2026-12-29 03:35 CST·B next=2027-01-03 04:30 CST ✓。

## R2 教训硬嵌核验

- fail-fast：set -euo pipefail+trap ERR（首拍属主失败时 trap 正确触发记账退出=活体证据）✓
- timeout：rsync --timeout 300/600+systemd TimeoutStartSec 1800/3600 ✓
- jsonl 留痕：双腿各 1 行 rc=0 ✓

## 施工修正链实录（三陷·防复发）

1. **属主预置**：/srv/fleet/backups 基座根属→fleet mkdir Permission denied（fail-fast 正常动作）→预置 chown 后重拍绿。
2. **find cwd 恢复陷**：manual `sudo -u fleet` 自 /root 起→find 恢复初目录败非零退→修源 `cd "$BASE"` 前置（1bf41d1ad·两种执行语境皆稳）。
3. **嵌套 ssh 吞 stdin 陷（新条·毒级）**：外层 `ssh 'bash -s'` 加 heredoc 语境下，内层 ssh 继承同 stdin fd 把脚本剩余文本当 stdin 吃掉→外层 EOF 静默截断（auth 探针打印后必死·两次同点复现）→修源 exec 调用补 -n（06e983c25·rsync -e 通道走自身管道禁加）。

## 回滚方案（在档）

- 腿级：systemctl disable --now 对应 timer+rm 四 unit+rm 机侧脚本（源面只读零写入·快照腿不碰源对象）。
- 通道级：rhy authorized_keys 删 transsnap-sg 单行即撤销（grep -c 可验）。
- 数据级：快照落点为独立新增目录，rm -rf 即净（源面零依赖）。

## 使用依据

- CTO 四项细则裁原文（今日·①-④）；SG 盘面勘料（排查卷 §4.4·cadac01ef）。
- 脚本正身 git 链：c15755ec4（初版）→1bf41d1ad（A 腿 cwd 修）→06e983c25（B 腿 -n 修）。
- 纪律锚：D-30（先源后部）/D-94（五步提交）/D-46（值面零出机·私钥未打印·指纹级引用）/D-24（机位断言=ssh 目标行逐字）。
- 关联件：`sde-rhy-disaster-investigation-20261228.md`（§4.4 勘料→本施工）。
