#!/bin/bash
# shadow-patrol-tcos.sh —— tcos 段影子拍脚本（§1452② 拆解定谳·COO §2126 施工令·CTO 两段面采认收形）
# 影子拍=观测位非执行位：只读数写卷·零会话拉起零席位唤醒零动作零修复（读数红只标注红）
# 溯源：D-30 先源后部——源侧位=TriMetaverse/scripts/ops-local/（window-reminder-patrol.mjs 先例同位）
# 部署位=/srv/fleet/shadow-patrol-tcos.sh（fleet 工作区·零 /tmp 散落）·crond 挂载=每小时整点
# 读数位（tcos 本地）：TCOS 8708 healthz（零鉴权零值面）
# 卷位：/srv/fleet/backups/shadow-patrol/ 日卷形（YYYY-MM-DD.log append 形·两机同形）
set -u
PATROL_DIR=/srv/fleet/backups/shadow-patrol
DAY=$(date +%Y-%m-%d)
TS=$(date '+%Y-%m-%dT%H:%M:%S%z')
LOG="$PATROL_DIR/$DAY.log"
mkdir -p "$PATROL_DIR"

{
  echo "=== shadow-patrol-tcos $TS ==="
  # TCOS 8708 healthz（零鉴权零值面）
  HZ=$(curl -s -m 8 http://127.0.0.1:8708/healthz 2>&1)
  if [ -n "$HZ" ]; then
    echo "tcos_healthz: $HZ"
    echo "$HZ" | grep -q '"ok":true' || echo "TRI_FLAG: tcos healthz ok!=true（红标注·零动作）"
  else
    echo "TRI_FLAG: tcos healthz 零读数（红标注·零动作）"
  fi
  echo ""
} >> "$LOG" 2>&1
