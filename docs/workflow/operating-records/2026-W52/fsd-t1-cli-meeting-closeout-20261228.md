# FSD 施工毕报卷 · §1314② V 线 T1 CLI 会议室接入（候 CTO 门·CEO 手测=验收主线）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: FSD 施工毕报卷（五要素包形·DEM-024·验收锚形=CEO 手测时点主线·CTO 门/STE 窗照走）
- lastSyncedAt: 2026-12-28T02:07:00Z（写前现查见 commit 链·+08=10:07）
- author: FSD 小全（m-fsd）
- 令源: COO 派工令 §2079 0fb0c274b（CEO 大令 09:51:00）+随修令 §2080 ea0642954（CEO 修正令 10:02:30·入口形=THC 命令形）+CTO 合流令 10:04（施工形六条·TriRLC 落点定谳）
- 状态: `CODE_CLOSED_AWAITING_CEO_HANDTEST`（码面段毕·CEO 手测=验收主线·真端点 smoke 候 TOS 面跳板形零在役）

## 一·五要素包（DEM-024·双口径）

- **分支/tip**：TriRLC dev·tip=`9742301`
- **base**：`8d7594b`（THC 安装器顶·现 TC dev 顶 fetch 后开工✓）
- **diffstat 双口径**：本笔单 commit（8d7594b..9742301 区间）=**4 文件 412 insertions**（新件 thc-meeting 242+thc-args 11+cli-thc 5+白盒 155）·随波件=零（区间内零他席落卷）·单 commit 口径=同值；已推 sg-server 顶验=`9742301cb85` 与本地全同✓（GitHub 腿照录候窗）
- **selftest**：TriRLC 全量 npm test 形 **896/891/5**——5 fail=既有基线同源（P2.5 收口 889/884/5 同基数·env 回退/obs 卡/init-sync/registry path/P0 通道五案·与本笔 grep 零交集照录）+**7 新案全绿**（白盒两案族）
- **journal 摘要**：9742301 单 commit；验收锚读数见 §二

## 二·验收锚读数（CTO 施工形六条对表·CEO 手测前置全备）

- **命令族 MVP 四面**（③今日节拍必达）：白盒 MT-A2 实锚——①`thc tos --meeting --title T [--objective O] [--type kind] [--to seat]` =收件（POST messages·缺省 to=m-cos 成员最小集·--tophigh 旗=kind:tophigh 最高会议标注·示例名候 CPO）②`--list [--list-state S] [--list-to seat]` =列表（GET 对象面过滤）③`--ruling <id> --decision D` =裁决④`--state <id> --state-to to` =流转——四命令 mock 面全通（MT-H1/H2：URL 拼形/双头鉴权/body 面/4xx→exit2 防静默假成功全断言）。
- **HTTP client 面**：TCOS 8708 直挂零后端新码（council API V1 五端点现役 CV1 smoke 实锚）——MT-H1 双头鉴权断言（x-tos-caller: ceo CLI 交互面+x-tos-caller-token=env THC_TOS_TOKEN·**值面零进包 D-46 照守**）+MT-H3 TOS 不可达 exit3 活性候查读数（零静默假成功照守）。
- **交互形两档**：单命令族=今日必达锚✓落形；REPL 尽力档=mapNaturalToAction 最小映射（MT-R1：/list=列表·「批/准」起=裁决·其余=收件）随窗。

## 三·CEO 手测配置指引（验收主线前置·零值面进包照守）

```bash
# ① 配 token（值面只进 env·零进包/零进卷）
export THC_TOS_TOKEN=<TOS caller token·dev 形值找 COS/TOS 面>
# ② CEO 手测命令族（TOS 8708 活性前提·healthz 面）
thc tos --meeting --title "T1 手测案" --objective "CEO cli 交互" --tophigh    # 收件（tophigh 标注）
thc tos --meeting --list                                                      # 列表读数
thc tos --meeting --ruling <msg_id> --decision approve                        # 裁决落卷
thc tos --meeting --state <msg_id> --state-to executing                       # 流转推进
# REPL 尽力档（候随·窗内余力接 readline 循环）
```
- 消费底座=supreme-council 五端点现役（TriCompany dist 面须 npm run build 后 start:os 在役·8708）——**手测前提=TOS daemon 在役+council API 绿**。

## 四·自测结果与技术债标记

- **全量守门**：896/891/5（5 fail 既有同源独立验：五案名与本笔 grep 交集=0·P2.5 基线同基数）
- **技术债标记**：①正式名/参数名候 CPO 定形卷随到随改（--tophigh 示例名·thc tos 示例形照令面）②REPL readline 循环=尽力档候随（mapNaturalToAction 已落·循环壳窗内余力接）③真端点 smoke 候 TOS 面跳板形（exec 跳板零在役动作·手测=验收主线替代面）④--meeting 值形分立面（--state <id> --state-to <to> 分立值形防与 ruling 值位混——CPO 定形卷可并形候裁）
- **STE 测试窗交接**：`node --import tsx --test test/thc-meeting.test.ts`（7 案·tsx 直跑 src 面·mock fetch 注入形）

## 五·使用依据

- COO 派工令 §2079 0fb0c274b（CEO 大令 09:51:00）+随修令 §2080 ea0642954（入口形=THC 命令形修正）· CTO 合流令 10:04（施工形六条）· 形态对表提示（会话形撤·防误施工对表闭环）· supreme-council.ts 五端点（TriCompany·V1 骨架 a202ef488 验收·CV1 smoke 实锚）· §1276 定形卷 §六①（API 为正身 thc 为入口增强）

（卷成：FSD 小全 2026-12-28T02:07 +08=10:07·候 CTO 门+CEO 手测主线·实测≈3 分钟码面段（10:04 合流令→10:07 毕·双口径积例第六例））
