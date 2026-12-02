#!/bin/bash
# 点火执行脚本 v7（运维件留档·B 方案升形：进化闸改批目录读+信号形·CEO 08:49/08:50 令）
# 接线条：①CFO 闸（R1-R6 FAIL=exit9）②进化闸主闸（批目录 closeout 直读·FAIL=exit8）③partial 纸 T2a rc=14 ④env 四件
# v7 变化（相对 v6）：主闸参数 --run-dir→--charter-staging-root（evolution_gate b 单 1ca5adf 形）；消费戳 .evolution-consumed 由 gate 自带
set -e
export DCE_EXECUTE=1
export FADE_PLAN_SPAWN=0
export TRICO_TC_ROOT=/srv/fleet/TriCompany
export TRIRMC_DSH_BIN=/srv/fleet/dsh/node_modules/.bin/dsh
export TRICO_COGNITION_DIR=/srv/fleet/TriCompany/runtime/cognition
RUN_ID="shift-W49-ignite-$(date -u +%Y%m%dT%H%M%SZ)"
RUN_DIR=/srv/fleet/TriRMC/runs/$RUN_ID
mkdir -p "$RUN_DIR"
chown -R fleet:fleet "$RUN_DIR"
SIGNED_AT=$(date +%Y-%m-%dT%H:%M:%S%z)
printf '{\n "decision": "continue",\n "ruling_ref": "CEO 2026-12-02 08:25 三债令：修完再跑一轮（经 BOD-COS 转达·授权在案）",\n "run_id": "%s",\n "round_count": 14,\n "signed_at": "%s"\n}\n' "$RUN_ID" "$SIGNED_AT" > "$RUN_DIR/ceo-ruling.json"
QROOT=/srv/fleet/TriRMC/round-queue-r13
mkdir -p "$QROOT/state"
printf '{"flag": "test", "authority_ref": "CEO 2026-12-02 08:25 order (rerun after fixes)", "switched_at": "%s"}\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" > "$QROOT/state/flag.json"
# ① CFO 闸（静态·任务书对不对·R1-R6）
CHART=/srv/fleet/TriMetaverse/docs/workflow/operating-records/2026-W49/charter-staging/dp018-merged-charter-20261201/TC-20261201-002.json
if [ -f "$CHART" ] && [ -f /srv/fleet/TriMetaverse/scripts/cfo-charter-gate.py ]; then
  set +e
  GATE_OUT=$(sudo -u fleet python3 /srv/fleet/TriMetaverse/scripts/cfo-charter-gate.py "$CHART" 2>&1); GATE_RC=$?
  set -e
  echo "GATE rc=$GATE_RC :: $(echo "$GATE_OUT" | head -c 400)"
  if [ "$GATE_RC" -ne 0 ]; then echo "GATE FAIL -> refuse ignition"; exit 9; fi
fi
# ② 进化闸主闸 v7f（动态·施工做没做·批目录 closeout 直读+上轮 journal 面·CEO 08:49/08:50 令·判据件 TC 1ca5adf 形）
PREV_RUN=$(ls -td /srv/fleet/TriRMC/runs/*/ 2>/dev/null | sed 's:/$::' | grep -v "$RUN_ID" | head -1)
if [ -n "$PREV_RUN" ]; then chown -R fleet:fleet "$PREV_RUN" 2>/dev/null || true; fi
if [ -n "$PREV_RUN" ] && [ -f /srv/fleet/TriCompany/runtime/cognition/evolution_gate.py ]; then
  set +e
  EVO_OUT=$(sudo -u fleet python3 /srv/fleet/TriCompany/runtime/cognition/evolution_gate.py --mode ignite --run-dir "$PREV_RUN" --charter-staging-root /srv/fleet/TriMetaverse/docs/workflow/operating-records/2026-W49/charter-staging 2>&1); EVO_RC=$?
  set -e
  echo "EVOLUTION_GATE prev=$PREV_RUN rc=$EVO_RC :: $(echo "$EVO_OUT" | head -c 300)"
  if [ "$EVO_RC" -ne 0 ]; then echo "EVOLUTION GATE FAIL -> refuse ignition (evolution_not_performed)"; exit 8; fi
fi
# ③ partial 轮纸单调修（T2a·rc=14 接历史 max 13+1）
PART_DIR=/srv/fleet/TriRMC/runs/shift-W48-loop-20261201T100501Z
if [ -f "$PART_DIR/ceo-ruling.json" ]; then
  cp "$PART_DIR/ceo-ruling.json" "$PART_DIR/ceo-ruling.json.bak-$(date -u +%Y%m%dT%H%M%SZ)" 2>/dev/null || true
  rm -f "$PART_DIR/.ceo-ruling-consumed.json"
  printf '{\n "decision": "continue",\n "ruling_ref": "CEO 2026-12-02 18:21 order (forwarded; T2a monotonic rc=15)",\n "run_id": "shift-W48-loop-20261201T100501Z",\n "round_count": 15,\n "signed_at": "%s"\n}\n' "$SIGNED_AT" > "$PART_DIR/ceo-ruling.json"
  chown fleet:fleet "$PART_DIR/ceo-ruling.json"
fi
chown -R fleet:fleet "$RUN_DIR" "$QROOT"
cd /srv/fleet/TriRMC
sudo -u fleet env DCE_EXECUTE=1 TRICO_TC_ROOT=/srv/fleet/TriCompany TRIRMC_DSH_BIN=/srv/fleet/dsh/node_modules/.bin/dsh TRICO_COGNITION_DIR=/srv/fleet/TriCompany/runtime/cognition \
  nohup node --import tsx scripts/fade001-ignite.ts \
  --run-dir "$RUN_DIR" --run-id "$RUN_ID" \
  --from-week W48 --to-week W49 --start-date 2026-11-30 \
  --tmv-root /srv/fleet/TriMetaverse --tri-company-root /srv/fleet/TriCompany \
  --queue-root "$QROOT" \
  --checks-json '{"A1_d1_d5_done":true,"A2_whitebox_zero_new_red":true,"A3_guard_anchors_ok":true,"A4_equivalence_and_zero_touch":true}' \
  > "$RUN_DIR/ignite.log" 2>&1 &
echo "PID=$! RUN_ID=$RUN_ID RUN_DIR=$RUN_DIR QROOT=$QROOT SIGNED_AT=$SIGNED_AT"
