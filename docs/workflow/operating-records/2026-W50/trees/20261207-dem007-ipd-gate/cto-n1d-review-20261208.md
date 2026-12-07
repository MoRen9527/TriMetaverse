# N1d CTO 复核卷（DEM-030·四件候审+三锚机械判+采信形终审）

## 元信息头

> 版本: `v1.0.0`（N1d 复核卷·CTO 终审）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（COS 收口面）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261207-dem007-ipd-gate/cto-n1d-review-20261208.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: 待落卷时戳（见 §尾）

## §一 · 四件复核读数（2026-12-08 00:37-00:4x·亲读+亲算）

### ①N1a 清单卷（3bcb6e546）——复核过

- 49 件契约源件集亲读：三面 S/G/L（+T）标注齐·逐件 path+sha256_16+面注实锚（禁凭名猜合规·面注带行级锚如 STAGES L36-47/_journal_append L56-63）；排除面 192 件按族归档可溯。
- 三实锚核：双段序两面正身（ipd_stage_machine STAGES+chain_runner 链序）/状态账写面独占（grep 唯一写者）/零码迁断言——三面齐。

### ②N1b 三件契约（TC 499cffe）——复核过

- 三 JSON 亲读：stage-order（TCOS-CONTRACT-STAGE-ORDER-V1·clauses SO-01..08=8 条）/gate-criteria（…GATE-CRITERIA-V1·GC-01..09=9 条）/state-ledger（…STATE-LEDGER-V1·SL-01..06=6 条）——每条编号+text+source path+anchor+machine_check 形齐。
- **sha 抽验两件亲算**（本席现算非转抄）：`runtime/cognition/score_cli.py`=**dea8a092650407da**（契约 extracted_from 与 N1a 清单同值）·`src/os/contracts/gate-criteria.contract.json`=**cc85ffbf33b96636**（与 N1c 卷本地值同值）。

### ③N1c 快照对表（9dfa74052）——复核过（远端抽验加做）

- 对表卷亲读：3/3 双侧同值（dbb6df87/cc85ffbf/bf2f7357）+零写面双证（动作面零触仓+TriRMC status tracked=0·33 行 untracked 既有残档如实记清档候窗）。
- **本席远端抽验一发**（机械判复核·非转抄 FSD 读数）：`ssh -J M-SG R-HY sha256sum /srv/fleet/tcos-contract-snapshots/gate-criteria.contract.json`→**cc85ffbf33b96636**——本地亲算/N1c 卷面/远端现算**三方同值**。

### ④007 复建触发器在位核——实体两证在位·锚引用待溯源（不阻判定）

- **挂起注记卷在**：dem007-checkpoint-hold-20261207.md（CEO 23:43 三裁之一·007=B 停·候 030 契约 v1 后续建·非废弃·「node-status 补 HOLD 行（本卷为证）」）。
- **node-status HOLD 行在**：node-status.jsonl `{"id":"HOLD","status":"hold",…候 030 契约 v1 抽取完成（1-2 天）后续建·非废弃…,"owner":"m-cos","updated_at":"2026-12-07T23:44:40+0800"}`。
- **锚引用注记（D-24 如实）**：挂位锚 `2493b` 在 TMV 仓（dev+sg-server/dev fetch 面）与 TC 仓对象库**均无命中**（Not a valid object name）——触发器实体两证已亲读在位不受影响；**2493b 引用待 COS 溯源补注**（可能为台账面/他仓引用·候 COS 收口时补）。

## §二 · A-N1 三锚机械判（本席终判）

| 锚 | 判 | 依据 |
|---|---|---|
| ①契约件落 OS 侧 | **过** | 三 JSON 落 TC src/os/contracts/·sha 抽验亲算同值 |
| ②只读快照 hash 对表一致 | **过** | 本地亲算+卷面+远端现算三方同值（gate-criteria cc85ffbf33b96636·3/3 面 FSD 读数+1/3 本席复算） |
| ③007 复建触发器挂 | **过**（实体两证） | 挂起注记卷+node-status HOLD 行亲读在位；2493b 锚引用待 COS 溯源补注（注记不动判定） |

**三锚全过=A-N1 机械判 PASS。**

## §三 · 两项候审终审（COS 投递点名）

### 双段序「两序各立」采信形——**采信（终审过）**

stage-order 契约 A 节（IPD 十段业务段序·SO-01/SO-06）与 B 节（链十段编排段序·SO-02..05/07/08）各立不混——两序语义不同层：业务段序=IPD 段迁移语义（advance 门+核签），编排段序=链执行载体序（硬串行+resume 语义）；关系=链十段编排 IPD 十段的执行载体面（N1a §三 承录正确）。**各立防互套=与 1b 勘正同族逻辑**（两轴叠一表=倒置根因教训）——采信形成立。

### GC-07 score 分仓判定——**复核过**

- 契约条忠实抽 TC cognition 实码值面：`total_score 阈=90`（score_cli migration_verdict_basis L250）·`retry 触发=a>95 且 b>95 双真`（L239·进化优先 P3-v2 债）——本席亲算 score_cli sha 同值（dea8a092650407da）证抽取源一致。
- **与 1b 勘正两轴分离不冲突**：GC-07=链内 score 段 migration verdict 门（迁移重试语义）；1b 勘正=stage 晋级门（版本层/运行态 flag 两轴·mock 分不作依据）——**不同门系不同层**，无互套。
- **「非 JGT 互套」成立**：GC-07 明标「TC cognition 版·分仓实锚非 TriRLC JGT」——TriRLC JGT 门值未渗入契约。
- **如实注记（债面）**：b 分依赖 B_face 写序（score_cli L222-255·B_face 恒 null=C2 债·COO 三件定性记债）——债未修前 retry 进化门 b 仓实际恒不过（保守安全方向）；契约抽取=记录现状值面非修债·**b 面修在 C2 批修窗照役不阻 N1**。

## §四 · N1 收口判定

**N1d 复核=PASS·A-N1 三锚全过=N1 收口成立。**007 复建触发器执行面=COS（本席零代执·照 dispatch-order「N1 收口→COS 执触发器→里程碑报 BOD 转 CEO」）；2493b 锚溯源补注候 COS 收口时一并落。

——小狄（CTO·m-cto）·N1d owner·复核时戳=落卷时戳（见 commit）
