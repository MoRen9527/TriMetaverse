# FSD 施工收口卷 · TD-024 两面四域标准键改造（READY_FOR_REVIEW）

- author: FSD 小全（m-fsd）
- 令源: CTO 派工单 cto-td024-dispatch-20261215.md（CEO 2026-12-15 21:24 统一批三裁全批）+方案卷 rdt-two-plane-four-domain-naming-defect-plan-20261215.md（894a67f80）
- 接令回执: 2026-12-15 21:31（D-15·hook 时点）→本卷落卷 2026-12-15T13:58:26Z / 21:58:26+0800（date 现查原值）
- 落卷时刻: 2026-12-15T13:54:21Z / 21:54:21+0800（date 现查原值）
- 状态: `ready-for-review`（CTO DEM-024 审批合入→STE 验→SDE release 窗）

## 一、版本提审五要素（DEM-024·返修后重发 2026-12-15T14:09:37Z）

- **分支**: `td024-two-plane-four-domain-keys`（TriCompany 仓·本地分支·未推远端——禁直推 dev，合入走 CTO 审批）
- **tip**: `3377d26fa6e7893917d2e2814ebbf90813e0d65d`（短 SHA 3377d26·同分支续笔两笔=1a4905f 首笔+3377d26 返修笔）
- **base**: `f1e630a`（本地 dev HEAD·含 CAO P1 术语正身 89b9ad8/f1e630a 与 RDT P4 培训 68009f3 先行批；与 origin/dev 的 merge-base=11434a8=上一 release 构建位）
- **diffstat**: 25 files changed, +601/−106（base→tip 累计；src/os 9 文件〔含新增 auth-keys.ts〕·test 12 文件〔含新增 td024 白盒案 361 行〕·docs/engineering 4 卷）
- **selftest**（返修后重跑·批次锚=下方落卷时刻现查值）: mjs 轨 `TCOS_COMPANY_ROOT="D:/Code/ai/TriCompany" node --test test/os/*.test.mjs test/os/relay/*.test.mjs` → **153/153 pass 0 fail**（改前基线同命令 142/142 全绿·新增 11 案全过）；tsx 轨 `npx tsx --test test/*.test.ts` → 11/21 pass·10 fail **与改前基线完全同谱**（n3b-dual-run+RCS CSD-01..03/04/05/07+A-N2 锚 1/2/5/6/7——链驱动/双跑集成族环境依赖既有红·独立复跑归因非转抄·零新增失败）；`npx tsc -p tsconfig.json` rc=0（dist 同步构建）
- **journal 摘要**: 续笔两笔——1a4905f 承载 §一 A/B/C/D 全部码面+测试+P3 四卷·3377d26 承载 FREEZE 返修三点（§〇）；施工读数与例外清单见本卷 §三/§四

## 〇、FREEZE 返修段（CTO 裁决卷 cto-td024-review-verdict-20261215.md·208b64f3d）

- **阻断缺陷定谳**: auth-keys.ts DAEMON_KEY_ALIASES.trirlc 现值 'mlc' 错（TriRLC 主控名键被归一到 TriMLC 域=域身份错挂）——**FSD 映射笔误·如实认账**；且 TD024-09 只测 trirmc 未兜 trirlc/trimlc/r-local 方向=案盲区属实。
- **trirlc 归一依据段（裁决卷 §二证据链收录·返修落码依据）**: ①字面唯一读法 trirlc=TriRLC——与 trirmc→rmc／trimmc→mmc 完全同构（tri+域短名）；②现役探针对表 scripts/ops/liveness-probes.ps1 L84-85——trirlc=8711（TriRLC）·trimlc=8713（TriMLC）·主控名族含独立 trimlc 键恰证 trirlc≠mlc；③env 现值实勘（TOS /srv/fleet/tcos-env/tcos.env 键名面零值面）daemon 表=trirmc/trimmc/r-local/trirlc 四键无 trimlc；④RLC/MLC 两仓 grep 无 daemon 上报实现（DEM-035 阶段 1/2 候窗）=零行为证据·归一只认字面+同构。附注随录：若 env trirlc token 实配 MLC=env 配置误——正解=SDE 键迁移窗 env 侧勘正（不迁就码内·兜底三律）。
- **修形三点落码**（返修笔 3377d26）: ①`trirlc: 'rlc'`+补 `trimlc: 'mlc'`（主控名族全量·DAEMON_KEY_ALIASES 现五条=trirmc/trimmc/trirlc/trimlc/r-local）；②TD024-09 补四旧键方向全归一断言+落痕域键双面断言（GET /v1/domains/heartbeat 读数=['mlc','rlc','rmc'] 全标准键+domains-heartbeat 落盘件零旧键字面量·store 正脸；heartbeatPath 注入缝随批防 cwd 污染）；③本卷依据段即本段。
- **门禁重跑**: tsc rc=0·mjs 153/153 全绿·tsx 与基线同谱（读数见 §一 selftest 行·重发五要素批现跑）。
- **release 窗**: CTO 裁定不变（STE 绿后 2026-12-16 凌晨·修正窗内完成窗照进）；SDE 窗增补注照裁决卷 §三.3（env daemon 表现值键族已录裁决卷 §二·键迁移窗含 trirlc token 对位核）。

