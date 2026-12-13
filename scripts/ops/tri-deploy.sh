#!/usr/bin/env bash
# tri-deploy.sh — 泛化模块部署脚本（J8 九步管线定稿形·2026-12-13）
# 用法: tri-deploy.sh <module> deploy|rollback|status|prune [<sha>]
# 真源:
#   - 定稿卷 trees/20261213-tos-b5-supervision-ops/tri-deploy-final-20261213.md（§二 九步/§六 骨架）
#   - CTO 卷 trees/20261207-dem007-ipd-gate/cto-trimem-db-untrack-and-j8-registration-20261213.md（§2.2 字段/§2.3 泛化五条）
# 清单: 同仓 deploy-modules.json（清单里没有的模块键=拒绝；hosts 外机器=拒绝，D-24 hostname 断言）
# 值面纪律（D-46）: 本脚本零打印 env 值；env_required 只报计数；secret 键只报「已设/非缺省」布尔。
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MANIFEST="$SCRIPT_DIR/deploy-modules.json"
DEPLOY_ROOT="/srv/deploy"
STAGING_ROOT="/srv/deploy/staging"

# ---------- 输出 ----------
msg() { printf '[tri-deploy] %s\n' "$*"; }
warn() { printf '[tri-deploy][WARN] %s\n' "$*" >&2; }
die() { printf '[tri-deploy][FAIL] %s\n' "$*" >&2; exit 1; }

# python 解释器探测（真跑 -c 形·防 WindowsApps stub 类假 python3——stub 对 --version 可答但 -c 静默失败）
pick_python() {
  local c
  for c in python3 python; do
    if command -v "$c" >/dev/null 2>&1 && "$c" -c 'pass' >/dev/null 2>&1; then printf '%s' "$c"; return 0; fi
  done
  return 1
}
PY="$(pick_python)" || die "无可用 python 解释器（python3/python 均不可用或为假 stub）"

# deploy.log JSONL 追加（模块 .deploy 目录·字段=ts/module/release/action/prev_release/host/note）
jlog() { # $1=module $2=release $3=action $4=prev_release $5=note
  local dir="$DEPLOY_ROOT/$1/.deploy"
  mkdir -p "$dir"
  LOGFILE="$dir/deploy.log" MODULE="$1" RELEASE="$2" ACTION="$3" PREV_REL="$4" NOTE="$5" HOSTN="$(hostname -s 2>/dev/null || hostname)" \
  "$PY" - <<'PY'
import json, os, datetime
row = {
    "ts": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "module": os.environ["MODULE"], "release": os.environ["RELEASE"],
    "action": os.environ["ACTION"], "prev_release": os.environ["PREV_REL"],
    "host": os.environ["HOSTN"], "note": os.environ["NOTE"],
}
with open(os.environ["LOGFILE"], "a", encoding="utf-8") as f:
    f.write(json.dumps(row, ensure_ascii=False) + "\n")
PY
}

# ---------- 清单读取（python3·mget <module> <field> 逐行输出；dict 输出 JSON 单行） ----------
mget() {
  [ -f "$MANIFEST" ] || die "清单不存在: $MANIFEST"
  MANIFEST="$MANIFEST" MODULE="$1" FIELD="$2" "$PY" - <<'PY'
import json, os, sys
m = json.load(open(os.environ["MANIFEST"], encoding="utf-8"))
mods = m.get("modules", {})
mod = mods.get(os.environ["MODULE"])
if mod is None:
    sys.stderr.write("unknown module key: %s (known: %s)\n" % (os.environ["MODULE"], ", ".join(sorted(mods))))
    sys.exit(3)
v = mod[os.environ["FIELD"]]
if v is None:
    pass
elif isinstance(v, list):
    for i in v:
        print(json.dumps(i, ensure_ascii=False) if isinstance(i, (dict, list)) else i)
elif isinstance(v, dict):
    print(json.dumps(v, ensure_ascii=False))
else:
    print(v)
PY
}

# mget 第一行（标量字段）
mget1() { mget "$@" | head -n 1; }

