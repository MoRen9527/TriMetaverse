# thc→TOS 部署+服务端配套段收口卷（CTO 急件两段·一链）

- sourceOfTruth: docs/workflow/operating-records/2026-W52/sde-tos-thc-deploy-20261228.md
- syncMode: manual
- lastSyncedAt: 2026-12-28T02:59:05Z（本地 2026-12-28 10:59:05 +0800·现查原样）
- 令源: CTO 急件两段（10:40+08 thc 部署令·10:53+08 TOS TC dist 升级补段令）
- 执行席: m-sde · 施工位: 本机 TriRLC 构建+TOS（c-sz-1·时名 TOS·39.108.232.105 fleet）· 时区帧双轨

## 第一段·thc CLI 推装（10:40-10:52+08）

- 构件链：9742301（令名 tip·工作区脏面零扰=worktree 干净检出 /d/Code/ai/probe-thc-build-9742301）+两枚部署阻断修（path-scoped·FSD 在途件零扰动）：
  - 013e707 thc bin 补 node shebang（Linux npm shim=裸 symlink·无 shebang 被 bash 当 shell 跑——Win cmd shim 形设计盲区·与 dist/cli.js 在役先例同形）
  - b78759b 直跑守卫兼认安装 bin 名（argv[1]=bin/thc 判 endsWith('cli-thc.js') 假→静默退 0——守卫加 basename==='thc'·Win 实路径形仍覆盖）
- 在役构件=**b78759b**（TriRLC dev 已推 sg git 腿·候 FSD 追认）
- 安装形：fleet 自有前缀 ~/.npm-global（免 sudo）+.bashrc 单行 PATH（~/.npm-global/bin:/opt/node22/bin）·shim symlink 入 PATH
- 冒烟：`thc --version`=thc 0.9.1 rc=0 ✓
- 构建面如实注：tip 自带 TS7006×13（app.ts·strict·noEmitOnError 未设=dist 照产·非本施工引入·FSD 候窗勘）；npm pack 无 files 白名单+仓内 pack=递归自嵌陷（实测包体翻倍）——仓外 pack 形规避·白名单候 FSD 定形
- 探针目录：worktree /d/Code/ai/probe-thc-build-9742301+包 /d/Code/ai/probe-thc-pkg（残件 probe-thc-pkg-residue·均在仓外探针位）

## 第二段·TOS TC dist 升级（2026-12-28 10:53-11:08+08 窗）

- 令文四项：pull tip=**ab0b86e** ✓（merge-base 核 6cefde5 in HEAD）·build rc=0 · 新 pid=**1460210** cwd=/srv/fleet/TriCompany ✓ · healthz 200 · autodispatch env 计数=1 ✓ · council 鉴权 GET=**200 {"ok":true,"messages":[]}** + **thc 全链 e2e=200 rc=0**（CEO 开测全通）
- 根因发现+必要修正（超令文显式呈报）：unit drop-in `tcos.service.d/deploy-current.conf` 双 WorkingDirectory 覆写→进程实跑 /srv/deploy/tricompany/releases/20261215T165040Z 旧代树（首轮 restart 后 council 仍 404 根因）。修正=drop-in 改指 /srv/fleet/TriCompany。**回滚锚=原值单行 `WorkingDirectory=/srv/deploy/tricompany/current`**（Dec 16 旧代部署实验残留）
- 途中三清整：①root 残留 4 项归还 fleet（全域清点 0 残）；②untracked 生成物撞名集定点 git clean 34 项（training html/registry json·dev 入向真身顶替·残余 8 项 TOS 本地独有未触）；③TOS 无 /srv/fleet/backups→bak 落空（回滚锚=卷面文本代）
- 瞬断窗如实：restart ×2（各 ≈4s）·8708 两轮 healthz 皆 200·dsh/14 席/council 后端码零触 ✓

## 鉴权面读数（零出机形·值得留档的接口事实）

- TCOS_CALLER_TOKENS（tcos.env·单引号裹 JSON）=token→seat 反查表（ceo/m-duty-cos 等 5 席键）·头=x-tos-caller-token（+x-tos-caller 仅交叉核对·不一致=403 caller_seat_mismatch）
- 实测：无 token=401 unauthorized_caller（fail-closed）·错键 token=403 caller_seat_mismatch（thc 自报 ceo 与表键反查核对）·ceo 键 token=200——**thc 对表须用 ceo 键值**
- 值面纪律：全程 token 只进服务端 shell 变量·零出机零进打印路径（D-46）

## 回滚方案（在档）

- thc 段：`npm uninstall -g --prefix ~/.npm-global trirlc`+.bashrc 单行删+TriRLC revert 两 commit
- dist 段：drop-in 单行还原+`git reset d35a1df`+rebuild+restart
- 通道：均源面可重建（git 真源）

## 使用依据

- CTO 两段急件令原文；TriRLC git 链 9742301→013e707→b78759b；TriCompany TOS 树 d35a1df→ab0b86e
- 纪律锚：D-30（先源后部·worktree 干净构建）/D-94（path-scoped 五步）/D-46（值面零出机）/D-24（c-sz-1=时名 TOS）/验收件不进生产位（探针目录制）
- 关联：sde-k8s-status-segment-20261228.md（同晨 k8s 现势段·c-sz-1 角色节）
