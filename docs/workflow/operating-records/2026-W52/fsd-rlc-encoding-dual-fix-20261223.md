# FSD 毕报卷 · RLC 消息编码双点修（①入库链 UTF-8 显式化 ②curl-deliver 字节形）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·结论回 COS 台账
- lastSyncedAt: 2026-12-23T12:04:40Z（date 现查·+08=20:04）
- author: FSD 小全（m-fsd）
- 令源: CTO→FSD 派工（BOD §路由·CEO 令「修完再实测一次」·CTO 接领·2026-12-23T11:49:30Z）·同步通道裁=CTO 回执（走 BOD 代同步）
- 状态: `APPROVED`（CTO 审形一遍过·2026-12-23T12:06:06Z 审形卷 4ccb5d870·附三条件见 §八）
- TriRLC 仓提交: `c18ab0a`（分支 `dem054-tui-ssh-entry`——共享检出现状分支未切，防动共享工作区；合并去向候 CTO 裁）

## 一、勘定实锚（先于修形·字节级·含对令文定性的勘正）

### 1.1 本机数据字节级三载体对表（铁证）

| 载体 | 写入者 | 「你好」字节（e4bda0e5a5bd） | 「浣犲ソ」字节 | 结论 |
| --- | --- | --- | --- | --- |
| `%LOCALAPPDATA%/trirlc/daemon/seat-r-cos.log` L66（uuid 7eac7bc8） | TriRLC daemon `[proto]` 日志 | **clean ✓** | 0 | daemon 写面干净 |
| `projects/C--Users-jedih/684fd49c….jsonl`（claude CLI 会话档） | claude CLI | **clean ×2 ✓** | 0 | CLI 会话档干净 |
| `projects/C--Users-jedih/05c4b016….jsonl` 内嵌工具输出（ts=2026-12-12T13:14:11Z） | claude 会话内 PS 工具读 log 回显 | 0 | **×3（mojibake）** | **mojibake 唯一实锚产地=PS 读取链** |

同文件早段（12-12）`[proto]` 行以「涓婄嚎鎶ュ埌」形出现于 05c4b016 嵌档，而 seat-r-cos.log L51（uuid 939b9cdc 同一条消息）盘上字节=`e4b88ae7babfe68aa5e588b0`=「上线报到」**干净 UTF-8**——同一字节流两载体两形态并存。

### 1.2 产点指纹实验（node 复现）

`new TextDecoder('gbk').decode(Buffer.from('你好','utf-8'))` === `'浣犲ソ'`（精确复现 ✓）。
→ 「浣犲ソ」形=**读取链存在 GBK 解码**的指纹（PS5.1 `Get-Content` 无 `-Encoding` 读 UTF-8 无 BOM 文件按系统 ANSI=CP936 解读同形）。node 写面无此路径（node fs/流默认即 UTF-8，且原生无自动 GBK 解码）。

### 1.3 对令文定性的勘正（如实呈·不推翻修形方向）

- 令文「错位在入库后链（任务 description/message 落盘或子进程传递链按系统码页重解读）」——**本机字节级实勘：daemon 入库/落盘/子进程链全干净**（app.ts 全解析点 `toString('utf-8')` ✓ 令文已核一致；session/letters/cron 存储=node:sqlite 原生 UTF-8；seat log/会话档字节级 clean）。
- 令② curl-deliver.ps1（PS `Invoke-WebRequest -Body "字符串"` 默认编码）是**独立真实的错位方向**，但其产物形态=非合法 UTF-8 序列（daemon `toString('utf-8')` 解出 U+FFFD 系/`?` 系），**不是「浣犲ソ」形**——「浣犲ソ」只能由 GBK **读** UTF-8 产生（§1.2 指纹）。
- **推断（标注为推断·禁当定谳）**：新机 CEO 实测所见的「浣犲ソ」载体，最可能在新机的 **PS 读取/显示面**（TUI/会话工具用 PS 读 daemon 数据或日志）或发送工具内部先经 PS 读文件（Get-Content 无编码）再发。**新机活体未探**（拓扑禁推定）——定谳需新机字节级对表（命令块见 §五）。