# ---------- 模块加载+hostname 断言（§2.3 条 5） ----------
load_module() {
  local key="$1"
  [ -n "$key" ] || die "用法: tri-deploy.sh <module> deploy|rollback|status|prune [<sha>]"
  mget "$key" key >/dev/null || die "模块键未登记: $key"
  M_KEY="$key"
  M_REPO="$(mget1 "$key" repo)"
  M_REF="$(mget1 "$key" ref)"
  M_NODE="$(mget1 "$key" node)"
  # hostname 断言: hostname -s 须命中 hosts 或 hostname_alias 之一（大小写不敏感）
  local h; h="$(hostname -s 2>/dev/null || hostname)"
  local ok=""
  while IFS= read -r x; do [ -n "$x" ] && [ "${x,,}" = "${h,,}" ] && ok=1; done < <(mget "$key" hosts)
  while IFS= read -r x; do [ -n "$x" ] && [ "${x,,}" = "${h,,}" ] && ok=1; done < <(mget "$key" hostname_alias)
  [ -n "$ok" ] || die "hostname 断言失败: 本机 '$h' 不在模块 '$key' 的 hosts/hostname_alias 内（D-24·拒部署）"
  M_ENV_FILE="$(eval echo "$(mget1 "$key" env_file)")"
  M_CUR="$DEPLOY_ROOT/$key/current"
  M_PREV="$DEPLOY_ROOT/$key/previous"
  M_BARE="/srv/git/$M_REPO.git"
}

# ---------- 公共小件 ----------
node_path_export() { export PATH="$(dirname "$M_NODE"):$PATH"; }

bare_top() { git -C "$M_BARE" log "$M_REF" -1 --format=%H 2>/dev/null; }

assert_sha_in_bare() {
  git -C "$M_BARE" cat-file -e "$1^{commit}" 2>/dev/null || die "bare $M_BARE 无该 commit: $1"
}

# deps 零变判定: 对 deps_lockstep_files 逐件 cmp current release vs 新 release 根
deps_reusable() { # $1=新 release 根（staging 内）
  [ -L "$M_CUR" ] && [ -d "$M_CUR/node_modules" ] || return 1
  local f
  while IFS= read -r f; do
    [ -n "$f" ] || continue
    cmp -s "$M_CUR/$f" "$1/$f" || return 1
  done < <(mget "$M_KEY" deps_lockstep_files)
  return 0
}

# deps_extra_copy 实体化（B3 定案: staging deps 面内 link 一律实体化）
deps_extra_copy() { # $1=release 根
  local row src dst
  while IFS= read -r row; do
    [ -n "$row" ] || continue
    src="$(printf '%s' "$row" | "$PY" -c 'import json,sys;print(json.load(sys.stdin)["src"])')"
    dst="$(printf '%s' "$row" | "$PY" -c 'import json,sys;print(json.load(sys.stdin)["dst"])')"
    [ -e "$1/$src" ] || { warn "deps_extra_copy 源不存在: $src"; return 1; }
    rm -rf "$1/$dst"
    cp -a "$1/$src" "$1/$dst"
    msg "deps_extra_copy: $src -> $dst（实体化）"
  done < <(mget "$M_KEY" deps_extra_copy)
}

# pre_activate（切换前·release 根 cwd·env_file 已 sourced·RELEASE_ID 已导出）
run_pre_activate() { # $1=release 根
  local cmd rc=0
  while IFS= read -r cmd; do
    [ -n "$cmd" ] || continue
    msg "pre_activate 执行: ${cmd%%$'\n'*}"
    ( cd "$1" && bash -c "$cmd" ) || { rc=$?; break; }
  done < <(mget "$M_KEY" pre_activate)
  return $rc
}

# landing_scan（§2.2: release 内缺省落点零断言·B3 教训正形）
landing_scan() { # $1=release 根
  local pat
  while IFS= read -r pat; do
    [ -n "$pat" ] || continue
    case "$pat" in
      "!data")   [ -e "$1/data" ] && die "landing_scan FAIL: release 内存在 data/（缺省落点·B3 教训）" ;;
      "!*.db")   [ -n "$(find "$1" -type f -name '*.db' -o -type f -name '*.db-wal' -o -type f -name '*.db-shm' -o -type f -name '*.db-journal' 2>/dev/null)" ] && die "landing_scan FAIL: release 内存在 *.db 族文件" ;;
      *)         warn "landing_scan 未知规则（跳过）: $pat" ;;
    esac
  done < <(mget "$M_KEY" landing_scan)
  msg "landing_scan PASS（缺省落点零断言）"
}

