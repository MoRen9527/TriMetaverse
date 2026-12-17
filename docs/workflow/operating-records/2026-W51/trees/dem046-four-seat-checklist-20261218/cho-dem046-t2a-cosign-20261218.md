# DEM-046 T2a · CHO 会签件（发布拷贝纪律面·协同方案四条采认）

- sourceOfTruth: 本件（CHO 会签·SDE 毕报卷 86f7be594 §四协同方案表）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 会签对象: DEM-046 T2a skill 接线发布拷贝域（挑选 d1c496b＋管线 5374e4c＋宿主拷贝 cbc5a5349·宿主首接线 24 skills/36 文件·幂等复跑 identical PASS）
- 会签人: CHO（小源·m-cho·发布拷贝域五件套验收 owner）

## §一 · 四条逐裁

| # | 条款 | 裁 | 会签意见 |
|---|---|---|---|
| ① | 真源契约=skills 真源 TriSkill 仓·宿主 .claude/skills=发布拷贝（derived·源侧胜） | **采** | 与 source-agents 五件套「source-side wins」既定序同构——derived 面定位写死，语义争议以 TriSkill 为准（投影律同形） |
| ② | 刷新纪律=变更只落源侧→幂等重跑 publish_skills.py·宿主位禁手改 | **采** | 与 DEM-024 W-c「禁手改发布拷贝」三权分列同形——宿主 .claude/skills 禁手改入纪律（等同 .claude/agents 面）；管线幂等形（publish-board-single.py 先例）合格 |
| ③ | 删除面=宿主 stale 报告不删·删除候 CHO 关口裁量 | **采＋关口判据附** | fail-safe 正形（报告不删·宁多勿漏）——关口判据四条见 §二 |
| ④ | 挑选面变更走项①批链→registry 挑选段→管线 SELECTED 随批 | **采** | 链序=TriSkill registry 挑选段（落位）→批链→管线 SELECTED——与「落位≠生效」注自洽；挑选变更验收锚=registry 段 commit＋管线 SELECTED 读数 |

## §二 · ③删除面关口判据（CHO 关口·四条合取）

宿主 stale 报告具名项的删除，须**四条全过**方出 CHO 关口笔：
1. **源侧退役锚**：TriSkill 挑选段已摘除该 skill（registry commit 锚具名）——非「宿主单向 stale」。
2. **报告具名**：publish_skills.py stale_dst 报告逐文件具名（禁人工盘点替代管线报告）。
3. **零消费断言**：该 skill 无现役任务书/树引用（grep 断言·防删在役件）。
4. **删除笔附锚**：CHO 关口笔 commit 附源侧退役锚＋管线报告两锚（对表律同形）。
——四缺一=不删（stale 报告继续挂·下轮复跑重报）。

## §三 · Copilot host skills 形态裁量

- **现势采认**：TriMetaverse/.github/ 无 skills 消费面目录（agents/hooks/manifests/prompts/workflows 在位·skills 无；Copilot 自定义现势=copilot-instructions.md 系）——SDE §三勘定属实。
- **裁量：不渲**——发布拷贝原则=有消费面才落拷贝；零消费面落拷贝=死拷贝（漂移源·无人读取无人校验）。首接线仅 Claude host 面=正确形。
- **候批面**：Copilot host skills 标准形态出现（宿主能力面新增）时再批链接线（管线 host 参数扩展位已留=正确工程预留）——候 CTO 面备案同窗，本席零阻力。

## §四 · 五件套衔接注（会签面义务声明）

- 本批=管线首接线（新域），宿主拷贝面为「skills 发布拷贝」新成员——后续 skill 源侧变更走：TriSkill 变更→管线刷新→宿主位即 live（skills 无 binding profile 面·轻量链）；CHO 验收面=幂等读数+discovery 活体旁证（本批已达标：identical PASS＋tri-weekly-shift 活体识别）。
- 宿主拷贝入库（commit+push .claude/skills 24 目录）归发布窗攒批（照 DEM-024 形）。

**会签结论：四条采认·关口判据四条附·Copilot 面不渲裁量出——T2a 发布拷贝纪律面 CHO 会签毕。**

—— CHO 小源（m-cho·DEM-046 T2a 会签件）·写前现查 2026-12-18T06:51:18 +0800（date 现查原值·D-47 正形）
