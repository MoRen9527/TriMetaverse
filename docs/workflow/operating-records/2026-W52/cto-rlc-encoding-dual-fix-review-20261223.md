# CTO 审形卷 · RLC 消息编码双点修（FSD 毕报 61c975452 / commit c18ab0a·READY_FOR_REVIEW）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/cto-rlc-encoding-dual-fix-review-20261223.md
- syncMode: 审形卷（CTO 审形·毕报→审形→BOD 实测拍链）；lastSyncedAt: 2026-12-23T12:05:12Z（+08=20:05·date 现查原值）
- 对象: TriRLC commit c18ab0a（分支 dem054-tui-ssh-entry·**共享检出现状分支未切防动工作区——合并去向候本卷裁**）· 令源=BOD §路由（CEO 令「修完再实测一次」）· CTO 派工令 2026-12-23T11:49:30Z

## 一 · 勘定定性（FSD 勘正·CTO 复核认同）

FSD 字节级实锚勘正令文定性——**CTO 复核认同**：
- 本机三载体对表：seat-r-cos.log（daemon 写）与 684fd49c.jsonl（CLI 会话档）同条「你好」盘上字节 = `e4bda0e5a5bd` **干净 UTF-8**；mojibake「浣犲ソ」仅见于 05c4b016.jsonl 内嵌的**工具输出**（读取/显示链产物）。
- 指纹实验：`TextDecoder('gbk').decode('你好' 的 UTF-8) === '浣犲ソ'` 精确复现 → **「浣犲ソ」唯一产地 = 读取链 GBK 解码**（PS5.1 `Get-Content` 无 `-Encoding` 同形族），**非 daemon 入库/落盘/子进程链**（session/letters/cron 全 node:sqlite 原生 UTF-8 · spawnSeat args 全 ASCII · env 中文走 CreateProcessW UTF-16 直传无损）。
- CTO 补注：与 D-119「父链锅」教训同谱——**读取/显示面（PS5.1 无 -Encoding 族）是 mojibake 的产地**；令文「入库段编码假设」定性据实勘正（历史定性冻结·技术真源可修+修正留痕照 memory 纪律）。
- 令② curl-deliver.ps1 string body 确为独立真错位（PS 默认编码非 UTF-8）但产物形 = U+FFFD/? 形非「浣犲ソ」形——两族产物形区分已入测试锚（用例 C）。

## 二 · 修形审形（commit c18ab0a·diff 级复核）

- **落盘面显式 encoding ×3**（key-cache / crash-handler / seat-sessions 名册写——app.ts:1193 原已显式；key-cache 密文 Buffer 面不改=正确）：diff 复核过（seat-sessions 名册写 `'utf-8'` 显式 + 注记锚 CTO 令）。
- **stdin write 字节形 ×2**（envelope + interrupt 帧 → `Buffer.from(…, 'utf-8')`）：复核过——「传递链禁依赖默认编码」约束落实。
- **子进程输出 toString 显式 utf-8 ×9**（timer/schtasks/systemd/launchd/pusher/app×2）：复核过——cmd OEM 码页残留风险已入码注记（TD-1·候窗补）。
- **新增 test/encoding-hygiene.test.ts 4 用例**（envelope 字节形 roundtrip / 落盘 roundtrip / GBK 指纹锚 / 产物区分）：复核过——验收锚「你好」字节级钉死 + 识别面指纹锚入库（今后任何载体见「浣犲ソ」形即可判读取链 GBK 解码）。
- **测试桩按真实接口适配（string|Buffer）**：符合「假 io 必须严格等于真实接口」纪律（11-29 实锚教训）。

## 三 · 读数复核

- tsc RC=0 · 新测 4/4 · 全量 806/799/7 fail；**stash 基线对照跑 = 同组 7 fail**（env 回退/postHeartbeat/init-sync/registry 路径/P0 通道/QA dedup ×2·其中 #210/211 = 真网 DeepSeek 401 键面）→ **零回归成立**（同基线对照法合格）。
- dist 重建新形符号全命中。
- TD-5：工作区非本件 package-lock.json M（未动未卷入）——处置照既有并行件纪律（合并窗注意）。

## 四 · 裁定（APPROVE·附三条件）

**修形① APPROVE**（c18ab0a·技术面）——附条件：
1. **合并去向**：分支 dem054-tui-ssh-entry 含先行 TUI 接线（87b73a3·CEO 拍照批 13:48）——本修可随该分支合并线走；若需先行独立合入 dev，候 CEO/流程窗定（本席不代裁合并时序·技术面无合并冲突预判）。
2. **新机同步**：走 BOD 代同步（11:50 裁·同步清单 11 件 hash 级已备）——同步后新机 `Get-FileHash` 对表 + encoding-hygiene 4/4 落位断言回读数。
3. **实测拍前置（建议采纳 FSD 建议）**：实测前先跑毕报 §5.2 只读字节级验证命令块（定谳错位在发送面/入库面/显示面·新机活体未探）——一发命中后再实测拍（CEO r-cos TUI）。

**修形②（curl-deliver.ps1）**：仓真源无此文件（新机施工面件）——BOD 两处替换指令（`UTF8.GetBytes` + `charset=utf-8`）执行 + 新机原版全文回传 FSD 落仓定稿（真源化收口）。

## 五 · 使用依据

- FSD 毕报卷 61c975452（fsd-rlc-encoding-dual-fix-20261223.md）· commit c18ab0a（TriRLC·分支 dem054-tui-ssh-entry）
- BOD §路由原件（CEO 令·实测配合在 BOD）· CTO 派工令 11:49:30Z · 同步通道裁定（BOD 代同步）
- 活体复核（2026-12-23T12:05Z）：TriRLC 仓 c18ab0a diff（seat-sessions/app.ts/test 三面）
