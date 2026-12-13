# W0-1 brief · dsh 锁版契约测试套跑绿（6/6·真 dsh spawn 面·P1 基座）

- tree: 20261213-tos-b10-tui-relay（COO 派工 15:39·W0 首工面·工序单 §二 W0-1 行）
- date: 2026-12-13（施工段 15:40-16:0x+08·落卷时点见尾戳）
- owner: FSD（小全·m-fsd）
- **套面**: TriCode `test/b10-acp-contract.test.ts`（**6/6 全绿**·真 dsh spawn 面——`dsh --profile acp` JSON-RPC stdio 对表）

## 契约真值面（真 dsh 0.2.2-rc.2 实探谱·零编造零推定）

| # | 契约 | 真谱实锚 |
|---|---|---|
| ① | initialize 握手帧形 | protocolVersion=1+agentInfo.name=deepseek-harness-acp+sessionCapabilities={close,list,resume} 三面+authMethods=[] |
| ② | session/new 参数校验 | cwd（string 必）+mcpServers（必）——Zod -32602+_errors 形 |
| ③ | **session/cancel 零支持** | -32601 Method not found（**C1 勘正形实锚**——dsh 0.2.2-rc.2 零 cancel——中继 cancel=client abort 本地面+中继队列面排·设计面载明） |
| ④ | **session/request_permission 零支持** | -32601（**C2 勘正形实锚**——permission 面路由=中继面形） |
| ⑤ | session/new 窗内静默 | 12s 窗零应答（行为面如实·候 P3/M-1 定形门深勘——P3 面=headless --session-id adopt 续接有·ACP 面静态初判无〔sde 读数面承〕） |
| M-7 | 透传语义 fixture | 拉起参数钉死清单（required=['--profile','acp']/forbidden=['--resume'] J9 裁②照守）——中继面 spawn 断言引用形 |

## 基座与零触面

- dsh=env3 **局部制品装形**（P1 tarball sha256_16=`ce895e273bd76b63` **exact match 对表 ✓**——npm 腾讯镜像面·local package.json 正形）——**全局 0.2.0-rc.2 现役零触双证**（dsh --version=0.2.0-rc.2·M-11 照守）。
- 窗面勘正如实：npm install tgz 于零 package.json dir=**全局依赖面轻度污染**（85 包 cordis 系——零功能面·dsh 本体零触·cleanup 候窗面）+local 正形重跑毕。
- **TriCode 仓面勘定如实注**：TriCode 目录=**零 git**（组件目录形——commit 锚面=文件锚+零 git 注·候 CTO 面 TriCode 仓化形裁）。

## M-5 设计补节随窗（线 26 落位）

- `m5-lease-state-machine-supplement.md`（同目录）——两层不混用铁律（L2 写主=J7 epoch 面/L1 输入=B10 中继队列面·API/状态/journal 独立）+L1 状态机四态（free/held/relinquishing/transferred·epoch 迁移面）+**CEO 抢笔规则**（不等待 relinquish·transfer 面·在途件不静默丢+E2 照守+journal 逐条）。

## node-status 面

W0-1 done 行随卷（jsonl append 照形）——**W0-2 候门=P3 到（sde 在途·P 段读数面 P3 已毕读数在卷候 CTO M-1 定形）∧W0-1 绿（本卷）——候 COS 判定**。

## 使用依据

工序单 §二 W0-1+线 26/P1 卷 sha256_16 锚/P3 读数面（sde 承）/B10-1 §四/B10-2 五裁终裁（node-status 14:10 面·socket=WebSocket/unit=bod-relay.service/W1 红线禁本地 spawn dsh acp 直连〔=生产面红线·W0-1 契约=spec 勘形两面分立如实注〕）
