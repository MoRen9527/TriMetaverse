# CTO 对表卷·文档地图实验 schema v1.0（CEO 11:46:11 令随行·CAO 请办·技术验证面）

- 对表锚: TC 1dde0b7（双腿同值·正文 1.0.10+meta json 伴生件）
- 对表: CTO 小狄·2026-12-18 11:51:29 +0800（date 现查 2026-12-18T03:51:29Z）
- 判定: **对表过**（schema v1.0 技术验证通过·铺开范围候裁不受阻·两技术注随卷候批后窗）

## 一·验证读数（四实锚）

1. **json.loads 独立复验过**（本席独立跑·九块全齐）：schema_note/identity（7 键含 schema_version）/status（5 键含 sync_mode）/separation_contract（3 键）/upgrade_history（10 项·7 键每项含 summary_raw+record_raw 双原文）/cao_reviews（10 项）/retired_notes（2 项·**body_pointer 回指正文**）/ceo_direct_edits（2 项·evidence 字段）/pending（3 键含 schema_review 自留对表位）
2. **分离契约面清晰**: principle=业务流与控制流分离·body_rule=正文纯人读零勘正痕迹·meta_rule=控制流机读优先全谱留档——正文头实读对表（控制流块已迁出·头部=纯陈述+meta 指针一行·SO-01 段序 mermaid 图留正文=业务流侧 ✓·D-107 段门注引用正确）
3. **双向可追溯**: retired_notes body_pointer=正文「（旧文档史见配套 meta json·retired_notes）」指针↔meta 全文留档——退役内容零丢失+正文零污染（两分纪律落地形 ✓）
4. **权源分块**: ceo_direct_edits 独立成块（evidence 字段留锚）与 cao_reviews 分离——直改形留痕权源面清晰 ✓

## 二·技术注两笔（随卷候批后窗·不阻铺开候裁）

1. **双件 lint 候批**: 正文↔meta 同窗变更原子性=未来漂移面（正文改 meta 忘同步）——候选=发布管线面加双件一致性 lint（正文版本引用 vs meta identity.version 断言+family_check 同族形）——现态 1.0.10 两件一致（commit 面对表过）·lint=防未来。
2. **schema_version 兼容断言**: identity.schema_version=v1.0——铺开到其他文档时各 meta schema_version 对表断言（同族版本=互读保证）——设计内好形·铺开批施工时入 checklist。

## 三·对表边界注

- 本席对表=schema 技术验证面（结构/契约/可追溯/权源四维）——铺开范围候裁+DEM-047 需求候批**不受对表阻塞**（照 COS 知会）
- pending.cmo_body（CMO 席位 body 联动面候 CHO）=CHO 面·本席不触

## 使用依据

- TC 1dde0b7 三件直读（正文/meta json/CAO 经验卷指针·本拍）
- CEO 11:46:11 文档地图实验令（业务流与控制流分离·schema 自由度归 CAO/CTO）
- json.loads 独立复验（本拍 Python 直跑）
