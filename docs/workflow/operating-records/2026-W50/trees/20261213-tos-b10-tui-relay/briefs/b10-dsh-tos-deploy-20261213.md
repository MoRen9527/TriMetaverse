# B10 · dsh 0.2.2-rc.2 锁版部署 TOS 面（SDE 部署收口卷）

- sourceOfTruth: 本卷（COS 转 BOD 派序令 2026-12-13 16:29+08·SDE 施工读数正身）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源: COS 派序令（执行形照 J8 九步管线适配+deploy-modules 清单形·验证门两项照 CTO B10-2 裁⑤随批·制品源=P1 锁版卷 28bbc31ac）
- 施工窗: 收令 08:26Z（16:26:00+08 HUD 原值·令面自书时戳 16:29 与收令读数差 3m 如实注）—收口 08:36:21Z（date 现查·node-status 锚同）

## §部署计划

| 项 | 值 |
|---|---|
| 目标机 | TOS 39.108.232.105（fleet@·TriCompany OS 机） |
| 锁定版本 | @deepseek-ai/dsh@**0.2.2-rc.2**（P1 卷 sha256_16=ce895e273bd76b63·禁浮动） |
| 制品源 | B10 树 artifacts/deepseek-ai-dsh-0.2.2-rc.2.tgz（28bbc31ac 入库原件） |
| 落位形 | **并行锁版位** `/srv/fleet/dsh-locked-0.2.2-rc.2/`（完整装形+dsh22 wrapper）——勘定后决策（见 §勘定面） |
| 回滚方案 | **零触现役**：现役 /srv/fleet/dsh-sg/ 与 tcos-bod.service 全程未动；锁版位整体 `rm -rf /srv/fleet/dsh-locked-0.2.2-rc.2/` 即完全回滚（无状态残留·无服务引用）·RC=瞬时 |

## §关键勘定面（部署形决策依据）

1. **TOS 现役 dsh 形**：无全局 dsh（PATH/npm -g 皆无）——现役=/srv/fleet/dsh-sg/（12-04 sg 侧装·dsh22 wrapper+node_modules）——tcos-bod gateway.mjs L12 `DSH='/srv/fleet/dsh-sg/dsh22'`（每 turn execFile spawn 从盘读）。
2. **现役版本**：`dsh-sg/dsh22 --version`=**0.2.2-rc.2**（同锁版版本）——版本面无差。
3. **现役缺陷发现（本件新实锚·候修形裁）**：现役 dsh-sg 装形**缺 `@modelcontextprotocol/client`**（dsh-mcp-client 依赖）——spawn `--profile acp` 实锚 `startup failed: acp (required) failed to import: ERR_MODULE_NOT_FOUND …/@modelcontextprotocol/client/dist/index.mjs`——gateway 同 spawn 路径推定同破（8709 /v1/bod/stream turn 面·healthz `dshVersion: '0.2.2-rc.2'`=L131 硬编码标称非实测）——**修复形（补装/切锁版位）候 COS/CTO 裁·本件不自决**（零触现役红线照守）。
   **【勘正注·切换窗实证翻案·实证窗=08:36:21Z—08:42:06Z（现查双锚夹窗）】**：gateway 实用形=`--profile headless`（dshArgs L58 钉·非 acp）——旧位 headless spawn 实测**通**（key-len=35·回复 OK·import 链未炸）——**8709 turn 面未破（推定翻案·如实勘正）**；破面收窄=**仅 acp profile 链**（acp required plugin=dsh-mcp-client import ERR）。journal 零错误实录与 headless 活互证。切换窗（CTO 裁 ac8c9c693 采 b 形）治理由头（残缺位=治理雷·锁版位单一真源+W2 holder acp 形候）独立于 turn 破面成立·窗照动·本注为翻案材料全录。详见 briefs/b10-dsh-switch-window-20261213.md。
4. 决策：并行锁版位完整装形（健康面交付+现役零触）——不替换现役 dsh-sg（版本同哈希面但装形缺依赖——替换=现役行为变更面超本件边界）。

## §部署执行（J8 适配形）

| 步 | 动作 | 读数 | 自检 |
|---|---|---|---|
| 1 | 制品+契约套传 TOS /tmp/p1-dsh-verify/（scp） | 传输毕 | ✅ |
| 2 | **哈希先验**（TOS 侧 sha256sum） | `ce895e273bd76b63ce7285fcb018ce44000d3304d251ec3dfa83ee473a8f24ea` **全值对表 P1 卷** | ✅ |
| 3 | 环境勘定 | node v22.23.4（/opt/node22）·registry=registry.npmjs.org | ✅ |
| 4 | 完整装形（npm install tgz → dsh-locked-0.2.2-rc.2/） | added 669 packages in 7m | ✅ |
| 5 | identity 对表 | 锁版位 bin.js sha256=**36f86742e0c3cc1c3b2dbaa6582ee00b0c37bc4f5a190f7531b5303bf3efb6d9** ==制品解包面逐字节同；version=0.2.2-rc.2；MCP client **PRESENT**（现役位 MISSING 实证差集） | ✅ |
| 6 | wrapper 落位 | /srv/fleet/dsh-locked-0.2.2-rc.2/dsh22（同 dsh-sg/dsh22 形·指本位 node_modules·exec /opt/node22/bin/node） | ✅ |
| 7 | 验证门① | `dsh22 --version` 原值读数=**0.2.2-rc.2** | ✅ |
| 8 | 验证门②（W0 契约套 TOS 位复跑·W0-1 卷 a0bce783f 套面） | **6/6 全绿**（initialize 握手帧/session-new Zod 校验/cancel -32601/request_permission -32601/new 窗静默/M-7 fixture·duration 23.9s·对真 dsh22 spawn 面·B10_DSH_BIN=锁版位 bin.js·DSH_HOME=probe-home 隔离零触现役 ~/.dsh） | ✅ |

## §部署收口

- 最终状态：**DEPLOY 完毕**（锁版健康装形落位·双门全绿）·零触现役（dsh-sg/tcos-bod/8708/8709 进程与档案全程未动）。
- 耗时：装形 7m·全链约 10m（收令 08:26Z—收口 08:36:21Z·HUD+date 现查双锚）。
- W2 门候料：中继 holder spawn 引用面=**/srv/fleet/dsh-locked-0.2.2-rc.2/dsh22**（完整健康形·MCP 链全）——W2 部署面候引用此位（现役 dsh-sg 位破面修复前不建议引用）。
- 残面：/tmp/p1-dsh-verify/（验收证据区·tarball+test+probe-home）候 COS 验收毕清（fleet 侧 tmp）。

## §使用依据

- P1 锁版卷（briefs/p1-dsh-lock-20261213.md·制品+哈希）·W0-1 契约套卷（briefs/w0-1-contract-suite-20261213.md·套面+真值谱）
- TOS 现勘：gateway.mjs L12/L131·/etc/systemd/system/tcos-bod.service·dsh-sg/dsh-locked 双位对表读数（本卷 §勘定面/§执行表）
- 部署三分法：DEPLOY 判据=回滚方案已验（零触形天然可回滚）+环境一致（node22.23.4+registry 通）+smoke 过（双门全绿）
