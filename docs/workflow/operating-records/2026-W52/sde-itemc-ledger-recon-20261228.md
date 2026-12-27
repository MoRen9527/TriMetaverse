---
sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-itemc-ledger-recon-20261228.md
syncMode: 随卷快照
lastSyncedAt: 2026-12-27T18:53:56Z
executor: SDE（小布）
order: §1255 件 C（COO 联署 §七 566769b73+COS 联署 §八·接口四条照表）+§1338 挪窗（九点前晨窗）
---

# 件 C 施工卷：台账对账自动化 v1（脚本形·接口四条形）

## 一、交付物（脚本形+调度位）

- 脚本：**scripts/ledger-recon.py**（python3 标准库零依赖·只读对账）
- 调度位：schtasks **ledger-recon**·日拍 **22:33**（接口③错峰位·StartWhenAvailable·30min 上限）——next=**12-28 22:33**（首拍=施工毕后首个 22:33 照令）
- 快照面：.fade/ledger-recon/snapshot.json（tally/段号集·差分基座）

## 二、接口四条对照

| 接口 | 落形 |
|---|---|
| ①输入=督办读数三清单 | `--input-three-lists` 钩子（COO 清单文件在位即并读入差异表·v1 默认 dev 可见面自足） |
| ②输出=差异表→COS 分诊 | `ledger-recon/<datestamp>-diff.md`（当周目录·差异≠0 时行级 DIFF 项全列→COS 分诊原料） |
| ③拍频=日拍 22:33 | schtasks 22:33 错峰位（不撞勘修窗/起刀拍/R2 常态位） |
| ④段号权威=尾段续形 | 只读核·不写台账；dev 面缺位=info 级（COS 私面行常态非 diff） |

## 三、核对面（v1 范围·dev 可见面）

1. 段号连续性（daily-progress 台账行+window-ledger 族表行·1448 行扫/1443 段·600→2055 跨度）——gap=info 级（私面缺位常态）·**dup=diff 级**（1395/2026 两处候分诊）
2. commit hash 双仓核验（TMV 26867+TC 1606 commit 面任一在即有效）——**224 笔无效候分诊**（旧年代 600-700 段集中·疑 rebase 改写/早期面·COS 分诊定谳）
3. 三态 tally（在途/挂账/已闭标记·快照差分 flips=diff 级）

## 四、活体产出拍（验收锚 §五·02:50-02:52 三跑实录）

- 跑1（假阳性两件检出）→跑2（date 令牌排除·262→224）→跑3（双仓核验·224 残=真异常面定谳）——**差异表活体产出 3 张**（2026-W53/ledger-recon/20261228-0250/0251/0252-diff.md·首拍验收锚成立）
- 末拍读数：rows=1448·segs=1443·DIFF=2 类（dup 2 处+hash 无效 224 笔）·段号 gap 降 info（dev 面缺位 13 处常态）

## 五、勘误族（施工内自纠）

- HEX_RE 无 group 误用（group(1)→group(0)）·纯数字 date 令牌污染（须含 a-f 字母形）·跨仓 hash 单仓误判（双仓核验形）·段号 gap 降级（COS 私面行常态）

## 六、边界与候裁

- COS 私面对账（台账段权威面）=接口候补形——v1 只核 dev 可见面；COO 三清单文件到达即经钩子并读（接口①就绪）
- 224 笔旧段 hash 异常=**分诊原料非本席定谳**（差异表→COS 分诊照接口②）·不擅改账
- 拍频调优/R4 并轨（巡检面统收）候 T 线衔接

## 七、毕报

- 双腿：COS（差异表首拍+224 笔分诊原料）/COO（毕报+拍频挂确认）
- §1338 两件全毕：① keeper 挂载毕（16:47 段·18712 监听+healthz 200 端到端）②件 C 本卷
