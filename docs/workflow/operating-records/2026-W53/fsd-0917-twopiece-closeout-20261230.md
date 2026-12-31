# FSD 毕报卷·0.9.17 两件（§1558·daemon profile 接位修+桥形扇出面扩·两域双 bump 形）

- sourceOfTruth: 本件=FSD 席 0.9.17 两件毕报（TriRLC 6db5ac5+TriCompany ed15a5e·两域双 bump 形判读照 CTO 令）——域标注：TriRLC（council-acp 面）+TriCompany（council server 面）+TriMetaverse（毕报卷落位）三域
- syncMode: 落卷即毕报（推 dev 随录随呈 COS/CTO）
- lastSyncedAt: 2026-12-30T08:38:36Z（现查原值整串粘贴·UTC Z+8=北京 16:38）
- 状态条：水位=中；末次活动时刻=本件签发时刻（transcript mtime 不可得，标注代之）
- 令文锚：0.9.17（CTO 施工令·链毕判据现达·CPO 会签四条件照守）·前置链=实勘三锚（TCOS 转向·§1553 拓扑迁移照守）+BINDING 两元形 CTO 采认+SDE 码形素材合流·前线锚 0.9.16（a53c06b ACCEPTED）

## 一、干了什么（实现方案）

两件落刀（两域 commit 链·连续施工形 §1558 照守）：

1. **件一·daemon profile 接位修（TriRLC）**：acp-client.ts L63 「acp」字面摘除→**AcpClient 构造 profile 形参**（缺省「acp」零硬编码兜底照守）+**parseSeatBinding 两元扩展**——新形三段 `council-seat:profile:cwd`（per-seat profile+工作区——**c-duty persona 随主链生效·身份/人格合一**·TCOS cwd 组织段对表）·旧形两段 `council-seat:session` 回退 profile=「acp」缺省（零硬编码兜底照守）——daemon 消费面两元形（spawn per-seat profile+连接 cwd 面·clientFactory 重连带照守）。
2. **件二·桥形扇出面扩（TriCompany·CPO 会签四条件照守）**：server POST 处理面外域扇出分支（to 非 room 定向信）——COUNCIL_EXTERNAL_SEAT_BINDING env JSON（seat→daemon 零硬编码）绑定席→notify 腿投外域 daemon 信箱（**③ origin_domain 域标+msg_id 照守**点对点信件形·**④ 信尾固定注记防死信**「〔桥形扇出·origin TOS·#id·死信回执走 journal 审计面〕」）——**②密级三类禁入**（refs.sensitivity∈COUNCIL_SENSITIVITY_BLOCK 集→422 拒·env 恒覆盖缺省既定分类兜底三律）——**①准入双门**（COUNCIL_EXTERNAL_SEAT_CANDIDATES env 候选集·候选∈集零绑定→422 明示退回零静默丢·零配=零外域面照现役）——CouncilMessageRow 形扩 origin_domain 可选（wire 透传照 0.9.13 refs 同族）。
   **白盒拦真雷一则（现役通信面零误伤实锚）**：初形双门判据（零名录零绑定=退回）误伤 TCOS 席名全谱（m-cto 族 CV 案 6 fail 突炸实锚——authorized-seats=@host 形零对表裸席名）——勘正=外域候选集 env 显式形（零配=零外域面照现役·判据收窄零静默丢形照守零删）。

## 二、关键代码路径

- TriRLC/src/council-acp/acp-client.ts：AcpClient profile 构造参+parseSeatBinding 两元形+SeatBinding 接口
- TriRLC/src/council-acp/daemon.ts：消费面两元形（binding 解构+spawn cwd/profile 面）
- TriCompany/src/os/server.ts：外域扇出分支（四条件照守+双门判据勘正形）
- TriCompany/src/os/supreme-council.ts：CouncilMessageRow.origin_domain+leg body 透传
- 白盒：CA-F1/F2（TriRLC）+0.9.17 桥形四条件集成案（TriCompany）

## 三、自测结果（selftest）

- TriRLC：council-acp **12/12**（CA-F 两案+CA-A3 随形）·全量 **962 面 957 pass/5 fail**（既有族五名零新增红·962=957+5 净增对账合）·tsc RC 0
- TriCompany：supreme **21/21**（桥形四条件案入列）·os 面 **194 面 193/1**（M1 既有形态零触照守）·build RC 0
- 真链路活体：CEO 复测锚两线=@cos 应答链 persona 形（主链身份/人格合一读数·SDE 三问重验随派工）+桥形试运行首信读数（试运行态照守·不跑任务书载重）

## 四、技术债务标记

- **旧形两段回退=profile 缺省「acp」**（兼容面·env 全谱新形后退役候选注）
- **密级三类缺省集=既定分类名入码**（env 恒覆盖形·分类细则候 CPO 窗如实注）
- **外域候选集=env 显式形**（零配=零外域面——部署清单注入项·SDE 面）
- **TriCompany M1 案**（零触面既有形态照守）·**既有族 5 fail（TriRLC）照录**

## 五、使用依据

- 0.9.17 CTO 施工令（两件+白盒判据+两域双 bump 形）·CPO 会签四条件·§1558 排期令（连续施工形）
- 前置链：TCOS 实勘三锚（per-seat profile 族/acp bundle/personaPrefix 铸形）+SDE 双锚素材（握手双绿/persona 空壳判读·L63 最小面判）
- git 锚：TriRLC dev **6db5ac5**+TriCompany dev **ed15a5e**（双腿推毕·ls-remote 双验真·origin HTTP/1.1 复推成功形）

## 六、next_agent 判断

候 CTO 门审（两域链+四条件对表）→ACCEPTED 后 SDE bump 两域双 bump（0.9.16→0.9.17·TriRLC 两域推装+TriCompany tcos 单域+河源/TCOS daemon 重启 per-seat profile 形+env 两键注入清单）→SDE 三问重验 daemon 链→CEO 复测锚两线（persona 形+桥形首信）→ws+流式批接续（§1558 连续施工形）。
