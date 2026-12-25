#!/usr/bin/env bash
# k8s-fleet-health-probe.sh — 三域 k8s 健康探针（§1219 O2·SDE 承制·COS 巡检消费面）
#
# 契约（COS 巡检拍接入面）：
#   - 运行：bash scripts/k8s-fleet-health-probe.sh（TABLET 本机·走既有 ssh config 别名）
#   - 输出：每域一行 JSON（一次运行 3 行·TriMMC/TriRMC/TCOS 各一）·stdout 纯 JSON 无其他输出
#   - 字段：domain（域身份名·§1222① 正名 TriMMC/TriRMC/TCOS）/hostname（机器名 tcos/sg/rhy·§1223① 增补·双字段并存=域身份+机器活性双判）/ts(UTC Z)/healthz(ok|FAIL)/node_ready(true|false)/pods_running/pods_total/mem_avail_mb/probe_rc
#   - 失败语义：单域探针失败不阻其余域；该域字段取默认 FAIL/0/false·probe_rc 非 0
#   - 三域端点：tcos 39.108.232.105:6843 / sg 47.245.122.61:6443 / rhy 8.155.54.79:6643（经 -J sg）
# 源卷：docs/workflow/operating-records/2026-W52/sde-o1-o4-ops-window-20261225.md

set -u
TS=$(date -u '+%Y-%m-%dT%H:%M:%SZ')
SSH_OPTS=(-o BatchMode=yes -o ConnectTimeout=20 -o StrictHostKeyChecking=accept-new)

probe_one() {
  local domain="$1" hostname="$2" target="$3" healthz_url="$4" kube_cmd="$5"
  local out healthz node_ready pods_running pods_total mem rc=0
  out=$(ssh "${SSH_OPTS[@]}" "$target" bash -s <<REMOTE 2>/dev/null
set -u
HZ=\$(curl -sk --max-time 6 -o /dev/null -w '%{http_code}' "$healthz_url" 2>/dev/null || echo ERR)
NODE=\$( $kube_cmd get nodes --no-headers 2>/dev/null | awk '{print \$2}' | head -1 || echo Unknown)
PR=\$( $kube_cmd get pods -A --no-headers 2>/dev/null | grep -c ' Running' || true)
PT=\$( $kube_cmd get pods -A --no-headers 2>/dev/null | wc -l || true)
MA=\$(free -m | awk '/Mem:/{print \$7}' 2>/dev/null || echo 0)
echo "HZ=\${HZ:-ERR} NODE=\${NODE:-Unknown} PR=\${PR:-0} PT=\${PT:-0} MA=\${MA:-0}"
exit 0
REMOTE
) || rc=1
  healthz="FAIL"; node_ready="false"; pods_running="0"; pods_total="0"; mem_avail_mb="0"
  local hzv nodev
  hzv=$(echo "$out" | grep -oE 'HZ=[^ ]+' | cut -d= -f2)
  nodev=$(echo "$out" | grep -oE 'NODE=[^ ]+' | cut -d= -f2)
  [ "$hzv" = "200" ] && healthz="ok"
  [ "$nodev" = "Ready" ] && node_ready="true"
  pods_running=$(echo "$out" | grep -oE 'PR=[0-9]+' | cut -d= -f2); pods_running=${pods_running:-0}
  pods_total=$(echo "$out" | grep -oE 'PT=[0-9]+' | cut -d= -f2); pods_total=${pods_total:-0}
  mem_avail_mb=$(echo "$out" | grep -oE 'MA=[0-9]+' | cut -d= -f2); mem_avail_mb=${mem_avail_mb:-0}
  printf '{"domain":"%s","hostname":"%s","ts":"%s","healthz":"%s","node_ready":%s,"pods_running":%s,"pods_total":%s,"mem_avail_mb":%s,"probe_rc":%s}\n' \
    "$domain" "$hostname" "$TS" "$healthz" "$node_ready" "$pods_running" "$pods_total" "$mem_avail_mb" "$rc"
}

probe_one TCOS   tcos tcos                  https://39.108.232.105:6843/healthz 'sudo kubectl --kubeconfig /etc/kubernetes/super-admin.conf'
probe_one TriMMC sg   M-SG-47.245.122.61    https://47.245.122.61:6443/healthz  'kubectl'
probe_one TriRMC rhy  R-HY-8.155.54.79      https://8.155.54.79:6643/healthz    'kubectl'
