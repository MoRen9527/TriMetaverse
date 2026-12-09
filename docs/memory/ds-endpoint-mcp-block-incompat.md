---
name: ds-endpoint-mcp-block-incompat
description: DeepSeek anthropic 端点拒收 mcp_tool_use/mcp_tool_result 内容块（CLI 历史重放原样上线）——窗口含此块即 422 砖化；DS 面禁 MCP 工具；修复=整块换 text 占位（scrub-mcp-blocks.py）
metadata:
  node_type: memory
  type: reference
  originSessionId: a261d389-ef8e-4878-9167-7f0c16446ee2
  modified: 2026-12-07T07:02:56.506Z
---

# DS 端点 × MCP 工具 = 422 砖化（2026-12-07 m-cfo 实锚）

## 教训一句

**DS（api.deepseek.com/anthropic）面现役期间，任何会话禁用 MCP 工具**——MCP 调用历史一旦进请求窗口，该会话每一请求都 422，直到历史被清洗。

## 机理

- Claude Code 把 MCP 调用/结果存为 `mcp_tool_use` / `mcp_tool_result` 内容块，历史重放时**原样上线**（type 改写挡不住：CLI 按工具名重发 mcp 变体）
- DS 反序列化器只认：text/image/document/thinking/server_tool_use/tool_use/tool_result/web_search_tool_result/web_fetch_tool_result/tool_addition
- GLM bigmodel 端点宽容（同块照收）→ GLM 时代用过的 MCP 调用是潜伏地雷，切 DS 后首次 resume 即爆

## 修复配方（实锚三轮·m-cfo 15:00:50 复活）

1. 停席（杀 claude 进程·看门狗会重拉，先杀）
2. 备份 transcript（`.fade/seat-transcript-archive/`）
3. 跑 `TriMetaverse/scripts/ops-local/scrub-mcp-blocks.py <transcript.jsonl>`——**整块置换为 text 占位**（tool_use 块+配对 result 双清；type 改写不够用）
4. 看门狗重拉 → ALIVE 探针验证
- `mcp_instructions_delta`（attachment 元数据）不用动；`server_tool_use` DS 接受

## 操作含义

- BOD 自身、14 席全部：DS 面不碰 codegraph_*/playwright/web_reader 等 MCP 工具（全局 CLAUDE.md 的 codegraph 纪律在 DS 面暂停）
- 受染会话 resume 前须先 scrub（BOD 旧档 7184895f/e887ddf3 在案）
- 切回 GLM 后禁令解除（GLM 宽容）

## 关联

- [[llm-limits-never-from-memory]]（模型事实先查证）
- [[local-settings-switch-self-targeting]]（同夜 provider 切换事故族）
- 正卷：BOD 台账 §一二一；工具：scripts/ops-local/scrub-mcp-blocks.py
