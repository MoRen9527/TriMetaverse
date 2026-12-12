#!/usr/bin/env bash
# sg TriCompany 部署过程——代码仓≠部署位（CEO 2026-12-12 定谳·BOD ntf-mxk6mygoy3refa + BOD 补正 17:0x）
#
# 正形：
#   代码仓（开发真源）= dev 机 D:\Code\ai\TriCompany  →  bare /srv/git/TriCompany.git（推送汇合）
#   部署过程          = 本脚本（显式·定版本·有记录·可回滚）
#   部署位            = sg /srv/fleet/TriCompany（按版本从 bare 同步·hook 只消费部署位）
# sg 的 /srv/fleet/TriCompany 不是开发仓：不在此处改码；它的内容只由本脚本按版本更新。
#
# 用法：
#   tricompany-gate-deploy.sh deploy [<ref>]   # 按 ref（缺省 origin/dev）部署：detached 钉版本＋闸件哈希核＋记录
#   tricompany-gate-deploy.sh rollback          # 回到上一次部署的版本
#   tricompany-gate-deploy.sh status            # 当前部署版本＋最近记录
#
# 记录：/srv/fleet/TriCompany/.deploy/deploy.log（JSONL·append-only·不入版控）
# hook：d100/d101/d47 hook 首选 env TRI_COMPANY_ROOT=/srv/fleet/TriCompany（sg ~/.claude/settings.json env）
# 保护：部署位里的本地修改（未提交）不被覆盖——若新版本与本地修改冲突，git 拒绝切换，本脚本中止并报告。
set -euo pipefail

DEPLOY="${TRICOMPANY_DEPLOY:-/srv/fleet/TriCompany}"
GATE_PATH="scripts/ops/gate"
LOGDIR="$DEPLOY/.deploy"
LOG="$LOGDIR/deploy.log"
now_utc() { date -u '+%Y-%m-%dT%H:%M:%SZ'; }
g() { git -C "$DEPLOY" "$@"; }

log_json() { # $1=action $2=commit $3=ref $4=prev
  mkdir -p "$LOGDIR"
  printf '{"at":"%s","action":"%s","commit":"%s","ref":"%s","prev":"%s","by":"%s@%s"}\n' \
    "$(now_utc)" "$1" "$2" "$3" "$4" "$(id -un)" "$(hostname -s)" >> "$LOG"
}

verify_gates() { # 部署位闸件与该 commit 的 bare 对象逐件比对
  local commit="$1" f bad=0
  while IFS= read -r f; do
    [ "$(sha256sum "$DEPLOY/$f" | cut -d' ' -f1)" = "$(g show "${commit}:${f}" | sha256sum | cut -d' ' -f1)" ] || { echo "ERR: $f 哈希不符" >&2; bad=1; }
  done < <(g ls-tree -r --name-only "$commit" -- "$GATE_PATH")
  return $bad
}

switch_to() { # $1=commit $2=action $3=ref
  local commit="$1" prev; prev="$(g rev-parse HEAD)"
  chmod -R u+w "$DEPLOY/$GATE_PATH" 2>/dev/null || true
  g checkout -q --detach "$commit"          # 本地修改冲突时 git 自行拒绝（不覆盖）
  verify_gates "$commit"
  chmod -R a-w "$DEPLOY/$GATE_PATH"         # 闸件只读（hook 消费面）
  log_json "$2" "$commit" "$3" "$prev"
  echo "$2: HEAD $(g rev-parse --short "$prev") -> $(g rev-parse --short "$commit") (ref=$3)"
}

cmd_deploy() {
  local ref="${1:-origin/dev}"
  g fetch -q origin
  local commit; commit="$(g rev-parse --verify "${ref}^{commit}")"
  g cat-file -e "${commit}:${GATE_PATH}" || { echo "ERR: $ref 无 $GATE_PATH" >&2; exit 2; }
  switch_to "$commit" deploy "$ref"
}

cmd_rollback() {
  [ -s "$LOG" ] || { echo "ERR: 无部署记录" >&2; exit 2; }
  local cur; cur="$(g rev-parse HEAD)"
  local prev; prev="$(sed -n 's/.*"action":"\(deploy\|rollback\)","commit":"\([^"]*\)","ref":"[^"]*","prev":"\([^"]*\)".*/\3/p' "$LOG" | tail -1)"
  [ -n "$prev" ] && [ "$prev" != "$cur" ] || { echo "ERR: 无可回滚的上一版" >&2; exit 2; }
  switch_to "$prev" rollback "-"
}

cmd_status() {
  echo "deploy HEAD=$(g rev-parse --short HEAD) ($(g log -1 --format='%ci %s' | cut -c1-70))"
  echo "local mods: $(g status --porcelain | grep -vc '^??' || true)"
  tail -5 "$LOG" 2>/dev/null || true
}

case "${1:-status}" in
  deploy) shift; cmd_deploy "$@" ;;
  rollback) cmd_rollback ;;
  status) cmd_status ;;
  *) echo "usage: $0 deploy [<ref>] | rollback | status" >&2; exit 64 ;;
esac
