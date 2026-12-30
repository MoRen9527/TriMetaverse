#!/bin/bash
# shadow-patrol-rhy.sh —— 河源段影子拍脚本（§1452② 拆解定谳·COO §2126 施工令·CTO 两段面采认收形）
# 影子拍=观测位非执行位：只读数写卷·零会话拉起零席位唤醒零动作零修复（读数红只标注红）
# 溯源：D-30 先源后部——源侧位=TriMetaverse/scripts/ops-local/（window-reminder-patrol.mjs 先例同位）
# 部署位=/srv/fleet/shadow-patrol-rhy.sh（fleet 工作区·零 /tmp 散落）·crond 挂载=每小时整点
# 读数位（河源本地）：TriRMC 8710 healthz（零鉴权）+TriRMC jobs.json 门检投影（零值面）
# 卷位：/srv/fleet/backups/shadow-patrol/ 日卷形（YYYY-MM-DD.log append 形）
set -u
PATROL_DIR=/srv/fleet/backups/shadow-patrol
DAY=$(date +%Y-%m-%d)
TS=$(date '+%Y-%m-%dT%H:%M:%S%z')
LOG="$PATROL_DIR/$DAY.log"
mkdir -p "$PATROL_DIR"

{
  echo "=== shadow-patrol-rhy $TS ==="
  # ① TriRMC 8710 healthz（零鉴权零值面）
  HZ=$(curl -s -m 8 http://127.0.0.1:8710/healthz 2>&1)
  if [ -n "$HZ" ]; then
    echo "trirmc_healthz: $HZ"
    # cron 池 degraded/failures 读数标注（ok=true 面零标注·degraded=true=红标注面）
    echo "$HZ" | grep -q '"degraded":true' && echo "TRI_FLAG: trirmc degraded=true（红标注·零动作）"
  else
    echo "TRI_FLAG: trirmc healthz 零读数（红标注·零动作）"
  fi
  # ② 门检 job 态投影（jobs.json·weekly-plane-shift/lg099 系 enabled 态·零值面零 token）
  JF=/srv/fleet/TriRMC/data/cron/jobs.json
  if [ -r "$JF" ]; then
    python3 - "$JF" <<'PYEOF'
import json, sys
try:
    jobs = json.load(open(sys.argv[1]))
    items = jobs.items() if isinstance(jobs, dict) else enumerate(jobs)
    for _k, j in items:
        if not isinstance(j, dict):
            continue
        n = str(j.get('name', ''))
        if any(t in n for t in ('weekly-plane-shift', 'lg099', 'dem009')):
            print("gate_job: %s enabled=%s lastStatus=%s" % (n, j.get('enabled'), j.get('lastStatus')))
            if j.get('enabled') is not True:
                print("TRI_FLAG: gate job %s enabled=False（红标注·零动作）" % n)
except Exception as e:
    print("TRI_FLAG: jobs.json 解析败 %s（红标注·零动作）" % e)
PYEOF
  else
    echo "TRI_FLAG: jobs.json 零读（红标注·零动作）"
  fi
  echo ""
} >> "$LOG" 2>&1
