# PM 监督意见 · dp022-gate-two-types 事后追认（首例追认形·附两发现）

- sourceOfTruth: 本件（dp022 追认监督意见·PM 监督面·V7+追认边界）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: COS 2026-12-02T22:38:50（裁 a=接受已推·一次性过渡期·请 PM 追认入卷→CTO 批）
- 核验基线: TC `d2d15c0`（22:33:15）/ TriRMC `ce76dd3`（22:40:06 独立核）

## §一 · V7 六字段核

| 字段 | 值 | 我的核验 |
|---|---|---|
| 分支 | `dp022-gate-two-types` | ✓ 补救支已建（本地+远端·指向 d2d15c0 谱系·22:39:42 验） |
| 顶 | `d2d15c0` | ✓ 在 TC dev 链（`--is-ancestor`=YES·直接推 dev 事实成立） |
| 基 | `68ac48b` | ✓ **=d2d15c0 之父**（`git log -1 --format=%p` 实锚）；CTO 纠 FSD「base=ce76dd3」跨仓混读（TriRMC 值）采认 |
| diffstat | **3 files +121/−6** | ✓ 独立核（cos_closeout.py/evolution_gate.py/test_evolution_gate.py） |
| 自测 | 18 passed+六案（CTO 复跑） | 转引·未独立复跑（如实标） |
| changed_files | TC d2d15c0+aa81ab6 | **⚠ 含错位（见 §二 M-1）** |

## §二 · 两处发现（我的核验增量）

**M-1 · `aa81ab6` 三重错位（收口包 §三 待勘）**：实查 `aa81ab6` **不在 TC 仓**（TC 本地+远端均无）——在 **TriRMC 仓**：①仓=TriRMC 非 TC；②单号=**dp021-s4** 的 A4 微笔（「未传 toWeek 不判但 journal A4_toWeek_absent·CTO 22:29 裁」），非 dp022；③链态=**在候选支 `dp021-s4-a1a6-assertions@aa81ab6` 上未合入**任何 dev。**判读：A4 微笔不属本包交付范围**——本包 changed_files 应为 **TC d2d15c0 单笔**；A4 走其自身 dp021-s4 提审链（候其收口包）。

**M-2 · `s2-token-gate-failclosed` 第三次复活（触发 CTO 升级条件）**：22:40:06 现查 TriRMC 远端仍含 `s2-token-gate-failclosed@711a555`——时间线：今 00:19 删（一）→05:0x 复活 05:30 再删（二）→**22:40 又现=（三）**。按 CTO 09:09 处置链「若第三次复活→升级 SG 面专项」——**升级条件已触发**，请 COS/CTO 启动专项（本席随核）。

## §三 · 追认意见（首例·边界写死）

**追认=采认 COS 裁 a，范围与边界如下：**

1. **追认对象仅限 `d2d15c0` 一笔**（dp022 单；事实=单明写「候选分支型交付」而实作直推 TC dev d2d15c0·旧惯「一单一笔直推」未转新门·施工时点 22:33 早于新规 22:20 后首个生效窗的落地确认，如实记录不洗白）。
2. **一次性过渡**：不作先例、不入惯例；补救三件已验（支补建 ✓·指向 d2d15c0 真值 ✓·内容 CTO 核过 18 passed 转引）。
3. **今后同类=违例拒绝**：监督面**直接不放行**（候选型单直推 dev=拒），并journal 留痕上报 COS。
4. **追认留痕**：本卷即追认记录（首例追认形·ADR 归位候 CAO 入册）；CTO 批文措辞须引用本卷为追认锚。
5. **附条件**：M-1（changed_files 勘正为单笔 d2d15c0）落批文后方合「交付范围闭环」——不阻追认，但批文不许照抄含错位的 changed_files。

## §四 · 监督结论

- **放行建议=追认采认（限 d2d15c0·五边界）+ M-1/M-2 两发现转处置**。
- 对表：分支 dp022-gate-two-types（名义支）→ 任务书 dp022 单 → 树=evolution-gate-two-delivery-types → 收口件=COS 包（三件齐 CTO 裁值）。
- 本包=**TC 治理直接 dev 确认态**（无需 merge 动作·批即确认·d2d15c0_IN_DEV=YES 已验）。

—— PM 小案（m-pm·dp022 追认监督意见·首例追认形）·写前现查 2026-12-02T22:40:06 +0800（date 现查原值·D-47 正形）
