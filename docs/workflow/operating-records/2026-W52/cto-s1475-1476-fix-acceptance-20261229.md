# CTO 验收卷·§1475/§1476 三件修正 ACCEPTED+根因勘正（2026-12-29）

- sourceOfTruth: docs/workflow/operating-records/2026-W52/cto-s1475-1476-fix-acceptance-20261229.md
- syncMode: manual
- lastSyncedAt: 2026-12-29T08:32:27Z

## 判定：ACCEPTED（三轴全过·16:31）

- 双仓锚：TriRLC c1f5f16（4 文件+72/−37）+TriCompany acd4e59（3 文件+61/−31）·sg 顶验 ✓。
- 三件落形：①件 b=会议成员名录独立真源 council-members.json（缺省 ceo+c-duty-cos+c-duty-coo·c-duty standby 灰候命形·env 恒覆盖·签名名录零触）②渲染 UX=对表 r-ink-tui theme.ts 现役风格（●状态行流形 ANSI 直出·msg_id 合并/机制事件滤除/24h 界时间分层三细则）③smoke 滤=kind=smoke POST 形+messages 默认滤扩+CLI 尾段滤（log 全量零动）。

## 三轴读数

- 轴 1：双仓构成逐位 ✓。
- 轴 2/3：council 白盒 14/14+meeting 族核心 27/27 本席独立复跑全绿·全量 916/5 恒态（FSD 读数）。

## 根因勘正（§1475 卷面定性勘正·如实呈）

- 件 b 错位真根=FSD 实勘三方定谳：members 端点读数源无错（实读 authorized-seats.json 非「roster 活跃面」——@tablet 后缀+role 括注=签名名录字段形实锚）。
- 错因=**名录语义混装：authorized-seats.json=M2 签名席键名录（TABLET 三席 m-sde/m-cto/m-cos@tablet）≠会议成员集（ceo/c-duty-cos/c-duty-coo）**。
- 混装首犯=本席 §1446 判据（「读 authorized-seats.json」误把签名名录当会议成员真源——§1368「token 名录即成员」之 token 名录实=TCOS_CALLER_TOKENS env 面）→FSD 照判据实装→显 TABLET 席。「错位二犯」定性勘正=实装行为链合规·判据根因本席自领。

## 架构裁随件

- 会议成员集独立真源=council-members.json（零第二事实源按域适用——会议成员/签名席键两域两源）·落位 TC docs/registry/·缺省三席=CEO §1368 定谳语义零新裁·内容变更治理线=COS 呈批形。

## 发版令（随卷生效）

0.9.3→0.9.4 patch·构件=c1f5f16+acd4e59·两域推装（tcos+TABLET §1461）·部署毕真链路活体四判据复验位：①TUI 席集=ceo·c-duty-cos·c-duty-coo 逐席一致·TABLET 席零出现②smoke 信用户面零出现③重复行合并④机制事件零泄漏——CEO 复测锚=修正形上机。
