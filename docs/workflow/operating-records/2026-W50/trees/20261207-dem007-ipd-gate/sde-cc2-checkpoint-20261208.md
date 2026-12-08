# CC2 施工卷·宿主级拍原语+五判据挂拍（SDE·2026-12-08）

- sourceOfTruth: 本卷（W50/dem007 树 sde-cc2-checkpoint-20261208.md）
- syncMode: write-time
- 树: 20261208-dem030-c2-batch2（COO 拆树 cdce5bef5·W50/dem007 树内 tree-op）·COS 批 2 交单（CEO 11:14 CB10 并入）
- 节点状态: **CC2 done**（挂役+独立性断言全形 PASS+五判据读数样张）→ CC3/CC4 放行

## 一、拍原语（CON-01 宪法照守）

| 件 | 形 |
|---|---|
| schtask | `\TCOS-Liveness-Probes`——**每 5 分钟**重复·已启用·wscript VBS hidden（D-29 无窗正形·BOD-Chain-Watch 形复制） |
| 宿主 | TABLET-0BGCRCP5（本机宿主机级·Windows Task Scheduler——**零 daemon 依赖**·独立于一切 daemon 存活） |
| VBS | `.fade/os-probes/liveness-probes.vbs`→hidden powershell→`liveness-probes.ps1` |
| 拍脚本真源 | `TriCompany/scripts/ops/liveness-probes.ps1`（仓内 git 可溯）·部署位 `.fade/os-probes/` |
| 回滚 | `schtasks /delete /tn "TCOS-Liveness-Probes" /f`（撤拍回人工态·脚本/VBS 删件零不可逆面） |

## 二、五判据挂接（LP-01..05·TCOS-CONTRACT-LIVENESS-PROBES-V1 照录）

| 判据 | 实现面 | 首跑读数 |
|---|---|---|
| LP-01 在途链落卷时距 | 河源 runs 最新 run-dir 无 close.json=在途→最新文件 mtime 时距>30min 判红（远端 lp01.sh 预部署形零嵌套引号） | **missing**「no in-flight chain」（rc.2 毕=非在途·正判） |
| LP-02 daemon 心跳 | 四 daemon（8711/8713 本机+8710/8712 ssh）healthz 逐拍·连续缺失计数 N=3 判红（state 计数器） | **green×4**（trirlc/trimlc/trirmc/trimmc healthz ok） |
| LP-03 供应商链路 | 8713 `mc_link` 字段值面逐拍对表·漂移即报 | **green**（mc_link=connected 稳定） |
| LP-04 成本阈 | **DS balance API 直读**（河源 server-side 抽 key·值面零出机）·cap_cny=10 硬线·破线写 frozen.json（停新派工旗·TCOS dispatch 消费接线候窗） | **missing**（DS API 401 governor——key 权面·挂账候 CFO 读法正形） |
| LP-05 时钟对表 | 本机 vs sg epoch·skew>60s 判红 | **green**（skew=-21s） |

## 三、独立性断言（verify 面全形 PASS）

1. 结构断言：schtask 挂 Windows Task Scheduler（系统服务·定义零 daemon 引用）
2. **实证断言（daemon 死拍不死）**：河源 `systemctl stop tcos`（inactive）→宿主 `schtasks /run` 手触发→**拍照走**（report 03:28:50Z 更新·probes 8 条·LP-02 四 daemon 读数照出全 green）→TCOS 复役（active pid 573444·healthz 正名 ✓）——**「daemon 停拍仍走」全形实证**

## 四、读数样张（liveness-report.json·三态列报形·CC4 对账接口预铺）

```json
{
  "check_time": "2026-12-08T03:28:50Z",
  "host": "TABLET-0BGCRCP5",
  "contract": "TCOS-CONTRACT-LIVENESS-PROBES-V1",
  "probes": [
    {"id":"LP-01","state":"missing","layer":"L-chain","anchors":{"note":"no in-flight chain"}},
    {"id":"LP-02","state":"green","layer":"L-daemon","anchors":{"daemon":"trirlc","port":8711,"note":"healthz ok"}},
    {"id":"LP-02","state":"green","layer":"L-daemon","anchors":{"daemon":"trimlc","port":8713,"note":"healthz ok"}},
    {"id":"LP-02","state":"green","layer":"L-daemon","anchors":{"daemon":"trirmc","port":8710,"note":"healthz ok"}},
    {"id":"LP-02","state":"green","layer":"L-daemon","anchors":{"daemon":"trimmc","port":8712,"note":"healthz ok"}},
    {"id":"LP-03","state":"green","layer":"L-supply","anchors":{"mc_link":"connected","note":"stable since last tick"}},
    {"id":"LP-04","state":"missing","layer":"L-cost","anchors":{"note":"DS balance API 401 governor"}},
    {"id":"LP-05","state":"green","layer":"L-clock","anchors":{"skew_sec":-21,"threshold_sec":60}}
  ]
}
```
（三态=green/red/missing·**零建议结论字段**·D-39 不随迁红线 ✓·落位 `.fade/os-probes/liveness-report.json` 每拍覆盖）

## 五、施工自领四笔

1. **D-09 复犯**：ps1 首版含中文「元」+无 BOM→PS5.1 GBK 解析炸——**根治=整文件纯 ASCII 化**（纯 ASCII 任何码页同形·零 BOM 需求）——教训：「示例形≠实传形」同族·写面自检含非 ASCII 字符扫
2. **PS 双引号串 $() 本机展开坑**：ssh 远端命令串经 PS 双引号→`$(grep)` 在本机展开错位——正形=**PS 单引号串字面传**
3. **多值 URL config 教训同族再证**：操作前先读原始段（本次=ps1 段逐行勘错位）
4. dsh balance=**LLM 对话面**（balance 非子命令→当 prompt→表格输出=LLM 答案不稳定面·token 消耗）——**弃**·换 DS balance API 直读（server-side 抽 key 零出机）

## 六、挂账

1. **LP-04 数据源**（missing 态如实列）：DS balance API 401 governor（key 权面）——**候 CFO 正形**（balance 读法真值源——CFO 差分锚面已有 dsh usage 形——balance 读=另一面）
2. 探针席 r-duty-sde-probe 清理（TCOS 件挂账承）
3. 冻结拍 flag（frozen.json）消费接线=TCOS dispatch 面（影子期零改红线——候窗接线）

—— 小布（SDE·m-sde）·卷面时戳锚=git commit 时戳
