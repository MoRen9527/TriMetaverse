# SDE 部署卷五·0.9.3 两域推装（§1459/§1461 节拍·渲染三件发版）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W53/sde-093-two-domain-push-20261229.md
- **syncMode**: 落卷即真源（本文件）
- **lastSyncedAt**: 2026-12-29T02:43:47Z（date 现查·发版令 10:38+08→毕 10:43+08）
- **执行席**: m-sde（小布）
- **令源**: CTO 发版令（渲染三件验收 ACCEPTED·三轴全过 916/5 恒态·§1459/§1461 节拍·两域先行勘正照守）
- **构件**: TriRLC bump `11541951`（0.9.3 patch）→ trirlc-0.9.3.tgz（md5 `37e42f6db84b8bb4ccfd540abb6db50d`·build 清零 pack）·渲染三件=TriRLC 8cb786b+TriCompany 57598ec+TS7006 a469689 随批

## 一·双域四面验锚表

| 面 | 构件 | 验锚 |
|---|---|---|
| TABLET thc CLI | trirlc-0.9.3.tgz | 0.9.3 ✓·supreme 形 2·摘要特征 5·members 2·别名拒 ✓ |
| TABLET 渲染层 | 同上 | `--meeting --supreme` 尾段=「最近 20 条·卡片/摘要混合形」真形上机（[投递]卡片+摘要行·零 raw JSON）✓ |
| tcos server | TriCompany 57598ec（ff+BUILD_RC=0+active+healthz 200） | members 端点 200（count=3）·messages 200（closed 滤面在场·现库零 closed 全出 8 pending=无害验证） |
| tcos thc CLI | trirlc-0.9.3.tgz | 0.9.3 ✓·摘要特征 5（root env PATH 形装） |

## 二·施工坑如实

1. **worktree 新依赖子包 build**：8cb786b 新依赖 `@tricompany/protocol-adapter`（file:packages 仓内相对形）——worktree fresh install 后 TS2307×3=该子包 dist 未 build——正形=`npm run build --prefix packages/protocol-adapter` 后全链 build 清零；主仓语境无感（主仓已 build）·TOS/装端零影响（cli 面零运行时依赖）
2. **冒烟 env 注入纪律**：TABLET 首冒烟 401=冒烟形漏显式 token 注入（宿主进程快照无键）——显式 `export THC_TOS_TOKEN=$(powershell 读注册表)` 后即通——**冒烟必显式注入**（同昨日正形·教训随卷）
3. 管道吞码三犯自纠见取证卷 §五（recon 复跑假读）

## 三·CEO 复测锚（在线等测）

- TABLET 新开终端 `thc --meeting --supreme`=尾段卡片/摘要混合形（20 条渲染）+入会两视图
- tcos 侧=members 端点+messages closed 滤面
- daemon 面照守：TriMLC 8713 零触（tcos.service restart=server 面发版组成照令·非 daemon 升级越面）

## 四·回滚态

- TABLET/tcos thc CLI=重装 ef13029（0.9.2·tgz 在档）即回滚
- tcos server=git revert 至 5d8dc75+rebuild+restart（先例形·三笔接线代补在链不丢）
