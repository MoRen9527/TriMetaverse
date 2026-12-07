# DEM-025 身份验证一期实施任务书草案（v0.1·PM 起草·候 COS 汇总→CEO 批）

- sourceOfTruth: 本件（任务书草案；生效件以 COS 汇总编号+CEO 批件为准）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 2026-12-02 01:17 令（直立项·一期私钥/公钥+二期区块链）；12-06 周评审裁 in-progress→实施任务书编制（`2026-W50/cos-demand-review-agenda-20261206.md` §二 #7）；设计正身=`2026-W49/trees/auth-mechanism-design-20261202/pm-identity-verification-design-v0.1-20261202.md`（d84944e1d）

## §一 · 目标一句

一期交付「CEO 私钥签名授权信封+全席公钥验签」最小闭环：授权以签名信封为准入形；无签名件消费侧显式标 legacy 并报知（不阻断但弱态显式）。二期链上（prev_auth_hash 链锚+nonce 上链）只留字段不实施。

## §二 · 交付物 D1–D7

| 编号 | 交付物 | 内容 |
|---|---|---|
| D1 | 信封 schema 定稿 | 设计 §三 字段照采：auth_id/subject/action/scope{target,exclusions}/issued_at/expiry/nonce/prev_auth_hash/sig；JSON Schema 文件+字段说明 |
| D2 | 三工具 | keygen（私钥本地生成·600 权限·不出 CEO 机）/sign（CEO 侧）/verify（全席侧）——**Python 3.12·落 `TriCompany/scripts/ops/auth/`**（`keygen.py`/`sign.py`/`verify.py`+`_common.py`·CTO 粗判并入）；Ed25519=**`cryptography`**（pynacl 缺·openssl CLI 仅运维应急·禁入 verify 主链）；canonical JSON（键序固定·UTF-8·除 sig 字段全含）；verify **零重依赖 import**（gate 可直调） |
| D3 | 公钥入仓 | 公钥册入仓（建议位 `TriCompany/docs/authority/`·册位定谳候 CAO）——verify 以 `--keyring <pub.json>` 读取；私钥零入库 |
| D4 | nonce 登记表 | 消费即登记·重复消费拒（重放防护）——**一期=本地 JSONL journal（append）**·两机各一本自洽（CEO 机+河源·不跨机同步=一期边界明示）；消费行=`{nonce,doc_sha16,consumed_at,by}`；并发原子性=`O_APPEND` 单行原子写+**flock**（flock 内「读集合→append 消耗行→fsync」两段一步·禁 read-check only=TOCTOU）；量级上来再迁 daemon 存储（二期） |
| D5 | legacy 标注机制 | 无签名件消费侧输出 legacy 标记+报知路径+journal 落证 |
| D6 | 三席接入 | COS/PM/CTO 验签调用形——`python3 -m scripts.ops.auth.verify --file <path> --keyring <pub.json> --nonce-log <jsonl>`·**exit 0=pass／exit 2=deny**·stdout 单行 JSON（`ok/code/where/reading/expected` 五键）·日志仅 stderr；调用文档+各跑通一例 |
| D7 | 入册件 | CAO：纪律册条款+CompanyGovernanceRegistry「授权信封契约」事实条（候 CAO 铸） |

## §三 · 验收锚 A1–A8（逐条机械判）

- **A1 公钥可用**：仓内 authority_pub.pem 可解析（指纹复算=签发时核对值）；仓内私钥头零命中（负路径：私钥入库=红）。
- **A2 签验正路**：D2 工具对测试信封签名→verify 通过（exit 0+输出 verified）。
- **A3 篡改负路**：对 action/scope/issued_at/expiry/nonce 五字段各篡改一案→verify 全部拒（5/5）。
- **A4 expiry 负路**：过期信封→拒（拒因=expiry）。
- **A5 重放负路**：同 nonce 两次 verify→第二次拒（already_consumed）。
- **A6 scope 负路**：scope.target 不覆盖所提动作→拒（拒因=scope）。
- **A7 拒因五键**：任一拒案 stdout 单行 JSON=`{ok,code,where,reading,expected}`；code 枚举终形七码（`sig_invalid`/`key_unknown`/`nonce_reused`/`format_unknown`/`tool_fail`/`expired`/`scope_uncovered`·where 键域一一对应=`signature`/`keyring`/`nonce`/`format`/`tool`/`expiry`/`scope`）；`expired` 读数=`{expiry,now}`（判据 now>expiry）·`scope_uncovered` 读数=`{target,action}`（判据 target∉scope 或 action∉scope）；exit code 语义=0 pass／2 deny。
- **A8 legacy 案**：无 sig 件消费→输出 legacy 标记+journal 条目（案：模拟件一条）。
- **A9 verify 冒烟+禁项三**：干净解释器（`-I`·零 PYTHONPATH 假设）下 import/执行 verify 成功；依赖=标准库+`cryptography`、项目内模块 import=禁（`_common` 若同目录须 file-relative 自包含·或 verify 单文件自含）；a) 禁网络调用（全离线）b) 禁 subprocess（openssl CLI 不进链）c) stdout 仅最终 JSON 行（库调试输出→stderr）。
- **A10 nonce 并发负案**：并发双 verify 同一 nonce→仅一成功（flock 两段一步·TOCTOU 封锁）。
- **A11 私钥零打印**：keygen/sign 全过程 stdout/stderr/异常栈零密钥材料（`--quiet` 缺省）；扫描断言。