# env_required 断言（env_file sourced 后·只报计数；secret 键只报布尔·D-46）
assert_env_required() {
  local n=0 total=0 k
  while IFS= read -r k; do
    [ -n "$k" ] || continue
    total=$((total+1))
    if [ -n "${!k:-}" ]; then n=$((n+1)); else warn "env_required 缺键: $k"; fi
  done < <(mget "$M_KEY" env_required)
  [ "$n" -eq "$total" ] || die "env_required 断言 FAIL: $n/$total"
  msg "env_required 断言 PASS: $n/$total"
  local d def oksecret=1
  while IFS= read -r k; do
    [ -n "$k" ] || continue
    if [ -z "${!k:-}" ]; then warn "env_secret 缺键: $k"; oksecret=0; continue; fi
    while IFS= read -r d; do
      [ -n "$d" ] || continue
      if [ "${!k}" = "$d" ]; then warn "env_secret 等于缺省值: $k"; oksecret=0; fi
    done < <(mget "$M_KEY" env_secret_defaults)
  done < <(mget "$M_KEY" env_secret_keys)
  [ "$oksecret" = 1 ] || die "env_secret 断言 FAIL（值面零出机·只报布尔）"
  msg "env_secret 断言 PASS（已设且非缺省·布尔面）"
}

# 三读数+health（J8 步 8: MainPID 换新+CWD 对表+health；可选 listen_assert/ss+expect_json 对表）
post_activate_verify() { # $1=旧 PID（可为空） $2=new release 路径
  sleep 3
  local pid cwd url expect
  pid="$(systemctl show -p MainPID --value "$M_SERVICE")"
  [ -n "$pid" ] && [ "$pid" != "0" ] || die "三读数 FAIL: MainPID 无效"
  if [ -n "$1" ] && [ "$pid" = "$1" ]; then die "三读数 FAIL: MainPID 未换新（$pid）"; fi
  cwd="$(readlink "/proc/$pid/cwd" 2>/dev/null || true)"
  [ "$cwd" = "$2" ] || die "三读数 FAIL: /proc/$pid/cwd=$cwd != $2"
  msg "三读数 1/2 PASS: MainPID=$pid（已换新）CWD=$cwd"
  # listen 断言（可选·PORT 须已从 env_file sourced——空 port=拒防宽匹配假绿）
  if [ -n "$M_LISTEN_ASSERT" ] && [ "$M_LISTEN_ASSERT" != "null" ]; then
    [ -n "${PORT:-}" ] || die "listen 断言 FAIL: PORT 未设（env_file sourced 面缺）"
    ss -ltn 2>/dev/null | grep -q "${M_LISTEN_ASSERT}:${PORT}" || die "listen 断言 FAIL: 未见 ${M_LISTEN_ASSERT}:${PORT}"
    msg "listen 断言 PASS: ${M_LISTEN_ASSERT}:${PORT}"
  fi
  # health（env_file 已 sourced·$PORT 可用；URL 打印仅含 host:port 非密值）
  url="$(eval echo "$(printf '%s' "$M_HEALTH_URL")")"
  local code; code="$(curl -s -o /tmp/tri-deploy-health.$$ -w '%{http_code}' --max-time 8 "$url" || true)"
  [ "$code" = "200" ] || { rm -f /tmp/tri-deploy-health.$$; die "health FAIL: HTTP $code ($url)"; }
  expect="$(mget1 "$M_KEY" health | "$PY" -c 'import json,sys;d=json.load(sys.stdin);e=d.get("expect_json");print(json.dumps(e) if e else "")' 2>/dev/null || true)"
  if [ -n "$expect" ] && [ "$expect" != "" ]; then
    EXPECT="$expect" BODY="/tmp/tri-deploy-health.$$" "$PY" - <<'PY' || { rm -f /tmp/tri-deploy-health.$$; die "health expect_json 对表 FAIL"; }
import json, os, sys
want = json.loads(os.environ["EXPECT"])
try:
    got = json.load(open(os.environ["BODY"], encoding="utf-8"))
except Exception as e:
    sys.stderr.write("health body 非 JSON: %s\n" % e); sys.exit(1)
for k, v in want.items():
    if got.get(k) != v:
        sys.stderr.write("health 键不对表: %s 期望=%r 实得=%r\n" % (k, v, got.get(k))); sys.exit(1)
print("health expect_json 对表 PASS:", ", ".join(want))
PY
  fi
  rm -f /tmp/tri-deploy-health.$$
  msg "三读数 3/3 PASS: health $url -> HTTP 200"
}

