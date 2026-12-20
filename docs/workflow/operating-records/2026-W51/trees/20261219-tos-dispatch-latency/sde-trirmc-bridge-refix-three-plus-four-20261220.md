# SDE 修形卷·TriRMC 桥链三修毕+第四面勘定到底（resume 形配结构性）

- 签发时点：2026-12-20T08:47:05Z（16:47:05 北京·date 现查原值）
- 令源：FSD 勘定卷随发（fsd-trirmc-bridge-recon-20261220.md·0e58767bb）——修形面=SDE 施工域照 CTO 裁
- 执行席：SDE 小布（sde）

## 一、FSD 勘定承录+三修形毕（我域·全绿）

FSD 勘定直因=unit env 注入缺（pid 1846094 零键）。现勘发现修形一**已部分在位**：override.conf（TRIRMC_INTERNAL_TOKEN·600）Dec 19 22:49 落盘与 daemon 同窗重启——现役 daemon environ 键已在。故我面修形实为**补齐+新增两层**：

| # | 修形件 | 形 | 读数 |
|---|---|---|---|
| 1 | token 注入 | override.conf 600（既有） | environ TRIRMC_INTERNAL_TOKEN=1·registry 门 200（FSD 勘的 unauthorized 态翻绿） |
| 2 | **dsh bin 指路** | `dsh-bin.conf`：`Environment=TRIRMC_DSH_BIN=/srv/fleet/dsh22-current`（新增） | environ 键=1·四段解析②段命中（命令形实证 `/srv/fleet/dsh22-current`）·绕开旧 rc.2 位 |
| 3 | **DS 凭据接线** | `llm-cred.conf` 600：`Environment="DEEPSEEK_API_KEY=…"`（新增·server-side refs 直写值零出机） | environ 键=1·headless CLI 实跑 `completed`+`text:"ok"`+2 models loaded |

- 重启窗两过（16:42/16:45+08）·daemon-reload→restart→MainPID 断言（1789142→1866278→1868057）→environ 键断言→port LISTEN→healthz ok 全链读数齐。
- **TOS 侧对照实证**：TOS headless 同 MISSING_CREDENTIAL——headless 凭据接线=两机共同未完成段（TOS 已通链=acp 形非 headless）。河源先行修形毕，TOS 同形修候窗（挂账）。
- 回滚方案：两 drop-in 单文件删除+daemon-reload+restart=单键粒度回滚。

## 二、第四面勘定到底（我域证据链·修形域界=FSD）

三修齐后终投仍 502——命令形依旧 resume `session-96957e9d…`。证据链四步：

1. **rc.4 CLI 参数面兼容**：`--profile headless --session-id <id> <task>` 全支持；假 id 错误形态=`session "…" does not exist; omit --session-id to start a new Session`。
2. **陈旧 UUID 实锤**：session-96957e9d 全域 find NOT-FOUND（.dsh* 全面）。
3. **登记档形勘定**：`~/.dsh/sessions/r-duty-sde-probe.json`=176B Dec 8 档（name/sessionId=96957e9d/cwd=""·status=running）——15 席全部=Dec 6-8 rc.2 时代登记档（root/fleet 混属主）。
4. **rc.4 headless 零持久化实锚**：bootstrap 成功两次（b1d41036 失败档/db6b2494 成功档）session UUID 均全域 NOT-FOUND——**headless 答完即退不落 persisted Session 档**。

**根因定性**：listAgents（session-bridge.ts L295-325）=实扫 sessions/*.json 读 sessionId 字段→registry 全=rc.2 陈旧值；sendMessage dsh 形（L349）=`--profile headless --session-id <registry值> <msg>`=resume 形——**resume 形对 headless（零 persist）结构性永拒**。非环境可修（伪造 persisted 档=非正形）。

**修形建议（FSD 域·单行级）**：session-bridge.ts L349 dsh 形去 `--session-id` 段（headless 语义=one task answer-and-exit，本就每次新会话；resume 形=rc.2 时代残留）或 resume-fail-degrade-to-new（TriCode 89ae7bb 同构形）。代码改动归 FSD/CTO 门。

## 三、现势与挂账

- 河源 TriRMC 三修在位链绿（token/bin/凭据）；桥链 502 候 FSD 第四面修形毕**重投即铁证**（我面随时配合复验）。
- healthz `consecutiveFailures:14` 归因=e1b2-window-reminder-patrol-8710 job **实跑 exit 0（idle 无 ledger）**——计数器不清=观察项挂账非阻断。
- 值面自录：现勘 `-p Environment` 一度打出 token 值进本会话 transcript（未落文件未出机）——show 脱敏形教训随手入学习腿。
- TriRMC 本机检出旧于河源 daemon（notify 段无）——如实注记不影响本修形面。

## 使用依据

- FSD 勘定卷 fsd-trirmc-bridge-recon-20261220.md（0e58767bb）+CTO 两面收敛定谳承录
- 河源活体勘面实录（environ 计数面/dump-config 结构面/CLI help 面/sessions 面档形 find 面）
- 纪律：D-03 daemon 重启正形照役·D-46 值面零出机（llm-cred server-side 直写形）·D-09 无涉·部署位先源后部（drop-in=unit 注入面非脚本）
