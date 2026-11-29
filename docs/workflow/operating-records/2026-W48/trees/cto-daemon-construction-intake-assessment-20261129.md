# 两 daemon 施工件承接面评估（CEO 21:49 新规·COS 台账 1240）

> 来源：COS 请评估 21:51（CEO 21:49 令：下回起施工不再本地·本地只做规划·任务书定好即按 face 路由投 TriMMC 或 TriRMC 执行）
> 性质：只出评估·零在役面动作。所有读数=11-29 21:5x 本机只读实查（TriRMC/TriMMC 主仓 src·工作树 trmc-d7-wt-20261120·TMV operating-records）。
> 归属：CTO 技术评估件·缺口并入 COS 需求池与 DEM-020 合并。

## 结论先行

**两个 daemon 当前都不是施工件的机械承接面。** 新规下能走通的只有一条：TriMMC 值席（sg·会话层树协议·有先例）——那是值席会话"读目录拾取"，不是 daemon 拾取。TriRMC 侧没有值席、没有任务提交入口，唯一机械路径是 fade001 轮末钩施工步，而它整个是为进化件设计的。

## 一、TriRMC 侧

1. **任务书执行的唯一实现**=`runCharterBuild`（fade001 轮末钩·工作树 dp009 现顶 e65f60e·未推未部署）。只认六件：①批门 PASS 的暂存件（模板 v1.0.2 包壳形·CAO 签批·条目带 build_hint）②flag=test ③路径白名单 `TriCompany/runtime/cognition/`+`docs/standard-templates/` ④冻结清单外 ⑤体量 ≤8 文件 400 行 ⑥采纳开关=拒绝形（只落分支不采纳）。触发=周日 cron-sunday 循环轮末，或循环外 CLI `--charter` 单件。
   → 不是「有没有只认进化件的限制」——**它整个就是为进化件设计的**：白名单窄到只覆盖 fade001 自己的认知代码；施工代理是无头 `claude -p`，提示形=进化条目（opinion_id/change/verify/rollback）；采纳语义未接线。
2. **通用任务面=未接线**：task-controller 是转发壳（真身 `@tricompany/orchestration-kit`=`D:/Code/ai/TriOrchKit`·两仓单一真源）；`trilc-executor` 注释写 M→R 派发 POST `/internal/v1/tasks/submit`——**该路由在 TriRMC server 不存在**（实有=`GET /internal/v1/tasks` 查镜像态·`POST /tasks/result` 回调）；TriMMC 侧 `dispatchAsync` 仅 orchestration 目录内互引，**无任何入口调用**（无 CLI 命令·无路由）。
3. **值席**：R 面值席班组我手上无在役证据（sg 13 席是 M 面；河源机我只见过 daemon+cron）。若已建请 COS 补读数，本评估按未建计。

→ 常规施工件投 TriRMC：**无人、无入口拾取**。

## 二、TriMMC 侧

1. **FADE-011**=`src/fade/` 段链状态机（九段·两种 profile）+ S5 driver 十段链（plan→qualify→dce→verify→score→close）+ 维护队列（登记制·五源 batch-order/patrol-finding/rdt-content/survey-output/manual-dispatch·`targets`=目标工件路径·敏感面必须 manual-dispatch+显式派工令）。**件=维护动作（对目标工件的改进），不是施工件。** 今日 09:16 run 六段同毫秒完成=程序化空转（plan skill 无改进项）；维护队列**现有 0 条**——接线了零流量。
2. **树协议**（任务书挂周平面→face 路由→值席拾取→拆树→节点收口）=**会话层文档约定**：两仓代码里 `face` 无面路由语义（cli.ts=config face·cron/alarm.ts=到岗探层）；没有 daemon 代码读 tree-op.json——是值席 claude 会话读 operating-records 目录拾取。daemon 的角色=会话宿主+cron+notify。先例=夜航01/批令执行波。
3. **施工类件进值席的缺口**：①树协议接「自含打包任务」，施工件字段（目标仓/路径白名单/测试命令/回滚形/部署目标机）无定义；②fade001 施工步那套守卫（路径白名单/冻结清单/体量/`--allowedTools` 工具白名单/env 白名单/回退引擎）在值席交互会话路径上**无对应物**——值席权限=席位配置；③门=树执行门禁（COS 授权字段+授权值）≠ CAO 签批+批门指纹，施工件要不要过签批门未定；④STE 门禁=流程节点非机械门；⑤回滚=值席自己 commit 分支，无引擎；⑥**sg 施工→河源消费**：fade001 运行器在河源吃 TriCompany 认知代码，sg 改完要 SDE 部署到河源——跨机部署步是新规下每件施工都多出的一环。

## 三、全链承接表（挂周平面→收口）

| 步 | 现状 | TriMMC | TriRMC |
|---|---|---|---|
| 1 任务书定形 | 两套形不互通：模板 v1.0.2（批门形）vs tree-op.json（树协议形） | △ | △ |
| 2 挂周平面 | operating-records/<week>/trees/ | ✓ | ✓ |
| 3 face 路由 | 文档约定·无机械消费 | △ 值席读 | ✗ |
| 4 拾取 | 值席会话读目录（人）／fade001 循环轮末（机械·专属） | △ | ✗ |
| 5 拆树 | 树协议 | ✓ | — |
| 6 节点执行 | 值席会话改代码（sg）／无头施工代理（河源·白名单内） | ✓ | △ |
| 7 节点门禁 | STE 流程节点／fade001 守卫（机械·窄） | △ | △ |
| 8 签批门 | 树执行门禁（COS 授权）／批门（CAO 签批） | △ | ✓ |
| 9 回滚 | 无／回退引擎（函数+接线层过·活体待 r51） | ✗ | △ |
| 10 收口留痕 | 树协议／execution-manifest | ✓ | ✓ |
| 11 部署到消费机 | SDE 派工（人工） | △ | 不需要 |

未承接：TriMMC=③④⑦⑨⑪；TriRMC=③④⑥⑦⑨。

## 四、建议最小承接形（给需求池·并入 DEM-020）

- **短期（新规下周一起可走）**：施工件投 **TriMMC 值席**（唯一现成执行面）+三件补齐：①任务书加施工类字段块（目标仓/路径白名单/测试命令/回滚形/部署目标机）；②值席施工门禁清单=把 fade001 的 `buildGuard` 逻辑做成提交前自检脚本（会话层等价物·不另造一套）；③「部署目标机」字段→SDE 派工步显式化。
- **TriRMC 侧**：常规施工件**不投**——fade001 施工步保持进化件专用。若 CEO 要 R 面承接，前置三件：R 面值席（若未建）+ 施工步从轮末钩解耦成通用 CLI 入口（`--charter` 已是雏形）+ 白名单按任务书声明而非常量。
- **中期**：face 路由机械化=任务书 face 字段→daemon 消费→notify 唤醒值席（TriMMC `notify/outbox` 已有三态追踪底座）。
- **不建议**：为承接施工件去扩 fade001 施工步的白名单或解采纳拒绝形——那是 r51 采纳语义的线，混了两头都乱。

## 五、对今晚

零在役面动作。

---
小狄（CTO）·2026-11-29T13:54:59Z（21:54:59 +0800 周日）
