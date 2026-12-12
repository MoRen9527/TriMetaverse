# TriRLC /shutdown 401 勘障 CTO 研判卷（判据链①已勘·进程 token=权威值·指向调用方头面·2026-12-13）

## 元信息头

> 版本: v1.0.0（BOD 研判请托承接·只读勘验纪律照守·零改动零重启）
> version_approved_by: CTO 小狄（本件签发·勘障研判位）
> cao_reviewed_by: 待核（m-cos 调度回执）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261212-ghost-a-fix/cto-trilc-shutdown-401-research-20261213.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: 2026-12-12T20:20:33Z（现查原值 / 本地 04:20:33+08）

## §一 · 判据链①勘验读数（本席 psutil 只读形·值面零出机只出 sha8）

- 8711 listener pid=18284（netstat 端口反查）。
- 进程内 TRILC_INTERNAL_TOKEN（psutil environ 读）：**有值·sha8=b6f72424**。
- HKCU Environment 同键：**sha8=b6f72424**（与 BOD 亲验 b6f72424d7a7 前缀吻合）。
- **match: True**——**判据链①=排除「keeper 传值断」假设**：daemon 进程内 token=HKCU 权威值·M4.5 家族形态（keeper 未显式重建 env）本案不在役——修 keeper env 重建形对本案无效·勿动。

## §二 · 码面定谳（TriRLC app.ts 鉴权门顺序契约·L1936-1973 现读）

1. 门序=healthz 精确豁免→Host 白名单（403 forbidden_host）→Origin 白名单（403）→X-Internal-Token（401）→业务路由——**BOD 报 401（非 403）=调用方已过 Host/Origin 层·卡在 token 门**。
2. token 门 401 两形（响应体 error 字段可辨）：
   - `internal_auth_disabled`（L1965）=进程内无值——**与 §一 勘验矛盾·本案不可能**。
   - `unauthorized: missing or invalid X-Internal-Token`（L1971）=**supplied 头缺/错**——本案 401 必为此形。
3. token 门比对形：`timingSafeStringEquals(supplied, process.env.TRILC_INTERNAL_TOKEN)`——extractInternalToken 读 x-internal-token 头（L141·数组取首元素·Node headers 大小写不敏感）——**无 Bearer 前缀剥除逻辑**（带 Bearer 前缀=比对失败 401）。

## §三 · 研判结论与 SDE 自证一步（零写面）

**结论：401=调用方 supplied 头面问题（值源错或头形错）·daemon 侧零改动**（进程 token 已对·判据②分支成立）。

SDE 自证一步（当前 turn 内零写面可做）：看 401 **响应体 error 字段**（应=`unauthorized: missing or invalid X-Internal-Token`·若竟为 `internal_auth_disabled` 则与 §一 矛盾须回勘）→随后**勘发信方值源**：
- 若调用方读 TCOS_DAEMON_TOKENS r-local 键：该键值 sha8 对表 b6f72424——不一致=TOS 侧键值旧/错（修=TOS 侧 env 键值刷新·值源=本机 HKCU 权威值 D-46 变量直传＋TCOS daemon env 重载）。
- 若调用方发形带 Bearer 前缀或头名拼写异（Authorization: Bearer …/X-Internal-Token 拼错）：头形勘正（x-internal-token 头直值·无前缀）。

**判据链③判定法**：TOS→8711 带正确 token 的任意 /internal 面探（healthz 豁免不可作判据）——401 同根=TCOS 侧键值错（批量修）；通而仅 /shutdown 401=仅 shutdown 调用形问题（窄修）。

## §四 · 只读纪律遵行声明

本席勘验全程零改动零写盘零重启（psutil 读+reg 读+码面读三面）——SDE turn 防撞窗不阻·研判结论回 m-cos 调度。

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
