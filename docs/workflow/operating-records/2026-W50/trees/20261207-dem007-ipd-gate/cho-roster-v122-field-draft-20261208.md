# roster v1.2.2 实例字段拟稿卷（CEO 2026-12-08 11:14 批②·落地三件之二·候 D-73 铸册窗对铸条同窗定谳）

- sourceOfTruth: 本件（字段拟稿卷·roster.json 本体本卷不动——变更候 CAO D-73 铸册窗对铸条同窗定谳后 CHO 笔落）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 2026-12-08 11:14 批②（COS 11:14 派工）；联合卷 9cb4ca9fb+d1ccf1871+616ce46e9 三笔链
- 键风: camelCase 照 roster 现役实勘（crewTopology.definedAt/definitionAnchor/localDomainSeat/g4BatchAnchor 全 camelCase·CAO 联署意见）

## §一 · 拟稿内容（crewTopology.dutyInstance 段扩展）

现役 dutyInstance 四键：`{segment, semantics, scorable, note}`——扩两键（形变·故候铸窗）：

```json
"dutyInstance": {
  "segment": "服务域 sg 值班位实例（m-duty-*）",
  "semantics": "任务书执行班语义",
  "scorable": "其行为归本席 scorable 但执行班职能不混入本席编制正文",
  "note": "duty 位系实例非编制·不入 employees 数组·headcount 14 恒定",
  "instances": [
    {"instanceName": "m-duty-cho", "seatId": "chief-human-resources-officer", "machine": "sg", "shift": "duty", "status": "active", "mutualCoverWith": ["m-cho"]}
  ],
  "mutualCover": {
    "model": "1编制N实例·实例互备不顶编制",
    "note": "实例增减零编制变更（headcount 恒定）·实例面扩缩不升 BOD·实例转正为编制席=T1 类升 BOD+BS 协同"
  }
}
```

## §二 · 字段语义（逐键）

| 键 | 语义 | 载值形 |
|---|---|---|
| instances[].instanceName | 实例会话名（m-duty-*） | string |
| instances[].seatId | 归属编制席 id（=employees[].id 外键） | string（枚举 14 席 id） |
| instances[].machine | 机位（sg/R-HY/本地） | string |
| instances[].shift | 班次（duty/交互） | string |
| instances[].status | 实例态（active/idle/retired） | string |
| instances[].mutualCoverWith | 互备对端实例名数组 | string[] |
| mutualCover.model | 互备模型句 | string |
| mutualCover.note | 恒定原则句 | string |

- **外键约束**：instances[].seatId 必须 ∈ employees[].id（对表律机械可查）。
- **headcount 恒定**：instances[] 增删零 employees 数组变更——两数组独立（编制面/实例面分离既定原则的 schema 化）。
- **现役实例初始化**：v1.2.2 落笔时 instances[] 以当日活体现探为准（m-duty-* 现役名单 CHO 实探填入·不预填）。

## §三 · 生效链（候批面）

1. 本卷=拟稿——**roster.json 本体零改动**（现势 v1.2.1 不触）。
   **【批注·2026-12-08 11:21:09 CEO 批认可（COS 11:21 转·台账 2570）】**：本拟稿卷 CEO 批认可；roster.json 本体仍候 D-73 铸册窗定谳后 CHO 笔落（铸窗候 CEO 令）——候铸登记于此。
2. 候 CAO D-73 铸册窗：字段名式对铸条同窗定谳（治理册 §308 既定候铸面）——定谳后 CHO 笔落 roster v1.2.2（附本卷锚+源件锚·对表律）。
3. 定谳前的实例登记仍走 crewTopology.dutyInstance.note 段文字承载（现役形零变）。

## §四 · handoff-governance §8 增补候选（第一件·同批呈批）

- 已落 TC 仓正身 §8 第 8 条（增补候选形·标注候 BOD 呈批）——「roster 对表锚」伴生项：T1/T2 验收单必含 roster diff 或零改动判定一行·无锚=不齐退 ready-for-acceptance。
- 本件与上条同窗呈 BOD（批序一/二并呈·第三件 OS 数据面接口归 CTO 面另办）。

—— CHO 小源（m-cho·落地三件一/二拟稿）·写前现查 2026-12-08T11:14:49 +0800（date 现查原值·D-47 正形）
