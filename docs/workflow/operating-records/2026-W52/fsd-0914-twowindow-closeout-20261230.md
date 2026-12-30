# FSD 毕报卷·0.9.14 两件并窗（§1536 正序统一+§1537 已读 A 形·两域）

- sourceOfTruth: 本件=FSD 席 0.9.14 并窗毕报（TriRLC e0df300+TriCompany 18584af 两域 commit 链·CPO 两卷照卷施工）——域标注：TriRLC（TUI+council-acp 面）+TriCompany（council server 面）+TriMetaverse（毕报卷落位）三域
- syncMode: 落卷即毕报（推 dev 随录随呈 COS/CTO）
- lastSyncedAt: 2026-12-30T01:51:33Z（现查原值整串粘贴·UTC Z 后缀+8 换算=北京 09:51）
- 状态条：水位=中；末次活动时刻=本件签发时刻（transcript mtime 不可得，标注代之）
- 令文锚：0.9.14（CTO 派工两件并窗·CPO 定形毕技术形照卷）·CPO 两卷=698b586ae（§1536 正序四锚）+7575dca13（§1537 已读 A 形）·前线锚 0.9.13（7093a0b/7d00b66 ACCEPTED）

## 一、干了什么（实现方案）

并窗两件一次施工（同改 TUI 渲染层+CPO 并窗建议照批·两域 commit 链）：

1. **件一·正序统一（§1536·TriRLC）**：renderMessages 流向 wire DESC→**视图 ASC（旧上新下·往史上翻）**——倒序形+混搭形同废（同流两向=违反 §1508 同构纪律·聊天应用惯例零学习成本照 CPO 卷）；**折叠是空间管理不是顺序例外**——折叠段内一律正序（旧上新下）；折叠段标题=**日期+条数摘要**（「── 往期（12-29 及更早·N 件）──」MM-DD 形·§1512 分层行照守）——四验收锚照卷（流尾追加 append-only 照守/历史展开段内正序/折叠标题日期形/混搭退役）。journal 尾段面（fetchJournalTail）=照役零动（件一范围=renderMessages 消息流面——白盒拦回一则如实注）。
2. **件二·已读 A 形（§1537·两域）**：名册行状态标三值扩位——「●已读至#msg_id」/「○候命」/灰 §1446 照守（renderRoster 扩位·**渲染侧轮转判**零 server 写：latest room 信基线 vs last_received 字典序——新广播翻候命·收到再翻已读·**如实不虚标**游标缺/落后=○）——last-received **轮级游标**（禁逐信 B 案照守·已读≠已办零考核挂钩）：
   - TriCompany：council db 新表 council_read_cursor+setReadCursor/getReadCursor（UPSERT）+POST /v1/council/read-cursor 轻端点（caller 自报鉴权）+members GET 投影扩 last_received（游标 join 名录）
   - TriRLC daemon：喂入成功=**技术到达**→read-cursor 上报（fire-and-forget 零阻主链）
   - TriRLC TUI：draw latest room 信基线接线→renderRoster 三值渲染
3. **候令不施工两面零动照守**：coo 递补触（新增语义候令）+换主命令 /floor coo（治理动作候令）——本批零动（如实注）。

**白盒拦真雷三则（零出仓）**：①TriCompany exec 串 cursor 表尾逗号接 CREATE=SQLite 多语句语法炸 store 全连锁（17 fail 突炸——build+跑门拦截即修分号）；②J5 断言误改随卷回（journal 尾段面照役零动——件一范围勘定）；③SJ1 mock 时戳写死病（真 now 漂移——动态 ISO 形修）。

## 二、关键代码路径

- TriRLC/src/cli/thc-meeting.ts：renderMessages ASC 反转+折叠标题日期形（§1536）
- TriRLC/src/cli/thc-meeting-tui.ts：renderRoster 三值扩位+draw latestRoomId 基线接线
- TriRLC/src/council-acp/daemon.ts：喂入成 read-cursor 上报（fire-and-forget）
- TriCompany/src/os/supreme-council.ts：council_read_cursor 表+setReadCursor/getReadCursor
- TriCompany/src/os/server.ts：read-cursor 端点+members 投影扩位
- 白盒：TT-J1/J2/K1（TriRLC）+CA-E1（TriRLC）+0.9.14 游标读写投影案（TriCompany）+六案随形改

## 三、自测结果（selftest）

- TriRLC：TUI 24/24·council-acp 10/10·meeting 27/27·**全量 955 面 950 pass/5 fail**（既有族五名零新增红·955=951+4 净增 TT-J1/J2/K1+CA-E1 对账合）·tsc RC 0
- TriCompany：supreme **20/20**（游标案入列）·os 面 **193 面 192/1**（M1 案=零触面既有形态照守如实注）·build RC 0
- 真链路活体：正序流+已读态**同屏验证**（CPO 并窗互为验收形照批）——CEO 复测锚=正序流（新在下）+已读态同屏+应答后输入面

## 四、技术债务标记

- **游标 msg_id 字典序=时间序判**（server msgId 生成形字典序照守——跨年/形变候选注·如实）
- **journal 尾段面照役**（§1536 件一范围=renderMessages——CLI join 面序=DESC 照守·统一形候窗如实注）
- **members 投影=游标 join 名录**（council-members.json 端点直读窗候 CPO 照录零动）
- **TriCompany M1 案**（零触面既有形态照守·候 SDE 清单对照）
- **既有族 5 fail（TriRLC）照录**

## 五、使用依据

- 0.9.14 CTO 派工令（并窗两件+候令不施工两面+白盒三族）·CPO 两卷 698b586ae/7575dca13（四验收锚+三值渲染+轮转语义+禁逐信裁决）
- §1508 append-only/§1512 分层行/§1504 日界/§1446 三态（前线照守链）·0.9.13 refs 案形（TriCompany 集成案照形）
- git 锚：TriRLC dev **e0df300**+TriCompany dev **18584af**（双腿推毕·ls-remote 双验真）

## 六、next_agent 判断

候 CTO 门审（两域链+照卷对表）→ACCEPTED 后 SDE bump 两域（0.9.13→0.9.14·TriRLC 两域推装+TriCompany tcos 单域）→CEO 复测锚=正序流+已读态同屏验证。
