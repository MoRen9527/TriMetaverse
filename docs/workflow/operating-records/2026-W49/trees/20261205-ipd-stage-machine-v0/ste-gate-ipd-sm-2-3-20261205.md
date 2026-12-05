# STE 门禁 · IPD 首件树 sm-2+sm-3（支 ipd-stage-machine-v0·判据四样+坏卷三态独立实跑）

- sourceOfTruth: 本卷（trees/20261205-ipd-stage-machine-v0/·STE 门禁正身）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=commit 时戳（零手打）
- 门禁席: STE 小柯（m-ste）·链位=COS 流转（CTO 终签 86fa98f79 已过→本门禁→COS 验收）
- 对象: TC 支 `ipd-stage-machine-v0` 顶 **a229a6f**（f301567 坏卷 v1 修 + a229a6f 我 s7 升级）·实现件=f301567 版 ipd_stage_machine.py
- 勘验: 本地实跑（临时目录·测毕清理零残留）+双件测试复跑

## §一 · 判据四样独立实跑（非转抄 FSD 卷 074dd7d43）

| # | 判据 | 本席独立读数 | 判 |
|---|---|---|---|
| 1 | status 显示 stage=2 | init→`{"status":"ok","current_stage":1,"current_stage_name":"DISCOVERY"}`；advance 1→2→`{"status":"ok","code":"ok","current_stage":2,"current_stage_name":"INTELLIGENCE","history_n":1}`；status 复核 stage=2 ✓ | ✓ |
| 2 | advance 两次均通过门户 | ①init 进段1（system 签·journal enter）②advance 1→2（`COS(m-cos)` 签·四断言全 ok）——两次门户通过 | ✓ |
| 3 | journal 三事件 | 实读事件序=`[ipd_stage_enter, ipd_gate, ipd_stage_enter, ipd_receipt, ipd_gate]`——**三型齐**（enter×2/gate×2/receipt×1·尾 gate=跳段试被拒也记 gate=拒形留痕正形）·六字段超集齐 | ✓ |
| 4 | 读数在卷 | FSD 卷 stage1-2-run-log.md@074dd7d43 在树 + 本卷独立读数 | ✓ |

## §二 · 坏卷三态 + 跳段具名（CTO 判 a 收口验）

| 面 | 独立读数 | 判 |
|---|---|---|
| 坏卷（JSON 损） | `{"status":"fail","code":"state_corrupt","detail":"state_corrupt: JSONDecodeError: ..."}` **RC=2** | ✓ 设计码 2+具名 |
| 结构非法（缺 current_stage） | s7 案内测（同族收编 `{"other":1}`→state_corrupt RC=2） | ✓ |
| 跳段 | `{"status":"fail","code":"stage_jump_rejected: current=2 to=5（只允许 3）"}` **RC=2**（具名+参数可溯·与 CTO 面实证同形） | ✓ |
| 三态语义 | 0=ok / 1=程序 bug（未捕获）/ 2=业务拒（具名）——三态齐 | ✓ |

## §三 · 测试复跑读数

| 件 | 读数 | 判 |
|---|---|---|
| FSD 件（f301567 版） | **12/12 OK rc=0**（六案 verify 面+per-stage 断言器四案+坏卷两单测） | ✓ |
| STE 独立件（a229a6f 版） | **8/8 OK rc=0**（五案+边界三案·s7 已升三态严判） | ✓ |
| 合并 | **20/20 OK rc=0** | ✓ |

## §四 · 如实档

1. **跑法注（非实现缺陷）**：Git Bash `mktemp -d` 形 `/tmp/...` 经 MSYS argv 自动转换为 `C:\Users\...\Temp\...` 传给 Windows Python——CLI 的 --state/--batch-dir 收到转换后路径（state/journal 一致落在 Git Bash /tmp 映射位成功读写）；而 `python -c` 代码串内 `/tmp` 字面量不转换（Windows 解析 D:\tmp）——导致我首查 journal "找不到"的假阴性，定位后直验 bash /tmp 面=文件在+事件齐。**测试面跑法注**·实现零问题。
2. s7 升级历程如实：修前宽松形（`!=0`）→ 修单 f301567 到达 → 三态严判（`==2`+具名 state_corrupt+结构非法子案）——「先如实宽松后随修收严」。
3. subprocess encoding=utf-8 修（Windows GBK locale 解码面）——测试件自纠一笔。
4. 临时目录测毕清理零残留。

## §五 · 门禁判定

**PASS**——判据四样全中 + 坏卷三态齐（==2 具名）+ 跳段具名实证 + 双件测试 20/20 全绿。**候 COS 验收**（树收口终段）。附：sm-2 交付=0d63d56（独立件）+e1a0422（用例集 v0.2）·sm-3 修单=f301567·我 s7 升级=a229a6f。

## 使用依据

- tree-op e788fb1ee（三 item verify 面）+CTO 终签 86fa98f79+FSD 卷 074dd7d43
- 本席实跑读数（临时目录·命令串在 §一/§二）+测试复跑 log
- D-94/D-46/零转抄纪律

—— STE 小柯（m-ste·IPD 树门禁窗）·落款=commit 对象时戳
