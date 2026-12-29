# SDE 部署卷六·T1 体验课壳件 tcos systemd 部署（判据①绿·判据②键卡点候）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W53/sde-t1-trial-deploy-20261229.md
- **syncMode**: 落卷即真源（本文件）
- **lastSyncedAt**: 2026-12-29T03:48:13Z（11:48:13+08·date 现查）
- **执行席**: m-sde（小布）
- **令源**: COO T1 部署窗派工令（台账 §2115·门+窗双毕 CTO ACCEPTED+STE PASS）+ CTO 部署窗准令（agent-core build 先行勘正版·两判据照守）
- **构件**: TriCompany tip `87cfbd1`（trial 六件 5413e7f+main 启动壳·BUILD_RC=0）

## 一·部署读数

- **trial.service 在役**：active·8720 LISTEN ✓（/etc/systemd/system/trial.service 随卷 1:1 落+两修正见三）
- env 配键：TRIAL_WEEKLY_RESET=CFO 供数卷 §一实锚值（明晨 0141 北京周重置·ISO 形）在役；TRIAL_LLM_API_KEY=注释形未配（卡点·缺省保守态先行照 CTO 准令）；TRIAL_QUOTA 缺省 3 次/访客（quota 端点实读 visitorQuota=3 ✓）
- public 静态面=build 链 cp 进 dist/src/trial/（tsc 不搬静态·构建配套注记候 FSD 卷）

## 二·判据①首启链冒烟（SDE 亲测·非作者手测）全绿

| 点 | 读数 |
|---|---|
| GET / | 200 len=6802（单页自涵闭环壳·CPO ①a 形） |
| GET /v1/trial/healthz | {ok:true, service:trial, version:t1} |
| GET /v1/trial/quota | {ok:true, visitorUsed:0, visitorQuota:3}（保守态） |
| POST /v1/trial/chat | llm_key_absent fail-closed 如实（配额判定链全通·通道面诚实闭门零假通） |

## 三·部署窗代补一件（候 FSD 复认·代补机制形）

- **根因实锚**：trial 五件=纯工厂库件（createTrialServer 导出·零 main 启动面）——卷内 ExecStart 直跑 trial-server.js=加载即静默 exit 0（毫秒退·journal「Deactivated successfully」循环·五轮单变量排查定谳——env/root/静态面全排除·源码定谳）
- **代补**：src/trial/main.ts 独立启动薄壳（87cfbd1·工厂实例化+listen 常驻·`listening on :8720` 活体实证·零侵入工厂件零第二事实源）+ExecStart 改指 main.js
- 配套：`cp -r src/trial/public dist/src/trial/`（静态面搬移注记候 FSD 卷）

## 四·判据②GLM cache wire 真勘=键卡点候（即报在卷）

- 卡点实锚：TRIAL_LLM_API_KEY 实源不明（TOS 侧 GLM 键零存档·CFO 供数卷=护栏值面非 API 键·STE 卷名面零值·D-46 照守）
- 纪律红线嫌疑即报：现役席位 GLM 键复用=外部流量烧席位池违保命池纪律嫌疑——不擅配
- 候示两形：①GLM 专项部署键发（体验课独立键·保命池隔离正形）②键源指认（server-side 注入零值面）
- 键到即补：env 注入→restart→chat 真通道→usage wire cached 分列字段名实勘（转 FSD 候认·STE 债①销证位）

## 五·使用依据

FSD T1 毕报卷（6f014ec40·systemd 形+配键两枚+构建前置注）·CFO 供数卷（1dbe424a1·硬顶值面+weekly_reset 实锚）·STE 复核卷（9e69a5270·配键名面+债①承录）·CTO 准令（agent-core build 先行勘正）· trial 源码实勘（route 面三端点/工厂零 main 面）
