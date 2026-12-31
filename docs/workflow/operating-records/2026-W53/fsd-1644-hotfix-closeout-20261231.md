# FSD 0.9.27 帧缓冲管理毕报（fsd-1644-hotfix·红检级速回·实证先于修）

- 时刻面：2026-12-31 晚窗（UTC+8）·令源=CTO 勘修令（§1644·TCP 分帧边界强候选实证先行照令）
- tip=d80f54c（origin GitHub+sg-server 双腿推成验真 ls-remote）

## 实证面（parseWsFrames 纯函数抽取·三型白盒直测）

- **型①分帧边界**：ping 帧字节切两半——首 half 零帧 rest 留·二 half 拼全帧出（「两半发→pong 回」判据白盒面——pong 帧达断言 0x8a+payload roundtrip）
- **型②粘包多帧**：text+ping+pong 三帧 concat 一次 parse 三帧齐出（零残全谱切净）
- **型③126 扩展残帧**：扩展头半截零出留·全帧达出 200 payload 面
- **实证结论=现役残帧面已具**（len 判 break+126 判照守——强候选「残帧错解」排除面·缓冲管理标准形已在——加固=函数化正形非逻辑修形）

## 修形（加固正形·单源消双源漂移）

- 帧循环消费 parseWsFrames 接线（frames 遍历·opcode 分派面照搬 0x9/0xA/0x8/0x1 四型·buf=rest 下拍续读）——parseWsFrames 白盒 export（TT-Zc 恒绿守恒面）——**零逻辑差函数化**（现役语义同源·双源漂移面消）
- TT-Zb 源级断言随消费形改（f.opcode 面·encodePongFrame(f.payload) 面）

## 门禁读数

1. **分段 ping 断言 ✓**：TT-Zc 型①（两 half→拼全帧→pong 帧达 0x8a 判据）
2. **粘包多帧断言 ✓**：TT-Zc 型②（三帧一次切齐出）
3. **text 三型零回归 ✓**：TT-Zb（f.opcode 分派面·council_message/chunk/activity 三型基座照守）+TUI 族 **39/39**
4. **全量 ✓**：**989 面 984/5**（既有五名恒态零新增·净增 TT-Zc 一案）·tsc RC 0

## 五要素包

| 要素 | TriRLC（单域） |
|---|---|
| 分支 | dev |
| tip | d80f54c（双腿推成验真） |
| base | d886575（0.9.26） |
| diffstat | 3 文件+46/-26 |
| selftest | 989 面 984/5（既有五名恒态） |
| journal | 本卷 fsd-1644-hotfix |

bump 0.9.26→0.9.27 随窗铸（patch 红检即发形）。

## 技术债务标记

- 零 fin/extended-64bit 面（127 扩展+分片帧零涉——council 事件 KB 级照役·控帧面候窗）
- parseWsFrames=客户端面（daemon ws 通道解帧面同族候统一窗——双源面 daemon 侧独立形照役）
- 活体面=TABLET 位推装后（0.9.27 dist 长连+活动流量期分段面活体读数随窗）

## 候令面

- CTO 门审（0.9.27 patch 红检形）·SDE 推装随令（0.9.27 dist=d80f54c·TABLET 位）·活动流量期断密度活体读数=推装毕随窗毕报
