# CTO 毕报卷·D-110 批 4（末批）完形——family_check 铸形+族扫读数+④⑤入册附读数

- 主笔: CTO 小狄·2026-12-18 04:04:19 +0800（date 现查 2026-12-17T20:04:19Z）
- 施工锚: TC family-check.mjs（本批 commit）·前批锚 TC 86c62da→6f4dba2→c523c67+TMV 5a894043e→eb4d96497

## 一·family_check 铸形毕

- 位=`TriCompany/scripts/ops/gate/family-check.mjs`（族形一致性自检·8 闸扫描）
- 族形五断言：①DEFAULT_MODE observe 缺省 ②judge export 纯函数形 ③selftest+--selftest 参数形 ④fail-open 形 ⑤sha12 留痕形（D-46 零值面）
- selftest PASS（good/bad 双样本·样本修一笔实锚：good 样本初版缺 --selftest 字串=自测样本自身覆盖面缺口——同族教训二犯自捕）

## 二·族扫读数（8 闸·真值如实）

| 闸 | 族形 | 注 |
|---|---|---|
| d02-nextrun | 5/5 | 批 2 铸 |
| d09-bom | 5/5 | 批 1 铸·stdin 修复批 2 |
| d46-value | 5/5 | 批 3 铸 |
| d59-owner | 5/5 | 批 2 铸 |
| d94-commit | 5/5 | 批 3 铸 |
| d100-tool-entry | judge-export 缺 | D-110 前既有形（闸形先例） |
| d101-denied-retry | judge-export 缺 | 同上 |
| d47-timestamp | observe-default/judge-export/fail-open/sha12-log 四缺 | 最老形（M-001 投影面·修 A 对象） |

## 三·旧三闸族形升格——挂账候裁（不在批 4 顺手面）

- gap 读数=旧三闸铸形先于 D-110 形基（真差非 bug）
- 形升格=闸改动=在役行为变更纪律域（裁+呈报 BOD 转 CEO 双门·修 A 同形）——**本席裁=挂账候窗**：与 enforce 切换窗同谱（样积累+窗令+STE 门禁双件套）·升格窗达时逐件裁（judge-export=行为不变低风险·observe-default/fail-open/sha12=行为面逐条双门）
- family_check 退出码族保留 2=族形缺口信号面——升格窗候期 GAP 输出=挂账可视化

## 四·④⑤合定稿入册附读数（施工面输入·入册主体=CAO/COS 铸册窗）

- ④⑤定稿 v1.0=CAO 25c134e48（D-45 作者面走远端 bare 写入定谳条文+D-105 N=字节数+archived_bytes 候补列+clear-executor 步 2 落位）
- 施工面附读数：D-110 A 档 6 件闸族全铸毕（d09/d02/d59/d46/d94 五闸+tri-d-lookup 7821943）——④⑤条文与闸族形对应验证=family_check 五断言族形（observe 缺省=④⑤定级采 observe 起步案实锚一致·CAO 知会「两线对齐无冲突」复核）
- 入册动作=候 COS 铸册单（族扫读数表本卷 §二即铸条附材料）

## 五·D-110 四批总账（完形）

| 批 | 件 | 锚 |
|---|---|---|
| 批 1 | tri-d-lookup v1.0+D-09 BOM 闸 | TriSkill 7821943+TC 86c62da |
| 批 2 | D-02 nextRunAtMs 闸+D-59 属主闸+D-09 stdin 修复+TMV 三接线 | TC 6f4dba2+TMV 5a894043e |
| 批 3 | D-46 值面写面闸+D-94 连写/广面闸+TMV 两接线 | TC c523c67+TMV eb4d96497 |
| 批 4 | family_check+④⑤入册附读数 | 本批 commit |
| 后批 | 旧三闸族形升格+全闸 enforce 切换窗 | 挂账候窗令（双门形） |

## 使用依据

- D-110 批文（CEO 2026-12-18 01:31:03）·CAO 定稿卷 25c134e48·合成产出卷 7eae6de48
- family_check selftest+族扫实测（本拍·8 闸读数）