service_restart() {
  OLD_PID="$(systemctl show -p MainPID --value "$M_SERVICE" 2>/dev/null || true)"
  sudo systemctl restart "$M_SERVICE"
}

# ---------- 动作: deploy ----------
cmd_deploy() {
  local sha="${1:-}"
  [ -d "$M_BARE" ] || die "bare 不存在: $M_BARE"
  if [ -z "$sha" ]; then
    sha="$(bare_top)" || die "bare 顶解析失败（先显式 push·J8 步 1）"
    msg "未给 sha→取 bare '$M_REF' 顶: ${sha}"
  fi
  assert_sha_in_bare "$sha"
  local bare_top_actual; bare_top_actual="$(bare_top)"
  msg "J8 步1 对表读数: bare 顶=$bare_top_actual 部署对象=${sha}"

  local ts rel_id stg src rel
  ts="$(date -u +%Y%m%ddT%H%M%SZ)"
  rel_id="${ts}-$(printf '%s' "$sha" | cut -c1-12)"
  stg="$STAGING_ROOT/$rel_id"
  src="$stg/$M_REPO"
  rel="$DEPLOY_ROOT/$M_KEY/$rel_id"
  RELEASE_ID="$rel_id"

  msg "J8 步2 archive 导出: $M_BARE@$sha -> $src"
  mkdir -p "$src"
  git -C "$M_BARE" archive "$sha" | tar -x -C "$src"

  # deps（§2.3 条 3 分派·不写死主流程）
  node_path_export
  if deps_reusable "$src"; then
    msg "J8 步3 deps: lockstep 零变→毕面复用 current node_modules"
    cp -a "$M_CUR/node_modules" "$src/node_modules"
    # 解封（首实战二勘实锚 2026-12-13）：cp -a 保 current 的 a-w 封存位→npm 后续
    # 动 .bin 即 EACCES——staging 面恢复 u+w（release 面在步 6 重封存）
    chmod -R u+w "$src/node_modules"
  else
    msg "J8 步3 deps: mode=$M_DEPS_MODE -> $M_DEPS_INSTALL_CMD"
    ( cd "$src" && eval "$M_DEPS_INSTALL_CMD" )
  fi
  deps_extra_copy "$src"

  # build 守卫（首实战实锚 2026-12-13）：清单 build_guard_bin 非空时，毕面复用的
  # node_modules 若经 npm prune --omit=dev 已裁 devDeps（tsc 等构建工具链不在）
  # →按 deps_install_cmd 重装全量再 build（lockstep 零变的省时义=runtime 大头复用，
  # devDeps 便宜）。字段缺省=零行为（tricompany install 形不裁 dev·不受此影响）。
  local guard_bin
  guard_bin="$(mget1 "$M_KEY" build_guard_bin)"
  if [ -n "$guard_bin" ] && [ ! -e "$src/$guard_bin" ]; then
    msg "J8 步3.5 build 守卫触发: $guard_bin 缺（复用面已裁 devDeps）→ $M_DEPS_INSTALL_CMD 重装"
    ( cd "$src" && eval "$M_DEPS_INSTALL_CMD" )
  fi

  msg "J8 步4 build+face 断言"
  local b
  while IFS= read -r b; do [ -n "$b" ] && ( cd "$src" && eval "$b" ); done < <(mget "$M_KEY" build)
  local face
  while IFS= read -r face; do
    [ -n "$face" ] || continue
    [ -e "$src/$face" ] || die "face 断言 FAIL: $face 不在构建产物内"
  done < <(mget "$M_KEY" faces)
  landing_scan "$src"

  msg "J8 步5 RELEASE.json（sha 身份锚+faces sha256）"
  RELROOT="$src" REL_SHA="$sha" REL_ID_S="$rel_id" MKEY="$M_KEY" REPO="$M_REPO" REF="$M_REF" NODE="$M_NODE" MANIFEST="$MANIFEST" \
  "$PY" - <<'PY'
import json, os, hashlib, datetime, subprocess
root = os.environ["RELROOT"]
mods = json.load(open(os.path.join(os.path.dirname(os.environ["MANIFEST"]), "deploy-modules.json"), encoding="utf-8"))["modules"]
mod = mods[os.environ["MKEY"]]
faces = []
for f in mod["faces"]:
    p = os.path.join(root, f)
    if os.path.isdir(p):
        faces.append({"path": f, "kind": "dir", "note": "directory face (existence-asserted)"})
    else:
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        faces.append({"path": f, "kind": "file", "sha256": h})
rel = {
    "ts": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "module": os.environ["MKEY"], "repo": os.environ["REPO"], "ref": os.environ["REF"],
    "sha": os.environ["REL_SHA"], "release_id": os.environ["REL_ID_S"],
    "deps_mode": mod["deps_mode"], "build": {"node": os.environ["NODE"]},
    "faces": faces,
}
with open(os.path.join(root, "RELEASE.json"), "w", encoding="utf-8") as fp:
    json.dump(rel, fp, ensure_ascii=False, indent=2)
PY

  msg "J8 步6 封存: u+w -> mv -> a-w（单层形）"
  chmod -R u+w "$src"
  mkdir -p "$DEPLOY_ROOT/$M_KEY"
  mv "$src" "$rel"
  chmod -R a-w "$rel"

  msg "pre_activate（切换前·env_file sourced）"
  set -a; # shellcheck disable=SC1090
  . "$M_ENV_FILE" || die "env_file 加载失败: $M_ENV_FILE"
  set +a
  assert_env_required
  run_pre_activate "$rel" || die "pre_activate FAIL（切换前失败·current 未动·release 留勘验: $rel）"

  msg "J8 步7 切换: previous<-current 自联+原子切"
  local prev_target=""
  if [ -L "$M_CUR" ]; then
    prev_target="$(readlink "$M_CUR")"
    ln -sfn "$prev_target" "$M_PREV"
  fi
  ln -sfn "$rel" "$M_CUR.tmp"
  mv -T "$M_CUR.tmp" "$M_CUR"
  jlog "$M_KEY" "$rel_id" "deploy-switched" "${prev_target:-}" "sha=$sha mode=$M_DEPS_MODE" # 审计链：切换毕即记（验证 FAIL 不丢切换事实）

  msg "J8 步8 restart+三读数"
  service_restart || { warn "restart FAIL→自动回切 previous"; [ -n "$prev_target" ] && { ln -sfn "$prev_target" "$M_CUR.tmp"; mv -T "$M_CUR.tmp" "$M_CUR"; sudo systemctl restart "$M_SERVICE"; }; jlog "$M_KEY" "$rel_id" "auto-rollback" "$prev_target" "restart fail after switch"; die "deploy 中止（已回切）"; }
  post_activate_verify "$OLD_PID" "$rel" || { warn "切后验证 FAIL→自动回切 previous（§2.3 条 4）"; [ -n "$prev_target" ] && { ln -sfn "$prev_target" "$M_CUR.tmp"; mv -T "$M_CUR.tmp" "$M_CUR"; sudo systemctl restart "$M_SERVICE"; }; jlog "$M_KEY" "$rel_id" "auto-rollback" "$prev_target" "post-activate verify fail"; die "deploy 中止（已回切）"; }

  msg "J8 步9 记录 deploy.log"
  jlog "$M_KEY" "$rel_id" "deploy-verified" "${prev_target:-}" "sha=$sha mode=$M_DEPS_MODE 三读数+listen+health 全绿"
  msg "deploy 完成: current -> $rel_id（prev=${prev_target:-无}）"
}

