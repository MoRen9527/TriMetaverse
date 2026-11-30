# SDE allowlist 代理四读数卷（P1 第二件·CTO 裁 a 形·CEO 22:5x 开干令面·%cI 标实例）

- sourceOfTruth: 本卷（allowlist 代理四读数·③四读数全过面）
- syncMode: write-time
- 执行席: SDE 小布；令源=BOD 转（CEO 22:5x「allowlist 代理开干」·CTO 裁 a 形）
- date 现查: 2026-11-30T15:0xZ（D-47 全程）

## §一 · 代理面

- **件位**：`/home/fleet/dsh-egress-proxy.js`（node ~50 行核·600·fleet 面）
- **形**：本地 HTTP **CONNECT-only** 代理（127.0.0.1:8899·pid 3800674·nohup fleet 面）——默认全拒·只放行白名单域名 443：**api.deepseek.com**（模型面）/open.bigmodel.cn（GLM）/registry.npmjs.org＋pypi.org＋files.pythonhosted.org（包源按需·宁缺勿滥）
- **审计**：每连接一行（时戳/ALLOW|DENY/目标 host:port/来源面）→ `/home/fleet/dsh-egress-audit.log`（PROXY-START 行含白名单全录）
- plain-http 面零代理（403 deny 直回——CONNECT-only 形）

## §二 · 四读数（③验证面·全过）

| 读数 | 面 | 结果 |
|---|---|---|
| a | HTTPS_PROXY=8899 下 dsh --profile headless 小任务 | **RC=0**＋事件面全载（session/turn_start/**text:"OK"**/step_end/usage）——**dsh 经代理跑通 ✓** |
| b | 同代理 curl -m 15 https://api.deepseek.com/models | **401**＝通面（CONNECT 隧道通·401=模型面 Bearer probe 形预期·非代理面红）✓ |
| c | 同代理 curl -m 10 https://www.baidu.com | **000 被拒**＋审计行 DENY CONNECT www.baidu.com:443 ✓ |
| d | dsh 跑审计放行行 | **ALLOW CONNECT api.deepseek.com:443 ×2**（dsh 会话两连·面全载）✓ |

## §三 · ⑤前置承录＋持久化面

- **fleet 身份 unshare 重测已毕**（前段实锚·fleet 直跑同禁·R1-1 维持——结论不变如实注照令⑤面）——代理形＝正形（沙箱形不可用面维持）
- **持久化**：fleet 无 sudo→**nohup 后台跑通验读数形**（本卷）——常驻形（systemd/专用 uid＋iptables）交 CTO 定形后另办承

## §四 · 待面（如实）

- 重启后代理面需手启（nohup 形非常驻——systemd 面候 CTO 定形另办承）
- 白名单扩面候令（包源按需·宁缺勿滥恪守）

## 使用依据

CEO 22:5x「allowlist 代理开干」令面；CTO 裁 a 形（规格五面）；BOD 更正面（fleet 身份面＋载键面撤销承）；四读数实录（a-d 面全过＋审计行实录）；D-24/D-46/D-47。

—— SDE 小布（allowlist 代理四读数卷·卷面时戳=commit %cI）
