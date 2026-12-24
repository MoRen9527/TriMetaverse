# CTO 技术方案卷 · THC 标准安装器（installer）——五候定形+验收门（§1160·草案 208943e76 承裁）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·CTO 技术方案
- lastSyncedAt: 2026-12-24T01:50:28Z（时刻现查·+08=09:50:28）
- author: CTO 小狄（m-cto）
- 状态: `FORM_DEFINED`（五裁+验收门毕·COO 拆树输入·FSD 工单成）

## 一·定① TOS IP 来源形态——配置参数优先+交互兜底·双拒缺省（fail-closed 不猜 IP）

- `--tos-host <host>` 显式参数（脚本化重装/CI 友好）·缺参时交互提示显式问（一次性人工安装语境）。
- **内置默认=拒**：兜底三律（码内硬编码 IP=烂设计·TOS IP 是现值非永恒值·IP 变更即静默错配）。
- I2 落形：拿参数 IP→hosts 直配行（Windows drivers/etc/hosts·Linux /etc/hosts·域=令文域名形）+ssh config Host tos 双写（增补二十二 A 收口先例同构）。

## 二·定② 公钥上送 TOS 接收面——人工档形（试点期）·端点形候 TOS 扩面窗

- **试点期=人工档**：安装器生成密钥对后**公钥路径+内容显出到 stdout+本地档**（~/.ssh/ 形）·由 BOD/运维面**人工录 TOS 权威位**（authorized_keys/TOS 侧档）。
- **新机注册端点=候 TOS 域扩面窗**：未认证注册端点=攻击面（任何人可注册机器=fail-open·拒）——端点形须带认证设计（token 门/TOS 侧预共享形）·非本窗范围（涉 TOS 侧面改动·候窗对表）。
- 效果锚达成路径：公钥达 TOS 权威位→TOS 侧注册档/连接面可见此机=「我们就能看到他了」。

## 三·定③ keeper Linux 形移植——技术可行·建议纳入本窗（I6 同窗）·排程取舍归任务书

- **技术可行 ✓**：Linux 形=systemd unit（TOS §1129 trimodel-server.service 同族形·Restart=always loopback）·Windows 形=schtasks（trilc daemon install 现役·LG-028 域知识族）——两分支形参照都在役·同窗施工量小（unit 模板+enable 一条链）。
- **建议纳入**：keeper 不装=断线无自愈——效果锚「可见此机」是持续性承诺非一次通快照·keeper=持续性面。任务书排程取舍归 CEO/COO（技术面意见=建议纳入）。

## 四·安装器形态——`thc install` 子命令形（§1162 CEO 勘正令随批·原独立 bin 裁废）

- **勘正随令（CEO 2026-12-24 10:00·「不应该叫 thc install 么？trilc install 不对吧」）**：安装器=`thc install` 子命令形——thc 命令族正形·学习 claude code cli 形（claude CLI install 子命令同形先例）·安装器=thc 全局能力不分域·**非 TriRLC 域专属 bin（原裁 `trilc-install` 名废）**。
- **域面语义勘正随令**：原「编排 CLI 语义不膨胀」裁语作废——CEO 裁=thc 为全局命令族（不分域）·install 与 domain/named 二模式并列=第三形态（全局能力位·非域专属）。
- **实现形**：thc-args parse 层增 install 子命令（第三 mode='install'·fail-closed 同族）+cli-install 执行体接线（P2.1 入口骨架同形·THC_USAGE help 即真源扩 install 行）·bin 面=thc 本体（无新 bin·package bin 零变更）。
- **关系=串行非父子**（不变）：thc install（装前初始化）→thc TOS（装后编排可用）——经 I1/I6 node/依赖安装衔接。

## 五·验收门四条（草案 §四 6 子锚归形）

1. **一次通门**：fresh 机/隔离环境跑 trilc-install 一次通=六步链全过或逐项如实报告（草案 6 子锚归此门）。
2. **效果锚门**（总锚·CEO 原话语义）：`thc TOS` 可见此机（TOS 侧注册档/连接面实证——非本机单方声明）。
3. **幂等/重跑门**：安装器可重跑——已装项显式跳过（I5 openssh「已装跳过」语义扩全链）·失败态可清可重入。
4. **留痕门**：全程 stdout 留痕（逐步骤结果行·失败定位面）。

## 六·使用依据

CEO 开工令 §1160（7f8d3355d）· COS 草案 208943e76（六步链 I1-I6/分离原则/三候面/验收锚建议）· **CEO 勘正令 §1162（d26f068c7·④随令改 thc install 子命令形·trilc-install 废）** · 增补二十二 A 收口先例（ssh config+hosts 双写同构）· keeper 形参照（v5 两机同构引擎·§1115/TOS systemd 双 unit §1129）· thc bin 形（P2.1 0389580·P2.2 判定矩阵）· 兜底三律（CEO 12-07 训话）

## 七·勘正记录（历史叙事留痕）

- 2026-12-24T01:50:28Z 初版④=独立 bin trilc-install（职责分域裁）——**§1162 CEO 10:00 勘正令随批作废**：thc install 子命令形（thc 全局能力不分域·claude cli 形先例）·原「语义不膨胀」裁语随令作废·trilc-install 名废。本卷 §四已随令改定形。
