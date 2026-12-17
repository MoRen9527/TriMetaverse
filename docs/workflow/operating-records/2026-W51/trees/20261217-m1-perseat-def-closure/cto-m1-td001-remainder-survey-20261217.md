# M1 余项清点勘卷（TD-001/TD-005 实现面 × tech-debt-ledger 对照）

- **令源**: COS 转达（charter ceo1217-M1·余项清点勘 CTO 承接·2026-12-17）
- **性质**: 读面勘定（不触施工窗）·M1 per-seat 定义收口的技术面配套清点
- **勘定对象**: TriRLC commit 8db831c（TD-005/TD-001/TD-023 并单·12 files +901/-61·base 426696b·2026-12-15 01:29:51 +0800·FSD 修毕提审→CTO APPROVE 裁决卷 9f0389500）
- **落卷时点**: 2026-12-17 11:25:24 +0800（date 现查）
- **勘定人**: CTO 小狄

## 一、勘定结论（一句）

TD-001/TD-005 技术实现面在 8db831c **已全链闭环**——ledger 两条 closed 定账**无翻案需求·无新增 ledger 行**；遗留面全部为**边界注记级观察项**（四项·不构成 reopen 依据·候需求驱动或随域外单另案）。

## 二、已落清单（六项·码面实锚）

1. **TD-005 写面白名单机制（核心面）**: src/orchestration/seat-policy.ts（SeatPolicyCardFields.writeAllowlist/allowedTools·resolveSeatPolicy 三级优先链 card→env→none·未配置=fail-closed 受控拒写·零硬编码单一根）。
2. **逐路径写校验接入**: file-write.ts L55 与 file-edit.ts L82 均 import checkSeatWritePath 并在写入前校验（三态显式错误码 seat_write_whitelist_unconfigured / seat_write_path_not_allowed / seat_write_allowlist_empty）。
3. **shell_exec 间接写面闸**: seat-policy.ts checkSeatShellExec（L238）——未配置整拒；白名单已配置须 allowedTools 显式列入 shell_exec 否则 seat_shell_exec_not_whitelisted。
4. **TD-001 per-seat 工具视图过滤**: agent-tool.ts listAgentsForDisplay 退役 TRIMC_BASE_URL M 面注册表拉取→改拉 TriRLC 名册视图端点（401/不可达显式报错禁静默）+ app.ts L2705 scope=rlocal 端点 + seat-roster-view.ts buildRlocalRosterView（仅 r- 系 14 席·m- 系零出现·contract resolver displayName）。
5. **TD-023 域认知重声明**: chat-headless.ts L202 每回合 user 消息前置重声明（不落盘·不进 resume 种子）+ 旧探针 33 件归档；席位身份链 L68-72（spawnSeat -n → env TRILC_SEAT_NAME → null）+ spawnSeat 子 env 钉（seat-sessions.ts）。
6. **测试与活体证据（提审在案）**: 白盒 test/seat-tool-policy.test.ts 26/26（允许/拒绝/未配置三路径+优先级链+shell 闸+名册视图过滤+重声明）+ agent-tool 13/13 + 全量 782=775 pass/7 fail（既有谱逐条对上·零新增）+ 活体断言四项全过（daemon pid 7600·r-cos Write 显式拒未落盘·自称/名册/视图过滤）。

## 三、ledger 对照裁定

- TD-001 条（tech-debt-ledger.md L18）: **closed**（验真锚 9f0389500+8db831c）——勘定确认 closed 定账准确，产品面部分已转 DEM-034（CPO 初判已落池·方案候选 P2·候周日评审四态裁）——技术面 closed 与产品面候选并行·边界清晰，无需动作。
- TD-005 条（L19）: **closed**（同锚）——现役注记口径「全席写面 fail-closed 缺省（席只走读面）；写面开放须配置面显式注入」与本卷实勘一致——无需动作。
- **裁定: 两条维持 closed·本勘定不新增 ledger 行·不产 reopen**。

## 四、候窗余项/边界清单（四项·观察项级·不翻案）

1. **shell_exec 命令内容级解析不在闸内（设计取舍·已知边界）**: 白名单已配置且 shell_exec 显式列入 allowedTools 时，命令内容可写任意路径（不做命令内容解析——命令解析不可靠，工具级显式授权=信任授予形态）。启用配置时此边界应在配置评审时点名。
2. **配置面现役零启用（现役姿态·非缺口）**: seats-rlocal.json 现役无席配置 writeAllowlist/allowedTools——全席 fail-closed 缺省（席只走读面）=12-15 值守解除口径。机制在役·配置待需求驱动（首例真写面需求出现时按 card 形 per-seat 配置）。
3. **M 面对等机制缺位（域外观察项·不入 TD-005 余项）**: 本单修复域=TriRLC（R 面 14 席）；M 面 TriMLC 席写面无同等 per-seat 白名单机制——如需对等治理属新提案，候需求驱动另案（不入本单 reopen 面）。
4. **env 形白名单粒度=daemon 级全局（边界注记）**: TRILC_SEAT_WRITE_ALLOWLIST/TRILC_SEAT_ALLOWED_TOOLS env 形为所有席共享同一配置；per-seat 粒度仅 card 形（seats-rlocal.json 席条目）。现役零配置下无实际差异；未来启用配置时建议优先 card 形。

## 五、M1 关联面（与 CPO 收口卷对表）

- CPO M1 per-seat 产品定义收口卷（cpo-m1-perseat-product-def-closure-20261217.md·TMV b7be59d2b）=产品语义面正身；本卷=技术面配套清点——**技术实现已在案（8db831c）·M1 minimal 分叉无新增施工需求**（接令回执口径不变）。
- 本席配合面: 余项勘定（本卷）+ 定义收口会签候 CPO 唤（如需）。

## 使用依据

- TriRLC 8db831c 码面实勘（seat-policy.ts/file-write.ts/file-edit.ts/chat-headless.ts/app.ts/seat-roster-view.ts 结构面+接入点 grep 实锚）
- TriMetaverse docs/workflow/hub-state/tech-debt-ledger.md L18/L19 现文本
- 裁决卷 9f0389500（TD-005/TD-001 合入裁决·2026-12-15）与派工单卷 19c2983dd（在案引用）