# ---------- 动作: rollback ----------
cmd_rollback() {
  [ -L "$M_PREV" ] || die "previous 不存在（无可回滚）"
  local prev_target; prev_target="$(readlink "$M_PREV")"
  [ -n "$prev_target" ] && [ -d "$prev_target" ] || die "previous 指向无效: $prev_target"
  local cur_sha=""; [ -f "$M_CUR/RELEASE.json" ] && cur_sha="$("$PY" -c 'import json;print(json.load(open("'"$M_CUR"'/RELEASE.json"))["sha"])' 2>/dev/null || true)"
  ln -sfn "$prev_target" "$M_CUR.tmp"
  mv -T "$M_CUR.tmp" "$M_CUR"
  sudo systemctl restart "$M_SERVICE"
  sleep 3
  local pid cwd
  pid="$(systemctl show -p MainPID --value "$M_SERVICE")"
  cwd="$(readlink "/proc/$pid/cwd" 2>/dev/null || true)"
  [ "$cwd" = "$prev_target" ] || die "回滚验证 FAIL: CWD=$cwd != $prev_target"
  if [ "$(mget1 "$M_KEY" rollback_db)" = "manual" ]; then
    warn "rollback_db=manual: 库结构未自动回退——按清单人工执行 migrate.js rollback 或用 pre_activate 备份还原"
  fi
  jlog "$M_KEY" "$(basename "$prev_target")" "rollback" "$(basename "${cur_sha:-}")" "manual rollback current->previous"
  msg "rollback 完成: current -> $(basename "$prev_target")（MainPID=$pid CWD 对表 PASS）"
}

