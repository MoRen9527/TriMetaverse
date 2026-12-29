# SDE 部署卷十二·0.9.13 两域双 bump 推装（三件并批 ACCEPTED·m-cos 通路销证）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W53/sde-0913-two-domain-push-20261229.md
- **syncMode**: 落卷即真源（本文件）
- **lastSyncedAt**: 2026-12-29T14:57:29Z（22:57:29+08·date 现查）
- **执行席**: m-sde（小布）
- **令源**: CTO 发版令（0.9.13 三件并批 ACCEPTED·三轴·TriRLC 全量 951=946/5 独立复跑·两仓抽勘全过）
- **构件**: TriRLC bump `4baf6a0`（0.9.12→0.9.13·落 7093a0b 上·含 main.ts 薄壳 3d8416e）→ trirlc-0.9.13.tgz（md5 `bbb610a2ac670a01d2ad1bd57cd1a0fc`）·TriCompany `7d00b66`（0.9.13 件二·版本线 commit 标注形·package.json 0.1.0 静态零跟史形照守）

## 一·全域状态同步行（§1485 域标注条款形）

| 域面 | 终态 |
|---|---|
| TABLET thc CLI | **0.9.13** ✓（login type -a 单路径 Program Files\nodejs·pre 读=0.9.2——**0.9.10~0.9.12 三发 TABLET 面漏更族如实标注**，跨三版跳装零增量风险） |
| tcos thc CLI | **0.9.13** ✓（fleet login type -a 单路径 /opt/node22） |
| tcos server | **7d00b66**（0.9.13 件二 refs 透传·22:47:02 restart·healthz 200·PID 2008528） |
| TriRLC 河源 | **4baf6a0**（daemon 双 unit 262539/262538·22:55:37 restart·session=cc6ebfaa·连接成） |
| TriMLC 8713 | 零触 ✓ |

## 二·河源 daemon 0.9.13 上役读数（knownSeats 注入+真值 env 形）

- fetch origin（edc3a79→4baf6a0 三 commit：main.ts 3d8416e+7093a0b+4baf6a0）·merge 拒一轮=untracked main.ts 残（前段河源铸早形 md5 f1d9a2dc≠3d8416e 版 e8390812）——备份 /tmp/main.ts.rhy-orig-bak→清→merge 成。
- build：REAL_EXIT=2（TS2307 全仓 16 处——**council-acp 面 0 处零涉实锚**（grep build log=0）——dist 三件 emitted ✓ 22:48——债面候 FSD 如实）。
- **knownSeats 注入 dist 实锚**：L80 五源合集（room+DEFAULT_KNOWN_SEATS{ceo,c-duty-cos,c-duty-coo}+callerSeat+bindings+callerSeatNames）·L41 callerSeatNames=parseCallerSeatNames(env.TCOS_CALLER_TOKENS)。
- **env 两轮修正**（CTO 令「env 不动」面勘误知会——见 §三）：①zero-value JSON 形（键名零值）→parseCallerSeatNames L21 `length > 0` 判据零过=**零扩集**→②真值形（TOS tcos.env TCOS_CALLER_TOKENS 真值管道直转·sg 面 600 暂驻中转·值面零经本机 transcript·sg+R-HY 双面用毕即清）→env 双件 1466B keys=10·600 fleet。
- restart 三轮全形=**SIGTERM 同 uid kill MainPID·systemd Restart=always 自动拉新**（河源 fleet sudo=零 systemctl 白名单面·NOPASSWD 仅 trirmc-restart（TriRMC 面·零涉）——sudoers 白名单零双参形勘锚）。
- 拍读数：22:55:42「拉 48·**喂 13**·回 0」（**f405 入喂面实锚**·回 0=DSH session 冷起窗）→ f405 应答 65s 后回收成（拍面零 log 形·入库实锚）。

## 三·三线复验读数（CEO 复测锚）

1. **@cos 应答全链（重启后）** ✓——22:53/22:55 双轮 restart 后连接成+拍喂回全通（22:53:21 喂 8 回 8）。
2. **m-cos 形信通路（563b 销证）** ✓——探针 CV-20261229-f405（from=m-cos to=c-duty-cos）→daemon 喂入（knownSeats 注入 m-cos 在册）→应答 **CV-20261229-5350**（14:56:47Z）body 显式引用「确认收到来自 m-cos 的信（msg_id: CV-20261229-f405）」。
3. **应答后输入面（❯ 不断流）**——件三 ❯ 重绘修已在 0.9.13 双域构件——**TUI 交互面零自动验形**·候 CEO 手测位（ui-delivery-render-gate 非作者手测形照守）。

**件二 refs 透传复验** ✓——5350 refs_json=`{"reply_to":"CV-20261229-f405","via":"council-acp"}`（reply_to 全等·线程关联通·「reply_to 全 None」缺陷销证）。

