# CTO 评估卷·astryx marketplace.json 对 TriSkill D-112 skill 管理面（CEO 18:08:58 口谕令五①·候裁不入施工）

- 令源: CEO 18:08:58 口谕（astryx marketplace.json 评估勘·台账 00244895f）·COS 分诊本席主勘·活性定性=准备活
- 评估: CTO 小狄·2026-12-18 18:11:31 +0800（date 现查 2026-12-18T10:11:31Z）
- 实锚: astryx .claude-plugin/marketplace.json（gh API 直读全文）+官方 claude-plugins-official marketplace.json（本机样例）+D-112 条文（TC 纪律册 1991-1999 行）——三源本拍直勘

## 零·实锚面

- **astryx marketplace.json**（单 plugin 自分发形）: name/description/owner + plugins[]（name/displayName/source=./plugins/astryx/description/category/keywords）——skill 打包成 plugin 经 marketplace 分发的自举形
- **官方样例**（多 plugin 目录形）: +$schema（anthropic marketplace.schema.json）/renames（别名映射）/plugins[]（author/category 等）
- **D-112 正身**: FADE 实例 skill 一律落 TriSkill 仓（skills/engineering/ 类目·与 tri-fade011 族同仓同规）禁散落四仓 .claude/skills——TriSkill=**真源管理位**

## 一·适用性勘（分发面适用·管理面不替代）

- TriSkill 仓=skill 真源管理位（目录+SKILL.md frontmatter+tri-d-lookup 索引——现役 25 件·D-112 统一管理制）·marketplace.json=CC plugin **分发/安装通道**——不同层不互斥。
- **适用判定**: marketplace.json 对 TriSkill **分发面适用**——TriCompany 25 skills 打包成单元经 marketplace 安装=安装通道正形（替代逐件拷贝 .claude/skills 的散装形——T2a astryx 用户级散装教训的反面印证·D-112「禁散落」精神在分发面延伸）；skill per-seat 勘形卷（83a1d461c）形 C 的落地机制即此。
- **不替代判定**: 真源仍=TriSkill 仓——marketplace.json=伴生分发清单非真源（与文档地图实验「正文↔meta json 分离」同构哲学：真源↔分发清单分离）。

## 二·结构借鉴勘（三借一不借）

- **借 1·plugins[] 元数据字段族**（name/displayName/source/category/keywords）——分发清单标准形。
- **借 2·$schema 引用**（官方形）——TriSkill 若铸 marketplace.json 加 $schema=机读校验（family_check 同族精神）。
- **借 3·category/keywords 检索增强**——候入 SKILL.md frontmatter 或 tri-d-lookup 索引列（批后细选）。
- **不借·renames 别名映射**——官方多 plugin 目录需求（历史改名映射）·TriSkill skill 名唯一稳定·零需求。

## 三·吸收判定（候裁形）

**判=选择性吸收（分发面借形·管理面不动）**：

1. 值得吸收：TriSkill 仓根铸 `.claude-plugin/marketplace.json`（TriCompany skills 单元·25 件打包）——分发正形·安装一条到位·与 D-112 真源位互补（真源仓+分发清单两件套）。
2. 不动：TriSkill 真源管理形零变更（D-112 制度不动·SKILL.md/索引形不动）。
3. 候注：keywords/category 字段借鉴（检索增强）候批后细选·renames 不借。

**候裁边界**: 本卷=评估材料·吸收与否候 CEO/COS 裁·批前零动工（不入施工照守）。

## 使用依据

- CEO 18:08:58 口谕令五①（台账 00244895f）·COS 分诊令
- gh API 直读 astryx .claude-plugin/marketplace.json 全文（本拍）+本机官方样例直读
- D-112 条文正身（TC 纪律册 1991-1999 行·CEO 01:43:00 批）
- skill per-seat 勘形卷 83a1d461c（形 C 通道关联）
