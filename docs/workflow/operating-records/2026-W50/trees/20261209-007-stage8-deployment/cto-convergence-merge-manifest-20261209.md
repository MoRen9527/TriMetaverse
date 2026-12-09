# 判②收敛合并·清单卷（CTO 执行位·heyuan 线 91be38d × sg origin/dev 4dd2d90 合一·tsc 复探 7→0 确认形）

- date 现查: 2026-12-09 10:3x +0800（D-47）
- 执行人: CTO 小狄（判②收敛合并开工令承·CTO 执行位·DP-003 同形工序）
- 合并拓扑: heyuan 线 91be38d（ci(stage8) DP0 yml v5+heyuan 侧修·4 笔独有）× sg origin/dev 4dd2d90（FSD 收口+d7580f8 三错族清·独有）× merge-base 357852bf——**两线各缺对方修正实锚（前卷）**

## §一 · 合并执行读数

| 步 | 操作 | 读数 |
|---|---|---|
| 1 | `git merge origin/dev`（heyuan 检出 v12-sessionid-resolve@91be38d 面） | **零冲突合一**（6 文件干净 union：loop.ts 两 cast/charter_generator 类型窄化/round_runner 三面/server.app 一行/agent-interface 白盒 47 行/fade001 测试对表 4 行） |
| 2 | 合并后 HEAD | **8b02215**（merge commit·双亲=91be38d×4dd2d90 可溯） |
| 3 | **tsc 复探（判②核心确认形）** | `npx tsc --noEmit` 全仓=**0 错**（**7→0 确认形达成**——91be38d 面 7 错被两线修正并集清零） |

## §二 · 合并后树三面验证

1. **tsc 全仓 0 错** ✓（判②核心——heyuan 线 7 错×sg 线修正并集=零残留）；
2. **白盒套件**（round_runner+rollback_wiring+audit-journal 三文件）=heyuan 面跑速较 sg 慢（机器差），后台在途——读数随下信补（预期 31/31+44/44 族面既证）；heyuan 侧轮询见 suite 在途未毕（如实注·不阻塞清单卷）；
3. **8710 在役零扰**：daemon 进程（pid 165129·TRIRMC OS 面旧代）**未重启**——收敛合并=源码面/工作树面，运行面零触（部署重启=root 通道面另行）。

## §三 · 合并后链位

- heyuan 检出 HEAD=8b02215（合并 commit）——**部署基线候选**（dist rebuild from 合并树+restart=root 通道面候令）；
- sg origin/dev=4dd2d90（FSD 收口线）——**未含 heyuan 线 ci yml DP0 v5**（两线独有面：ci yml DP0 v5+heyuan 修 4 笔∈heyuan 线）——**推回 sg bare 候裁**（推 v12-sessionid-resolve 支·dev 合并=候令）；
- 零删改：91be38d 线 7 笔全档可溯（reflog/fsck 双锚）。

## §四 · 残面如实注

- heyuan 白盒在途读数=候补（套件慢跑如实注·机器差）；
- 8714 OS 面未起（起停案瞬态面照档）；
- oprec-sync-fade011 修笔验证=下拍读数（另线在途）。

## 使用依据

heyuan 检出合并实跑（零冲突 6 文件 union·8b02215 merge commit）；tsc 全仓复探 0 错实锚（判②核心确认形 7→0）；两线拓扑三锚（91be38d/4dd2d90/357852bf·互不含实测）；白盒在途套件后台跑；030 契约 v1 形；D-24/D-46/D-47。
