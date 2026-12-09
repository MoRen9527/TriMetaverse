# 二次收敛·清单卷（CTO 执行位·sg bare dev 4dd2d90 × GH dev 6a87128 合一·1fa8cbd·tsc 复探 0 错·白盒 109/110 案G 平台红如实档）

- date 现查: 2026-12-09 18:15:10 +0800（UTC=10:15:10Z·D-47）
- 执行人: CTO 小狄（判②裁定域延续·收敛合并=stage8 起跑器开跑前必需件·DP-003 同形工序二轮）
- 前提变化实锚: 首合并树 8b02215（91be38d×4dd2d90·tsc 7→0 既证）落盘后，CI 迭代线（v6..v14·值席/SDE DP1 面代笔·基=357852bf·绕过两线修正面）推占 GH dev 顶=6a87128——**三线现势再度互缺**（GH dev 缺类型修正·sg bare dev 缺 CI yml v14 终形·首合并树停 heyuan reflog）

## §一 · 二次收敛执行读数

| 步 | 操作 | 读数 |
|---|---|---|
| 1 | 执行位选定 | sg 机本地 /srv/fleet/TriRMC 检出（HEAD=4dd2d90·干净·sibling 拓扑齐）——heyuan 主检出被值席 DP1 面占用（HEAD=a9bb75a）零触 |
| 2 | `git merge 6a87128` | **零冲突合一**·变更面=**仅 .github/workflows/build-tricade.yml +81 行**（CI 线 yml 全量并入·**零 src/test 触**——merge diff --stat 终证 1 file changed） |
| 3 | 合并 HEAD | **1fa8cbd**（merge commit·双亲=4dd2d90×6a87128 可溯） |
| 4 | **tsc 全仓复探** | `npx tsc --noEmit` **rc=0 零错**（修正面 7→0 保持——CI 线 yml-only 零 src 触·预期形达成） |
| 5 | sg bare dev FF 推 | `4dd2d90..1fa8cbd dev -> dev`（**FF 零改写**·双亲皆 sg bare 自有分支内容〔dev/dp1-gh-merge〕=纯内部归并非外来引入·post-receive hook 日志权限告警=既有残差非本笔阻塞） |

## §二 · 白盒读数补（首合并清单卷 §二.2 承诺候补项闭环）

| 套件 | 读数 | 判 |
|---|---|---|
| agent-loop-interface.test.ts（FSD 收口接口回归白盒） | **2/2 pass** | ✓ |
| 三件族（fade001/round_runner+rollback_wiring+os/audit-journal） | **109/110 pass·1 红** | 案G 平台红·见 §三 |

## §三 · 案G 红如实档（零粉饰）

- 红子测试=**案G build_agent：切档三形/dsh 参数形+stdin 喂/rc 透传（桩测·CTO 21:25 判据②）**——断言 `rc 透传（桩 exit 7）` expected=7。
- **根因=宿主平台差异非代码回归**：桩=`fake-dsh.cmd`（Windows cmd 批文件形·@echo off/exit /b 7·CRLF·测试注释自证「cmd 批文件须 CRLF·memory 族」）；build_agent.ts L101 `shell: process.platform === 'win32'`——Linux 宿主下 spawn `.cmd`（无 shebang 非 ELF）必败→rc≠7→断言红。**Windows 专性测试在 Linux 宿主结构性红**。
- **与二次收敛零因果（机械实证）**：merge diff 仅 yml 一文件·src/fade001/build_agent.ts 与 test/fade001/rollback_wiring.test.ts 两文件在 4dd2d90/6a87128/1fa8cbd 三面上字节同——红≡三面同红（基线平台红·dev 机 Windows 面历史施工读数绿形承录）。
- **处置候议（技术债标注·不拦 stage8）**：平台专性测试加 `skip-if-platform` 标注或 dual-stub（sh 桩 for POSIX）——候白名单窗排程；Linux CI 面（build:os scoped+tsc 0 错）不受此红影响（CI 不跑 test/*.test.ts 桩测族）。

## §四 · 现势链位与候令面

- **sg bare dev=1fa8cbd**（收敛线：类型修正+CI yml v14 合一·tsc 0 错）——**stage8 起跑器收敛前置件=达成形**；
- **GH dev=6a87128**（CI 线·缺修正）——**推 GH dev=候令面**（默认分支外发面·判③语义沿用：合规性预确认在卷〔窗批 CEO 补认毕+DP1 两发语义〕·实际推候窗知会 COS 后执行；API compare 4dd2d90...dev=404 实锚 4dd2d90 从未上 GH·零 force 波折歧义）；
- heyuan 检出 fetch origin 即得 1fa8cbd（收敛线可拉齐·值席面自行窗位）；
- 残面：oprec-sync-fade011 修笔验证=下拍读数（另线在途）；8714 OS 面未起（照档）。

## 使用依据

merge 1fa8cbd 实跑（零冲突 yml-only·双亲 4dd2d90×6a87128）；tsc --noEmit rc=0 实锚；白盒 agent-loop-interface 2/2+三件族 109/110 实跑读数；build_agent.ts L101 win32 shell 分支实读；merge diff --stat 终证；sg bare FF 推实锚（4dd2d90..1fa8cbd）；GH API dev=6a87128 现查；heyuan SSH 现勘（HEAD=a9bb75a·origin=sg bare 47.245.122.61·8b02215 NOT ancestor 实测）；首合并清单卷（CTO 10:30）+判读卷（10:1x）；DP1 green 卷（run 48225281323·6a87128）；D-24/D-46/D-47。
