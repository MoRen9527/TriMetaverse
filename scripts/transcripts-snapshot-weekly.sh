#!/bin/bash
# transcripts-snapshot-weekly.sh — SG→RHY 周快照 B 腿
# 细则源：CTO 四项裁 2026-12-28（②B=异机周推·收端改裁=rhy 非 TOS·TOS 未审净不出机 ③周全量保留 4 份 ④systemd timer 周日 04:30）
# 通道：专用 ed25519 key（restricted from=sg）·BatchMode·StrictHostKeyChecking=yes·值面零出机
# R2 教训硬嵌：fail-fast + timeout + jsonl 留痕（同 A 腿）
# 运行位：sg /srv/fleet/ · 身份=fleet · 回滚=disable timer + rm unit + rm 脚本 + rhy authorized_keys 单行撤销
set -euo pipefail

SRC=/home/fleet/.claude/projects/-srv-fleet-TriMetaverse/
KEY=/home/fleet/.ssh/id_ed25519_transsnap
RHOST=fleet@8.155.54.79
RDST=/srv/fleet/backups/sg-transcripts-weekly
BASE=/srv/fleet/backups/claude-transcripts-weekly
DAY=$(date +%F)
LOG=$BASE/weekly-log.jsonl
START=$(date +%s)

note() {
  printf '{"ts":"%s","leg":"B-weekly","day":"%s","rc":%s,"files":%s,"bytes":%s,"dur_s":%s,"note":"%s"}\n' \
    "$(date -u +%FT%TZ)" "$DAY" "$1" "${2:-0}" "${3:-0}" "$(( $(date +%s) - START ))" "${4:-}" >> "$LOG"
}
trap 'rc=$?; note "$rc" 0 0 "fail-fast line=$LINENO"; exit $rc' ERR

# 源面+key 面存在性断言（fail-fast 前置）
test -d "$SRC"
test -f "$KEY"
mkdir -p "$BASE"

SSH="ssh -i $KEY -o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=30"
# SSRUN=exec 调用专用（-n=stdin /dev/null）：manual heredoc 语境下内层 ssh 会吞脚本 stdin 致外层截断（嵌套 ssh 吞 stdin 陷）·rsync -e 通道走自身管道不受此陷·禁加 -n
SSHRUN="ssh -n -i $KEY -o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=30"

# 0 收端目录就绪
$SSHRUN "$RHOST" "test -d $RDST || mkdir -p $RDST"

# 1 周全量推（rsync -az over ssh·jsonl 压缩率高·--timeout 挂死防护）
rsync -az --delete --timeout=600 -e "$SSH" "$SRC" "$RHOST:$RDST/$DAY/"

# 2 rotate 保留 4 份（rhy 侧·新→旧序第 5 起删）
$SSHRUN "$RHOST" "cd $RDST && ls -1d 20[0-9][0-9]-* 2>/dev/null | sort -r | tail -n +5 | xargs -r rm -rf"

# 3 对账读数（rhy 侧实读）
RF=$($SSHRUN "$RHOST" "find $RDST/$DAY -type f | wc -l")
RB=$($SSHRUN "$RHOST" "du -sb $RDST/$DAY | cut -f1")

note 0 "$RF" "$RB" "ok rhy"
echo "B-leg ok day=$DAY rhy_files=$RF rhy_bytes=$RB"
