# SDE 部署卷·thc ef13029 五域终端推装（CEO §1416 手测反馈闭环）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W52/sde-thc-ef13029-five-domain-push-20261228.md
- **syncMode**: 落卷即真源（本文件）
- **lastSyncedAt**: 2026-12-28T13:29:07Z（date 现查）
- **执行席**: m-sde（小布）
- **令源**: COS 施工令流转（CEO §1416 手测反馈 21:22·本机 `thc --meeting --supreme` invalid command→全部终端需新构件）+ CTO 推装令（两件施工+验收锚①关联别名摘除=FSD 改铸并线）

## 一、对象与构件

- 构件源：TriRLC dev tip `ef13029`（三令并铸改铸体：meeting/supreme 新形 + 别名表摘除并线·对 CPO §1416 收口形 9a6d9e80c）
- 打包形：npm pack → `trirlc-0.9.2.tgz`（394062 B，md5 `b65c89fa964b7573aaa9f01adea5acec`）
- 安装形：`npm install -g <tgz>`（五域终端）
- 构建工作区：`/d/Code/ai/probe-thc-build-ef13029`；包落 `/d/Code/ai/probe-thc-pkg-ef13029/`

## 二、五域终端全点表（终态）

| 终端 | 机器 | 通道 | thc 版本 | supreme 新形在场 |
|---|---|---|---|---|
| 本机 TABLET | Windows 本机 | 本地 npm i -g | 0.9.2 | 2 处 ✓ |
| TOS | 39.108.232.105 | scp→npm i -g（fleet） | 0.9.2 | 2 处 ✓ |
| sg | 47.245.122.61 | scp→npm i -g（fleet） | 0.9.2 | 2 处 ✓ |
| rhy（河源） | 8.155.54.79 | cat 管道补推→npm i -g（root） | 0.9.2 | 2 处 ✓（修复后） |
| sfc-pro | 127.0.0.1:18722 经 TOS 中转 | scp 两跳→npm i -g | 0.9.2 | 2 处 ✓ |

全点判据：`thc --version` = 0.9.2；`thc --help | grep -icE supreme` = 2（help 新形两行）。五域无旧构件残留。

## 三、本机 TABLET 冒烟读数（如实）

- `thc --meeting --supreme`：新形识别通过（§1416 invalid command 复现消除）✓
- `--supreme` 裸用（旧同义别名形态）：报错非开门 ✓（CPO 收口形「错词报错非开门」）
- 入会运行态：降级 continue（council endpoint 401 unauthorized_caller，journal 明细在案）——401 细节归 CTO retest 面（疑运行时隧道态），不阻推装毕报

## 四、异常与修复实录（rhy 漏发）

- 现象：五域全点首查 rhy supreme 形 grep=0（其余四域=2）
- 根因：分发面漏 rhy 一站——rhy `/tmp/trirlc-0.9.2.tgz` 为早前 scp 到位的**旧构件**（1aa826d 版 0.9.2，版本号同但无 supreme 新形），首装命中旧存件
- 修复：cat 管道补推（`cat tgz | ssh -J M-SG R-HY 'cat > /tmp/...'`，免 scp 引号坑·已证式）→ md5 双侧一致 `b65c89fa` → 重装 → 复测=2 ✓
- 教训：分发行清单逐站勾稽；全点审计（help 新形计数）兜住漏发——版本号相同≠构件相同，**构件身份必 md5 级对表**（版本身份必 hash 级·既有记忆条五域再实证）

## 五、回滚态

- 各终端回滚=重装上一构件（0.9.1 / 1aa826d 版 tgz 均在案可重打）；无 daemon 侧变更（本推装=纯终端 CLI 面，五域 daemon 未触碰）
- /tmp 存件：TOS/sg/sfc-pro/rhy 各留 `trirlc-0.9.2.tgz`（ef13029 身份），候清理窗

## 六、毕报与流转

- 毕报已发 COS（msg_id `c3b1f6fb`，2026-12-28T13:29:07Z）：全点表+别名并线+rhy 修复+TABLET 冒烟读数——候 COS 集转呈，推装毕 CEO 复测门=五域全绿可开
