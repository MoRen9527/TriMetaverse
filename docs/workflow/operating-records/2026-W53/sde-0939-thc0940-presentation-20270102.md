# SDE 推装记录 0939：TABLET thc 0.9.40（呈现窗——自回显 b 形+预览兜底+activity ❯ 前缀修形）

> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W53/sde-0939-thc0940-presentation-20270102.md
> syncMode: 部署收口记录（静态归档·不回写）
> lastSyncedAt: 2027-01-02T19:27:04+08:00

- 执行席：SDE（m-sde）
- 令链：BOD 推装令（19:25·CTO 三轴全过 87/0+1027/5·wire payload 100% 零动）+FSD 交接同步（19:25·增补词面探锚+TD-F14 勘察请求）
- 窗时刻：19:25 受令 → 19:26 收针（第十熟路窗）·IPD 骨架顺延 0.9.41 照裁

## 推装面（TABLET=本机宿主·0.9.39 → 0.9.40）

- 工件身份链：HEAD=bf97877（19:21:47·base 57371e7·5 文件 +263/−37）·src 脏差=0·dist 19:20:08=commit 前纯构建·pkg=0.9.40·stage 快照先于安装
- 依赖对表：零漂移（DEPS-IDENTICAL）→ overlay 一步装
- 回滚锚：trirlc.bak-0.9.39-20270102（pkg 0.9.39+README+dist 147 文件）

## 完工探针（BOD/FSD 全绿）

- `thc --version`=**0.9.40** ✓
- **自回显单行回执族**：formatSelfMessageReceipt ×3+`✓ 已发送` ×2+selfViewOpts（tui ×6）+truncateDisplayWidth ×2（EAW 40 列）——五入口同构词面族在装 ✓
- **activity 清行首 ❯**：emitLine ×13+formatPromptClearPrefix ×2 在装 ✓
- wire POST body 零动（CTO 门审面·fix diff 未触 wire 面词源）✓
- 旁证：seat --list 照常·renderChunkFinal=2·stage↔installed 全等

## TD-F14 前置勘察（FSD 请求·TCOS 只读·值面零出）

- `/srv/fleet/council-acp-tos`=**非 git 仓**（裸部署件目录：dist+node_modules+package.json·零 lineage）
- 部署件身份：**package.json name=trirlc version=0.9.19**（12-19 时代 build·对应 sg TriRLC checkout 87b73a3 19:19 接线期线）
- 双 pid 2726272/2726273=`node dist/council-acp/main.js`（ppid=1·12-31 21:30:26 起）=**systemd 双 unit 现役**：council-acp-cos.service+council-acp-coo.service（TOS migrate 2026-12-30 §1553·WorkingDirectory=/srv/fleet/council-acp-tos·**EnvironmentFile=/srv/fleet/council-acp-{cos,coo}.env 分席档**·ExecStart=node dist/council-acp/main.js）
- **activity 跨仓窗含义（FSD 裁面）**：0.9.19 时代件=activity 跨仓三点方案落码前提=部署件换新（TriRLC 现 HEAD build 推装）或 git 化——artifact 与源仓关系=部署件拷贝形（非 git 谱系）

## 使用依据

- BOD 推装令+FSD 交接（19:25）·TriRLC bf97877 diff+发射词面逐项·TCOS 只读勘察（unit 形+pkg 面·值面零出）
- 手法族基线：sde-0929~0938（stage 快照+依赖判据+词面探针）·D-03/D-13/D-46/D-94/D-47（零触发）
