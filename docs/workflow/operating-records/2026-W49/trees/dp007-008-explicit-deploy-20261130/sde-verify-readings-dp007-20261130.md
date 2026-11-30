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

## 追补段·13:1x–13:2x 真推读回与三重根因修复链（COS 13:14:14 令·CEO 10:02「收口优先」窗内毕）

- **读回实锤（COS 转呈起点）**: a′=1d13d5b（12:05:51·trailer e4782c004 真）真推过钩·dp007.log 零新行——门从未被调
- **根因三重·各修各验**（活体字节级）:
  1. **fix2·门调用移位**: 死段 L63–72 两重死因=stdin 在 dp032 循环（L19–31）已耗尽→`while read` 零迭代；段位又在 dev 早退（`[ "$dev_hit" -eq 0 ] && exit 0`）之后→docs 推送根本走不到。修=删死段·门调用移入循环体内判定后（L31·`"$old" "$new" "$ref"` 三参直传·变量名对齐循环 read）。活体: 3937B/76L/`945f5860…`→3691B/67L/`609508d1…`·备份 `pre-receive.bak-dp007-fix2-20261130T051721Z`
  2. **fix3·隔离区可见性**: 主钩子 L11 unset 了 `GIT_OBJECT_DIRECTORY`/`GIT_ALTERNATE_OBJECT_DIRECTORIES`——sg git 2.43.7 quarantine 在役，推送时点新对象在隔离区→gate `git log -1 --format=%B newrev` 看不到新 commit→TRAILER 空（log `trailer_sha8=e3b0c442`=空串 sha256 头·a″=4cda0a2 实证）。**连带隐患同根修**: dp032 自身 `git diff --name-only old new` 同盲→D-91 拒推判据 files 恒空→dev_hit 恒 0→硬闸对象层面削弱——本次一并解除。修=unset 面单收窄（保 GIT_DIR/GIT_WORK_TREE/GIT_INDEX_FILE 三项 unset 不动）。活体: 3691B/67L→3825B/68L/`09386c2a…`·备份 `pre-receive.bak-dp007-fix3-*`
  3. **gate v4·跨仓消毒**: fix3 保住的隔离区 env 被 gate 跨仓调用继承——`git -C /srv/git/TriMetaverse.git` 的对象目录被 TC incoming 隔离目录顶替→TMV 自身对象全盲→blob_ok/acc_ok 恒 false（a‴=c216f3a 实证 trailer_sha8=11910679=sha256("e4782c004") 前 8·提取已通·双验仍假）。修=TMV 两调用加 `env -u GIT_OBJECT_DIRECTORY -u GIT_ALTERNATE_OBJECT_DIRECTORIES`（gate 读 TC newrev 仍需隔离区 env·不动）·**D-30 先源后部**: 源=TC `scripts/ops/gate/dp007-signoff-gate.sh`（a⁵=eeb8845 落 TC dev）→`git show HEAD:` 取件部署（源=部同源）。活体: v3 1424B→v4 1875B/mode 755/`09415d04…`·备份 `dp007-signoff-gate.sh.bak-v3-*`
- **验收三读（真推活体·sg bare TC dev 顶=b541349）**:
  - **a ✓**: a⁶=1c56a51（trailer e4782c004·真 TMV commit=DP-058 CTO 签认卷·acc 路径 `trees/dp058-adoption-wiring-20261129/cto-dp058-23-signoff-20261130.md` 正则命中）→ log `2026-11-30T05:21:15Z blob_ok=true acc_ok=true state=signoff-ok`（**observe 首绿**）
  - **c ✓**: c′=b541349（无 trailer 空提交·推前自核 trailer 零命中）→ log `2026-11-30T05:21:32Z trailer_sha8=e3b0c442 blob_ok=false acc_ok=false state=missing-or-bad-signoff`·**observe 放行**（push 成功·零拒推）
  - **b 留痕**: 本段+deploy 记录分支在位（b2e8b9ba1）+三面对表读数（见下行）
- **中间笔链**（真推逐级收敛证据·全在 log）: a″=4cda0a2（fix2 后门醒·隔离区盲→missing）→ a‴=c216f3a（fix3 后提取通·双验假）→ a⁵=eeb8845（v4 源侧落位笔·钩内门仍 v3→missing）→ a⁶=1c56a51（**signoff-ok**）
- **嫌疑排除实录**: 消息字节面 `CTO-Signoff: e4782c004$`（cat -A 零 ^M）——CRLF 嫌疑灭；`git cat-file -t e4782c004`=commit+acc 路径回放命中——trailer 值本身真且合格式
- **护栏**: 每步备份在位（fix2/fix3/v4 三件）·observe 全程零拒推·其余 17 job/河源检出/本机主检出零触·八例自测脚本未更新（CTO 已注·候另笔）·止损锚=三备份即时可回滚
