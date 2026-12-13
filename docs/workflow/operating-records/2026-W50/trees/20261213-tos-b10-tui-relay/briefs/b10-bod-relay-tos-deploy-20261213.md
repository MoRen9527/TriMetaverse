# B10 · bod-relay.service TOS 部署段收口卷（W2 TOS 域·落位+验证门形·零激活）

- sourceOfTruth: 本卷（COS 转 BOD W2 TOS 域令 19:33+08·SDE 施工读数正身）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源: COS 转 BOD 令（bod-relay.service 独立 unit 形照 CTO 裁② 4c893a1e6+deploy-modules 清单形+J8 管线·制品源=W2 五行码面 TriCompany cb924da 顶+TriCode fde8cb2）
- 施工窗: 19:32:59Z 收令（HUD 原值）—20:01:46Z 收口（date 现查锚）

## §红线承读数（零激活零重启）

- **零激活零启动双断言**：`systemctl is-enabled bod-relay.service`=**disabled**·`is-active`=**inactive**（unit 落位后现查）——enable/start 候 M-6 合包窗五步序（激活=窗内段·fsd ④承）✅
- **零触现役**：dsh 锁版位（/srv/fleet/dsh-locked-0.2.2-rc.2）/tcos-bod 8709/本机 8713/8711 全程零触 ✅（本窗全部操作=新位落位+只读验证）
- TOS 窗操作=本席承线值守+分段即报 ✅

## §制品面（deploy-modules 清单形）

| 件 | 源 | 落位 |
|---|---|---|
| relay 服务端 dist（4 js） | TriCompany cb924da 顶构建（本机 tsc·src/os/relay/{lease,relay-backfill,relay-server,relay-turns}） | `/srv/deploy/bod-relay/dist/src/os/relay/` |
| relay 白盒 4 test.mjs | 同仓 test/os/relay/ | `/srv/deploy/bod-relay/test/os/relay/` |
| TriCode 契约面（acp-client.ts+session-mapping.ts+w1-client-contract.test.ts） | TriCode fde8cb2（最小传面实证定谳：type-only import 擦除·零 react 依赖·隔离目录 7/7 先证） | `/srv/deploy/bod-relay/tricode/` |
| unit 文件 | 本件铸形（CTO 裁②独立 unit 结构） | `/etc/systemd/system/bod-relay.service` |
| package.json（type:module）+tsx devDep（3 包·TOS 位 npm i） | — | `/srv/deploy/bod-relay/` |

- **哈希先验**：bod-relay-artifact.tar.gz sha256=`f3ffa0e4ffa099d3e5f08e96395b063ddd09db3d3ada1a9d3d8f04cdd7a40b76`（本机==TOS 侧逐字节同）
- 依赖闭包勘定：relay 四文件=node 内建+同目录相对 import（**零外部 npm 依赖**·自含模块）——25KB 制品包 12 文件

## §验证门读数

1. **门①制品落位完整性+unit 语法**：落位结构验（12 文件清单齐）✅·`systemd-analyze verify /etc/systemd/system/bod-relay.service`=**rc 0** ✅
2. **门②契约套+relay 单元测试 TOS 位跑绿（31/31 基线复现）**：
   - relay 白盒（TriCompany）：`node --test "test/os/relay/*.test.mjs"`=**24/24 pass**（duration 234ms）
   - TriCode b10-w1-client-contract：`node --import tsx --test`（TriCode test script 钉形·tsx loader）=**7 ok / 0 fail**
   - 合谱=**31/31** ✅（b10-acp-contract 6/6=dsh 段 16:37Z 已在案·本窗不重复跑——dsh spawn 悬挂面本机复跑已证非 TOS 位读数所需）
   - 基线口径注：31/31=relay 24+w1-client 7 合谱（本机基线先行复现同值·再 TOS 位复现）
3. **版本探针 dsh --version**（dsh 段 16:37Z 已跑·锁版位读数 0.2.2-rc.2 在案——bod-relay 段不涉 dsh 版本面）

## §unit 文件形（CTO 裁②独立 unit 结构）

- ExecStart=/opt/node22/bin/node …/dist/src/os/relay/**relay-main.js**——**候 bin 件**（relay-server.ts 为库形 export·启动入口 relay-main.js 候 M-6 合包窗激活段交付——unit 注释载明）
- Environment=TCOS_RELAY_BACKFILL_TURNS=200（v1.0 裁③轮口径·env 钉显式形·非法拒启兜底三律随码）
- Restart=always RestartSec=5（独立 Restart 面·不采 tcos 附属）
- 监听面=127.0.0.1（relay-server L253 码面自证零外露）

## §激活候窗注记（M-6 合包窗）

- 激活五步序（fsd ④承）窗内段：候 bin 件（relay-main.js）交付→enable→start→健康读数（healthz/监听面）→journal 记录
- 本窗交付面终态：**码面+测试面+unit 结构全落位·验证门全绿·disabled/inactive 候窗**

## §残面

- 本机临时区：.tmp-w2-tos-probe/.tmp-w2-artifact/bod-relay-artifact.tar.gz 候清（PowerShell 形·rm -rf 宿主拦面已两次实录）
- TOS /tmp/bod-relay-artifact.tar.gz 候清

## §使用依据

- COS 转 BOD W2 TOS 域令（19:33+08）·CTO 裁② 4c893a1e6（独立 unit）·W2-5 cb924da/TriCode fde8cb2 制品顶
- 部署三分法：本段=DEPLOY 判据的落位段（激活候窗=M-6 门槛·非本席代裁）
