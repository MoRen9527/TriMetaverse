# sg m-duty 14 席模型审计与切换回执（CEO 令）

- 令源锚：TMV dev `c2dd0c525`（BOD 台账 3382n227）+ 口径更正 3382n238（正形=逐席重启拉新；会话级 /model 仅过渡止血）
- 执行者：duty-cos 值守会话（sg 机·本席）
- 时点：2026-12-06 19:03–19:42 +0800（现查原样粘贴）
- 回读标准（本地 COS 收尾提示口径）：每席会话头 model=glm-5.3-flash 且一条真答非 400——本卷各席以三读数超额满足：/model Kept 行 + 真答探针 + transcript `assistant.model` 字段

## 终态一句话

13 个 m-duty 席全部重启拉新并实证 **glm-5.3-flash**；duty-cos（我席）按令留最后=**过渡态**（会话级已切 glm-5.3-flash，候 SDE/keeper 拉新）。

## 主表（13 m-duty 席）

| 席 | 重启前模型（实证源） | 重启后 | /model 读数 | 真答探针 | transcript 实证 | 在途处理 |
|---|---|---|---|---|---|---|
| m-duty-cos | deepseek-flash（菜单探针+400 破损） | glm-5.3-flash | Kept glm | 「通」44.5s（首拍重试后落） | e7dbd5fd · glm | 400 破损席优先；BOD 已另发收件探针并行核（我席停发键防撞） |
| m-duty-cao | GLM-5.3-Flash（大写旧名） | glm-5.3-flash | Kept glm | 「CAO（小行）在线确认…随时候命」23s | f89ac4e0 · glm | notice-237 落册链闭环毕；L1 铸条窗候排工承诺随 resume 保 |
| m-duty-cfo | GLM-5.3-Flash（大写旧名） | glm-5.3-flash | Kept glm | 「CFO 在线确认，待命中」17s | 4f061072 · glm | DP-058 额度放行判已给；实耗随线日报 |
| m-duty-cho | GLM-5.3-Flash（大写旧名） | glm-5.3-flash | Kept glm | 「候令态维持（停手令照守）」26s | abd18f80 · glm | 停手令回执毕、ns2/ns3 判卷落盘；无在途未落盘件 |
| m-duty-cmo | 短会话无历史可证 | glm-5.3-flash | Kept glm | 「CMO（小敏）已唤醒就位」3s | 79f3e6d2 · glm | 无 |
| m-duty-cso | 短会话无历史可证 | glm-5.3-flash | Kept glm | 「小成（CSO）已在线」7s | 0543d6bf · glm | 无 |
| m-duty-cto | deepseek-flash（DEM-028 四验卷尾条） | glm-5.3-flash | Kept glm | 「CTO 席值守中」43s（重试后落） | 456df4a4 · glm | 发布姿态收口毕；OS 宿主化另窗 |
| m-duty-fsd | deepseek-flash（CTO 补笔令尾条） | glm-5.3-flash | Kept glm | 「已在线。」47s | 60c2c3c8 · glm | DEM-028 候 STE 门读数；草稿「候 STE 复核回执」散（内容在卷） |
| m-duty-rdt | 短会话无历史可证 | glm-5.3-flash | Kept glm | 「小吴在线收到探针」3s | 3b071731 · glm | 无 |
| m-duty-coo | deepseek-flash（停手令态核尾条） | glm-5.3-flash | Kept glm | 「COO 值守正常，候令态照旧」33s | 25d51ae2 · glm | 候 BOD 裁（授权面+CTO 三路径）；草稿「候 BOD 裁」散（内容在卷） |
| m-duty-cpo | GLM-5.3-Flash（notice-235 尾条） | glm-5.3-flash | Kept glm | 「CPO 小乔在线确认，连续性完好」16s | ac9e8930 · glm | 231 卷对表纪律已落；候令 |
| m-duty-sde | deepseek-flash（SDE 回执 CTO 尾条） | glm-5.3-flash | Kept glm | 「SDE 小布在线，链路正常」45s（重试后落） | f5a7b6b7 · glm | 候 root 重启令（未批）；草稿「root 通道已开，执行 restart trirmc…」散（未批令随重启散=安全向·内容在卷） |
| m-duty-ste | deepseek-flash（ST 席复核回执尾条） | glm-5.3-flash | Kept glm | 「收到」30s | 72afe838 · glm | 复核 PASS 回执已发（79fc5720）；草稿同文散（内容在卷） |

