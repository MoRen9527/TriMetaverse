# FSD 毕报卷·0.9.16 三件（§1550 r2 卷照卷·定向收敛+回执暗档+引用分层）

- sourceOfTruth: 本件=FSD 席 0.9.16 三件毕报（TriRLC 面 a53c06b·CPO r2 卷照卷施工）——域标注：TriRLC（TUI+council-acp 面·主域单域形）+TriMetaverse（毕报卷落位）两域
- syncMode: 落卷即毕报（推 dev 随录随呈 COS/CTO）
- lastSyncedAt: 2026-12-30T07:22:27Z（现查原值整串粘贴·UTC Z+8=北京 15:22）
- 状态条：水位=中；末次活动时刻=本件签发时刻（transcript mtime 不可得，标注代之）
- 令文锚：0.9.16（CTO 派工三件·承接回执 D-15 照守）·CPO r2 卷=W53/cpo-supreme-tui-presentation-r2-20261230.md（三件细则+两档亮度总纲）·前线锚 0.9.15（ad09fc1 ACCEPTED）

## 一、干了什么（实现方案）

三件落刀（TriRLC 单域 4 文件 90+/14-）：

1. **件① 定向信无关席暗色知悉一行**：renderMessages 视角 options 扩（caller+readCursors·**向后兼容缺省形**——零 opts=零 caller=零收敛=现役全卡形照守零破）——定向信（to≠room）非当事人（from≠caller 且 to≠caller）视图收敛=**「· from→to 已发送/已读」一行暗色**（最小知情零正文摘录——已读态=to 席游标≥msg_id 字典序判·§1537 同族暗色零逐信）——当事人（to/from=caller）全卡照守·room 信全卡照守（广播模型零收敛）·**零点击展开**（细节走 journal 审计面 §1508 append-only 全量在卷）——**密度面与 §1506 准入上墙面两层零冲突照守**（准入=谁上墙·本件=上墙后密度）。
2. **件② 已发送行暗色**：TUI 回显行（已发送/已裁/流转 系）=状态类 C_GRAY 包裹（§1544 件②准则套用零新增语义照卷）。
3. **件③ re 引用行换行+暗色**：daemon 回信 subject 改=`re: @from #msgId` 记号形（引用回显行自标识）+renderOne re: 前缀分支=引用行 C_DIM 暗色→**换行**→`席> 正文`（正常色）——**与 §1544 件③分界照卷**（信卡自身头行已废 vs 引用回显行保留降档——两物分清）。
   总纲：**两档亮度封顶**（内容亮/非内容暗——GRAY+DIM=暗档·零三档）。

## 二、关键代码路径

- TriRLC/src/cli/thc-meeting.ts：RenderViewOptions 接口+renderMessages opts 扩（定向收敛分支+re: 分支）+renderNewRows opts 透传
- TriRLC/src/cli/thc-meeting-tui.ts：draw 视角接线（caller+readCursors from rm.rows 投影）+回显行暗色包裹
- TriRLC/src/council-acp/daemon.ts：回信 subject 记号形
- 白盒：TT-N1 三视图案（三视角+已读态+零正文摘录）+TT-N2 引用换行暗色序列案+TT-N3 两档亮度审计案（色码白名单）

## 三、自测结果（selftest）

- 三件面=TUI 30/30·meeting 27/27·council-acp 10/10 = **67/67 全绿**（+3 TT-N 净增）
- 全量守门=**960 面 955 pass/5 fail**——既有族五名逐字对齐零新增红；960=957+3 净增对账合·tsc RC 0
- 门判据四面：①定向信三视图案 ✓（当事人全卡/无关席一行/已读态+零正文摘录）②已发送行暗色案 ✓ ③引用行换行+暗色序列案 ✓ ④两档亮度审计案 ✓（色码白名单零三档）

## 四、技术债务标记

- **定向信已读判=字典序=时间序照守**（msgId 形变跨年候选注照录）
- **视图收敛=渲染面形**（journal 审计面全量在卷零丢——append-only 红利照守）
- **既有族 5 fail 照录**（SDE 清单在录·零新增）

## 五、使用依据

- 0.9.16 CTO 派工令（三件+门判据四面+承接回执 D-15）·CPO r2 卷 W53/cpo-supreme-tui-presentation-r2-20261230.md（三件细则+总纲两档亮度）
- §1544 准则/§1506 两层分界/§1537 游标族/§1508 引用锚与 journal 全量（照守链）
- git 锚：TriRLC dev **a53c06b**（push sg-server 验真·base=f430ff3 并行链健康）

## 六、next_agent 判断

候 CTO 门审（域判读=TriRLC 单域形认）→ACCEPTED 后 SDE bump 单域（0.9.15→0.9.16·TriRLC 两域推装）→CEO 复测锚=三件形上机（无关席收敛/回执暗档/引用分层）。
