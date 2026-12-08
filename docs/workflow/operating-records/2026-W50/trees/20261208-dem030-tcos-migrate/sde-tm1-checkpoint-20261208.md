# TM1 施工卷·检出 build＋unit 白盒（SDE·2026-12-08）

- sourceOfTruth: 本卷（W50/dem030-tcos-migrate 树 sde-tm1-checkpoint-20261208.md）
- syncMode: write-time
- 树: 20261208-dem030-tcos-migrate（CEO 21:36:59 批令生效·COO 拆树 b5b0b2b64）·SDE 施工
- 节点状态: **TM1 done**（对顶零动作+build 过+hash 双机同+unit 白盒落位 fail-closed）

## 一、检出对顶（零动作判定）

- sg /srv/fleet/TriCompany HEAD=**b1c4d4d**=本机 TC dev HEAD **同 commit**（reflog 链证：b1c4d4d→…→7e21e0a→613f363→4d34862 调参链）——**对顶已成立·零动作**
- 脏面勘定：仅 untracked bak 文件族（runtime/cognition/*.bak-wp17 + `D:/` 怪目录）——**不阻塞 checkout/build·零触碰**
- 插曲自纠：613f363 一度疑「不在链」——实为链深第 7 误读（假读数家族新形态：**同仓链深≠缺失**）；三 hash 差=CRLF/LF 行尾假阳性（status clean 佐证内容等）

## 二、build（构建序勘定）

1. `npm ci`（/opt/node22/bin npm 10.9.9·node v22.23.4）→ 3 包 2s 0 vuln ✓
2. 首发根 build **TS2307**：`Cannot find module '@tricompany/agent-core'`
3. **根因勘定（构建序非源破面单因）**：
   - agent-core=独立包（`main:./dist/index.js`）·根仓**无 workspaces 无 tsconfig paths**
   - agent-core 先 build 产 dist 后·根 build **仍 TS2307**
   - **真源破面实锚**：根 package.json devDeps 仅 typescript+@types/node——**@tricompany/agent-core 未登记 deps**；本机能 build 全靠 12-07 21:04 **手动 symlink 残留活**（node_modules/@tricompany/agent-core→packages/agent-core）
   - **FSD 源修挂账**（转请）：①根 package.json 登记 @tricompany/agent-core 依赖 ②构建序入 scripts（prebuild 串 agent-core build）——源修毕本卷 symlink 白盒可撤
4. **TM1 unblock（部署位白盒·零源改）**：sg 侧 `mkdir -p node_modules/@tricompany && ln -sfn …/packages/agent-core …`（本机同形正形）→ **BUILD_RC=0** ✓ dist/src/os/server.js 产（11374B）

## 三、产物 hash 对表（双机同=逐字节等）

| 机 | HEAD | dist/src/os 文件数 | server.js sha256（前 24） |
|---|---|---|---|
| sg（新产） | b1c4d4d | 11 | **60d324672a9011a9032dac35** |
| HY（现役） | bc00ba98（rc.2 旧顶） | 11 | **60d324672a9011a9032dac35** |

- **双机同 hash** ✓ ——bc00ba98..b1c4d4d 间 src/os 零变更（HEAD 差=docs/training 面·编译产物逐字节等）——对表 PASS

## 四、unit 白盒落位（fail-closed）

- 落位：`/etc/systemd/system/tcos.service`（sg 侧·root 写）
- 形：User=fleet · WorkingDirectory=/srv/fleet/TriCompany · **ExecStart=`__TM2_NODE_PLACEHOLDER__` dist/src/os/server.js（占位）** · Environment=NODE_ENV=production 单键 · **EF 不配**（「无源即无漂」HY 承录形·加 env 走单源 .env 已备 /srv/fleet/tcos-env/tcos.env 见 TM2 卷） · StartLimitIntervalSec=120/Burst=5 · Restart=on-failure/5s
- 头注释载：白盒形声明（NOT enabled/started/reloaded）+TM2 回填位+候选两形（/opt/node22/bin/node v22.23.4 探针 | /usr/bin/node HY 现役形 v22.23.2）
- **is-enabled=disabled ✓**（零现役面·R-HY 旧态保留红线守）
- 注：占位标记形=若误 daemon-reload/start 即 parse 炸（fail-fast 显性优于静默错跑）

## 五、回滚方案

- 零现役变更（unit disabled·无 enable/start/reload）——回滚=`rm /etc/systemd/system/tcos.service`+sg node_modules symlink 摘除+dist 删除=全净（0.5h）——R-HY 侧零触碰 ✓

## 六、挂账

1. **FSD 源修**：agent-core deps 登记+构建序 scripts（§二.3）——修毕 sg symlink 白盒撤
2. ExecStart 回填候 TM2 定谳签（CTO）——回填批含 unit EF 引用行（EnvironmentFile=/srv/fleet/tcos-env/tcos.env）
3. sg 检出 `D:/` 怪目录+bak 族清理候窗（零阻塞）

—— 小布（SDE·m-sde）·现时刻锚 2026-12-08T13:45:49Z（粘贴原值）·卷面时戳=commit 时戳