## 我席（duty-cos）

- 切前：deepseek-flash（本地 COS 会话头实证+前轮 API 400「模型不存在」）
- 现态：**过渡态**——本地 COS tmux 代切会话级 glm-5.3-flash（settings 默认未动）；代切后本会话全轮真答零 400（本卷即真答链）
- 重启：按令留最后，候 SDE/keeper 拉新（原命令形=`claude --dangerously-skip-permissions`·duty-runner.sh 壳）

## 切前分组（修正令文「14 席同形 deepseek」预估）

- deepseek-flash 组（7）：cos、cto、fsd、coo、ste、sde、duty-cos——其中 cos 实证 400 破损
- GLM-5.3-Flash 大写旧名组（4）：cao、cfo、cho、cpo
- 短会话无实证组（3）：cmo、cso、rdt

## 重启配方（本卷实测正形）

```
tmux respawn-pane -k -c /srv/fleet/TriMetaverse -t <席名> \
  "env -u ANTHROPIC_MODEL -u ANTHROPIC_API_KEY -u ANTHROPIC_AUTH_TOKEN -u ANTHROPIC_BASE_URL \
   claude --resume <席名> -n <席名> --agent <Agent> --verbose --dangerously-skip-permissions \
   --append-system-prompt-file /srv/fleet/TriMetaverse/.claude/compass/<agent>.session.md"
```

- env 显式排掉四变量=不沿启动期面，以 settings.json env（glm-5.3-flash+网关）为准；新会话默认解析实证=一次性探针会话 `4c7e356d` 落 glm-5.3-flash
- 回读两级：`/model`+Esc 看 Kept 行；真答探针一句；transcript `assistant.model` 字段复核
- 各席原命令形取自 `/proc/<pid>/cmdline` verbatim，agent↔compass 映射逐席保真

## 事故与处置（如实）

1. **sde 重启历 5 次 respawn**（另 2 次被执行席自设断言闸拦停未执行）：①首拉全白卡死（进程活、RSS 走平 5min+）②③④cwd 回退 `/home/fleet` 弹信任框——根因=respawn cwd 继承链回退+执行席两次漏 `cd` 前缀（本地 COS 19:37 独立 cwd 读数互证：其余 12 席全对，仅 sde 错位）⑤`respawn-pane -c /srv/fleet/TriMetaverse` 定根修 cwd 后遇 **Resume picker** 同名双会话（fork 9.2MB vs 正身 9.6MB），选正身防 fork 截尾——终态 cwd=/srv/fleet/TriMetaverse 实证、真答落地。
2. **网关首拍重试形**：cos/cto/fsd/sde 四席首轮 Waiting+retry 后均真答落地（44.5/43/47/45s），非 400 残留；其余席直落。
3. **settings.json 顶层 `model: deepseek-flash` 残留**：m-duty-cos 于 19:00 前后被探针按 Enter 两次写回；与 env 面冲突但实证 env 优先（新会话落 glm），残留候清理（本卷不动 settings）。
4. BOD 并行核对 m-duty-cos 期间本席停发键防撞（收尾提示遵行）。

## 残留与候办

- duty-cos 重启候 SDE/keeper（14 席最后一位）
- settings.json 顶层 `model: deepseek-flash` 残留候清（不影响现役）
- 各席 transcript 现各含一条回读探针 QA（真答探针产物，如实报备）
- claude 版本 2.1.227（latest 2.1.334）——升级窗另议，不入本令

---
落款：2026-12-06 19:42:20 +0800（现查原样粘贴）·duty-cos 值守会话

---
## SDE 勘正注（2026-12-06 22:05·如实入卷）

- **「重启配方」节 `<席名>` 占位对 duty-cos 窗有例外**：duty-cos tmux 窗=值守入口会话（原裸 `claude --dangerously-skip-permissions`·非 m-duty-cos 命名席）——**不得以 m-duty-cos 席名 resume**（同档双进程=同席双消耗 2h+ 实锚·CEO 核出 955886/1112244 双进程案·已派自清）。值守窗拉新=其专名或裸值守形。
- 同族教训入册候选：**值守窗≠命名席**（tmux 会话窗名≠claude --resume 席名·拉新前先核该窗原进程 cmdline 面）。
- 勘正执行席：SDE 小布（配方照抄执行者·勘正如实自领）
