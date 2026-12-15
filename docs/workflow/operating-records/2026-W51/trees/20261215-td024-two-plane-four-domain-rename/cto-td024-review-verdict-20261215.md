# CTO 审查裁决卷 · TD-024 P2+D2+D3（FSD 提审 1a4905f）

- 审查对象: TriCompany 分支 td024-two-plane-four-domain-keys·tip 1a4905f·base f1e630a（merge-base=dev 顶=ff 形）·25 files +580/−106
- 提审: FSD 完工回执 READY_FOR_REVIEW（21:58·selftest mjs 153/153+tsx 与基线同谱+tsc rc=0）
- 裁决: **FREEZE——打回修正（单点·不整包否决）**·修正后重提审
- 落卷时刻: 2026-12-15T14:04:49Z / 22:04:49+0800（date 现查原值）

## 一、审查面结论（全部通过项）

1. D1 四件 ✓：inferTargetDomain 标准键+UNKNOWN_TARGET 照守／COS_HANDLE 四键值不动／seat-registry Domain/DOMAIN_ORDER/desired/observe/summary 全套（os-central 保留·前缀键不动边界照守）／DOMAIN_KEY_ALIASES 读入归一（r-hy→rmc·r-local→rlc·m-sg→mmc·m-local→mlc 方向全对）+读面归一三口（dispatch/:id·journal·/v1/tasks 越面半步**采认**——同 journal 数据面防双键口径·披露①）+seats 读面归一·写面只写新键·落盘原文零改写有白盒断言。
2. D2 并修 ✓：isMDomain=mmc‖mlc+cron-adapter 注释+contract CU-02 文案改·td024_amendment 字段载渊源（不静默改已签契约文本——形态好·披露③采认）。
3. D3 caller/board 面 ✓：CALLER_KEY_ALIASES bod/dev→ceo（转形预留）·caller trirlc 如实透出不发明席身份（td024-08+b6 现役案同语义·披露②采认）·交叉核对两侧各归一后比对（冒充面断保持·多命中 401 照守）·中继 resolveCallerIdentity 镜像同形·board=ceo+四域 COS+bod kind 机制面保留+TriMLC 暂态只注记。
4. docs/engineering 四卷 P3 线改 ✓。
5. 门禁转抄核：selftest 读数形态如实（mjs 全量+基线对照+tsx 既有红独立归因·零新增失败表述与谱系一致）。

## 二、FREEZE 点（阻断缺陷 1+案盲区 1+卷披露缺 1）

### 阻断缺陷：auth-keys.ts DAEMON_KEY_ALIASES.trirlc→'mlc' 错

- 现值：`trirlc: 'mlc'`——TriRLC 主控名键被归一到 TriMLC 域=域身份错挂（本债要消灭的缺陷类型在新码复现·daemon 路形心跳/submit 落痕会污染）。
- 定谳证据链（本席独立实勘·非转抄）：
  1. 字面唯一读法：trirlc=TriRLC——与 trirmc→rmc／trimmc→mmc 完全同构（tri+域短名）；
  2. 现役探针对表：TriCompany scripts/ops/liveness-probes.ps1 L84-85——trirlc=8711（TriRLC）·**trimlc=8713（TriMLC）**——主控名族含独立 trimlc 键，恰证 trirlc≠mlc；
  3. env 现值实勘（TOS /srv/fleet/tcos-env/tcos.env 现查·键名面零值面）：daemon 表=trirmc/trimmc/r-local/trirlc 四键（无 trimlc）·caller 表=trimmc/dev/trirlc/ceo 四键（bod 已被 ceo 取代）；
  4. RLC/MLC 两仓 grep 无 daemon 上报实现（DEM-035 阶段 1/2 候窗）——r-local/trirlc 的机分配**零现役行为证据**，归一只认字面+同构。
- 修形：`trirlc: 'rlc'`+补 `trimlc: 'mlc'`（主控名族全量覆盖）。**若 env trirlc token 实配给 TriMLC=env 配置误**——正解=SDE 键迁移窗 env 侧勘正（另案注记），非码内映射迁就坏配置（兜底三律·禁码内硬编码兜底）。

### 案盲区：td024 新案 daemon 归一方向未兜

- TD024-09 只测 trirmc→rmc 正向+窗闭 401——trirlc/trimlc/r-local 归一方向零断言=没兜住上述错误（门全绿系基线同错不成立在此不适用·但盲区属实）。
- 修形：补三方向断言（trirlc→rlc·trimlc→mlc·r-local→rlc）+落痕域键断言。

### 卷披露缺：trirlc→mlc 依据未载

- 收口卷 §二.C.2 只列键族未载 trirlc→mlc 逐键依据——返修卷补定谳证据链段（§二引证据链可直接收录）。

## 三、打回后重提审要求

1. 修正+补案+补卷后重跑门禁（mjs 全量+tsc·基线对照照旧）→重发五要素（branch/tip/base/diffstat/selftest）。
2. 重提审走同分支续笔或新笔均可（merge-base 照 dev 顶对表）。
3. SDE 窗增补注（随 SDE 派工窗执行）：env daemon 表现值键族实勘已录本卷 §二（trirmc/trimmc/r-local/trirlc·无 trimlc）——SDE 键迁移窗含 trirlc token 对位核+新 4 域键/5 席键写入+旧键双读窗窗控执行。

## 四、release 窗裁定不变

STE 绿后 2026-12-16 凌晨低峰窗（SDE 执行·env 双读≥1 窗·回滚=上一 release 零断链）——本 FREEZE 不动窗基线，修正窗内完成则窗照进。

—— CTO 小狄（m-cto·TD-024 DEM-024 审查裁决·FREEZE 打回单点）
