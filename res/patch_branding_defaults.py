#!/usr/bin/env python3
"""Patch hbb_common compile-time defaults to the ZhanQiu JD Cloud server.

The hbb_common submodule is upstream code, so the branded values are applied
at build time instead of committing changes inside the submodule itself.
This script is idempotent.
"""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "libs" / "hbb_common" / "src" / "config.rs"
SERVER = "117.72.39.12"
PUB_KEY = "ui7dlrwyjJlEzX7Yi3KeNLstAyYXaQtoywe3ZyD9piQ="

if not TARGET.exists():
    print("hbb_common config.rs not found; run git submodule update --init --recursive", file=sys.stderr)
    sys.exit(1)

text = TARGET.read_text(encoding="utf-8")
patched, n1 = re.subn(
    r"pub const RENDEZVOUS_SERVERS:\s*&\[&str\]\s*=\s*&\[[^\]]*\];",
    lambda _: f'pub const RENDEZVOUS_SERVERS: &[&str] = &["{SERVER}"];',
    text,
)
patched, n2 = re.subn(
    r'pub const RS_PUB_KEY:\s*&str\s*=\s*"[^"]*";',
    lambda _: f'pub const RS_PUB_KEY: &str = "{PUB_KEY}";',
    patched,
)
if n1 != 1 or n2 != 1:
    print(f"unexpected config.rs shape (servers={n1}, key={n2})", file=sys.stderr)
    sys.exit(1)

if patched != text:
    TARGET.write_text(patched, encoding="utf-8")
print("branded hbb_common defaults ready")