## 二、修形落码（令①四款约束照落·防御性显式化）

TriRLC 仓 commit `c18ab0a`（11 files·+103/−19）：

| 约束 | 落位 |
| --- | --- |
| 落盘面显式 utf-8 | `key-cache.ts`（config-cache JSON 写）·`crash-handler.ts`（crash.log）·`seat-sessions.ts:178`（14 席名册 JSON·**含中文文案主面**）。`app.ts:1193` 原已显式 ✓；`key-cache.ts:201` 密文写为 Buffer 面不改（encoding 无意义） |
| 子进程传递链字节形 | `seat-sessions.ts:542` 任务 envelope `stdin.write(Buffer.from(envelope,'utf-8'))` · `:580` interrupt 帧同形。args 面无中文直传（spawnSeat args 全 ASCII：seat/model/resumeId·CreateProcessW 直传 ✓；`TRILC_SEAT_DOMAIN_NOTE` 中文走 env——CreateProcessW env block UTF-16 直传 ✓ 无损，已核） |
| 子进程输出读回面 | `cron/timer.ts`（cmd.exe 输出）·`daemon/schtasks.ts`·`systemd.ts`·`launchd.ts`·`mirror/pusher.ts`·`app.ts`（两处 HTTP 响应解析）裸 `toString()` 全部显式 `'utf-8'`。注记已入码：cmd 控制台程序输出码页可为 OEM/CP936，job command 输出中文时的控制台码页错位属读侧环境面，node 单侧不可根治（显式化解码语义） |
| 测试 | 新增 `test/encoding-hygiene.test.ts` 4 用例：A stdin envelope 字节形→行解回→JSON.parse 无损+hex 断言；B 含中文 JSON 落盘 roundtrip；C mojibake 产点指纹锚（GBK 解 UTF-8=浣犲ソ）；D 产物字节区分 |

桩适配：`test/seat-sessions-reliability.test.ts` fakeProc stdin 桩按真实接口收 `string|Buffer`（#183 我的刀：`.trim is not a function`——已修，复跑过）。

## 三、自测读数

- `npm run check`（tsc --noEmit）RC=0
- 新测 `encoding-hygiene`：**4/4 pass**
- 全量：**806 tests / 799 pass / 7 fail / 0 skip**
- **既有基线对照（git stash 法铁证）**：stash 本修全部 src 改动后跑基线 = 同一组 7 fail（53 env 回退 / 56 postHeartbeat 分类 / 105 init-sync / 164 project-registry 路径 / 199 P0 通道 / 210·211 QA dedup——#210/211 日志实锚=真网 DeepSeek 401 键失效面·非码面）→ **零回归实锤**。pop 后改动恢复，dist 重建（`dist/orchestration/seat-sessions.js` 等新形产物在·dist>src 对表齐）。
- dist 产物验证：`Buffer.from(envelope` ×1、`toString("utf-8")`（timer 2·schtasks/systemd/launchd 各 2）等新形符号全命中。

## 四、②curl-deliver.ps1（仓真源无此文件——出 BOD 执行指令·需原版定稿）

勘察：TriRLC 仓（src/scripts/docs 全域）无 `curl-deliver.ps1`、无 `send-rcos-utf8.ps1`——两件均在新机 D:\TriRLC 施工面（BOD 域）。改形指令（BOD 拿原版后两处替换）：

```powershell
# 原（疑）: Invoke-WebRequest -Uri $url -Method Post -Body $body -ContentType 'application/json'
# 改①body 字节形:
$bytes = [Text.Encoding]::UTF8.GetBytes($body)
# 改② ContentType 加 charset:
Invoke-WebRequest -Uri $url -Method Post -Body $bytes -ContentType 'application/json; charset=utf-8'
```

护栏照令：值面 token 读变量不打印（原形已守保持）。**候 BOD 回传原版全文**→ 我按原形最小 diff 落 TriRLC 仓真源（scripts/ops/）定稿，再走代同步。若原版已有同形段（如已设 `-Body $bytes`）则如实记零改。

## 五、BOD 代同步清单 + 新机验证命令块

