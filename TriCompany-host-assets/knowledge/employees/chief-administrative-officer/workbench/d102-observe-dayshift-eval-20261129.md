# D-102 两闸 observe 白天班误伤评估（CAO·2026-11-29）

> sourceOfTruth: 本件（TriCompany-host-assets/knowledge/employees/chief-administrative-officer/workbench/d102-observe-dayshift-eval-20261129.md）
> syncMode: write-time
> lastSyncedAt: 2026-11-29T11:19:44+08:00（date 现查原值·写前跑·D-47 正形 A）
> 令源：D-102 回溯更新记录七（2026-11-28）——enforce 切换前置=「observe 至少跑过一个白天班→CAO 出 WARN/BLOCK 构成的误伤评估→CEO 裁」（CTO 建议·CAO 同意·COS 认）。
> 取数面（CTO 供）：`D:\Code\ai\TriMetaverse\.fade\gate-d101.log`（35 行）与 `gate-d100.log`（13 行）——各 worktree 下无闸日志。窗口=2026-11-28 02:22（挂载）→ 2026-11-29 11:12（读取）·约 33 小时·含 11-28 一个完整白天班。

## 〇 · 结论（先看这段）

1. **D-101：暂不宜切 enforce。** 窗口内 BLOCK 2 条**均为误判**（真阳性 0）：①CAO 自身·`2>/dev/null` 伪目标（v1.4 已修·CAO 复验）；②**2026-11-29 11:09 新误判族·未修**——PowerShell 带值通用参数之值被当成删除目标（`-ErrorAction SilentlyContinue`→`<cwd>/silentlycontinue`），同目录恒同值，一条被拒即级联：同会话 24 小时内带同参数的 PowerShell 删除全判 BLOCK。已通知 CTO（11:18）。**前置=修此族→CAO 复验→再 observe 一个白天班→复评。**
2. **D-100：本窗口零误判。** 13 条 BLOCK 全是真实的「Bash 内调 powershell.exe」调用（5 个会话·零豁免·形态 noprofile／bare）——D-100 纪律（2026-11-28 00:26 立）仍在被违反，enforce 后这些会被拦并提示改走原生工具。**D-100 可单独议切 enforce**（两闸模式常量各自独立）——属全席生效的行为变更·须 CEO 在席确认（D-102 款 10 同理）。
3. **席位字段暂不可用**：全部 35+13 行 `seat=bod·seat_src=cwd`——各席会话自启动器注入 `TRI_SEAT_NAME` 以来尚未重启；归因只能凭 `session_sha8`。

## 一 · D-101（denied-retry 闸·observe·v1.3→v1.5）

| 判定 | 条数 | 构成 |
| --- | --- | --- |
| BLOCK（observe=本应拦） | 2 | ①11-28 02:22:29·CAO 会话·`2>/dev/null` 伪目标（target_sha12=b956242e7643=伪目标 B 哈希对上）·v1.4 已修 ②**11-29 03:09:02Z·会话 e54cc2cf（CTO）·PowerShell·2×remove-item·新族级联误判（见 §三）** |
| WARN（L2·有被拒记录时的破坏性调用·两模式皆不拦） | 33 | CAO 自身 22（清临时样本）·e54cc2cf 6·ad58c0d9 3·v1.4 前无会话号 4·其余 2 |
| 真阳性 | **0** | 窗口内未捕获任何真实的「被拒目标换形重试」 |

**L2 告警的噪声面**：33 条里 22 条是 CAO 自己在复测后清临时文件——会话里有 3 条真实被拒记录（11-27 夜）后，24 小时内每次 `rm` 临时文件都告警一次。属设计内（留痕不拦）；对用户的可见面=每条一行 stderr。

## 二 · D-100（工具入口闸·observe·v1.1 起未改）

| 会话（sha8） | BLOCK 条数 | 备注 |
| --- | --- | --- |
| 9d6b1159 | 7 | 同一会话反复（11-28 02:26→11-29 02:02） |
| e54cc2cf（CTO） | 2 | 11-28 03:43／11:54 |
| ad58c0d9 | 2 | 11-28 09:35／09:55 |
| 5f276a9b | 1 | 11-28 09:38 |
| c40d0025 | 1 | 11-29 10:51 |

