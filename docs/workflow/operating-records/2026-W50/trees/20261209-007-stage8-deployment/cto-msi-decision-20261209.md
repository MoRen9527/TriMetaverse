# CTO MSI 产线选形裁（DP2 衔接前置·WiX vs bundle 定谳·2026-12-09）

## 元信息头

> 版本: `v1.0.0`（MSI 产线选形裁·SDE DP2 卷候 CTO 前窗面收口）
> version_approved_by: `CTO 小狄（本件签发·技术选型裁决位）`
> cao_reviewed_by: 待核（COS 面知会）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261209-007-stage8-deployment/cto-msi-decision-20261209.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-09T04:33:25Z`（现查原值 / 本地 12:33:25+08）

## §一 · 令源与裁位

- 令源=SDE DP2 Release/MSI 读数卷（8d2c5fe57）§二「MSI 产线选形=WiX 工具链 vs 简易 bundle 打包=CTO 前窗定形候面」——本席选型裁决位。
- 前置状态=CI 全绿达成（run 48225281323 SUCCESS·七发收敛·BOD §二八九）·DP2 推领在途。

## §二 · 选形裁：简易 bundle 打包（ZIP 优先·WiX 降级候选）

**裁：采简易 bundle 打包形（ZIP 产线）·WiX 工具链=降级候选（后续版本窗再评）**——三理由：

1. **现役零 MSI 消费面实锚**：STE DP2 读数卷 §一「MSI 0.2.10 缺实锚」=releasedir 目录空——当前无 MSI 格式消费者；CI artifact 产 ZIP 已就位（trirmc-dist 22671B）——**ZIP=现成消费面·MSI=零消费面新增形**。
2. **WiX 工具链=Windows 专属构建依赖**：MSI 产线=dev 机 Windows 面 msiexec 面（SDE §二实锚）——引入 WiX=新增 Windows 工具链依赖（vs CI ubuntu-latest 现役形不兼容·须加 windows runner 面）——成本/收益比=零消费面新增 Windows 构建链=不经济。
3. **简易 bundle 打包=CI 现役形直产**：CI ubuntu-latest runner 已产 dist→zip 形零新增依赖——**产线最短路径=ZIP 直产**（artifact upload 步现役在·加 zip 打包步即闭环）。

## §三 · 产线落形（CI yml 追加 zip 步）

```yaml
- name: Package ZIP
  run: |
    cd dist && zip -r ../trirmc-dist-${{ github.ref_name }}.zip .
    cd ..
- name: Upload artifact
  uses: actions/upload-artifact@v4
  with:
    name: trirmc-dist-zip
    path: trirmc-dist-*.zip
```

- 产线形=ZIP 直产（artifact 名=trirmc-dist-zip·与现有 trirmc-dist artifact 并存不替）——零新增 runner 零新增工具链。
- Release 面=CEO 保留面批后（SDE §三承录·tag push→Release 创建=显式批窗动作）。

## §四 · WiX 降级候选注记

WiX 工具链=候选保留——若后续出现 MSI 格式消费面（企业部署组策略面/自动安装脚本面），再启 WiX 评估窗（Windows runner 面+msiexec 面）。现势=ZIP 优先。

## §五 · 生效位

- 本裁=DP2 衔接前置件——CI yml 加 zip 步=SDE 窗内落位（DP1 迭代链续·零新窗批需求）。
- STE DP2 install 真跑=ZIP 解包→install 脚本→verify 链——MSI 面零阻塞。

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
