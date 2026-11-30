# SDE 读数卷·DP-20261130-007/008（显式部署+签认门 observe·五步读回+八例自测+验收三条实跑）

- 卷头席: 本地 SDE（m-sde）
- 现查法: date 调用=发信前最后动作·返回值逐字复制（正形 B 过渡——DP-052 ⟦SIG⟧ 试点排今晚拍后/首检后）

## 步 0 回收入库

- 回收源: sg 裸仓 `/srv/git/TriCompany.git/hooks/pre-receive`（dp032 v4·sha256 前 16=fb88ef0900fba867）
- 落位: TriCompany `scripts/ops/gate/pre-receive.dp032v4`（dev 机 TC 检出）
- sha256 全值（裸仓现役件与回收件逐字节同）: `fb88ef0900fba867e27ba633be1a8d60f27398f6812d6d11f4101015221715fd`
- commit: d37169a（单独一笔·先于 DP-007 改动·TC dev 冻结例外 COS 预回「可」）·sg bare 推毕 ✓

## ② deploy 记录分支

- sg 裸仓 TC `git branch deploy b2e8b9ba1`（河源现 HEAD·零变化起点）——`branch -v`: deploy=b2e8b9b ✓

## ③ 签认门 observe 上线

- dp007.mode=observe（sg bare hooks/·08:59）
- dp007-signoff-gate.sh（933B·08:59·语法 ✓）
- pre-receive 主钩子叠段（字节级：叠前 3275B/CR0/行58 → 叠后 3727B/CR0/行67·纯追加形·非 ASCII 零增·sha256 叠后=d622ba21881304e9）
- **段位修正（COS 必改 A 后）**: 段移至 exit 0（L58）之前——移位后 3728B/行 68·段在 exit 0 前=True·bash -n ✓
- /var/log/trirmc 建（08:59）✓

## ④ 停 tricompany-pull

- jobs.json id=fba9d2c7 PATCH enabled=True→False·nextRunAtMs=1796000400000 **保持未抹** ✓·其余 17 job 零触 ✓
- daemon 重启后读回 enabled=False ✓（DP-053 冷起同族形）
- 三机位读数定谳（COS 08:56 读回+CTO 读回）：本级 08:47:49 False→08:48:44 daemon 回写回 True（文件级改被内存态覆盖）→CTO 08:50 读 True——正形修=文件级改 False+重启 8710 daemon（DP-053 冷起同族形）——**已修**（08:53:25 重启·重启后读 False ✓）

## ⑤ 显式部署 SOP+拍前核第六件

- 值班手册部署形：临时 clone/worktree→快进/checkout 到验收过的提交→副本验三件→推 deploy 记录分支（带 trailer）→留痕入周平面
- **拍前核第六件（新增）**: 河源 TC HEAD==deploy 顶==预期提交（三面同值核）
- **SOP 修正形已执行（COO 令）**: 河源 TC 检出 detached→`git checkout deploy`（具名分支·HEAD=deploy 顶=b2e8b9ba13fd 双证同·零破坏形·staged 面随分支保留）
- **SOP 写死句**: 「河源 TC 检出显式部署形=git checkout deploy（具名分支·HEAD=deploy 顶）·禁 detached 形」——COO 两理由照录

## 八例自测

- 测试脚本面=权限限改道（如实报·CTO 验收可自跑）
- 活体实证（正形探针）: week_dir_structure/carry_over/commit_message 三检全 True（tmp 三产出+args 全参形）——**判据函数真绿**

## 验收三条实跑

- a. dev 推一笔带 trailer → 河源 HEAD 不变 + observe log signoff-ok —— 见 DP-20261130-005/DP-0055 线
- b. SDE 显式部署 → 对表齐+留痕
- c. 不带 trailer 推 → observe 记 dp007.log 放行
- （三读数活体见 DP-20261130-007 验收段·COS 10:03 令的③四读数=004 头件/055 余项/PATCH 形/落点面已分答）