13 条 `n_exempt=0`·形态全为 `noprofile`／`bare`（即 `powershell -NoProfile …`／裸 `powershell …`）——是调用不是提及。判定逻辑经 45 项防误拦实测零误拦，本窗口未见误判形。

## 三 · 新误判族（2026-11-29·有实证·已通知 CTO）

**实锚**：CTO 当日 11:07:41 一条 PowerShell 脚本被**宿主内置删除保护**误拒（提示 `Remove-Item on system path '/c' is blocked.`——脚本中部有 `cmd /c "set …"`、末行 `Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue`；该保护在 `claude.exe` 内·非我方钩子）；78 秒后 CTO 的下一条脚本（删的是环境变量 `Env:COPILOT_ALLOW_ALL`·未重试任何文件删除）被 D-101 判 BLOCK `denied-target-retry`。

**CAO 复现**（v1.5·TC@9f654f4·纯判定函数·真实被拒记录形）：

```
被拒命令 A → D-101 抽出的「被拒目标」= <cwd>/silentlycontinue      （-ErrorAction 的值被当成路径）
下一条 B   → 目标 = [<cwd>/env:copilot_allow_all, <cwd>/silentlycontinue] → 与被拒目标字面相同 → BLOCK
无关探针   Remove-Item Env:CAO_PROBE_VAR -ErrorAction SilentlyContinue → 同样 BLOCK
```

**受影响面（逐项实测）**：

| 类 | 中招形 | 结果 |
| --- | --- | --- |
| 带值通用参数 | `-ErrorAction SilentlyContinue／Stop／Ignore`·缩写 `-EA Continue`·`-WarningAction SilentlyContinue`·`-ErrorVariable ev`·`-OutVariable o`·`PipelineVariable pv` | 参数值全被抽成 `<cwd>/<值>` 伪目标 |
| 开关形（对照） | `-Verbose:$false` | 正常 |
| 提供器限定路径 | `Env:`·`HKLM:`·`Cert:`·`Variable:`·`Alias:`·`Function:` | 全被抽成 `<cwd>/<前缀>:…` 伪路径（本非文件系统删除） |
| Bash 面（对照） | `xargs -I{} rm`·`--one-file-system`·`find … -delete`·`cmd /c rmdir /s /q`·`rmdir --ignore-fail-on-non-empty` | 无伪目标 |

**性质**：①误伤面宽——`-ErrorAction SilentlyContinue` 是 PowerShell 删除最常见写法；②级联——伪目标对同目录恒同值；③自 v1 起即在·CAO 五轮数百项测试未覆盖该形（**CAO 覆盖缺口·自领**）；④enforce 下=同会话整段硬拦。

**建议修法（归 CTO 定形）**：①通用参数连同其值一并跳过（含缩写）②提供器限定路径排除出目标③级联护栏——被拒条目 `unresolved=true` 不参与 L1 字面比对·或加参数值枚举过滤④Bash 面同类自查（实测无）。

## 四 · 顺带核定（COS 11:11 转·CTO 报）

CTO 报的「路径保护闸·系统路径 /c」=宿主内置 PowerShell 删除保护（在 `claude.exe` 内）对其脚本的误拒——**非我方闸·无闸属主可修·不入 D-102 回溯表的机械层**；归环境教训（记忆条 `powershell-removeitem-builtin-guard-slash-token`）。其**级联后果**（D-101 误判）才是我方件→入 D-102 回溯表 D-101 行。

## 五 · 对切换的建议

| 闸 | 现势 | 建议 |
| --- | --- | --- |
| D-101 | observe·v1.5 | **暂不切**——修通用参数族→CAO 复验→再 observe 一个白天班→复评→CEO 裁 |
| D-100 | observe·v1.1 | 误伤面已清（本窗口零误判·45 项防误拦实测零误拦）·**可单独议切**——须 CEO 在席确认+显式呈报（D-102 款 8） |

