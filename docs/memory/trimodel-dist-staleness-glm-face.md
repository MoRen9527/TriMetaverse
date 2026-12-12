# TriModel dist 陈旧陷阱+GLM 键权威源（2026-12-12 M4.5 实锚）

**教训一句**：TriModel 运行真身=dist/src（package main），src 已修 dist 未构建=「同 env 异果」首选根因——本例 src 已有 GLM 正门（glm-anthropic provider·GLM_API_KEY·bigmodel 默认）而 dist 仍旧形（glm 走 'anthropic' provider·读 ANTHROPIC_BASE_URL·缺省 api.anthropic.com），daemon child 无 ANTHROPIC_BASE_URL → 403 Request not allowed；manual 复现通=会话 env 恰带宿主 GLM 配置（**伪基线：manual env=os.environ 覆盖层，非纯目标 env**）。

**判据速查（trimodel 403/401/known 三态）**：
- `known=false`（STREAM 日志）→ 模型不在注册表=provider 注册门槛 env 未过（glm 族门槛=providers.has('anthropic')=ANTHROPIC_API_KEY）；
- 403 `Request not allowed` → URL 打错门（查 dist 版本的 baseUrl 语义）；
- 401 身份验证失败 → 键死（查 HKCU 用户级权威源·活键以「最近一次真实成功调用」回溯）。

**正形**：改 TriModel src 后必 npm run build（dist/src/client.js grep glm-anthropic 验新形）；多源键对表用 sha256 哈希（值面零打印）；daemon env 文件≠HKCU 用户级 env——psutil environ() 读的是进程启动快照，文件加载键（env.ts 不覆盖已存在）要读活进程。

**关联**：trirlc chat --headless 常驻席位接线全卷=TOS `TriCompany/docs/engineering/tcos-chat-headless-m45.md`+台账 §三三二；TriRLC 3d796c7/TriCompany 1403fad+1e547d4。
