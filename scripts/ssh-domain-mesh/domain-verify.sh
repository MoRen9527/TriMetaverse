#!/bin/bash
# domain-verify.sh — 显式 D-24 域验身工具（连上后首行 hostname 核对照旧·CAO 款2）
# 用法: domain-verify.sh <domain>  → 经域别名连接取 hostname 对表验身 → PASS/FAIL
DOMAIN="$1"
TABLE="$HOME/.ssh/domain-machines.tsv"
[ -z "$DOMAIN" ] && { echo "usage: domain-verify.sh <domain>" >&2; exit 2; }
real=$(ssh -o BatchMode=yes -o ConnectTimeout=45 "$DOMAIN" hostname 2>/dev/null)
rc=1
while IFS=$'\t' read -r target expect; do
  case "$target" in ''|'#'*) continue;; esac
  if echo "$real" | grep -qE "$expect"; then
    echo "D-24 PASS: $DOMAIN hostname='$real' 匹配锚 $target(expect=$expect)"
    exit 0
  fi
done < <(awk -F'\t' -v d="$DOMAIN" '$1==d{print $2"\t"$3}' "$TABLE")
echo "D-24 FAIL: $DOMAIN hostname='$real' 不匹配域机器表任何锚"
exit $rc
