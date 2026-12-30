# SDE 部署卷十七·c-duty-coo caller token 错位修链毕（§1548·5 分钟形·D-46 值面零出机全程）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W53/sde-0918-coo-token-fix-20261230.md
- **syncMode**: 落卷即真源（本文件）
- **lastSyncedAt**: 2026-12-30T07:01:27Z（15:01:27+08·date 现查）
- **执行席**: m-sde（小布）
- **令源**: BOD 转勘（§1548·17081191c·14:48·CEO 手测「coo没在么」触发·c-duty-cos 排查定谳转部署面）
- **D-46 照守声明**: 本卷全文零 token 值面——读数均为布尔/长度/sha256 前 12 位指纹形；修形值走 server-side 内存+stdin，零经命令行零经 transcript 零经纸面

## 一·根因定谳（值面零出机读数链）

1. **沿用别席实锚**（河源本地布尔比对）：coo.env 的 THC_TOS_TOKEN = cos.env 的 THC_TOS_TOKEN 同值（64 位）——coo 腿出站 token=c-duty-cos 的键值 → TOS 校验 x-tos-caller: c-duty-coo ≠ token 映射席 → 403 caller_seat_mismatch（每拍）。
2. **TOS 侧无缺**：tcos.env TCOS_CALLER_TOKENS 10 键齐全含 c-duty-coo；跨机指纹比对双键全等（RHY 名册[c-duty-coo]=TOS[c-duty-coo]·sha256[:12]=510f1c010ec0；[c-duty-cos]=90ba5fc44e0a）+cos 腿正常在役活体佐证——TOS 侧是正的一侧。
3. **coo.env 自带真值名册**：daemon 侧 TCOS_CALLER_TOKENS 键 10 席齐含 c-duty-coo（指纹=TOS 全等）——席名键全对（CALLER/FEED_SEAT=c-duty-coo·BINDING 含 coo:r-duty-coo）——唯 THC_TOS_TOKEN 单行错挂。
4. **改向定谳**：令文字面「TCOS_CALLER_TOKENS[c-duty-coo] 与 coo.env 对齐」指向改 TOS 侧——实测反转：**改河源 coo.env 单行**（活体优先·实锚如上）。

## 二·修形（5 分钟形·14:50 承接→14:55 毕）

- server-side python 单步（ssh heredoc·值在远端内存流转）：coo.env 的 THC_TOS_TOKEN 行 ← 本文件名册内 c-duty-coo 键值（零跨机传值零管道暴露）→ 属主/权限归还 fleet:fleet 600（stat 实锚 ✓）。
- **coo unit 单腿 restart**（council-acp-cos/tunnel 零触照守）→ active。
- 换后布尔自证：THC==名册[c-duty-coo]=**True**·THC==名册[c-duty-cos]=False ✓。

## 三·验锚读数（14:53 restart 后）

| 时点 | 读数 |
|---|---|
| 14:53:06 | 连接成（c-duty-coo→r-duty-coo·session=4628f785 新） |
| 14:53:11 | 拍读数：**拉 90·喂 72·回 0**（零 403·backlog 全拉喂入） |
| 14:53:46 | 拍读数：拉 91·喂 1·回 0（增量轮转活·零 403） |

- **403 消除实锚** ✓（token 修复=拉取面通）·回 0=DSH session 冷起窗已知面（§1538 形·backlog 首轮应答零回收零害）。
- **终验锚=CEO 手测 coo 应答**（喂入 72 条已在·候手测）。

## 四·全域状态行（§1485 形·机位断言随行）

| 域面 | 终态 |
|---|---|
| 河源 council-acp-coo | **修毕在役** ✓（R-HY 8.155.54.79·unit council-acp-coo·pid 542970·session 4628f785·拍轮转活零 403） |
| 河源 council-acp-cos / tunnel | 零触 ✓（在役照守） |
| TOS tcos.env | 零触 ✓（真值侧定谳无缺） |
| TriMLC 8713 / TABLET | 零触 ✓ |

## 五·附带闭环（同窗）

- **影子拍 15:00 自然拍双机绿**（sde-0916 候办销）：tcos 拍头 15:00:01+0800（uptime_s 16419 演进）+河源拍落卷（degraded=true consecutiveFailures=16 持续如实未恶化）——影子拍全链闭环（挂载毕+自然拍验）。
- TriRLC GitHub 腿补推成（14:40 窗·ad09fc1..f430ff3 远端接受实锚·ls-remote 后验遇间歇断连·push 更新行即成功实锚）——0.9.15 线候办销。

## 使用依据

BOD 转勘 §1548·河源/TOS 活体探针（布尔/指纹形）·sde-0913 卷（env 真值形先例+DSH 冷起窗面）·D-46（值面零经纸面）·D-24（机位断言随行）。
