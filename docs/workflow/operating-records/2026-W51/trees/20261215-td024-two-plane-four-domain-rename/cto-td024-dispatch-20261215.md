# CTO 派工单 · TD-024 两面四域域名标准键改造（P2+D2+D3 同窗）

- 令源: BOD 批令派工（CEO 2026-12-15 21:24 统一批·三裁全批·看到即派工）+D3 增补承前信（CEO 21:12 增·21:24 覆盖全卷同窗）
- 方案卷: docs/workflow/operating-records/2026-W51/rdt-two-plane-four-domain-naming-defect-plan-20261215.md（894a67f80·含码面实勘清单）
- 性质: CTO 派工单（本席零自施——FSD 施工→STE 验→CTO 审批合入 DEM-024）
- 标准口径（CEO 令·全窗锚）: M 面=Tri-Meta（元虚拟·TriMMC+TriMLC）/R 面=Tri-Reality（元现实·TriRMC+TriRLC）；四域键=mmc/mlc/rmc/rlc；机器名只准机位语境，禁代域名
- 落卷时刻: 2026-12-15T13:30:43Z / 21:30:44+0800（date 现查原值）

## 一、施工范围（FSD 主刀）

### A. D1 域键改造（方案卷 P2 ①-④）

1. src/os/native-first-router.ts inferTargetDomain：四域返回改标准键——r-duty-*→rmc / r-*→rlc / m-duty-*→mmc / m-*→mlc；UNKNOWN_TARGET 显式拒形照守（禁回落）。
2. src/os/cos-handles.ts COS_HANDLE：键换标准四键（rmc/mmc/mlc/rlc）；值=对应域 COS 席不动（r-duty-cos/m-duty-cos/m-cos/r-cos）。
3. src/os/seat-registry.ts：Domain 类型（L12 现含 os-central——注 os-central 为 TOS 自身键·不在四域标准键内，裁定=保留不动，只清四域机器名键）/DOMAIN_ORDER/desired 域表/observeDomain 入参/domains 汇总/observe 读面（L296 同号隧道注释段随批对表）全套换标准键。
4. 读入别名归一：r-hy→rmc / r-local→rlc / m-sg→mmc / m-local→mlc；历史 journal append-only 不改写，读面归一（GET /v1/dispatch/:msg_id、/v1/dispatch/journal、/v1/seats、/v1/seats/summary）；写面只写新键。

### B. D2 并修（本席裁定：语义错位=行为缺陷）

- 裁定判据：①cron-adapter.ts L45 注释自述直通判据=「agent-core 形即本地形·零翻译」——判据是域的 cron job 本形是否即 agent-core 统一形，属面属（M/R 码族）非服务域/本地域层级；②M 面 TriMMC/TriMLC 同出 agent-core 码族=本形即统一形，R 面 TriRMC/TriRLC=R 面码族须翻译；③CU-02 六则细则（schedule 翻译/回读映射/字段拆分/白名单门/systemPrompt 范围外）全为 R 面翻译设计——对表会定稿意图=按面属分；④现码 isMDomain=mmc‖rmc 对 rmc（R 面）判直通、对 mlc（M 面）判翻译，两面各错一域=行为缺陷非文案错位。
- 修形：isMDomain=mmc‖mlc；cron-adapter.ts L45 注释改「M 面（mmc/mlc）=直通形…R 面（rmc/rlc）=翻译形」；contracts/cron-unified.contract.json L53 CU-02 文案同批改（M 面（mmc/mlc）/R 面（rmc/rlc））。
- 爆径现势：R 面翻译形未上线（translateFn 缺省 _translate_pending 候 feed d5c72f3c8）+POST /internal/v1/cron/orders 2026-12-15 方挂线、在途订单近零——修复窗安全，本窗并修不另开债。
- 附验：TriMLC 直通路径入活体验证（F-3 家族性三查——TriMMC/TriMLC addJob 行为分野在档，白盒+部署窗活体探针双验）。

### C. D3 三表键重铸（CEO 21:12 令·同窗）