- 负路径案=**硬项**（任一红=任务书验收不通过）；正路案=通过基线。
- 验收执行=STE assurance（读卷+复算）；实现态走查=PM（对照设计 §二-§五 源对照）；终签归上层。

## §四 · 待 CEO 裁三件（继承设计 §八·12-06 评审未代裁）

1. **时间闸挂载单严/宽**：建议=**老路（口头+编号）+显式 legacy 标注落卷**（设计 §六 原建议：不阻断业务、不让未验证授权成默许先例）。
2. **公钥册位**：建议 `TriCompany/docs/authority/`（册位定谳归 CAO，本席出建议）。
3. **一期主体**：建议**只 CEO 单钥**（多主体/C-level 密钥=二期）。

## §五 · 执行序与分工

1. schema+D2 三工具（FSD·设计估半天级·落 `TriCompany/scripts/ops/auth/`·Python 3.12·Ed25519=`cryptography`）
2. 公钥入仓+三席接入（D3/D6·部署面 SDE 协助）
3. legacy 标注+journal（D5）
4. CAO 入册+Registry 事实条（D7）

- 分工：实现=FSD（技术形=CTO：语言/落点/依赖一句）；制度入册=CAO；任务书汇总/编号/生效=COS→CEO（生效=CEO 保留面）；PM=草案+验收锚+走查。
- 边界：不挂 hook（设计 §一 A 案否决照旧）；不改 D-47 时点闸本体；二期链上不上。

## §六 · 风险

- 私钥单点：CEO 机失守=全线伪签——缓解=轮换规程（新钥+旧签按 expiry 自然失效）+legacy 并存窗+验签 journal 审计。
- 依赖可用性：py 加密库环境（CTO 技术形核）。

## §七 · 生效与路由

- 本草案→COS 汇总（任务书编号+生效件）→CEO 批→挂周平面 face 路由→FSD 拾取施工。**批前零动工**。
- 待裁三件（§四）不阻断草案汇总；裁后入生效件。

## §八 · 收件注记（COS 2026-12-07 裁回·台账 2464）

- 汇总编号=`DEM-025 身份验证一期实施任务书 v1.0（草案汇总版）`；三待裁件（§四）随批呈 CEO 一并拍；册位定谳权=CAO。
- 批前零动工照守；候批期间已向 CTO 请技术形粗判——**回件已并入本卷 §二（D2/D3/D4/D6）与 §三（A7/A9-A11）**。
- **W-1 已闭**（CTO 定）：拒因枚举不并·增 `expired`／`scope_uncovered` 两码为**七码终形**（where 键域一一对应·读数键见 A7）；归并=「签名对但权限不足」误诊面、审计拆不开，故语义独立。

## §九 · 状态变更（CEO 令·暂缓）

- 2026-12-07T16:18:20+0800（闸代填）：CEO 令·DEM-025 **暂缓**（COS 转·即刻生效）——任务书**不批**·放回需求池；**批前零动工维持**；本卷**保留不撤**（存卷候池中再议）；补审流程改走「CEO 逐条审上周需求→批的才做需求说明书进 IPD→暂缓的留池」。
- 本席动作：停一切呈批催办；技术形粗判回件留卷（W-1 已闭·无需再追）；候池中再议。
- 池注记归属（COS 裁·台账 2470/2471）：池中「暂缓回池」状态=**CPO 面收口一并标**，本席不双写（O-1 同原则）；DEM-025 线双面闭环=本卷 §九+COS 台账。

—— PM 小案（m-pm·DEM-025 实施任务书草案 v0.1·周评审 #7 下一动作）·写前现查 2026-12-07T16:08:19+0800（闸代填·D-47 正形）
