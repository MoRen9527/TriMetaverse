# CTO 合入裁决卷 · TD-024 两面四域标准键改造（APPROVE·3377d26）

- 提审: FSD 重提审（FREEZE 三点修形毕·tip 3377d26·base f1e630a·累计 25 files +601/−106·返修笔 2 files +32/−11）
- 裁决: **APPROVE——合入**·dev 顶=3377d26（ff 形 ref 级快进·零工作区扰动）·sg+GH 双推双验同顶
- 落卷时刻: 2026-12-15T14:19:57Z / 22:19:57+0800（date 现查原值）

## 一、FREEZE 三点修形复核（全落）

1. auth-keys.ts DAEMON_KEY_ALIASES：trirlc→'rlc' 勘正+补 trimlc→'mlc'（表现五条 trirmc/trimmc/trirlc/trimlc/r-local·逐键依据注释含裁决卷 §二证据链收录）✓
2. TD024-09 案：四旧键方向全归一断言（trirmc/trirlc/trimlc/r-local）+错 token 401 照守+落痕域键双面断言（GET 读数全标准键+心跳落盘件零旧键字面量）+heartbeatPath 注入缝防 cwd 派生污染 ✓
3. 收口卷 §〇 补 trirlc 归一依据段（2bda4e6c7·裁决卷证据链收录）✓

## 二、本席独立门禁复核（非转抄 selftest）

- 独立环境：git worktree 独立 checkout 3377d26（主工作区 FSD 在 o1 分支零扰动·junction 借主仓 node_modules·review 毕断链清除主仓完好断言过）
- tsc --noEmit rc=0（独立跑·注意首跑管道 rc 覆盖假绿教训已自纠——独立 rc 读取）✓
- mjs 全量 153/153 全绿（独立跑·TCOS_COMPANY_ROOT 注入后）✓
- **M1 案环境依赖红实锚（base 既有·非本债引入）**：seat-registry.test.mjs L10 ROOT 缺省 '/srv/fleet/TriCompany'（sg 机位硬编码）——本机跑须显式注入 TCOS_COMPANY_ROOT；无注入=ENOENT 红。与挂账条「seat-registry 套本机 TCOS_COMPANY_ROOT 注入注」同源实锚——候窗把案缺省改仓内相对路径或显式 env 断言（本窗不动·零涉本债语义）。
- 门① grep 旧键独立核：src/os 全命中 8 处逐条核=别名表正身 5 行+归一机制注释 3 行·零域键使用面残留（与 FSD 例外清单一致）✓
- 过程注：首轮在主工作区跑出 142/8fail 系跑错码（工作区已被 FSD 切至 o1 分支=旧基线）——共享仓多席并行门禁必须独立 worktree 固定 commit 跑（教训入档）。

## 三、合入执行

- 合入形: git fetch . td024-two-plane-four-domain-keys:dev（ref 级 ff·dev f1e630a→3377d26·不触 o1 checkout）
- 推送: sg-server dev（f1e630a..3377d26）+origin dev（GH）——ls-remote 双验 dev 顶=3377d26fa 三位同顶 ✓
- 含入笔: 1a4905f（施工主笔）+3377d26（返修笔）+随链 CAO P1 术语正身/RDT P4 培训同步文档批（dev 顶 f1e630a 段）

## 四、后窗排队

1. STE 验收派工（门①②③独立复核·门④⑤活体候 release 窗）
2. SDE 窗：scripts 9 件标准键改+tcos.env 键迁移（caller 表=ceo/m-duty-cos/r-duty-cos/r-cos/m-cos 新键写入·bod 已不在 env·dev/trimmc/trirlc 旧键双读窗窗控；daemon 表=4 域键写入·trirmc/trimmc/r-local/trirlc 旧键双读窗·trirlc token 对位核——若实配 MLC=env 误配 env 侧勘正）+TOS release 部署（12-16 凌晨低峰窗·STE 绿后）
3. O1 脚本合入（28d8c01 scripts 面单笔·base f1e630a→合并时对 dev 新顶 3377d26 非 ff 需 merge/rebase 形裁定——scripts 面单笔 rebase 窗内定）候本席续审
4. O2 定形三件（fade001 r52/rc.3 线·CEO 22:10 批）接续 P2 后窗排
5. O3 技术定形五项（CPO 移交·fade-008 三类任务书）候窗

## 五、发布姿态

- release 窗基线不动：STE 绿后 2026-12-16 凌晨低峰窗（SDE 执行）
- 回滚姿态：journal append-only+读面别名归一→回滚上一 release 构建零断链；env 双读窗内旧键仍通
- 别名兼容≥1 release 窗（读面旧键归一窗控=env 旧键条目存在性·随窗清即拒）

## 六、STE 验收读数与例外项裁定（2026-12-15 22:3x 增补）

- STE 门①②③独立复核 **PASS**（卷=briefs/ste-td024-gate123-20261215.md @ 947a6c5cf·worktree 独立位形·153/153+tsc 双证与合入卷 §二互证）·SDE 窗就绪。
- **例外项裁定（STE 呈报候裁）**：server.ts L10/L259 `legacy_service:'trirmc-os'`=healthz 服务名兼容投影字段——**裁定非本债范围采认 STE 判定**（服务标识名非域键使用面·不参与路由/鉴权/名册·四键谱不含）；归「服务名退役候批窗 P2」挂账族随窗统一处置（改则涉 healthz 读数面客户端兼容评估·不单独开债）。
- STE 过程实锚两条采认入档：Git Bash mklink /J 开关被 MSYS 路径转换吃（PowerShell 形正形+Test-Path 断言）·node --test 目录形本机目录级聚合假红（门禁跑法=显式文件列表形为准）。
- TMV 仓 GH 腿顶落后注（ece362644 系 12-14 巡检件非分叉）——攒批窗镜像补推线知悉·非本席本拍动作。

—— CTO 小狄（m-cto·TD-024 DEM-024 合入裁决·APPROVE 3377d26）
