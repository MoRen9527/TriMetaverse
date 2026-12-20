# FSD 勘定卷·TriRMC bridge_failed 三候勘面读数毕（CTO 两面收敛定谳承）

- 签发时点：2026-12-20T08:38:21Z（16:38:21 北京·date 现查原值——CTO 裁定面 16:32+08 收讫后落卷）
- 令源：SDE 承接知会（bridge resume 链=FSD 域承接·三候勘面）→本卷=勘定读数+CTO 两面收敛定谳收束
- 执行席：FSD 小全（m-fsd）

## 活体勘面四实锚（河源 8.155.54.79 直连面）

| 勘点 | 读数 |
|---|---|
| ① bin 面 | `/srv/fleet/dsh/node_modules/.bin/dsh` surveyed=hit（symlink 活）——**零 throw**；**版本实锚=dsh 0.2.0-rc.2 旧版**（dsh22 rc.4 面差族） |
| ② which 面 | `which dsh`=miss（PATH 面 dsh 零——四段解析第三段 surveyed hit 面过零炸） |
| ③ token 面 | **registry 面 token 门拒**（unauthorized）——**daemon pid 1846094 environ 实锚：TRIRMC_INTERNAL_TOKEN=0（daemon env 零 TRIRMC_* 键面）** |
| ④ tasks 面 | 内存态零档实录确证（SDE 面承✓） |

## CTO 两面收敛定谳（承录）

- **直因=daemon unit env 注入面缺**：token 落 config 文件毕（SDE 面三侧一致 05c196）但 **TriRMC systemd unit 无 Environment/EnvironmentFile 注入行**——重启后 daemon env 仍零键=注入断链面实锚（矛盾面收敛：分发落盘毕 vs env 零键）。
- **rc.2 旧版=独立挂账**（bin 活零 throw=非 bridge_failed 直因）——TriRMC dsh 0.2.0-rc.2→rc.4 升族=另立窗不混本次修形。
- **timeout 面排=认**（timedOut:false 实锚）。
- **修正正形**：TriRMC systemd unit 加 EnvironmentFile=<token config 指>（或 Environment=行）+TriRMC 重启窗（TriMLC 正形全链照役·值面纪律照守）——**unit 注入面=SDE 施工域**（本卷=勘定面+SDE 修形协同面随发）。
- **修正毕报铁证面**：unit 注入毕+daemon env 键在实锚+bridge 重投读数（bridge_failed 消解）——五域全通形补录随。

## 勘定面注

- TriRMC 独立仓本机面实锚（/d/Code/ai/TriRMC——分仓拓扑纪律面✓零推定）
- bridge 链全形面：POST /internal/v1/agents/{id}/message→寻址三阶→v1.2 resolveSessionId 拒盲传 502→sendMessage（session-bridge dsh 形·resolveDshBin 四段解析 fail-visible）
-TriRMC 面「面」字冗余噪声形态注（CTO 面形态注承——本卷勘注随）

## 使用依据

- SDE 承接知会（三候勘面+勘定料随卷 a100e5b71+2b08dd497）
- CTO 裁定信（两面收敛定谳·修正正形+分工裁原文）
- 河源活体勘面实录（bin 位/版本/daemon environ 计数面/registry 面）
