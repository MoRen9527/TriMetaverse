# 工② A 案 wss 8709 · SDE 推装随件（FSD→SDE 交接面）

> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W53/trees/fsd-wss-8709/deploy-handoff.md
> syncMode: 派工随件（SDE 消费面·执行毕回执本树）
> lastSyncedAt: 2027-01-02T00:14:00+08:00

## 代码面（已收口）

- 仓=TriCompany dev · commit `f02a5b8`（base 3640b57·4 文件 +250/−6）
- gate 白盒 7/7 绿（`test/os/wss-gate.test.mjs`·W1 在役+TLS/W2-3 token 拒/W4 fail-closed/W5 8708 零回归/W6 坏证书拒启/W7 零配置零起）
- CTO 门审：方案已呈候裁（msg 78480f04）·复审 ACCEPTED 后推装

## TCOS 机物料（已落）

- 证书（自签·FSD 已生成）：`/srv/fleet/TriCompany/tls/wss-cert.pem`（644）+ `wss-key.pem`（600·fleet 属主）
  - CN=39.108.232.105 · SAN IP:39.108.232.105 · 有效期 365 天（2027-01-01 → 2028-01-01 UTC）
  - 客户端信任面=该 cert.pem 分发 CEO 新窗 TUI 进程 `NODE_EXTRA_CA_CERTS` 指向（TLS 校验照开·TLS_REJECT_UNAUTHORIZED 已否不用）

## daemon env 增配（SDE 重启窗执行）

```bash
export TCOS_WSS_CERT=/srv/fleet/TriCompany/tls/wss-cert.pem
export TCOS_WSS_KEY=/srv/fleet/TriCompany/tls/wss-key.pem
# TCOS_WSS_PORT 缺省 8709（显式可覆）·8708 照役零动
```

## 重启序（TriCompany daemon·PID 2719285 现役形）

1. 新 dist 推装（本机 build 产物→TCOS /srv/fleet/TriCompany/dist/）
2. daemon 冷启（现役 systemd/supervisor 形照旧·env 增配两条随启）
3. 完工探针（restart-window-completion-criteria 形）：
   - `ss -tlnp | grep 8709`（在役）
   - `openssl s_client -connect 127.0.0.1:8709 -CAfile /srv/fleet/TriCompany/tls/wss-cert.pem 127.0.0.1 </dev/null | grep Verify`（TLS 链通·自签信任）
   - ws 握手探针：无 token→拒（destroy）；`?caller=tui&token=<callerTokens 表值>`→101
   - 8708 照役探针：healthz + 既有 ws 面零回归

## CEO 新窗 TUI env（BOD/CEO 面·随件转呈）

```bash
export THC_TUI_COUNCIL_WS_URL="wss://39.108.232.105:8709/v1/council/ws?caller=tui&token=<callerTokens 表值任一>"
export NODE_EXTRA_CA_CERTS=<本机 wss-cert.pem 副本路径>
```

## 安全组面（候三确认后·BOD 开）

- TCP 8709 入站（39.108.232.105 公网）——三确认=在役+TLS+token 三探针绿（SDE 完工报 BOD）

## 回滚形

- env 两条摘除+daemon 冷启=零 wss 降级（8708 照役零动·主服零牵连）
- 证书撤销=ls 摘 tls/ 文件+重启（装配 fail-closed 显性报错不静默）
