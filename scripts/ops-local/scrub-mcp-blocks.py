# -*- coding: utf-8 -*-
"""
scrub-mcp-blocks.py — repair Claude Code session transcripts for DeepSeek endpoint replay.

Root cause (2026-12-07 incident, m-cfo):
  Claude Code stores MCP tool calls/results as content blocks of type
  `mcp_tool_use` / `mcp_tool_result` and re-emits them when replaying history.
  The DeepSeek anthropic-compat endpoint (api.deepseek.com/anthropic) deserializer
  only accepts: text, image, document, thinking, server_tool_use, tool_use,
  tool_result, web_search_tool_result, web_fetch_tool_result, tool_addition.
  => 422 "unknown variant `mcp_tool_use` / `mcp_tool_result`" on EVERY request
  whose window contains such a block. Sessions poisoned while on GLM brick on DS.

Fix shape (verified 3 rounds, m-cfo 2026-12-07 15:00 alive):
  - type rewrite alone was NOT enough (wire still re-emitted mcp variant);
  - working fix = replace the whole MCP tool_use block AND its paired tool_result
    with plain text blocks ("[MCP ... elided]") — history stays consistent,
    no oracle references remain.

Usage:
  python scrub-mcp-blocks.py <transcript.jsonl> [--dry-run]
  Stop the seat process BEFORE running; back up the file first; relaunch via watchdog.

Notes:
  - mcp_instructions_delta attachments are session metadata, not replayed; leave them.
  - server_tool_use blocks are accepted by DS; leave them.
"""
import json
import sys


def scrub(o, stats):
    if isinstance(o, dict):
        t = o.get("type")
        if t in ("mcp_tool_use", "mcp_tool_result"):
            if o.get("tool_use_id") is not None:
                o.clear()
                o.update({"type": "text", "text": "[MCP tool result elided for DS endpoint compatibility]"})
            else:
                name = o.get("name", "?")
                o.clear()
                o.update({"type": "text", "text": f"[MCP tool call {name} elided for DS endpoint compatibility]"})
            stats[0] += 1
            return
        for v in o.values():
            scrub(v, stats)
    elif isinstance(o, list):
        for v in o:
            scrub(v, stats)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    path = sys.argv[1]
    dry = "--dry-run" in sys.argv
    stats = [0]
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if "mcp_tool_" not in line:
                out.append(line)
                continue
            try:
                d = json.loads(line)
            except Exception:
                out.append(line)
                continue
            before = stats[0]
            scrub(d, stats)
            out.append((json.dumps(d, ensure_ascii=False) + "\n") if stats[0] > before else line)
    print(f"scrubbed {stats[0]} block(s)" + (" (dry-run, not written)" if dry else ""))
    if stats[0] and not dry:
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.writelines(out)
        print("written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
