#!/usr/bin/env python3
"""trimmc-config-export — TriMMC config-cache 导出形脚本（phase-2 P2-2 预铸·2026-12-09）。

§B 面正形承录：data/config-cache.json＝非 UTF-8 加密缓存形（daemon 内存面持有
解密形）——迁移面＝daemon 级 config 导出面（API 形）·**非文件拷贝形**（缓存文件
迁移无益——加密形键与 daemon 绑定面候迁移窗核）。

本脚本＝预铸双形（P2-2 验收锚「脚本卷＋干跑读数（导出面 dry 输出）」）：
  --via-api   正形——daemon API 端点拉取（端点位＝daemon 侧新增·现役 404 缺位
              如实档——端点在位前 running 此形＝exit 3 端点缺如实）
  --copy-file 备选形——文件级拷贝（加密 binary 原样·零解密——**新机同 daemon
              版本＋同密钥面解密性候迁移窗核**（§B 实锚注·非正形候补）
  --dry       干跑读数（端点在性＋源文件面——零写零出机）

值面纪律（D-46）：全程零值回显——stdout 只报形/路径/尺寸/端点状态面。
退出码：0 导出毕／2 端点缺或源缺（如实）／3 参数面。
"""

import argparse
import json as _json
import os
import shutil
import sys
import urllib.request
from pathlib import Path

DEFAULT_BASE = "http://127.0.0.1:8712"
DEFAULT_TOKEN_ENV = "TRIMC_INTERNAL_TOKEN"
DEFAULT_SRC = "/srv/fleet/TriMMC/data/config-cache.json"
EXPORT_ENDPOINT = "/internal/v1/config/export"  # 候接端点（daemon 侧新增位）


def _token(token_env: str) -> str:
    return os.environ.get(token_env, "")


def via_api(base, token_env, out):
    token = _token(token_env)
    url = base.rstrip("/") + EXPORT_ENDPOINT
    req = urllib.request.Request(url, headers={"X-Internal-Token": token})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read()
        out.write_bytes(body)
        return 0, {"form": "via_api", "ok": True, "out": str(out),
                   "bytes": len(body), "note": "daemon 级导出面（正形）"}
    except urllib.error.HTTPError as e:
        return 3, {"form": "via_api", "ok": False,
                   "reason": f"HTTP {e.code}（端点缺位如实档——daemon 侧新增候）"}
    except Exception as e:  # noqa: BLE001 — never raises
        return 3, {"form": "via_api", "ok": False,
                   "reason": f"{type(e).__name__}: {str(e)[:150]}"}


def copy_file(src, out):
    if not src.is_file():
        return 2, {"form": "copy_file", "ok": False, "reason": f"源缺: {src}"}
    shutil.copy2(src, out)
    return 0, {"form": "copy_file", "ok": True, "out": str(out),
               "bytes": out.stat().st_size,
               "note": "加密 binary 原样拷贝（零解密·新机同版本+同密钥解密性候迁移窗核——备选形非正形）"}


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="TriMMC config-cache 导出形（P2-2 预铸双形）")
    p.add_argument("--via-api", action="store_true",
                   help="正形：daemon API 端点拉取（候接形——端点在位前 exit 3 如实档）")
    p.add_argument("--copy-file", action="store_true",
                   help="备选形：加密 binary 文件级拷贝（零解密·解密性候迁移窗核）")
    p.add_argument("--base", default=os.environ.get("TRIMC_DAEMON_BASE", DEFAULT_BASE))
    p.add_argument("--token-env", default=DEFAULT_TOKEN_ENV)
    p.add_argument("--src", default=DEFAULT_SRC)
    p.add_argument("--out", required=True, help="导出目标路径")
    p.add_argument("--dry", action="store_true", help="干跑读数（零写零拉·面面档）")
    a = p.parse_args(argv)
    out = Path(a.out)

    if a.dry:
        src = Path(a.src)
        print(_json.dumps({
            "dry": True,
            "via_api_endpoint": a.base.rstrip("/") + EXPORT_ENDPOINT,
            "src_file": str(a.src), "src_exists": src.is_file(),
            "src_size": src.stat().st_size if src.is_file() else None,
            "note": "干跑读数（零写零拉·P2-2 验收锚形）",
        }, ensure_ascii=False, indent=1))
        return 0

    if a.via_api:
        code, rep = via_api(a.base, a.token_env, out)
    elif a.copy_file:
        code, rep = copy_file(Path(a.src), out)
    else:
        print(_json.dumps({"error": "须 --via-api 或 --copy-file 择一（双形·零默认真触）"},
                          ensure_ascii=False, indent=1))
        return 3
    print(_json.dumps(rep, ensure_ascii=False, indent=1))
    return code


if __name__ == "__main__":
    import sys
    sys.exit(main())