### 5.1 同步清单（本机 TriRLC → 新机 D:\TriRLC，hash 级）

| 落位（新机 D:\TriRLC 相对） | sha256 前 16 | 行数 | 源（本机） |
| --- | --- | --- | --- |
| `src/config/key-cache.ts` | 8946d4530b2c81a1 | 820 | 同名 |
| `src/crash-handler.ts` | 3fd56c11000bfc87 | 68 | 同名 |
| `src/cron/timer.ts` | f25ecc124e062170 | 430 | 同名 |
| `src/daemon/launchd.ts` | ce3cd42db8e2b62d | 314 | 同名 |
| `src/daemon/schtasks.ts` | 5b339afd3b208acd | 334 | 同名 |
| `src/daemon/systemd.ts` | 3797df8386b0f929 | 278 | 同名 |
| `src/mirror/pusher.ts` | 6684a781b8d8c64f | 166 | 同名 |
| `src/orchestration/seat-sessions.ts` | aba674d7095e0986 | 603 | 同名 |
| `src/server/app.ts` | 0559d2a99a1cb5a5 | 5893 | 同名 |
| `test/encoding-hygiene.test.ts` | a20032a92b506ab1 | 72 | 同名 |
| `test/seat-sessions-reliability.test.ts` | ba3f05de297cb96f | 180 | 同名 |
| `dist/**`（对应产物） | — | — | 或新机 `npm run build` 重建（有 node 环境时优先重建） |

落位断言：同步后新机 `Get-FileHash -Algorithm SHA256` 前 16 位与上表逐条对表 + `node --test test/encoding-hygiene.test.ts` 4/4 pass。
**前置请 BOD 一并回传**：新机 `D:\TriRLC\curl-deliver.ps1` 原文全文（§四 定稿依赖）。

### 5.2 新机字节级验证命令块（CEO 实测载体定谳用·只读）

```powershell
# 新机跑（BOD 转 CEO 代跑）：定位 CEO 实测那条「浣犲ソ」任务在 daemon 侧的真实字节
# ① 若任务在 seat-*.log：找含该时间窗的行，输出 content 字段 hex
node -e "const fs=require('fs');const b=fs.readFileSync(process.argv[1]);const s=b.toString('utf8');for(const l of s.split('\n')){if(l.includes('\"type\":\"user\"')){const m=l.match(/\"content\":\"([^\"]*)\"/);if(m)console.log(JSON.stringify(m[1]).slice(0,60),Buffer.from(m[1],'utf8').toString('hex').slice(0,60));}}" D:\TriRLC\<dataDir>\daemon\seat-r-cos.log
# ② 发送侧字节锚：发送前打印 body 字节 hex（token 行勿贴出）
node -e "console.log(Buffer.from(process.argv[1],'utf8').toString('hex'))" "你好"
# 判读：① hex=e4bda0e5a5bd→入库干净，错位在显示/读取面；① hex=非 e4bd 开→发送侧/传输面错位
```

## 六、技术债务标记

- TD-1：cmd.exe/schtasks.exe 控制台输出码页（OEM/CP936）在输出含中文时仍会错位——读侧环境面，node 单侧不可根治；已入码注记。如需根治需子进程级 `chcp 65001` 或输出走文件中转（候 CTO 裁是否立项）。
- TD-2：新机现象载体未定谳（§1.3 推断标注）——候 §5.2 命令块读数回传后收线。
- TD-3：curl-deliver.ps1 定稿候原版（§四）。
- TD-4：TriRLC 全量测试既有 7 fail（基线对照在案 §三）——非本件面，挂账 CTO 域（含 #210/211 真网 401 键面）。
- TD-5：本件提交在共享检出分支 `dem054-tui-ssh-entry`（未切防动共享工作区）——合并去向候 CTO 裁。
- 旁注：TriRLC 工作区有非本件 `package-lock.json` M（未动未提交·归属不明，未卷入提交）。

## 七、使用依据