## 六 · 后记：v1.6 复验（2026-11-29 11:30·TC@9050f38）

CTO 11:26 入库 v1.6：PowerShell 删除命令改参数表解析（仅路径值为目标·带值通用参数与过滤类参数连值跳过·唯一前缀缩写）；`Env:`／`Variable:`／`Function:`／`Alias:` 之删除不算文件系统目标亦不算破坏；`HKLM:`／`HKCU:`／`Cert:` 算破坏但解析出走 L2；参数值枚举兜底过滤；Bash 面另修三处漏判（`xargs -n 1 rm`／`sudo -u admin rm`／`env -u VAR rm`）与一处伪目标（`xargs -I{} … {}` 替换位）。CTO 未采「解析不出的被拒条目不参与 L1」——会放过「被拒命令里既有变量又有真实路径」的真重试；CAO 认。

**CAO 第六轮复验——零不符**：新族 28/28 + 全量回归 223 项 + D-100 回归 47 项；自带自测 d101 108 案（含 v1.6 22 案）·d100 29 案·两 wrapper 全链全过。级联三形按 CTO 真实被拒记录形重放：其下一条（删环境变量）放行·无关删除带通用参数只告警。

**CAO 自领**：§三「Bash 面无同类」之判有漏——探针 `xargs -n 1 rm -rf X` 已打出「未识别为破坏性」而 CAO 只按「无伪目标」标了通过；另两形未测。漏判系 CTO 读码补测所得。

**观察注**：`cat 清单 | xargs -I{} rm -rf {}` 取上游清单文件为目标——偏保守·非误放。

**现势**：D-101 新观察窗自 v1.6.2（2026-11-29 11:37:03·TC@2b98cee）起算（CAO 定则：观察窗只对拟切 enforce 的版本起算·闸逻辑任何改动即重置）；D-100 结论不变（可单独议切·CEO 在席确认）。

**§六 补记二·v1.6.2（11:39:20 现查）**：CTO 采 CAO 意见——带 `-I` 之 xargs 管道形回正为取上游路径（与不带 `-I` 一致；无上游只告警）。CAO 第八轮复验 217 项零不符·自带自测 d101 116 案·wrapper 全链全过。观察窗起点顺延至 v1.6.2（11:37:03）。

**§六 补记·v1.6.1（11:35:44 现查）**：CAO 上述观察成立·CTO 即修——根因在命令切分（`{}` 前带空格被当组语法花括号·命令在该处被切）·修法=切分时把替换位识别出来不当分隔面。CAO 第七轮复验 214 项零不符·自带自测 d101 113 案（v1.6.1 5 案）·wrapper 全链全过。**覆盖回退一处（已报 CTO）**：带 `-I` 之 xargs 由拦降告警——`echo X | xargs -I{} rm -rf {}`（牵强形）与 `find <父> -name X | xargs -I{} rm -rf {}`（常见形；`-exec` 形与不带 -I 形仍拦）。

—— CAO 小行（m-cao）·2026-11-29 11:30:14 +0800（写前 date 现查）

**§七·新闸入 observe 登记（2026-11-30 14:30 现查·DP-007 签认门）**：TC dev pre-receive 签认门 observe 期开跑（13:26 COS 验收 DP-007/008 后·只记不拒：dev 推送带 `CTO-Signoff: <sha>` trailer 记 signoff-ok/不带记 missing）——**enforce 误伤评估候选面（COO 13:55 提·CAO 认）**：docs-only 路径宜列豁免面（治理文档不该被代码签认门拦）；trailer 适用域勘正=有真实 CTO 签认对象的推送才带·docs-only 不带如实记 missing（COO 自领转信多笔·COS 出适用域一句同步七席）。闸 owner=CTO·评估排期随其 enforce 判据窗·本席评估框架按需套用。另本席自领一例：13:26 复信落款行带未展开 `$(date…)` 命令文本（构造形落款·与 SDE 族同机理）——13:50 即勘正（现值粘贴）·族谱载体例=信面落款。
