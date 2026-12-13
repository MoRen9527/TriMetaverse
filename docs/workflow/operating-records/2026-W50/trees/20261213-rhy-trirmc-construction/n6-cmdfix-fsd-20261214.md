# N6 卷·weekly-plane-shift job cmd 空补正（FSD·树二 N6·雷钉四步+py38 决策+读回验）

- sourceOfTruth: 本卷（N6 扩项域·job 修复面·T1② 修形窗承+cmd 空实锚承）
- syncMode: write-time
- lastSyncedAt: 2026-12-13T18:51:50Z（+0800 2026-12-14 02:51:50）
- 施工形: store 面全程解析 edit（雷钉四步照守·落位≠生效）

## job 现状勘定（改前）

- job=9c81c7ec-ed76-4489-98c0-81c6601f541b（name=weekly-plane-shift）·enabled=true·**command=''（空实锚）**·sched=cron 50 23 星号星号 0 Asia/Shanghai
- lastError=「command exited with code 3: [shift_notify_fail] chain-fail alert sent (dual-address blocking)」（T1② 勘定形复锚——真败点=preflight 动态检查面 exit 3）
- state.lastRunAtMs=13 位 ms 数值时戳（换算=2026-12-14 23:50+08 **未来值疑**——字段语义面候勘注·lastRun 语义 vs nextRun 语义面·原值在 store 面可回查）
- jobs.json 结构=dict{jobs:{id:job}} 映射形（inner len=7）

## 雷钉四步施工实锚

1. **步① 改前备份**：jobs.json.bak-20261214-n6-cmd（10134B 回滚锚）。
2. **步② 全程解析 edit**：python load→cmd 补正→dump（**共享 JSON 账本写法纪律照守**——禁文本行插）+断言链（cmd 空才补·非空拒写）。
3. **步③ 验证（读回验）**：N6_CMD_FIX_OK·cmd_len=173·inner_jobs=7 零动·enabled/name 保·JSON 可解析。
4. **步④ 回退锚**：bak 文件（cp 还原即回退）。

## cmd 补正形（照修形 A 形）

    cd /srv/fleet/TriCompany-rc && python3 -m runtime.cognition.weekly_plane_shift_fade --operating-root /srv/fleet/TriCompany-rc/docs/workflow/operating-records --sync --notify

- weekly_plane_shift_fade.py=SDE 席 wrapper（CEO 2026-12-01 11:32:57 预裁授权·新增 wrapper 不覆写现役入口 weekly_plane_shift.py）——用法=python -m runtime.cognition.weekly_plane_shift_fade --operating-root abs路径 --sync --ref-date YYYY-MM-DD --boundary next|current --notify（参数名 plain 文形载）
- --notify=通知面活形（通知默认抑制·--notify 才发——job 真跑=通知活形）

## py38 决策随批

- **决策=3.12.3 现成形**（dnf py38 零需）：河源 python3=3.12.3 现成·weekly_plane_shift_fade.py=from __future__ annotations+zoneinfo try import（py3.9+ 形）——3.12.3 兼容实锚——py38 候选（dnf install python3.8）=零需销项。

## 落位≠生效照守

- edit=store 面落位（cron scheduler 活读 jobs.json——**下一次触发读新 cmd**）——**生效=周日 23:50 自然触发窗（2026-12-20 第 15 试拍）**
- degraded 清零验证=候触发后验（现态 healthz cron degraded:true consecutiveFailures=14 残留=正常形——清零=第 15 试毕验面）

## 使用依据

- COO 树二开工令（N6·cmd 空补正+py38 决策随批+degraded 清零验证）+T1② 修形定性卷（preflight exit 3 形）+修形 A 卷（TriCompany-rc 就绪形）+共享 JSON 账本写法纪律+雷钉四步

—— 小全（FSD·m-fsd）·落卷读数=2026-12-13T18:51:50Z（+0800 2026-12-14 02:51:50）
