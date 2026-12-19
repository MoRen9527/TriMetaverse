# FSD 勘验卷·TriRLC dist 陈旧破案（CEO 实连急件·BOD 转派）

- 签发时点：2026-12-19T09:00:43Z（17:00:43 北京·date 现查）
- 触发：CEO 16:40 实连报「没接上历史」→BOD 诊断「TriRLC dist=bundle 快照形陈旧（13:52）」转派修法单三步（重建/冒烟/毕报）
- 执行席：FSD 小全（m-fsd）

## 修法单三步执行记录

### ① TriRLC 重建

- `cd /d/Code/ai/TriRLC && npm run build` → BUILD_OK（RC=0）
- `dist/cli.js` mtime = Dec 19 16:42（新面）

### ② 冒烟断言——正确探面定谳（BOD grep 面差如实注）

**BOD 修法单 grep 面（`grep -c "replay-rejoin|loadSession" dist/cli.js`）=探面差**：

- TriRLC dist=**tsc per-file 编译面，非 bundle 单文件快照形**——r-ink-tui 代码不在 `dist/cli.js` 内。
- r-ink-tui 面=runtime 动态 import（`import('@trimetaverse/tricode/r-ink-tui/render.js')`）→ `node_modules/@trimetaverse/tricode` **junction symlink** → `/d/Code/ai/TriCode`（readlink 实锚）→ **运行时解析面=TriCode dist 直面**。
- 故 `dist/cli.js` grep=0 是入口文件不含 r-ink-tui 的结构事实，**非缺码非陈旧**。

**正确探面读数（TriCode dist 新码三面全命中）**：

| 探针 | 读数 |
|---|---|
| `dist/r-ink-tui/acp/replay-rejoin.js` | 在位（line 1 命中） |
| `dist/r-ink-tui/hooks/useAcpSession.js` | loadSession 命中 4 处 |
| `dist/r-ink-tui/app.js` | acp-ssh 命中 5 处 |
| render.js acp-ssh | =0（backend 形在源面，符合预期） |

**runtime=新码面判定**：junction 直指 TriCode dist 新面（15:51 新码），CEO 实连运行时加载面=新码照面，非陈旧。

### ③ 「没接上历史」真面定性

- 真面=**显示面零接线**（定谳卷 `fsd-tui-autoresume-verdict-20261219.md`·bd1e8c8d3 承）：
  - boot 链自动 resume 最近会话=已工作形（session/list 9 会话跨进程可见+resume 通）。
  - 体感面缺历史=**dsh 零协议帧+③显示面薄层候接线窗面**——display-history rebuild 通道面定后接线。
- **dist 陈旧面不成立**（如实注，不代裁）：BOD 诊断「bundle 快照形」与实勘「tsc per-file+junction runtime 解析」面差在此留痕；CEO 体感根因=显示面候薄层窗，非构建陈旧。

## 结论

- BOD 修法单①②=完成面（重建毕+冒烟锚=正确探面读数齐）。
- 修法单②「实连 boot 链探针」面：静态新码面已证 runtime 可达；历史渲染接续断言=候③薄层接线窗（协议帧面定后），本卷如实注候面照。
- 毕报回执已发 BOD（msg_id d7878d93，17:00 前后）+COS 双达随发。

## 使用依据

- BOD 急件修法单原文（三步形）
- 定谳卷 fsd-tui-autoresume-verdict-20261219.md（bd1e8c8d3）
- 实勘读数：TriRLC dist/cli.js mtime / junction readlink / TriCode dist 三面 grep