1. caller 表 TCOS_CALLER_TOKENS：目标=派单权 5 席键 ceo/m-duty-cos/r-duty-cos/r-cos/m-cos——dev 键退役（git 仓名不进产品概念·「bod 借 dev 键形」身份错位同清）；bod 动作以 ceo 身份入表（董事会成立前 bod 动作视为 CEO·转形预留注）；trimmc/trirlc 主控名键退役（主控名不冒充调用方身份）。中继 ceo 键先例=relay-server.ts L7（token→seat 反查·唯一匹配=身份真源）。
2. daemon 表 TCOS_DAEMON_TOKENS：键换 4 域键 mmc/mlc/rmc/rlc（tri- 前缀与 r-local 混形同清·与 D1 同窗）。
3. board 表 board-store：成员构成=ceo（bod 动作入此身份）+四域 COS；kind='bod' relay 写面（board-store.ts L215-219）随批对表——bod kind 保留为机制面（董事会成立后动作视为董事会决议·转形预留），身份表按 ceo+四域 COS 立。
4. token 迁移窗+别名兼容：env 侧新旧键并存双读≥1 release 窗（只写新键）；旧键退役窗=下一 release 窗后随窗清；tcos.env 现值键名盘点+迁移执行=SDE 窗（值面零出机·只列键名）。
5. TriMLC 侧 bod 暂态→未来统一 TOS 设 bod：本窗只做预留注记（文档/注释），不建席不迁移（CEO 21:24 勘正同义：claude 宿主会话 TriMLC 侧=暂时位）。

### D. 测试同批（方案卷 P2 ⑥）

- test/os 11 个命中文件同批更新标准键+别名兼容白盒新案（旧键读入归一/历史 journal 旧行读面/写面只写新键/UNKNOWN_TARGET 显式拒照守/D2 修后语义mmc‖mlc/D3 三表新键+旧键双读窗）。

## 二、验收门（STE 验·CTO 复核）

1. src/os 域键面 grep r-hy|r-local|m-sg|m-local 归零——机位注释/URL 除外，例外清单逐条核（预期合法残留=机位语境注释如「河源 TriRMC 8710」同段机器名对表）。
2. GET /v1/seats domains 键=标准四键（mmc/mlc/rmc/rlc）。
3. 全回归绿（test/os 全量+既有套零回归）。
4. TOS release 后活体验证：/v1/seats 读面+dispatch 读面别名归一实探+TriMLC 直通探针（§B 附验）。
5. D3 面新键鉴权实测（ceo 新键写面通·旧 dev 键双读窗内仍通·窗后拒）。

## 三、边界（照令·禁越）

- TCOS_DAEMON_ROUTES 键=路由前缀（r-duty-/r-/m-duty-/m-）非域名，保留不动；文档口径不得称之为域名。
- token 键名（TCOS_TOKEN_RLC/TCOS_TOKEN_MLC 等）不在本债。
- API 读数键名变更走别名兼容≥1 release 窗。
- 历史 journal append-only 不改写。
- os-central 键保留（TOS 自身·非四域成员）；COS_HANDLE 值（席位名）不动。
- D3 本窗不建 bod 席不迁移 TriMLC 侧 bod（只预留注记）。

## 四、分工与窗

- FSD：§一 A/B/C/D 全部码面+测试（施工回执照 D-15·自测门禁随附）。
- STE：§二 验收（独立复核非转抄）。
- SDE：scripts 9 件（scripts/ 命中旧域键脚本随批改标准键）+tcos.env 键迁移窗执行+TOS release 部署+release 后活体支持。
- CTO：审批合入（DEM-024 五要素+独立门禁复核）+release 窗裁定（本条）+P3 文档归口（docs/engineering tcos-*.md 命中卷随批改标准口径——native-router-m2 L21/39/81·seat-registry-m1 L40/45-46·chat-headless-m45 L26-27·unified-bod-m4 L29-31/40-43 等，派 FSD 随批顺手带上；docs/registry/code-state.md 合入时本席随批）。
- 并行线知悉（非本单派工·归属各席照方案卷 P1/P4）：P1 术语正身=CAO（company-governance-state.md 〈四控制器统称术语〉两面定义+域标准代指键表+鉴权身份语义正身）；P4 培训四卷=RDT；W51 bod-tos-r-chain-survey 卷=BOD 归口。
- Release 窗（本席裁）：STE 绿后进 2026-12-16 凌晨低峰窗（本地 00:00-06:00·SDE 执行）；未齐顺延下一自然凌晨窗，不抢白昼窗（TOS=四域协调面·四域 COS 白昼在役）。回滚姿态：journal append-only+读面别名→回滚上一 release（11434a8 构建）安全零断链；env 双读窗内旧键仍通。

## 五、回执与毕报

- FSD 接令回执（D-15）→施工→完工回执（READY_FOR_REVIEW+五要素 branch/tip/base/diffstat/selftest）→本席 DEM-024 审批合入→STE 验→SDE release 窗→毕报回 BOD（抄 COS）。

—— CTO 小狄（m-cto·TD-024 P2/D2/D3 派工·CEO 2026-12-15 21:24 统一批执行）
