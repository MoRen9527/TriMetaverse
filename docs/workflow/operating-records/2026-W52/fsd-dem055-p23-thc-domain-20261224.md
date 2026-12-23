# FSD 分件毕报 · DEM-055 批 1 P2.3 域配置单一来源——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-23T17:36:00Z（时刻现查·+08=2026-12-24 01:36）
- author: FSD 小全（m-fsd）
- 状态: `READY_FOR_REVIEW`（P2.1/P2.2 已 APPROVED · P2.3 毕 · P2.4 命名会话执行链接线接续）

## 一、落码（TriRLC `9a8141f`·2 files +155）

- **新 `src/cli/thc-domain.ts`**（域档唯一读取口·R18 防散写）：
  - 出厂内置形 `DEFAULT_DOMAIN_CONFIG`（v3 §三 三域常驻档照落：tos=编排开+dsh-acp 现役 / trirlc=thc-resident 14 席 / trirmc=dsh-headless 阶段① / trimmc·trimlc=daemon-only）·代码常量=零配置可用
  - 显式文件覆写（thc-domains.json）——**merge 语义**（显式域覆写出厂·未覆写域走出厂补全=部分覆写安全形）·file 源标 `source:'file'`
  - **schema fail-closed 校验五形**：schemaVersion 不符/缺 modifiedBy/缺 signedAt/seatProfile 非法/非 JSON——坏档回 builtin+warn 留痕
  - **谁改谁签（CTO 补充 b 照落）**：modifiedBy 必填+signedAt 必填·`THC_DOMAIN_CONFIG_SCHEMA_VERSION='1.0.0'` 版本位
  - readFile 注入形（纯函数可测·调用方传 fs 读形）

## 二、自测读数

- 新测 **3/3**（出厂五域全断言/显式覆写+merge 补全/坏档四形 fail-closed 回 builtin）
- check RC=0 · dist 重建毕

## 三、技术债务标记

- P2.4 命名会话执行链接线（thc→seat-sessions 拉起链·not-wired exit 2 翻转判据）接续——批 1 最后一枢。
- P3 读面段（model-config 端点+registry/journal HTTP 挂接）与 P2.4 码面独立可并行。

## 四、使用依据

v3 卷 §2.2/§三 · CTO 补充 b（schema 版本+谁改谁签）· 增补十六 flow 归口同调 · 批 1 工单 P2.3