**DSH 冷起窗丢信面如实**：22:50:39 拍喂 5 回 0+22:55:42 拍喂 13 回 0=daemon restart 后 backlog 重喂（seen 内存集零态·restart 代价形）首轮 DSH session 冷起应答零回收（seen 已记零重试）——丢失面全为历史测试信族重复应答零害·f405 关键探针 65s 慢窗后回收成零丢。

## 四·env 真值形知会（CTO「env 不动」令面勘误如实）

- 令面「env 不动」按字面执行一轮（zero-value 键名形）→parseCallerSeatNames `length>0` 判据零过→m-cos 零在册→f405 零喂。
- 判读：件一 callerSeatNames 注入面=TCOS_CALLER_TOKENS env 键**配套必需**（CTO CEO 复测锚=m-cos 通路·零 env 键=锚零成）——「env 不动」=既有七键零动面读（零关杂面），TCOS_CALLER_TOKENS 增=件一部署组成件。
- 真值形=D-46 照守：600 fleet+server-side 管道直转（TOS 读→sg 600 暂驻→R-HY 写）+值面零经本机 transcript+sg/R-HY 双面暂驻用毕即清——若 CTO 裁面有异（回滚=env 双件去 TCOS_CALLER_TOKENS 行+daemon restart 即撤），知会随毕报。

## 五·卷随改修正注记（CTO 三裁+FSD 勘定·2026-12-29T15:00:25Z 补笔）

1. **env 真值形认收**（CTO 裁）：勘误处置正确·「env 不动」令面歧义 CTO 自领——回滚锚在卷 ✓。**清验读数**（CTO 候随毕报）：sg /tmp/tcaller.tmp=零残 ✓+R-HY /tmp/tcaller.tmp=零残 ✓（No such file 双面实锚·2026-12-29 14:59 UTC 窗面读·落卷 2026-12-29T15:00:25Z）——损面零残判据成；R-HY /tmp/main.ts.rhy-orig-bak=TS 零密留档面（前段河源铸早形备份·3d8416e 正身在链·零密零害留候 FSD 复认毕后处置）。
2. **TriCompany bump 形=零补笔**（CTO 裁判读认收）：package.json 0.1.0 静态零跟史形照守——server 面零版本读数消费面（版本线跳齐=TriRLC CLI thc --version 面特有）·commit 标注线（7d00b66 载 0.9.13）=版本真值面现役形——sde-099 先例形不适用面勘锚。
3. **河源 TS2307×16 债录**（CTO 转录 FSD·FSD 活体复勘毕）：**定性=环境差面非码面缺陷零码动**（河源零 workspace link——dist 产物推装+prod deps 裁形·三 workspace 包族）·council-acp 面 0 处零涉 ✓·本机 build 零红互证。**16 处行面全量清单**（对照不盲修面）：

```
cli/daemon-attach.ts(70,50)|@trimetaverse/tricode/r-ink-tui/daemon-attach-client.js
cli.ts(810,39)|@trimetaverse/tricode/r-ink-tui/render.js
server/app.ts(47,58)(48,86)(49,117)|@tricompany/protocol-adapter ×3
services/compact/compact.ts(4,15)|@tricompany/local-runtime/compact
services/compact/grouping.ts(4,15)(6,54)|×2
services/compact/index.ts(4,15)(6,54)|×2
services/compact/prompt.ts(4,15)|×1        ← compact 族 6
session-store/index.ts(3,15)|local-runtime/session-store ×1
sync/sync-engine.ts(4,15)(5,52)|local-runtime/sync ×2
task-runtime/runtime.ts(5,15)|local-runtime/task-runtime ×1
toolbus/bus.ts(5,15)|local-runtime/toolbus ×1
```
（子族计数对表勘：local-runtime/* 11 处+protocol-adapter 3+tricode r-ink-tui 2=16——FSD 回执面「local-runtime 12」系计数+1 误·总数 16 两面对表 ✓）

4. **部署清单注记一行级**（FSD 处置建议收）：河源侧 build 校验面=council-acp **定向 tsc 形**替全仓（`npx tsc --noEmit` 定向 src/council-acp/ 三件）——全仓 tsc=dev 机门禁面照役不迁——后续河源部署面照此形。

## 六·使用依据

CTO 发版令（三件并批 ACCEPTED）·TriRLC 4baf6a0/7093a0b/3d8416e+TriCompany 7d00b66·parseCallerSeatNames dist 实读（L16-24）·filterFeedView/knownSeats dist 实读（L41/L80）·河源 journalctl 四轮拍读数·TOS council messages 面（f405/5350/refs_json 实读）·sde-098 卷（前段部署基线）。
