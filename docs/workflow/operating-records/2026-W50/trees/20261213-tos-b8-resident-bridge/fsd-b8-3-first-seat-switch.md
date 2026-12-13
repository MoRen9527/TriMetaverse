# B8-3 灰度首席 m-rdt 切常驻卷（属主交接形甲·首灰度席 1/13）

- **tree**: 20261213-tos-b8-resident-bridge（COS 径裁 m-rdt·无人值守低频·D-10 照守·事后呈报形）
- **date**: 2026-12-13（施工段 12:37-12:41·落卷时点 2026-12-13T12:41:15+0800）
- **operator**: FSD（小全·m-fsd）
- **v1.1 照守**: §〇 形甲（live 册取+盘档增长断言·不一致中止）+D-6 拉起钉死+D-9 反向配方+禁热翻（③）

## §一 · 交接步骤实录（同 id 恒持链）

| 步 | 操作 | 读数 |
|---|---|---|
| ①现役勘 | live 册：pid=21476·sid=`c505ffcb`·**idle 无在途**·cwd=TriMetaverse | 盘档 10893 行 34.3MB·mtime=当日 00:10（两源同 sid 同源一致 ✓·中止条件未触发） |
| ②停交互 | taskkill /PID 21476 /F（TerminateProcess 形） | live 册零残留（2s 级）·盘档基线 10893 锁定（停时零新写=完整交接点） |
| ②'常驻接管 | keeper（schtasks `b8-rdt-resident`·pythonw 无窗 D-29）spawn `claude -p --resume c505ffcb --input-format stream-json --output-format stream-json --verbose --agent rd-trainer -n m-rdt` | boot 12:38:58·**live 册新行 pid=27052 同 sid idle**·SessionStart:resume hook exit=0·session_title_changed→"m-rdt" |
| ③mode 登记 | 卷面登记 mode(m-rdt)=resident | roster 正式落位候实现段（管理器未建·手工形首验证——如实注·mode 变更只经 drain→交接流程 ✓ 禁热翻照守） |
| ④回滚演练 | 见 §二 | 全环 <1 分钟 |
| ⑤回切常驻 | Start-ScheduledTask 重跑 keeper | 8.6s·live 册 pid=7288 **同 sid** idle·title 钉回 ✓ |

**pid 链如实注**：keeper log pid=13260=claude.CMD 壳；live 册 pid（27052→7288）=node 真身——读数双源如实分列。

**D-6 钉死注**：--agent rd-trainer（TriRLC DEFAULT_SEATS 同款映射实锚）+--verbose+固定 cwd+清 ANTHROPIC 四变量（本机 User env 零设·置空防御照写）；--permission-mode 现役交互位值勘缺→不推断不传（候实现段对齐·如实注）；--model 继承 settings 全局（与交互位同源）。

## §二 · 回滚演练耗时读数（门禁四增补④·全环实跑）

| 演练段 | 形 | 耗时 | 回执 |
|---|---|---|---|
| a. fork 旁路 | 常驻持有中·`--fork-session` 安全分叉面（实证 1 C 形——零触常驻档） | **23s** | `ROLLBACK-PROBE-OK` |
| b. 全停 | Stop-ScheduledTask+kill 真身 | **3.6s** | live 册零残留 |
| b'. fork 接管 | `-p --resume <sid> --fork-session` 单发 | **12.3s** | `FORK-TAKEOVER-OK` |
| ⑤回切常驻 | keeper /run·resume 同 id | **8.6s** | live 册 pid=7288 同 sid idle |

**门禁判读**：per-seat 回滚全环 **~48s ≪ 5 分钟级**（硬门禁④+回滚姿态总形 ✓）·交接可逆实锚（交互→常驻→fork→常驻·sid `c505ffcb` 恒持·档零派生）。

## §三 · 零中断断言（值班链硬门禁）

- m-rdt 职能面：切窗四步回执全达（常驻接续 hook 过/fork 旁路 OK/接管 OK/回切 title 钉回）——**职能可达零断 ✓**。
- 其余 12 席+值席：零触（本施工仅 m-rdt 一席进程面+专用 keeper 任务）——13 席值班链零中断 ✓。
- 测试旁路写面：fork 演练两发=分叉新 id 档（零触 `c505ffcb` 主档——实证 1 C 形语义）。

## §四 · 遗留面（如实）

- 管理器未建（B8-3 实现段随批）：mode roster 落位/自动重拉（keeper 现形=一次性起+检活·崩溃重驱候管理器）/D-5 输入队列/接桥——本卷=属主交接模型**手工形首验证**（模型可行性+可逆性+耗时基线已实锚）。
- keeper 自愈面：schtasks once 23:59 兜+手工 /run——崩溃自动重拉候管理器（如实注·非临时进程形——进程=schtasks 宿主持有常活）。

—— 小全（FSD·m-fsd）·落卷时点=2026-12-13T12:41:15+0800（date 现查原值）
