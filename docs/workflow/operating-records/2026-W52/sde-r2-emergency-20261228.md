---
sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-r2-emergency-20261228.md
syncMode: 随卷快照
lastSyncedAt: 2026-12-27T20:24:03Z
executor: SDE（小布）
order: COS 应急分诊（R2 04:10 拍席灭态·CTO 三断言·恢复优先+回核随办）
---

# R2 首拍席灭应急卷（SG 复活+回核 v4+RHY 独立灾害发现）

## 一、应急恢复读数（①拉起毕）

- **SG 14/14 席全活**（04:40 复核·值班连续性恢复）：
  - cto/coo/cpo/cso/cao/cfo/cho/cmo=**watchdogd 04:15 自拉**（sg 现役保活面·值班中断窗 ≈5min 实测后自愈）
  - cso/fsd/pm=本席 resume 形复验（pid 143062/143408/143757·与 watchdog 拉起叠加无害——resume launch 撞 duplicate-session 静默败·活体=watchdog 形）
  - cos exempt+ste/rdt/sde=TERM-not-free 后存活/自拉态（fresh 守卫验证拍全跳=正确行为）
- **本席应急动作勘误自纠**：COS 急件初判本席误锚 RHY 面复活（14 席 -n 冷启·见 §三独立灾害）——SG 六席灭态实际由 watchdogd 04:15 自拉覆盖·本席 RHY 动作=独立灾害应对（非本件主目标·歪打正着发现 §三）

## 二、②回核毕+修复形 v4（已部署 sg·备份 v3 留）

**根因定谳**（今日 04:10 拍尸检 log）：TERM 发出→**16s 宽限不足**（大 transcript flush 面 300MB 级席>16s）→判 TERM-not-free→**跳过重拉**→进程延后死=既不轮换也不保活（COS/CTO 判读成立）·九席 TERM-not-free 记录在 log·六席灭=CTO 三断言窗内 watchdogd 未及拉起的时隙。

**v4 修复形**（/srv/fleet/seat-rotate.sh·备份 .bak-v3）：
1. TERM 宽限 16s→**60s**（30×2s·大 flush 面覆盖）
2. 宽限后仍活→**KILL 升级**（确定性·seat 面非 daemon pidfile 族·D-03 不涉）
3. **必重拉**（TERM-not-free 跳过分支删除——任何确认死态必跟重拉）
4. 重拉后 **pane 验活**（tmux list-panes dead=0+cmd=claude 断言）·败→**-n 冷启兜底**（resume picker/dead 面·rhy 复活教训通用化）

## 三、RHY 独立灾害发现（新案·候查）

- 应急误锚 RHY 面时实勘：**rhy 席族+tmux server+transcripts 全灭**（/home/fleet/.claude/projects/-srv-fleet-TriMetaverse 目录不存在——昨日 11:59 检视时在位·灭点窗=12-27 11:59 后某时）
- 本席应急复活=14 席 **-n 冷启形**（resume 不可得·联合案 fallback 正形 §1194 先例）·纯净 env server 形（TABLET 凭据泄漏防入·settings 承载认证）——**rhy 席上下文损失=实损失**（transcripts 灭·无 fade 快照）
- **候选因候查**（非本卷定谳）：rhy 侧何进程/何窗清扫了 projects 目录——TriRMC daemon cron 七 job 面（lg099/dem009 门检类）候排查·候授权后查

## 四、timer 与下拍

- sg seat-rotate.timer **保持 active**（12-29 04:10 下拍·v4 首实轮验证拍）
- 本席手动验证拍（04:23）：全席 fresh 跳=守卫正确（watchdog 04:15 拉起席<24h 全 fresh ✓）——v4 rotate 路径候 12-29 自然拍实轮验证
- R2 读数五项（CHO 签认位）随 12-29 拍+采集拍走（08:03 拍今日 R2 实况=失败卷 448481b06 已录·补拍 12-28 04:10 失败见本卷根因）

## 五、答 COS 两件（速报线）

- ①拉起毕读数=本卷 §一（14/14·值班连续性恢复·中断窗≈5min）
- ②回核毕=本卷 §二 v4 形+复验计划（12-29 自然拍实轮·三断言随录）——修复已部署非候窗（备份可回滚）
