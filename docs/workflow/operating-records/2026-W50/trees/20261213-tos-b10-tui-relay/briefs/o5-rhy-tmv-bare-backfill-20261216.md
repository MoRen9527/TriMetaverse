# O5 准令①·河源 TriMetaverse.git bare 补齐段卷（BOD 准令承·SDE 归口）

- sourceOfTruth: 本卷（BOD O5 续接回执准令①·2026-12-16 00:11+08 收令·SDE 施工读数正身）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 施工窗起: 2026-12-15T16:12:07Z（date 现查锚）
- 前置链: 勘定卷 f0bcb3dd5 → 施工卷 14b179dd6（缺口发现面）→ BOD 准令①→本段

## §补齐施工读数（河源·毕 ✅·验收=sg↔河源双向可用+hash 级对表）

| 步 | 动作 | 读数 | 自检 |
|---|---|---|---|
| F0 | 施工前态 | bare validity=true·refs=1（孤立态原样在录） | 前态留痕 ✅ |
| F1 | origin+mirror 同构定形（同 TriCompany.git 形） | origin=ssh://fleet@47.245.122.61/srv/git/TriMetaverse.git（fetch+push）·remote.origin.mirror=**true**·fetch refspec +*:* | ✅ |
| F2 | sudo -u fleet git fetch origin（mirror 追平） | new refs 入（github/project/trimetaverse·github/wt 族·tag pre-trimc-baseline-20260707 等） | ✅ |
| F3 | 追平后读数 | refs=**68**（=sg 全谱）·HEAD=refs/heads/dev@**0f96703bd**（双侧同顶·含本日 O5 卷 merge 顶） | ✅ |
| F4 | serve-drill（河源 bare 可作克隆源） | git clone --bare 河源 bare→/tmp/drill-tmv.git：37 refs（36 heads+1 tag·clone --bare 不带 remote-tracking refs=正常形）·dev 顶=0f96703bd 对表 ✓·毕即清场 | ✅ |
| F5 | 机械级对表（河源→sg fleet 通道·非眼扫） | diff sg for-each-ref vs 河源 for-each-ref → **REFS-PARITY-IDENTICAL（68 refs hash 级逐行一致）** | ✅ 验收锚 |
| F6 | 属主全域清点 | /srv/git 下唯容器本身 root（预期形）·零 root 残留 | ✅ |

- 双向可用判读：河源←sg（mirror fetch 追平·流转拉腿 ✓）＋河源 bare 可作克隆源（serve 腿 ✓）——验收锚全落；sg→河源推送面（河源为上游的推）非镜像设计面·与 TriCompany.git 同判（如实注）
- 零现役触面：/srv/fleet/TriMetaverse 检出·TriCompany 部署目录·三机服务——全程未触（fetch 只写 bare 自身 refs/objects·fleet 属主）

## §准令②·教训并录（工程教训·供 CAO 面归口）

- **教训名**：/srv/git 类 root 容器目录下建 bare 的属主正形
- **坑形**：`/srv/git` 父目录 root:root 755——fleet 用户不可 mkdir，`sudo -u fleet git clone` 直落 /srv/git/TriCompany.git 时 Permission denied（首试零残留实锚 2026-12-16 00:04 窗）
- **正形**：root 只建空目录+`chown fleet:fleet` → `sudo -u fleet git clone --mirror` 入该目录——git 对象/refs 全程 fleet 写·零 root 残留（同 TriMetaverse.git 2026-12-14 先例形；本日 TriCompany.git/TriMetaverse.git 双例复证）
- **反面形**：root 跑 git clone 后 chown -R 补救——对象库中途 root 写入面难全清点（12-10 root git 残留雷族同源），禁用
- **适用域**：河源/sg 双机 /srv/git 容器族·一切 `sudo -u fleet` git 施工位

## §使用依据

- BOD O5 续接回执准令①②（2026-12-16 00:11+08 收令）+ 前置双卷（f0bcb3dd5 勘定面/14b179dd6 施工面）
- 河源/sg 活体探针读数（本卷·sudo -u fleet 形·值面零出机·零现役行为变更）
