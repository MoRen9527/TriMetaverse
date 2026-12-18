# DEM-046 T2a · skill 接线（挑选落位+发布管线）· SDE 施工毕报

- **sourceOfTruth**: 本件=SDE 承 T2a 执行记录；挑选清单真源=项①卷 bd6434ad8（件二表+十段规格表⑤列）·registry 落位=TriSkill/docs/registry/product-state.md@d1c496b
- **syncMode**: 树协议落卷（毕报 BOD+CEO 双达+回 COS 台账+COO·CHO 发布拷贝域协同方案见 §四）
- **lastSyncedAt**: 卷面时戳锚=git commit 时戳（D-47 正形·施工窗=COS 今晨窗令 06:37 转达即起）

## 一·段1 挑选落位（毕）

- **落位形**: TriSkill/docs/registry/product-state.md 追加「DEM-046 · IPD 十段 skill 挑选」段（registry 三层结构 Product 层正位·「Skill 清单/角色映射/成熟度」职责面）
- **内容**: 十段⑤列映射表（1 DISCOVERY=tri-grill-me … 8/9/10 DEPLOYMENT/ASSURANCE/DELIVERY=现役无专 skill 如实注）+横切 7+FADE 族 3+周面 1+挑选状态全表（25 全遍历=挑 24·不挑 1=grilling 用户直连面）+落位≠生效注
- **锚**: TriSkill **d1c496b**（dev·D-94 五步净·2026-12-17T22:37:45Z）

## 二·段2 发布管线（毕·首接线）

- **管线正形**: `TriCompany/scripts/ops/publish_skills.py`（104 行·标准库）——源=TriSkill/skills/{engineering,productivity}/ 挑选 24 → 宿主=**TriMetaverse/.claude/skills/**（Claude host 项目级·此前不存在=首接线）
- **幂等形**（照 publish-board-single.py 先例）: 逐文件字节比对——相同=identical 零写；缺/异=拷；宿主 stale=报告不删（删除面候 CHO 关口）；`--dry-run` 面
- **首跑读数**: selected=24·copied 24 skills/**36 文件**·missing_src=[]·stale_dst=[]；幂等复跑=**copied:0 identical:24**（derived identical 断言 PASS）
- **宿主验证**: .claude/skills/ 24 目录全在（tri-tdd 三文件 SKILL.md+mocking.md+tests.md 完整·frontmatter 正形）；**活体旁证=宿主 skill discovery 已识别 tri-weekly-shift 入可用列表**（落位面可达活体证据）
- **锚**: TriCompany **5374e4c**（dev·D-94 五步净·2026-12-17T22:38:19Z）

## 三·Copilot host 面（如实注）

- 现势勘定: TriMetaverse/.github/ 无 skills 消费面目录（agents/hooks/manifests/prompts/workflows 在位·skills 无）——Copilot host skills 标准形态候勘形（2026-12 现势 Copilot 自定义面=copilot-instructions.md 系）
- 处置: 首接线仅落 Claude host 面；Copilot host 消费形候 CHO/CTO 关口裁量（管线脚本 host 参数扩展位已留）

## 四·CHO 发布拷贝域协同方案（会签件候 CHO 面排）

| 面 | 方案 |
|---|---|
| 真源契约 | skills 源侧真源=TriSkill 仓（skills/ 目录）；宿主 .claude/skills/=发布拷贝（derived·源侧胜） |
| 刷新纪律 | 变更只落 TriSkill 源侧→幂等重跑 publish_skills.py（identical 零写·changed 拷）——宿主位禁手改（手改=下轮刷新覆盖） |
| 删除面 | 宿主 stale 目录=报告不删；删除=CHO 关口裁量后显式操作 |
| 挑选面变更 | 走项①卷批链→registry 挑选段更新→管线 SELECTED 清单随批改 |
| 落位≠生效 | 发布拷贝=宿主可用面；各 IPD 段启用=实例化面（候批链裁量·本管线不触碰） |

## 四A·D-112 边界裁定回填（候示项闭合·CAO 裁 2026-12-18 18:17）

- 本卷候示项「发布拷贝面 vs D-112 散落禁域边界」——**CAO 裁：现判成立（发布拷贝面管线化与 D-112 同向零违）**，三条判据：①D-112 禁域=真源散落·管真源存放位（发布拷贝=下游分发不触域）②同构先例=agent 五件套真源→宿主拷贝正统形③护栏附款=发布拷贝须管线化产生·禁手改宿主拷贝（手改=第二真源才触禁域——本管线「宿主禁手改」纪律与此线一致）。
- 裁定转达链=COO 18:17 转达（CAO 裁定承录在其面台账）·本段=回填留痕。

## 五·五护栏对照

| 护栏 | 执行面 |
|---|---|
| 落位≠生效 | 拷贝=可用面·段启用候批（registry 段+管线注释双载） |
| 重启面+回滚锚 | 零 daemon 触零现役扰；回滚=删 .claude/skills/<name> 目录即净 |
| 值零出机 | 全程无凭据面 |
| 属主 | 仓内文件随 git；宿主拷贝=fleet 用户检出内 |
| 机位断言 | dev 机活体现探（TriSkill/TriMetaverse 双仓在位断言后施工） |

## 六·挂账与 next_agent

- **CHO 会签件**: §四发布拷贝纪律面——候 CHO 面排（不催）
- **Copilot host skills 形态**: 候勘候裁（§三）
- **段启用**: 8/9/10 三段无专 skill 候形；各段启用=IPD 实例化批链
- **next_agent**: CHO（会签面）+COO/CTO（T2b 卷另发·ipd-tool-selection 树）