## 二、施工面清单（照派工单 §一）

### A. D1 域键改造
1. `native-first-router.ts` inferTargetDomain：r-duty-*→**rmc** / r-*→**rlc** / m-duty-*→**mmc** / m-*→**mlc**；UNKNOWN_TARGET 显式拒形照守（rlc-/mlc- 遗留前缀拒照旧·禁回落）。
2. `cos-handles.ts` COS_HANDLE：键=标准四键 rmc/mmc/mlc/rlc；值不动（r-duty-cos/m-duty-cos/m-cos/r-cos）。
3. `seat-registry.ts`：Domain 类型（**os-central=TOS 自身键·裁定保留不动**）/DOMAIN_ORDER/desired 域表/observeDomain/domains 汇总全套标准键；L296 同号隧道注释段随批对表（机位语境机器名合法残留保留）。
4. 读入别名归一：`DOMAIN_KEY_ALIASES`（r-hy→rmc/r-local→rlc/m-sg→mmc/m-local→mlc·cos-handles 单源）——请求 target_domain 旧键先归一再比对（兼容窗内不断·错域报错携原始入参）；读面归一=GET /v1/dispatch/:msg_id・/v1/dispatch/journal・**/v1/tasks**（兄弟面防双口径·见 §五披露①）・/v1/seats・/v1/seats/summary（normalizeSeatPayloadDomains：domains 键/live[].domain/drift.missing）；写面只写新键；历史 journal append-only 落盘原文不改写（白盒断言 rawAfter==rawBefore）。

### B. D2 并修（CTO 裁：语义错位=行为缺陷）
- `isMDomain = mmc‖mlc`（原 mmc‖rmc 对 rmc 判直通/对 mlc 判翻译·两面各错一域）；cron-adapter.ts 注释与 `contracts/cron-unified.contract.json` CU-02 文案同批改「M 面（mmc/mlc）=直通形…R 面（rmc/rlc）=翻译形」；契约件增 `td024_amendment` 字段载勘正渊源（CTO 令文案改·可溯注不静默改契约）。

### C. D3 三表键重铸（同窗）
1. caller 表=派单权 5 席键 **ceo/m-duty-cos/r-duty-cos/r-cos/m-cos**：token 反查按原样键（唯一匹配=身份真源照守）·身份透出归一（bod→ceo〔转形预留：董事会成立前 bod 动作视为 CEO〕·dev→ceo〔借键形持有者=bod·dev 键退役〕·trimmc/trirlc 主控名键窗内如实透出不发明席身份）；交叉核对两側各归一后比对（窗内旧自报不误拒·冒充面断保持·多命中歧义拒照守）；中继 `resolveCallerIdentity` 镜像同形对表。
2. daemon 表=4 域键 **mmc/mlc/rmc/rlc**（trirmc/trimmc/r-local/trirlc 别名归一·心跳落痕/读数写面只出标准键）。
3. board 身份表=**ceo（bod 动作入此身份）+四域 COS**；bod kind=机制面保留（relay 写面门照旧）；TriMLC 侧 bod 暂态预留注记（board-store 注释+unified-bod-m4 §五·不建席不迁移）。
4. token 迁移窗：env 侧新旧键并存双读≥1 release 窗——**窗控=env 旧键条目存在性**（查表按原样键·旧键条目在=窗内通；SDE 随下一 release 窗清=窗闭·旧键自然 401 拒）；只写新键；tcos.env 键名盘点+迁移执行=SDE 窗（值面零出机）。

### D. 测试同批
- 11 命中文件同批标准键：b1-writeauth/b2-report-channel/b5-supervision-ops/board-store/native-first-router/relay·w3-dispatch-ws/seat-registry/ste-w2-t1-t06-independent/ste-x4-t13-t14-independent/task-supervisor/workflow-plane。
- 新案 `td024-two-plane-four-domain.test.mjs` 11 案：TD024-01 标准键推断+UNKNOWN_TARGET 照守／02 COS_HANDLE 四键+别名表完整／03 读入归一+写面新键+真错域仍拒／04 旧行读面归一+落盘原文零改写断言／05 seats 读面归一（纯函数不改写入参）／06 D2 修后语义 mmc·mlc 直通 translateFn 不触+rmc 翻译+rlc 缺省 _translate_pending／07 caller ceo 新键写面通+身份落痕=ceo／08 dev/bod 双读窗→归一 ceo+旧自报不误拒+冒充 403+多命中 401+窗闭 401+trirlc 透出／09 daemon 双读窗→落痕 rmc+窗闭 401／10 board=ceo+四域 COS 决议流+bod kind relay 门／11 中继镜像归一。

