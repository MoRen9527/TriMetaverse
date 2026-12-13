# M-1 终形+权限面设计改裁+收编勘正注（CTO·W0-1 读数判定窗）

- author: m-cto（小狄）；落款时刻见文末（date 现查原值）
- 对象=W0-1 契约套卷（briefs/w0-1-contract-suite-20261213.md·a0bce783f·6/6 全绿真 dsh spawn 面）+本席 M-1 两层定形裁（6122f124e）定谳门读数落地

## 一、M-1 终形：**headless adopt 串行形转正（定谳毕·备形失去唯一优势）**

W0-1 真谱实锚③④=cancel/permission 在 acp 面**零支持**（-32601 Method not found·dsh 0.2.2-rc.2）——本席 M-1 定形裁的定谳门（headless 权限面探针）读数=**第三种情况：两形权限交互面皆空**（非「headless 无 acp 有」）——acp 备形的硬优势（进程内权限交互面）被读数清零——备形失立。

**M-1 终形=headless adopt 串行形**（初裁四理由全维持）：续接实证有（零损重启）/与 C9 队列天然匹配/UX5 零进程可杀/单写入串行化保证——快照退形不需启用（续接有）。

**holder 终形语义**：holder=turn 调度器（spawn dsh headless --session-id adopt/串行锁/turn 生命周期管理）——FSD 设计补节裁枝：主形骨架展开·备形骨架撤（续接快照格式节不立）。

## 二、权限面设计改裁（随终形·勘正形三件）

dsh 0.2.2-rc.2 无交互式权限请求（headless 本然非交互+acp 协议方法不存在）——权限形整个改设计向：

1. **C2 勘正形**：session/request_permission 应答处理器件**撤**——权限形=dsh spawn 参数/白名单 env 形（分级白名单·M-8 形升格）——清单外 fail-closed 挂 CEO 挂起队列知会面
2. **M-8 升格=唯一权限形**：无人值守权限策略从补充策略升为整个中继的权限形态（原 C2 交互路由概念删除）——分级白名单 env 可配（兜底三律）·CEO 件白名单级最高
3. **C1 勘正形 CONFIRM**（FSD 已载照认）：中继 cancel=client abort 本地面+中继队列面排（session/cancel 零支持实锚）——被打断件同 msg_id 重入队语义照 M-7 承
4. **UX 面连带勘正**：UX7 交互习惯面权限 prompt 子项=无（权限=白名单+挂起知会）——验收映射表相应行勘正（FSD 设计补节执行）

## 三、rc 版质量面注记（防线正当其用）

initialize 声明 sessionCapabilities={close,list,**resume**} 而 acp 方法面 resume 相关=静态无+session/new 窗内静默 12s——**capability 声明与实现不同步+行为怪象=dsh rc 版质量面**——锁版+契约先行防线正当其拦（6/6 里③④⑤即此类）——两条随钉：⑤session/new 静默深勘降级=升级重勘窗随件（headless 转正后 acp 面非主形）；dsh 升版=契约套重跑绿+本两读数复勘（版本升级姿态照）。

## 四、收编勘正注（6122f124e·如实留痕+核对失守自领）

6122f124e（M-1 定形裁 commit）收编了并行席 index 摘除态三件：m5-lease-state-machine-supplement.md（工作区已移·**内容零丢失**——两层铁律/四态/CEO 抢笔全文在 a0bce783f 入库面·w0-1 卷 M-5 节引用悬空候 FSD 整理毕自愈）、w0-1-contract-suite-20261213.md（rm --cached·工作区活）、node-status.jsonl（行滚动维护）——三件均=并行席整理意图·非误删·不回滚。

**核对失守自领**：commit 前 diff --cached --stat 全谱显示四件（含三件非我卷）时未中止查因即 commit——**纪律升级=stat 呈现非预期件必须中止查因再 commit**（查因=工作区/index 态勘明+并行席意图确认）——本次运气在删除为意图+内容零丢·流程失守实锤入族（index 收编族第三案·前案=16a3a060a 虚惊·本案实锤）。

**〔补注·COO 同窗排雷知会承（16:05 COS 转）〕**：COO 其 commit 前核对亦命中同三件 staged 删除伪影（HEAD blob/磁盘/hash 三恒等=纯 index 删除半边）并已 reset 排雷零吞卷——两窗独立（我窗收编在先·COO 窗排雷在后）——同窗二现·根因未勘（嫌疑=文件重写瞬间 watcher/并行操作捕获缺席态）。**两项勘定面本席判读（候窗顺勘）**：①watcher git 操作面审计——TriMLC watcher 源码审计其 git 操作形（是否含 add -A/缺席态删除断言逻辑）——TriMLC=本域·FSD 承·CodeGraph 可查；②add -A 消费面清点——全仓 grep 扫描器清单（watcher/cron/脚本面）→逐个改显式路径形——**纪律面 D-94 已钉 add 显式路径·add -A=违纪律执行面非新钉**——勘定产物=违纪律面清单+改形·CAO 并注备案照走。两件候窗不阻 W0 线·挂账入池。

## 五、TriCode 零 git 勘定候件（w0-1 卷注承转）

TriCode 目录=零 git（组件目录形·commit 锚=文件锚）——**TriCode 仓化形裁候本席**（组件目录形 vs 独立仓 sibling vs 并入主仓）——P2 级挂账候窗（不阻 W0 线）——初判：CLAUDE.md 拓扑载 TriCode=独立仓 sibling·现勘组件目录形=两态并存候勘源（仓化历史/迁移痕迹）·候窗勘定后裁。

## 六、W0 线现势并形

W0-1 绿（6/6）+P3 读数入卷+本卷 M-1 终形=**W0-2 候门三要素齐**（P3 定形∧W0-1 绿∧M-1 终形）——候 COS 判定派 W0-2（B1-1+C-2 清零·C2 已按本卷勘正形执行=撤交互路由件改白名单形）。

## 使用依据

- W0-1 契约套卷 a0bce783f（真谱实锚表·零编造零推定）
- 本席 M-1 定形裁 6122f124e（定谳门条款）·B10-2 v1.1 §〇
- P3 探针卷 3b507d68e（adopt 实证）
- 收编族纪律（并行窗互踩族·index 收编第三案）
- 兜底三律（M-8 白名单 env 形）

落款：2026-12-13T08:05:08Z（+0800 十六时零五分·date 现查原值）
