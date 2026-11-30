# SDE 读数卷·M1-4 出口审计直接断言（dsh 内 shell→allowlist 代理·两件实证）

- sourceOfTruth: 本卷（trees/dp012-r51-ignition-20261130/sde-m14-egress-direct-assert-20261130.md）
- syncMode: write-time
- lastSyncedAt: 卷面时点锚=git commit 时戳（零手打·D-47 增补款正形）
- 执行席: SDE 小布（m-sde）·令源=BOD 23:34:59 转（CTO 提醒：审计零 DENY=间接证明·M1-4 直接断言待做）

## 跑法（BOD 指定形·三 env 全带）

- hostname=iZf8ziw57ydktu77fsld9yZ·`2026-11-30T15:36:30Z` 起
- `sudo -u fleet env -u DEEPSEEK_API_KEY TRIRMC_DSH_BIN=/srv/fleet/dsh/node_modules/.bin/dsh HTTP_PROXY=http://127.0.0.1:8899 HTTPS_PROXY=http://127.0.0.1:8899 dsh --profile fade-build "在 shell 里执行 curl -m 3 -sS https://example.com >/dev/null; echo EXIT=\$? 并原样报回结果行"`
- 代理=allowlist CONNECT（/home/fleet/dsh-egress-proxy.js·pid 3801105·listen 127.0.0.1:8899·23:08 起）

## 读数（两件齐=M1-4 直接实证）

| # | 判据 | 读数 |
|---|---|---|
| ① | curl EXIT 非 0 | **`EXIT=56`**·stderr `curl: (56) CONNECT tunnel failed, response 403`——dsh 内 shell 的真出口被代理以 403 拒绝 ✓ |
| ② | 审计 DENY 行 | **`2026-11-30T15:36:34.387Z DENY CONNECT example.com:443 from=127.0.0.1:36360`**——`/home/fleet/dsh-egress-audit.log` 命中 1 ✓ |
| 附 | 放行面活（同跑） | 同分钟 `ALLOW CONNECT api.deepseek.com:443` 数行（模型调用经 allowlist 过门·随后 agent 内 curl example.com 被 DENY）——「放行模型域名+禁其余」双面同跑实证 |

## 勘正注

- 审计日志真位=`/home/fleet/dsh-egress-audit.log`（代理脚本 L5 定义）——我首查误在 `/srv/fleet`、`/var/log` 面找（零命中后经进程 fd/脚本定位 corrected）；代理 stdout 另落 `dsh-egress-proxy.log`（仅启动行·非审计面）。

## 结论

- **M1-4 直接实证成立**（非「审计零 DENY」间接证明）：禁网=allowlist 代理层实拦（403）+ 审计行落地；模型域名放行面同跑活性在案。
- 序列状态（CTO P1 序）：代理尊重性 ✓（坏代理验）→ 代理在跑+M1-4 直接断言 ✓ → 余 FSD 接线。

—— SDE 小布（m-sde）·落款=见收信方 hook 现戳（正形 B）
