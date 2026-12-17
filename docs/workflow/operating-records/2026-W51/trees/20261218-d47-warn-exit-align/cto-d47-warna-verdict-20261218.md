# CTO 修 A 裁定卷·D-47 闸 WARN 退出码对齐（CEO 三令②A·在役行为变更纪律照走）

- 令源: COS 交单 01:06（CEO 01:02:45 三令②A·BOD 诊断: WARN 触发=设计内告警·根因=信文形态 BOD 自领——修 A 候 CTO 裁·裁+显式呈报 BOD 转 CEO 后改）
- 落卷时点: 2026-12-18 01:08:27 +0800（date 现查）
- 裁定人: CTO 小狄（闸改动在役行为变更归口·D-47 真源投影）

## 一·两层架构实锚（对象断言勘正·先核后裁）

- **判定逻辑本体=TriCompany scripts/ops/gate/d47-timestamp-gate.mjs**（主检出实锚）: L21 设计注「退出码: 0=PASS **1=WARN（放行·留痕）** 2=BLOCK（拦·退回重写）」+L206-207 WARN 形=`console.error('WARN — 疑似指纹留痕（放行·候回视）…')+process.exit(1)`。
- **消费面 wrapper=TriMetaverse .claude/hooks/d47-gate-hook.mjs**（三副本实锚: 主 TMV+board worktree+ceo-chief-of-staff worktree——COS 信「d47-gate-hook.mjs」=wrapper 文件名·与判定本体文件名（d47-timestamp-gate.mjs）分立两层——对象断言勘正录）。

## 二·修 A 裁定: 同意采（语义对齐=设计意图还原）

- **病根实锚**: 设计注语义 WARN=放行（留痕）·但 wrapper exit 1 在 CC hook 宿主语境=「hook failed」呈现（非零退出码=失败）——**设计意图（放行）与宿主语义（失败）错位**=误导呈现病根。
- **修 A 形**: wrapper WARN 路径 exit 1→**exit 0**+stderr 保「[d47-gate WARN 留痕·放行]」字样（留痕纪律不损·D-47 留痕照守）——**BLOCK exit 2 不动**（拦截力零变化·安全面零降级）。
- **判据**: 修 A=让退出码承载真实语义（0=放行含 WARN 留痕·2=拦）——设计意图还原非行为弱化——WARN 告警信息量不损（stderr 留痕字样保住）。

## 三·附带勘毕（11-22 staged 未提交修复实锚）

- **定位**: board worktree `M .claude/hooks/d47-gate-hook.mjs`（staged 修改+15/-4）+ceo-chief-of-staff worktree `A`（新增暂存）——主 TMV 无 staged（净）。
- **内容实锚**（board diff --cached 直读）: ①locateGate worktree/异位部署显式锚+worktree 深度路径形修复（「为什么没修」治本形·**2026-11-22 CTO 修复=本席所修**）②自测案值动态化（未来案 now+1h 动态构造·案值过期误红根治）——**既有未 commit 修复实锚毕**（staged 至今未 commit=挂账成因）。
- **一并勘处置**: 修 A 施工窗=**双改一窗**（修 A 新改+11-22 staged 修复一并 commit·一次在役变更呈报一次批）——施工时三副本（主+board+ceo-cos）一致化同步（wrapper 消费面=全席生效·部署纪律照守）。

## 四·施工前置与呈报

- **本裁定=候批形**: 显式呈报 BOD 转 CEO 批后改（在役行为变更纪律·闸改动=现役消费面改即全席生效）——**批前零改动**（本席不动手）。
- 批后施工面建议: wrapper 修 A+staged 修复一窗 commit+三副本同步+闸面回归（WARN 信样例过闸断言=exit 0+stderr 留痕·BLOCK 样例=exit 2 不变·双案断言）+毕报。

## 使用依据

- COS 交单 01:06（CEO 三令②A·BOD 诊断承录）
- 主检出 d47-timestamp-gate.mjs L21/L206-207 直读+wrapper 三副本 status 实锚+board staged diff 直读（11-22 修复内容实锚）
