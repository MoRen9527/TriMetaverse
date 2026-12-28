# FSD 毕报卷·tos→tcos 文本面全扫急改令（CEO 20:32 训话·CTO 令·今日内件）

- **门裁终态**：CTO 速门 **ACCEPTED✓**（2026-12-28 21:00·轻验活体 grep 三处=B 机器解析层照守面非 A 域词残留·三分类判读认采·全量 904/899/5 零新增认）——急改令今日内达成✓·CEO 回执面随 COS 集转
- **时刻锚**：开工段 2026-12-28 午后窗（承 fsd-thc-opt-closeout 同日）·毕读数现查=2026-12-28T12:58Z（20:58 北京）
- **令源**：CEO 训话 2026-12-28 20:32:55「别特么用 tos 了」→ CTO 急改令：thc 全部 tos 词元文本面立改 tcos（①help 输出 ②域模式清单注释/示例 ③域配置示例 ④文档面全扫 TriRLC README/注释+TMV 现役文档面）·边界=过渡别名可留（机器解析层 parser 容错照守·10:38 昨勘正承载不动）·毕读数=tos 文本面残留计数（0 残留=毕）+改面清单
- **交付锚**：TriRLC dev `c4b307d`（已推 sg-server·ls-remote 顶验 c4b307debf6 对表 ✓）+ TMV dev `48ec98546`（已在 origin/dev 链上·随 COS 并行件 b04b84ebd 同波推送·ls-remote 验 contained ✓）

## 改面清单

### TriRLC（c4b307d·6 文件 +42/−27）

| 文件 | 改面 |
|---|---|
| src/cli/thc-args.ts | THC_DOMAINS 加 `tcos` 正形位（tos 降过渡别名·解析层照守）；THC_USAGE 域清单/示例全 tcos；orchestrationDefault 双域判；`--tcos-host` 正形+`--tos-host` 别名照通；注释面正形化 |
| src/cli/thc-meeting.ts | 头注示例 thc tcos；MEETING_USAGE 全 tcos 正形（别名注记行保留=如实注）；`TOS council API 面`→`TCOS council API 面`（注释）；输出文本 `TOS unreachable`→`TCOS unreachable` |
| src/cli/thc-domain.ts | domains Record+DEFAULT_DOMAIN_CONFIG 加 tcos 键（与 tos 同义同配）；`v3 §2.2：tos=开`→`tcos=开`；`（TOS 现役）`→`（tcos 现役）` |
| src/cli/cli-install.ts | 域调用示例 `thc TOS 可见此机`→`thc tcos 可见此机`×4（头注验收门+I4 OK log+总验收 log+运行时选域注） |
| test/thc-args.test.ts | describe/第一案 tcos 正形+别名照通案；五域循环 orchestration 双域判；**L132 残根修**=usage 断言收窄正形五域（`tos` 别名零文本出正照守·continue 跳过） |
| test/thc-meeting.test.ts | MT-H3 标题+断言 `TCOS unreachable` 随改；L3 注释 TCOS council API 面 |

### TMV（48ec98546·3 文件）

| 文件 | 改面 |
|---|---|
| docs/registry/code-state.md | `TOS 域专仓真源位`→`TCOS 域专仓真源位`（registry 真源面·CEO 10:30 令①真源立即改） |
| docs/execution/fade-008-governance-loop.md | §12.1 段10 `TOS 状态账`→`TCOS 状态账`（现役设计文档现行口径） |
| scripts/ssh-domain-mesh/domain-machines.tsv | 补 tos 别名行注记行（正形=tcos 行·别名行解析层照守·退役时点候 COO 节拍） |

## 毕读数：残留计数（grep -w 全扫）

- **A 域面词文本残留=0 真残留**（TriRLC grep 3 命中=别名如实注记三处「旧形 thc tos --meeting=过渡期别名照通」·令文豁免承载面非正形使用）
- **B 机器解析层/别名照守面（令文豁免）**：`'tos'` 枚举/类型并集/解析分支、`--tos-host` 参数别名、`THC_TOS_TOKEN` env 键、`x-tos-caller`/`x-tos-caller-token` 协议头（服务端契约）、hosts/ssh config `Host tos` 机别名（安装器写入面）、tsv tos 别名行、别名照守测试族（thc-domain.test domains.tos 键案等）
- **C 机器正名 TOS 面（照守·12-11 CEO 正名 TOS=39.108.232.105=TriCompany OS 机·10:38 勘正明示「域面≠机器名」）**：`TOS 主机/IP`、`TOS 8708`、`TOS M4.5`、`TOS bridge/watcher/BOD 中继`、`fleet@TOS`、`TOS 权威位`、`TOS 侧实证`、`TOS 部署实锚` 等 ~28 处注释/log 文本
- **TMV 现役面余量**：company-governance-state.md L440=改名政策制度原文如实载（照守）；five-domain-patrol `TOS ssh 通道`=机器正名（照守）；how-tos URL/vendor ToS/dist-bak/package-lock 路径引用=假阳性/历史面

## 自测读数

- thc-args 单件 16/16 绿（残根修后）；全量 904 面（顶层 761+子目录 143）=**899 pass/5 fail·零新增红**
- 恰合验证：改前基线 897 pass+本次修复 2 案（260/263）=899 ✓
- 余 5 fail=既有族独立验毕（逐案 grep 零 tos 词元+与改面文件零交集）：LOCALAPPDATA env 回退×2、postHeartbeat 失败分类（obs 卡①）、init-sync 五维、P0 createTriRLCApp 真 HTTP 门

## 技术债/候窗注记

1. **cli-install 直跑形仅认 `--tos-host`**（L242 indexOf 单值）：经域模式（thc tcos install --tcos-host）cli-thc 转发壳重发 --tos-host 链路照通；直跑 `thc install --tcos-host` 不认——正形别名补齐一行级小件候窗（解析层改动·本令文本面射程外如实标记）
2. `THC_TOS_TOKEN`/`x-tos-caller` 协议面改名=服务端+消费端联动改（机器契约面·非本令射程·如若改名须 CTO 出形）
3. tos 别名退役时点（THC_DOMAINS/tsv/别名注记行清理）候 COO 节拍+定形卷

## 使用依据

CEO 训话 20:32:55·CTO 急改令（文本面全扫四向+边界豁免）·CEO 10:38 域面词勘正（域面≠机器名）·CEO 10:30 令①（真源立即改/存量渐改·company-governance-state L440）·12-11 TOS 机器正名·D-94 五步形·DEM-024（本件=急改小件·五要素=双 commit 锚+diffstat+全量读数如上）
