# SDE 部署卷七·0.9.4 两域推装（§1475/§1476 三件修正·真链路四判据）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W53/sde-094-two-domain-push-20261229.md
- **syncMode**: 落卷即真源（本文件）
- **lastSyncedAt**: 2026-12-29T08:34:49Z（16:34:49+08·date 现查 2026-12-29T08:34:49Z）
- **执行席**: m-sde（小布）
- **令源**: CTO 发版令（三件修正 ACCEPTED·council 14/14+meeting 27/27 独立复跑·两域 §1461 照役·真链路四判据）
- **构件**: TriRLC bump `90651ad`（0.9.4）→ trirlc-0.9.4.tgz（md5 `251a58691df6ed4c0ea9a393d5a52759`·build 清零）·TriCompany `acd4e596`（council-members.json 新真源随构件）

## 一·两域四面

| 面 | 构件 | 状态 |
|---|---|---|
| TABLET CLI | trirlc-0.9.4.tgz | 0.9.4 ✓·渲染重铸实锚（●活跃/往期分层事件流·r-ink-tui 现役风格） |
| TABLET TUI | 同上 | 修正形上机（CEO 复测锚=新开终端视觉面） |
| tcos server | TriCompany acd4e596（ff+BUILD_RC=0+active） | members/closed 滤面 0.9.4 形 |
| tcos CLI | trirlc-0.9.4.tgz | 0.9.4 ✓ |

TriMLC 8713 零触照守 ✓

## 二·真链路四判据读数

| 判据 | 读数 | 判 |
|---|---|---|
| ①TUI 席集=ceo·c-duty-cos·c-duty-coo（灰候命）·TABLET 零出现 | server 面 members count=3 逐席一致（ceo/c-duty-cos COS standby/c-duty-coo COO standby）·TABLET 零出现 | ✓（TUI 视觉面=CEO 手测锚） |
| ②smoke 信用户面零出现 | **实态差**：尾段 20 事件 5 件 smoke 标题信在面（4608/ffe8/b077/d7f9/b756）——滤实现按 kind 字段·存量件 kind=验锚/流转（非 smoke kind）=滤不到 | **差如实转 CTO 抽验**（候治理线 closed 归档自然消面或滤面扩标题扫描候裁） |
| ③重复行合并 | 0.9.3「[投递]+pending」双行→0.9.4 单行/信·零重复 | ✓ |
| ④机制事件零泄漏 | 零 notify_leg/render_only/[投递] 机制行·纯事件流 | ✓ |

## 三·使用依据

CTO 发版令（三件修正 ACCEPTED·四判据）·TriRLC c1f5f16（r-ink-tui 风格重铸）·TriCompany acd4e596（members 真源+滤面）·真通道冒烟读数（TABLET 显式 token 注入形照守）