# ---------- 动作: status ----------
cmd_status() {
  echo "== module: $M_KEY ($M_REPO@$M_REF) =="
  echo "current:  $(readlink "$M_CUR" 2>/dev/null || echo '(无)')"
  echo "previous: $(readlink "$M_PREV" 2>/dev/null || echo '(无)')"
  if [ -f "$M_CUR/RELEASE.json" ]; then
    "$PY" -c 'import json;d=json.load(open("'"$M_CUR"'/RELEASE.json"));print("sha:",d["sha"],"release:",d["release_id"],"ts:",d["ts"])'
  fi
  echo "service:  $M_SERVICE $(systemctl is-active "$M_SERVICE" 2>/dev/null || echo unknown)"
  local url; url="$(eval echo "$(printf '%s' "$M_HEALTH_URL")")"
  echo "health:   $url -> $(curl -s -o /dev/null -w '%{http_code}' --max-time 5 "$url" 2>/dev/null || echo ERR)"
}

# ---------- 动作: prune ----------
cmd_prune() {
  local keep; keep="$(mget1 "$M_KEY" retain)"
  local list; list="$(find "$DEPLOY_ROOT/$M_KEY" -mindepth 1 -maxdepth 1 -type d ! -name '.*' | sort -r)"
  local n=0 total; total="$(printf '%s\n' "$list" | grep -c . || true)"
  while IFS= read -r d; do
    [ -n "$d" ] || continue
    n=$((n+1))
    if [ "$n" -le "$keep" ]; then continue; fi
    msg "prune: $d（retain=$keep）"
    chmod -R u+w "$d" 2>/dev/null || true
    rm -rf "$d"
  done <<< "$list"
  msg "prune 完成: 保留 $keep，原有 $total"
}

# ---------- 主入口 ----------
ACTION="${2:-}"
[ -n "$ACTION" ] || die "用法: tri-deploy.sh <module> deploy|rollback|status|prune [<sha>]"
load_module "$1"
M_SERVICE="$(mget1 "$M_KEY" service)"
M_DEPS_MODE="$(mget1 "$M_KEY" deps_mode)"
M_DEPS_INSTALL_CMD="$(mget1 "$M_KEY" deps_install_cmd)"
M_HEALTH_URL="$(mget1 "$M_KEY" health | "$PY" -c 'import json,sys;print(json.load(sys.stdin)["url"])')"
M_LISTEN_ASSERT="$(mget1 "$M_KEY" listen_assert)"
case "$ACTION" in
  deploy)   cmd_deploy "${3:-}" ;;
  rollback) cmd_rollback ;;
  status)   cmd_status ;;
  prune)    cmd_prune ;;
  *) die "未知动作: $ACTION（deploy|rollback|status|prune）" ;;
esac