- CTO 派工令（2026-12-23T11:49:30Z）+ CTO 同步通道裁回执
- 本机字节级实锚：`%LOCALAPPDATA%/trirlc/`{daemon/seat-r-cos.log, projects/*.jsonl, sessions.db, letters.db}（只读）
- node TextDecoder('gbk') 实验（§1.2）
- TriRLC commit c18ab0a + stash 基线对照读数

## 八、审形记录（CTO 2026-12-23·APPROVE）

- CTO 审形卷 4ccb5d870（已推 sg·12:06:06Z 现查）：**修形① APPROVE 一遍过**——diff 级复核过·读数复核过（stash 基线对照零回归成立·同基线对照法合格）；勘正定性认同并入卷（浣犲ソ 产地=读取链 GBK 解码·指纹锚识别面用）。
- 附三条件：①合并去向候 CEO/流程窗（dem054-tui-ssh-entry 含 TUI 先行件·CTO 不代裁合并时序）②新机同步走 BOD 代同步（11 件清单照用·Get-FileHash 对表+encoding-hygiene 4/4 落位断言回读数）③实测前先跑 §5.2 只读命令块定谳载体（采纳）。
- 修形②：候 BOD 回传新机 curl-deliver.ps1 原版全文 → FSD 落仓定稿（真源化收口·UTF8.GetBytes+charset=utf-8 两处替换形）。
- 现势：候 BOD 两件回传（原版全文 / 同步+验证读数）→ FSD 定稿 curl-deliver.ps1 → 实测拍 → 闭环。

## 九、修形②定稿记录（curl-deliver.ps1 真源化·2026-12-23）

- BOD 回传新机 `D:\TriRLC\curl-deliver.ps1` 原版全文（24 行·token 行 D-46 遮蔽回传）→ FSD 落仓定稿：TriRLC `scripts/ops/curl-deliver.ps1`（commit **4233951**·26 行·sha256 前 16=**4b3df7ed475b590e**）。
- 最小 diff 两处（与 BOD 新机已执行形一致）：`$bytes = [Text.Encoding]::UTF8.GetBytes($b)` + `-ContentType 'application/json; charset=utf-8'`（`-Body $bytes`）。
- 定稿三护栏：D-46 token 变量读取形原样保持（不内联不打印）；**全 ASCII 注释**（零中文字符——PS5.1 无 BOM 按 ANSI 读中文即乱码陷阱，注释英文化彻底免疫）；行尾 CRLF 归一（CR=LF=26 对表）。
- 自测：PS5.1 `PSParser::Tokenize` PARSE OK；字节形对照 `[Text.Encoding]::UTF8.GetBytes('你好')` = `e4bda0e5a5bd` 与 node utf8 字节一致（ENC-BYTES OK）。
- 同步注：新机施工面已先行执行同形替换（BOD 侧）——本定稿=真源化收口，后续以仓为权威（新机拷贝与仓 hash 对表即可验一致）。
- **CTO 快核 APPROVE（12:21:16Z）**：修形② diff 直读过——三护栏+自测全过；对表形照办（差=行尾/注释差以仓为准回同步）。双点修全线=①APPROVED + ②APPROVED（快核）——**只差实测拍读数（候 BOD 对表毕报）入全线闭环**。

## 十、BOD 对表毕报+实测拍（全线闭环前最后执行面·2026-12-23）

- **修形②对表毕**：仓版 4233951 CRLF 工作区形 hash=`4b3df7ed475b590e` **精确对表**→推新机覆盖→新机 Get-FileHash 复验 **match=True**——真源对齐毕。
- 工程注记（BOD 提·入卷备查）：git blob（LF 形）与工作区（CRLF 形）两形 hash 分野——定稿 hash=CRLF 工作区形，部署对表以 CRLF 文件同形算法为准。
- **修形①同步毕**：11 件 scp+Get-FileHash **11/11 对表**+`encoding-hygiene` **4/4 pass**（新机 strip-types 形）+dist 全目录重建推送+daemon 重启（trirlc-daemon-target）。
- **实测拍已发 HTTP=200**（BOD §1120·52adb02fd）——毕报 §5.1/§5.2 对应执行面完成。
- 全线现势：**①②毕+同步毕+实测拍 200——候 CEO TUI 中文确认+CTO 终审形即闭环**。
