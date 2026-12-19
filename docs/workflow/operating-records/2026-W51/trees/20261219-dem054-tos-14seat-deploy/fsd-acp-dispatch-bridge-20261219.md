# FSD 施工卷·令 A 投递/寻址 bridge 接 acp 池 14 席（T4b 窗提前·CTO 四约束）

- 签发时点：2026-12-19T10:09:45Z（18:09:45 北京·date 现查）
- 令源：COS 开工令 10:01:49Z（CTO 分工定谳 FSD 主执·四约束随令）
- 执行席：FSD 小全（m-fsd）

## 一、现役链实勘（施工前置）

| 勘点 | 读数 |
|---|---|
| bridge 正身链 | `/srv/fleet/bin/tcos-dispatch.mjs`（25 行驱动器）→`DaemonDispatchExecutor`（TriCompany src/os/trilc-executor.ts·dist 动态 import）→routes 前缀匹配→daemon HTTP 桥 |
| routes 现役表 | 四前缀键（r-duty-→8710/r-→8711/m-duty-→8712/m-→8713·url+tokenEnv 形·精确键优先前缀长序） |
| roster 正身 | TriCompany/docs/registry/employee-roster.json v1.2.2——14 席 employees[].id 形 |
| TOS profile 现役名 | `/home/fleet/.dsh/profiles/`——**15 profile 全对表**（acp-<rosterId> 直拼形零错位+acp-board 15th——SEAT_DIR_ALIAS=source-agents 源目录别名非 profile 名实锚） |
| TOS TriCode | dev 检出零 dist（scp 两文件部署面成立·零分支翻动） |
| TriCompany 部署链 | 本机真源 commit→dist scp TOS（在役快面）+TOS 仓对齐挂账候窗（薄层① 同形） |

## 二、施工两件

### 件 1（TriCode·bridge 正身直改入仓——CTO 其四）

`src/r-ink-tui/acp/dispatch-bridge.ts`——**纯协议执行者 CLI**（寻址映射归 executor 侧）：

- 入参：`--profile acp-<seat>`（形名断言 `^acp-[A-Za-z0-9_-]+$` fail-closed）+`--message|stdin`+`--cwd`（缺省 /srv/fleet）+`--dsh-bin`（env TCOS_ACP_DSH_BIN 缺省 /srv/fleet/dsh22-current）+`--timeout-ms`（env TCOS_ACP_PROMPT_TIMEOUT_MS 缺省 270s=daemon 梯值）
- 帧链：spawn dsh22 --profile（shell:false Linux 直形）→initialize→session/list{cwd}→有段 resume 最新/无段 new→**session/prompt**→agent_message_chunk 收集=reply→close→dispose（EOF·serve 随退）
- **CTO 其二**：客户端面按需形——每投递一进程零探测零 pid 文件（禁常驻 pid 假说）
- 回执：stdout 一行 JSON `{ok, reply, sessionId, stopReason}`/`{ok:false, error}`——exit ok?0:1
- D-46：stderr 只协议级诊断·零消息正文
- 编译产物自含面：import 只 `./acp-client.js`（type-only AcpUpdate 零运行时）——**部署=两文件面**（dispatch-bridge.js+acp-client.js）

### 件 2（TriCompany·executor 增量分支——CTO 其三存量零触）

`src/os/trilc-executor.ts`：

- `resolveAcpProfile(employeeId, rosterPath)` 导出纯函数：board→acp-board 特判+roster 动态读（**每投递重读=热更即生效**·read 失败 fail-closed null=非 acp 族照旧形）——零硬编码席位表（CTO 其一）
- execute() 增量判别：**routes 非空且未命中**分支内插 acp 判别（命中=daemon HTTP 照走零触·routes 空表=原回退形照守）→roster 命中→`executeViaAcpBridge`
- `executeViaAcpBridge`：spawn（process.execPath·零 node 硬编码）桥 CLI（profile/cwd/timeout=DAEMON_HINT_MS 内层梯形）+message=stdin 传（命令行长度限制面）+AbortSignal 外层梯形照守+回执末行 JSON 防御取形+审计自建（onAudit 同形·daemon_task_id=bridge sessionId 对账锚双域 id）
- env 显式配置位（兜底三律）：`TCOS_ACP_BRIDGE_BIN`/`TCOS_ACP_ROSTER_PATH`（码内缺省=部署缺省形·配置位=tcos.env 显式键候部署段加面）

## 三、自测读数

| 案 | 读数 |
|---|---|
| TriCode build | RC=0（桥产物 import 面=仅 acp-client.js） |
| TriCompany build | RC=0（agent-core+root tsc） |
| 桥冒烟 1（非法 profile） | exit 2+`args_invalid`——形名 fail-closed ✓ |
| 桥冒烟 2（合法名+dsh 缺） | exit 1+`{ok:false,error:spawn ENOENT}`——错误面干净 ✓ |
| resolveAcpProfile 四案 | board→acp-board / full-stack-developer→acp-full-stack-developer / m-cos→null / roster 缺→null——**RESOLVE-ASSERT PASS** |

## 四、部署方案（候 CTO 审形放行——在役行为变更面）

1. TriCode dist 两文件 scp：dispatch-bridge.js+acp-client.js→`/srv/fleet/TriCode/dist/r-ink-tui/acp/`（TOS dev 检出零 dist·零分支翻动零 build）
2. TriCompany dist 单文件 scp：trilc-executor.js→`/srv/fleet/TriCompany/dist/src/os/`（备份先例形）
3. tcos.env append 两显式键（TCOS_ACP_BRIDGE_BIN+TCOS_ACP_ROSTER_PATH·备份先例形）
4. 探针：`tcos-dispatch.mjs --employee full-stack-developer`（真投递 acp-full-stack-developer——[probe] 前缀标探针消息）——真链路读数随报
5. 真源锚：本 commit 双仓——TOS 仓对齐挂账候批窗（薄层① 同形）

## 五、值面事件如实注（自纠）

施工前置勘 tcos.env 时 sed 脱敏规则错位（`TOKEN=` 不匹配 `TCOS_TOKEN_MMC=` 键形）——daemon/caller token 族值面出 transcript 面（本机会话）。**处置**：卷/毕报零引用值面不扩大传播+轮换评估呈报候裁（CFO/CTO 域）——首犯自纠入档（教训：键名含 TOKEN 即掩值·禁只匹配行首形）。

## 使用依据

- COS 开工令 10:01:49Z（CTO 四约束原文）
- 现役实勘：tcos-dispatch.mjs 25 行/trilc-executor.ts 158 行/roster v1.2.2/TOS profiles 目录 15 清单/tcos.env 键面（值面脱敏后）
- 自测：双 build RC=0+桥冒烟两案+RESOLVE-ASSERT 四案
