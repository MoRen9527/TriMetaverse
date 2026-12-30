# FSD 毕报卷·0.9.15 三件（§1544 定形卷照卷·markdown 接入+dim 层级+头行去形）

- sourceOfTruth: 本件=FSD 席 0.9.15 三件毕报（TriRLC 面 ad09fc1·CPO 定形卷照卷施工）——域标注：TriRLC（TUI 渲染层·主域单域形）+TriMetaverse（毕报卷落位）两域
- syncMode: 落卷即毕报（推 dev 随录随呈 COS/CTO）
- lastSyncedAt: 2026-12-30T06:28:20Z（现查原值整串粘贴·UTC Z+8=北京 14:28）
- 状态条：水位=中；末次活动时刻=本件签发时刻（transcript mtime 不可得，标注代之）
- 令文锚：0.9.15（CTO 派工三件·承接回执 D-15 照守）·CPO 定形卷=W53/cpo-supreme-tui-presentation-20261230.md（三件全定形）·前线锚 0.9.14（e0df300/18584af ACCEPTED）

## 一、干了什么（实现方案）

三件落刀（TriRLC 单域 3 文件 103+/26-·零触 TriCompany server 面——域判读=单域形）：

1. **件① markdown 接入**：`renderMarkdownAnsi` 零依赖轻量三形——加粗（**text**→ANSI bold）/代码块（``` 围栏等宽保形·内容原样行零渲染）/表格（|a|b| 列宽对齐 padEnd·分隔行零出）——边界照卷：范围=发言正文（系统消息纯文本零渲染 §1408 照守）·**解析失败兜底=降级裸文**（宁裸文不错排·try/catch 全包裹）·代码块等宽保形。
   **实现形如实注（候 CTO 勘差）**：r-ink-tui components/Markdown.tsx=React/ink 组件形（依赖 marked+React——readline 直出环境不可直用）——工程实现=零依赖轻量三形 **照 r-ink-tui Markdown 三形行为对表**（「复用现成能力」=行为形态复用·非字面 import——止损语义全落·三形验收面全覆盖）——候勘差候选注。
2. **件② dim 层级翻转**：dim 集=msg_id·pending·时间戳（机器记账 C_DIM 暗形）——正文=**正常前景色零色包裹**（人的话在前在亮——white 硬色翻转照卷）。
3. **件③ 信卡头行去形**：发言行=**「身份> 消息正文」**（席名> 统一所有发言行·零 ● 形零 re: 头行**零 @ 前缀**——@保留点名语义 §1486 零稀释照守）——元信息 **dim 尾注**=正文行下 `#id·state·HH:MM`（C_DIM——msg_id 引用锚**零去尾**照守·pending 在途可见 dim 化保留 §1408）。
   三件合成准则同屏：「正文亮元信息暗首行人话尾注机器账 @只管点名 markdown 保表达力」。

## 二、关键代码路径

- TriRLC/src/cli/thc-meeting.ts：renderMarkdownAnsi 新函数+renderOne 重铸（身份> 形+dim 尾注+body markdown 合并渲染）
- 白盒：TT-M1 markdown 三形案（bold/等宽保形/列对齐+降级裸文）+TT-M2 dim 层级合成面案（正文前景/C_DIM 集/@ 零稀释断言）+五案随形改（TT-A1/A1b/MT-J5/J6/SJ2——聊天流形→身份> 形）

## 三、自测结果（selftest）

- 三件面=TUI 24/24·meeting 27/27·council-acp 10/10 = **61→63/63 全绿**（+2 TT-M 净增）
- 全量守门=**957 面 952 pass/5 fail**——既有族五名逐字对齐零新增红；957=955+2 净增对账合·tsc RC 0
- 门判据三面：①markdown 三形案 ✓+系统消息纯文本案 ✓+降级裸文案 ✓ ②dim 层级断言 ✓（正文前景+元信息 C_DIM 集）③身份>形案 ✓+@语义零稀释 ✓（渲染面零 @ 前缀+mapNaturalToAction @ 点名照守零动）——三件合成准则同屏 ✓

## 四、技术债务标记

- **markdown=零依赖轻量三形非字面 import**（React/ink 形不可直用——行为对表实现·候 CTO 勘差认——ink 渲染形迁移候 TUI ink 升级窗并卷）
- **markdown 三形外形态零渲染**（标题#/列表- 等=原样直出——三形=§1544 验收面·扩形候 CPO 窗）
- **既有族 5 fail 照录**（SDE 清单在录·零新增）

## 五、使用依据

- 0.9.15 CTO 派工令（三件+门判据三面+承接回执 D-15）·CPO 定形卷 W53/cpo-supreme-tui-presentation-20261230.md（三件细则+合成准则+IA 兼容核）
- §1486 @点名/§1408 系统消息/§1508 引用锚（照守链）·r-ink-tui components/Markdown.tsx（三形行为对表真源）
- git 锚：TriRLC dev **ad09fc1**（push sg-server 验真·base=e6b9bb4 0.9.14 SDE bump 并行链健康）

## 六、next_agent 判断

候 CTO 门审（域判读=TriRLC 单域形认+实现形勘差认）→ACCEPTED 后 SDE bump 单域（0.9.14→0.9.15·TriRLC 两域推装）→CEO 复测锚=三件形上机（markdown 表达力+dim 层级+身份> 形同屏）。
