#!/bin/bash
# transcripts-snapshot-daily.sh — SG transcripts 日快照 A 腿
# 细则源：CTO 四项裁 2026-12-28（①对象=-srv-fleet-TriMetaverse 唯一现役面 ③A=rsync 镜像+7 日 rotate ④systemd timer 日 03:35）
# R2 教训硬嵌：fail-fast（set -euo pipefail+trap ERR）+ timeout（rsync --timeout + systemd TimeoutStartSec）+ jsonl 留痕
# 运行位：sg /srv/fleet/ · 身份=fleet · 回滚=disable timer + rm unit + rm 本脚本（源面只读零写入）
set -euo pipefail

SRC=/home/fleet/.claude/projects/-srv-fleet-TriMetaverse/
BASE=/srv/fleet/backups/claude-transcripts-daily
DAY=$(date +%F)
DST=$BASE/$DAY
LOG=$BASE/snapshot-log.jsonl
START=$(date +%s)

note() {
  printf '{"ts":"%s","leg":"A-daily","day":"%s","rc":%s,"files":%s,"bytes":%s,"dur_s":%s,"note":"%s"}\n' \
    "$(date -u +%FT%TZ)" "$DAY" "$1" "${2:-0}" "${3:-0}" "$(( $(date +%s) - START ))" "${4:-}" >> "$LOG"
}
trap 'rc=$?; note "$rc" 0 0 "fail-fast line=$LINENO"; exit $rc' ERR

# 源面存在性断言（对象面变更 fail-fast）
test -d "$SRC"
mkdir -p "$DST"
# cwd 前置基座化（manual sudo -u fleet 自 /root 起时 find 恢复初目录败→非零退·cd 后两种执行语境皆稳）
cd "$BASE"

# 日全镜像（dated 目录·--delete 对齐拍点切面·--timeout 网络面挂死防护）
rsync -a --delete --timeout=300 "$SRC" "$DST/"

FILES=$(find "$DST" -type f | wc -l)
BYTES=$(du -sb "$DST" | cut -f1)

# rotate 保留 7 份（新→旧序第 8 起删·cwd 已前置 $BASE）
ls -1d 20[0-9][0-9]-[0-9][0-9]-[0-9][0-9] 2>/dev/null | sort -r | tail -n +8 | xargs -r rm -rf

note 0 "$FILES" "$BYTES" "ok"
echo "A-leg ok day=$DAY files=$FILES bytes=$BYTES"
