#!/bin/bash
# domain-pick.sh — a 形 ProxyCommand 传输选活脚本 v4（§1393 CTO 出形·2026-12-28 SDE 施工）
# 用法: domain-pick.sh <domain>  （ssh config ProxyCommand 形）
# 行为: 读 domain-machines.tsv 表序 → 每行 hostname 验身探（ssh+jump·探=验合一）→ 首匹配行 exec ssh -W 传输
# 铁律: fd0/fd1=传输管道神圣——①验身内层探针 stdin/stderr 全隔离 ②exec 必在重定向环外
#   （实锚坑谱：内层偷食管道字节=握手污染；环内 exec 继承 awk 管道 EOF=carrier 瞬闭；目标 Host 块
#    IdentitiesOnly 压默认 key→raw host 形拒→别名形 target（config key/user 随行））
# 日志: ~/.ssh/domain-connect.log（选活/验身/死亡行全留痕可审计）
DOMAIN="$1"
TABLE="$HOME/.ssh/domain-machines.tsv"
LOG="$HOME/.ssh/domain-connect.log"
log(){ echo "$(date -u +%FT%TZ) $*" >> "$LOG"; }
[ -z "$DOMAIN" ] && { echo "usage: domain-pick.sh <domain>" >&2; exit 2; }
PICKED=""; PJUMP=""; WHOST=""
while IFS=$'\t' read -r target expect jump whost; do
  case "$target" in ''|'#'*) continue;; esac
  probe_host="${target##*@}"; [ "$probe_host" = "$target" ] && probe_host="$target"
  [ -n "$whost" ] && probe_host="$whost"
  JF=""; [ -n "$jump" ] && JF="-J $jump"
  real=$(ssh -o BatchMode=yes -o ConnectTimeout=12 -o StrictHostKeyChecking=accept-new $JF "$target" hostname </dev/null 2>>"$LOG")
  rc_probe=$?
  if [ $rc_probe -eq 0 ] && echo "$real" | grep -qE "$expect"; then
    log "$DOMAIN -> $target PICKED (hostname=$real 验身✓ jump=${jump:-none})"
    PICKED="$target"; PJUMP="$jump"
    WHOST="$whost"; [ -z "$WHOST" ] && WHOST="$probe_host"
    break
  else
    log "$DOMAIN -> $target 探失败/验身不符 rc=$rc_probe real='$real' expect=$expect → 下一候选"
  fi
done < <(awk -F'\t' -v d="$DOMAIN" '$1==d{print $2"\t"$3"\t"$4"\t"$5}' "$TABLE")
[ -z "$PICKED" ] && { log "$DOMAIN -> 全表无活机/验身全败"; echo "domain $DOMAIN: 无在岗机器（表序探活+D-24 验身全败）" >&2; exit 1; }
JF=""; [ -n "$PJUMP" ] && JF="-J $PJUMP"
exec ssh -W "$WHOST:22" -o BatchMode=yes -o StrictHostKeyChecking=accept-new $JF "$PICKED"