## 三、验收门自检读数（§二·STE 独立复核前自证）

- **门①**：src/os grep `r-hy|r-local|m-sg|m-local` = **8 命中·例外清单逐条**：
  | # | 位置 | 性质 |
  |---|---|---|
  | 1-4 | cos-handles.ts L27-30 DOMAIN_KEY_ALIASES 四行 | 别名映射表正身（功能本体·读入归一必需字面量） |
  | 5 | auth-keys.ts L25 DAEMON_KEY_ALIASES 'r-local' 条目 | 同上（daemon 侧归一表） |
  | 6-8 | cos-handles.ts L7·auth-keys.ts L21·native-first-router.ts L72 注释 | 归一机制说明性指涉（非域键使用面） |
  零域键使用面残留；机位语境注释（河源 TriRMC 8710/TriRLC 8711 等）零旧键字面量。
- **门②**：/v1/seats domains 键=标准四键——seat-registry 本形只产新键+读面 normalizeSeatPayloadDomains 兜底（TD024-05 白盒在链）；release 后活体读数=SDE 窗（门④）。
- **门③**：全回归绿读数见五要素 selftest 行（mjs 153/153·tsx 与基线同谱）。
- **门④⑤**：TOS release 后活体+D3 新键鉴权实测=STE/SDE release 窗（本卷只备白盒+窗控形）。

## 四、技术债标记（如实）

1. **旧键字面量例外残留**：别名表正身 5 行+注释 3 行（§三门①清单）——别名兼容窗退役时随窗清（cos-handles DOMAIN_KEY_ALIASES+auth-keys DAEMON_KEY_ALIASES 两表即退役点·下一 release 窗后评估删除）。
2. **tsx 轨 10 案既有红**：链驱动/双跑集成族环境依赖（改前已红·非本批引入）——归属既tech-debt 台账域外·如实记录不掩盖。
3. **relay-server.ts 零触现役注**：本批仅 resolveCallerIdentity 镜像对表（identity 归一）——relay 激活候 M-6 合包窗（原注照守）；若合包窗先于旧键窗闭，relay 面旧键语义与本批一致无分叉。
4. **别名窗寿终机制**：窗控=env 条目存在性·代码无 kill-switch——SDE env 清键即窗闭；若 env 清键滞后于「≥1 release 窗」上限，无机械强拆（如实标记·候 SDE 窗纪律执行）。

## 五、决策与披露（候 CTO/STE 核）

1. **/v1/tasks 归入读面归一**：派工单点名四面（dispatch/:id・journal・seats・summary）外，/v1/tasks 同读 dispatchJournal.list 同数据——不归一=同 journal 双键口径并发；已随批归一并披露（越点名面半步·防键名泄漏面）。
2. **b6-fabric-security trirlc 案保留不动**：该案现役消费「主控名键窗内如实透出」语义（from_caller=trirlc 断言）——恰成 D3 透出行为现役消费面；新案 TD024-08 补 trirlc 透出断言同语义。未改 b6（不在 11 命中清单·语义正确）。
3. **CU-02 契约件勘正形**：CTO 令文案改照改+`td024_amendment` 字段载渊源（不静默改已签契约文本）。
4. **scripts 9 件未触**：SDE 线（派工单 §四）；tcos.env 键迁移=SDE 窗。

## 六、next_agent

CTO（DEM-024 审批合入 dev·release 窗裁定）→ STE（§二门①②③独立复核+④⑤release 窗执行）→ SDE（scripts 9 件+tcos.env 键迁移窗+release 部署+活体支持）→ 毕报回 BOD（抄 COS）。

## 使用依据

- CTO 派工单：`docs/workflow/operating-records/2026-W51/trees/20261215-td024-two-plane-four-domain-rename/cto-td024-dispatch-20261215.md`（c4cc4ab82）
- 方案卷：`docs/workflow/operating-records/2026-W51/rdt-two-plane-four-domain-naming-defect-plan-20261215.md`（894a67f80·码面实勘清单）
- 码面：TriCompany dev@f1e630a 实勘（src/os 27 文件+test/os+docs/engineering+scripts grep 全量）·施工分支 tip=1a4905f
- 先例形：relay-server.ts ceo 键先例（方案卷 D3 段）·TC-F6/W1-5① 鉴权判据（b1-writeauth 判据正身卷）
