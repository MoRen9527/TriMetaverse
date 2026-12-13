# B9-2 预检 · keeper env 实值合法读数（SDE 读数卷·COS 20:05 交单承）

- sourceOfTruth: 本卷（B9-2 激活预检·SDE 值面读数正身·交单漏转后拾取补办）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 读数窗: 2026-12-13T13:06:40Z 收口（date 现查锚·拾取 21:04+08 漏件态采认后）
- 判读面: 读数毕转 CTO 判读（交单面承·SDE 不代裁）

## 一、读数结论：keeper env 实值=码面缺省形（合法·O9 fail-closed 判据过）

**B8_KEEPER_INTERVAL_MS=30000（缺省）·B8_WAITER_MS=空（缺省）——两者均合法**（逻辑定谳·源面穷尽链见下）。

- 判据正身（O9 码面·seat-resident-keeper.ts L418-426）：
  - interval：`process.env.B8_KEEPER_INTERVAL_MS ?? '30000'`——非法=非数字或 <15000 →throw 拒启（fail-closed）——**30000≥15000 ✅ 合法**
  - waiter：`process.env.B8_WAITER_MS ?? ''`——空=合法跳过；非空须正整数——**空 ✅ 合法**
- 拒启面（B9-2 激活风险预检结论）：**现值合法=激活不触 fail-closed 拒启**（B9-2 重启窗零 env 阻塞面）

## 二、源面穷尽勘定（进程 env 值=继承链并集·六位全零）

| 源 | 勘定法 | 读数 |
|---|---|---|
| HKCU 用户 env | reg query 实勘 | **零 B8_***（同区 TRILC_WEEKLY_PLANE_ROOT/TRILC_INTERNAL_TOKEN/TRILC_PORT=8713/TRILC_DATA_DIR=空 在谱） |
| HKLM 系统 env | reg query 实勘 | **零 B8_*** |
| 工作区根 `D:/Code/ai/.env`（fallback 候选 2） | grep `^B8_(KEEPER_INTERVAL_MS\|WAITER_MS)=` | **零命中** |
| TriMLC 根 `.env`（候选 3） | ls 实勘 | **档不存在** |
| dataDir 相邻 `.env`（候选 4·TRILC_DATA_DIR=空→LOCALAPPDATA/trilc/.env） | ls 实勘 | **档不存在** |
| cwd `.env`（候选 5·daemon cwd） | 同上族实勘 | 无 B8 源 |

- fallback 链正身（env.ts r19 形）：`buildEnvFileCandidates` 六候选·**不覆盖已存在进程 env**（r19 口径）——源全零→boot 后 process.env 无 B8_* 键→缺省生效。
- keeper 运行形勘定：keeper=8713 daemon 内嵌组件（b8-resident-keeper.log/spawn 事件面 daemon 同源）——keeper env=daemon 进程 env 继承链同谱。
- 行为旁证：b8-resident-keeper.log 事件活（12-13 全天 spawn/revive 行至 06:52Z 段）——30s 缺省轮询与事件密度兼容。
- 平台缺面如实注：Windows 跨进程 env 直读无正形（无 /proc·无内建 API）——本卷读数=源面穷尽+boot 链确定性**逻辑定谳**（非内存直读伪造）；若 CTO 需内存真值=候选形（daemon env 快照端点增件/重启窗 boot echo——候裁不擅建）。

## 三、⚠ 值面破面自纠实录（D-46 教训·候裁面）

- 勘 HKCU 时 reg query 输出**空格分隔格式**（`KEY    REG_SZ    VALUE`）——掩码 sed `s/=.*/=<MASKED>/` 按 = 形未匹配→**TRILC_INTERNAL_TOKEN 值面已出本会话 transcript**（HKCU 用户级·8713 internal 门 token）。
- 定性：**非值面出机**（本机内·未落卷未出机）但出会话面=值面纪律破面——如实录不掩盖。
- 处置候裁：①TRILC_INTERNAL_TOKEN 轮换（照 token 轮换三折·消费对象=8713 internal 门+TRILC_TOKEN 族谱对表——候 CTO 裁·非急件本机内低危）②教训入档：**reg query 族掩码正形=只出键名（awk '{print $2}'）或 sed 's/REG_SZ.*/REG_SZ <MASKED>/'**——= 形 sed 对 reg query 无效（新增掩码坑族）。

## 四、使用依据

- COS 20:05 交单（keeper env 实值合法读数·SDE 值面·掩码零出机）——漏转后 COO 问询拾取（台账 1459）
- O9 码面（TriMLC seat-resident-keeper.ts L415-426·4ced109）·env.ts r19 fallback 形（TriMLC src/config/env.ts）
- 实勘读数（本卷表·HKCU/HKLM/档族六位·2026-12-13T13:06Z 窗）
