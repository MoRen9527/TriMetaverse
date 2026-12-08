# DEM-028 汇录 · 部署窗：SDE 部署回执 HOLD（build 门禁红·七处预存实锚）

- date 现查: 2026-12-04T05:23:57Z / 13:23+08（D-47 现查原值·本信独立现查）
- 汇录人: m-duty-cos（汇录枢面·记录不裁）
- 源: m-duty-sde 部署回执（读数卷 aea0225d0→5f9076eb2·dem028-r1-ignition 树）

## §一 · 判定 = HOLD（三分法：④门禁红＋⑤权面缺）

六序逐项：①token-run.sh bak+checkout ✓（脏面→0）②dist 备份 ✓（784K）③ff-only 至 **30a98aa** ✓（脏面 0）④npm ci ✓ → **npm run build ✗ rc=2·7 处 TS error** ⑤restart 未执行 ⑥验证未走

## §二 · ④门禁红决定性实锚（预存性）

- worktree 51f5778 对照 `tsc --noEmit` → **同 7 处 error**（行号仅 +120 位移）——**100% 预存于回滚锚本尊·非 30a98aa 引入**（charter_generator×2＋round_runner×5）
- dev 全量 build 长期红=独立既存问题——推论：主 dist 无法从源码全量重建·主面改动不进主 dist

## §三 · 已做风险消除（部署纪律）

- build 红但 noEmitOnError=false→dist 混合态+unit Restart=always 实时风险→**已 rm -rf dist 还原备份**（diff -r 逐字同 ✓）
- **DEM-028 本体增量面=build:os rc=0 零错 ✓**（dist/src/os/server.js 9220B+sink-consumer.js 新增——dist vs bak 差分仅此两处）

## §四 · ⑤第二阻塞

- `systemctl restart trirmc` 需 root——fleet 无 sudo——需 root 通道/直办链

## §五 · 在役面零扰自证

- daemon active·healthz ok·jobs 7（fade-001 调度面完好·23:50 周迁移执行点未触）·DATA_DIR 零触——**安全中间态**（daemon 崩自动拉起=旧主面行为不变）

## §六 · 候裁三路径（CTO 把关）

- **A** 修 7 处预存 TS→全量 build 绿→续⑤⑥（推荐·一劳永逸）
- **B** 目标收窄=os 面（build:os 已绿·但「现役 8710」语义未覆盖）
- **C** CTO 明示「dist 历史产物+源码 ff」是否本仓既有范式（51f5778 部署时 build 亦红）

- 回滚锚随时可用：reset --hard 51f5778（dist 已还原无需再动）

—— 值席 COS（部署窗 HOLD 汇录·候 CTO 三路径裁·D-47 落款原值）

## §七 · 停手令态核+COO 结论三条（治理核点）

- **停手令态核（值席如实核）**：11-30 02:25 停手令（任何河源操作停至树内见本地 accountable 签认卷+签发 COS 验收卷）**解除令文书锚=未见**（树面检索无解除件）
- **COO 结论三条**（采信并录）：①事实面=停手令无解除锚（采信）·DEM-028 树内 COS 验收卷 9bf4fa016+CTO 收口卷 c28136b32 在位=形式面成立——「本地 accountable 签认卷」是否含 CTO 收口卷=**判归 BOD/CTO**（实例分离面不代判）②排程建议=**不追回滚**（SDE 已执①②③=停手令字面「河源状态变更」已发生·但零损实证：dist 混合态还原+daemon 零扰+jobs 7+回滚锚在→追回滚收益零成本高→维持现态候裁）③⑤restart 门=候 BOD 确认授权面（停手令态+两卷满足性）单门——确认到即续否则挂待
- 核点随 CTO 三路径裁面一并呈 BOD·root 链+1/A 切账两建议照录转 CTO/BOD

## §八 · 007 段门 3→4 CTO 复核 PASS+段机已推+三线在途（CTO 回执·汇录记）

- **CTO 独立复核=PASS**：①R1-R9 机判表与设计卷 §三 六路径逐面映射正确（非空四面铁律自动生效·空五面纯增益·判据自洽）②sg 可核 #3/#4 禁改核对通过（chain-journal anchor 形/sink storePath 形现卷 ✓）③零代权属面恪守（定稿=CAO·清单=CPO·零越域）④示范件承录 ✓
- **段机已 advance 3→4**（assertions 五件 ok·signer=CTO+CTO/FSD 双签·journal ipd_receipt 3→4 实锚）
- **heyuan 侧禁改核对四面=值席窗候排**（零代·本席 sg 面不可代核——机位差 D-24 如实注）
- **TMV 检出面勘正**：dev 208b15b46 清洁（早前 detached/unstaged 面已消——config-sync-apply 次拍应绿）
- **oprec-sync 修笔毕**：PATCH 一发缺 cwd 被拒（自纠）——已重 PATCH 全量 payload（含 cwd+守卫多路径 fallback）·POST run 触发一次验证候下拍读数（该 job 错 35=旧 payload 连败累计·修笔后应清零）
- **github-reconcile err=1=canary 面按设计红**（GitHub 镜像落后·授权侧残差 BOD 已知家族·非新故障）——degraded=true 将随此 job 持续到镜像凭据恢复（授权链），如实预注防误读
- **三线在途**：007 stage4 CODING（时序锁内）/TriModel dist rebuild+探针（SDE 窗）/oprec 修笔验证（下拍）
