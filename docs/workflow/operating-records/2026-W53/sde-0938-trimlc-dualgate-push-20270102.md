# SDE 推装记录 0938：TriMLC 防御闸双件（cc9fa7e·闸 A env 消毒+闸 B interactive fork 截胡）rebuild+纪律重启

> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W53/sde-0938-trimlc-dualgate-push-20270102.md
> syncMode: 部署收口记录（静态归档·不回写）
> lastSyncedAt: 2027-01-02T19:24:47+08:00

- 执行席：SDE（m-sde）
- 令链：BOD 推装令（19:20·CTO 门审放行）→ 执行毕 → FSD 交接（19:22·同步件·含增补两探针——照办补验）
- 窗时刻：19:20 受令 → 19:23 收针
- 零重做确认：§1755 ps1 单引号修形在位复核（poison-env gate ×1·上一窗产物零动）

## 码面

- HEAD=cc9fa7e（19:10:37·fix(dispatch): 防御闸双件·base 59ca47d·3 文件 +706/−6）·src 脏差=0
- rebuild：`tsc -p tsconfig.json` **rc=0**（dist 全新 19:21:08·index/session-bridge/app 三件齐）
- 发射词面：sanitizeSpawnEnv ×3（session-bridge.js·闸 A）+`interactive_seat_fork_denied` ×1（app.js·闸 B）

## 重启链（§1755 熟形·禁裸杀照守）

- 血统自查（19:18 前窗已锚·WindowsTerminal 谱系）→双 watchdog Disable SUCCESS→/shutdown X-Internal-Token→**200**→PORT-FREE→schtasks /run→**NEWPID=17088**（19:21:39·node.exe CIM）+8713 LISTEN 对表+healthz ok→双 watchdog Enable SUCCESS→19:22:01 拍 **Last Result 0**（pid 不变旁证）

## 四探针族（CTO 定+全绿）

1. **①进程内 TEMP/TMP 展开锚（复核）**：修形 ps1 门 19:21:39 冷启通过（fail-closed 未熔断=展开值零 `$env:` 字面·存活即证）+闸 A sanitizeSpawnEnv 在役 dist 词面（守护双写：ps1 门=启动面·sanitize=spawn 面）
2. **②闸 B 实锚**：`POST /internal/v1/agents/m-cos/message`（X-Internal-Token·缺省无 allowFork）→**HTTP 409 `interactive_seat_fork_denied`**（state=interactive·allowForkRequired=true·hint=D-125 双写防+显式 allowFork 逃生门+交互唤醒正道）；**`claude agents --json` 15 席·m-cos-fork-* 实例=0**（拒在 fork 前）
3. **③闸 A 词面**：sanitizeSpawnEnv 在役 dist ×3 ✓
4. **④三断言**：uptime 7→154→176s 连续爬升（同一进程）·pid 17088 CIM 19:21:39 跨 19:22 拍不变·watchdog Last Run 19:22:01 Result 0

## D-125 红线复核

- seats-mresidents.json 真身=`%LOCALAPPDATA%\trimlc\seats-mresidents.json`（878B 在档·只读复核）——**contains-m-cos-resident: False**（零 resident 写入·红线零触·与闸 409 体「state=interactive·无 keeper resident」自洽）
- **绝对不碰守则全程零违**（读面复核·零写）

## 使用依据

- BOD 推装令（19:20）+FSD 交接（19:22·同步件）·TriMLC cc9fa7e diff 实读+发射词面逐项·§1755 纪律链先例（sde-0937）·D-03/D-13/D-46/D-94/D-47·D-125 双写防线
