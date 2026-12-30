#!/usr/bin/env python3
"""Static audit for single-file interactive HTML study guides.

Checks:
  1. Zero raw LaTeX delimiters/commands in HTML prose (outside <script>/<style>).
  2. Zero raw underscore subscripts in visible HTML text nodes.
  3. Zero banned casual/folksy metaphor phrases in visible text.
  4. Optional check for unexpected excluded-topic terms.
  5. Syntax check (`node --check`) on every inline <script> block.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

DEFAULT_METAPHORS = [
    "仿佛",
    "犹如",
    "好比",
    "好似",
    "宛如",
    "就像",
    "打个比方",
    "打比方",
    "换句话说就是",
    "通俗来讲",
    "形象地说",
    "可以想象成",
]

RAW_LATEX_TOKENS = ["$", "\\frac", "\\Delta", "\\theta", "_{", "^{"]


def strip_code_blocks(html: str) -> str:
    no_script = re.sub(r"<script\b[^>]*>.*?</script>", "", html, flags=re.S | re.I)
    return re.sub(r"<style\b[^>]*>.*?</style>", "", no_script, flags=re.S | re.I)


def main() -> int:
    parser = argparse.ArgumentParser(description="Static quality audit for study-guide HTML.")
    parser.add_argument("html_path", type=Path, help="Path to the HTML file to audit.")
    parser.add_argument(
        "--ban-phrase",
        action="append",
        default=[],
        help="Additional metaphor/style phrase to forbid (repeatable).",
    )
    parser.add_argument(
        "--exclude",
        action="append",
        default=[],
        help="Topic phrase to report occurrences for (verify it appears only in exclusion notices).",
    )
    parser.add_argument("--skip-js", action="store_true", help="Skip node --check validation.")
    args = parser.parse_args()

    html = args.html_path.read_text(encoding="utf-8")
    prose = strip_code_blocks(html)
    plain = re.sub(r"<[^>]+>", " ", prose)
    compact_len = len(re.sub(r"\s+", "", plain))

    latex_hits = [tok for tok in RAW_LATEX_TOKENS if tok in prose]
    underscore_hits = re.findall(r">[^<]*[A-Za-zθ]_[A-Za-z0-9\u4e00-\u9fff]+[^<]*<", prose)
    metaphors = DEFAULT_METAPHORS + args.ban_phrase
    metaphor_hits = [w for w in metaphors if w in plain]

    print(f"File: {args.html_path}")
    print(f"Total chars: {len(html):,} | Visible prose chars: {compact_len:,}")
    print(f"Raw LaTeX hits: {latex_hits}")
    print(f"Visible underscore hits ({len(underscore_hits)}): {underscore_hits[:10]}")
    print(f"Metaphor hits: {metaphor_hits}")

    for m in re.finditer(r'<article id="([^"]+)"(.*?)</article>', html, re.S):
        aid, body = m.group(1), m.group(2)
        tlen = len(re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", body)))
        tbls = len(re.findall(r"<table\b", body))
        svgs = len(re.findall(r"<svg\b", body))
        print(f"  {aid:10s} | text={tlen:5d} | tables={tbls} | svgs={svgs}")

    for term in args.exclude:
        matches = [m.start() for m in re.finditer(re.escape(term), plain)]
        print(f"Exclusion check '{term}': {len(matches)} occurrence(s)")
        for pos in matches[:5]:
            snippet = re.sub(r"\s+", " ", plain[max(0, pos - 24) : pos + len(term) + 32]).strip()
            print(f"  ...{snippet}...")

    failed = bool(latex_hits or underscore_hits or metaphor_hits)

    if not args.skip_js:
        node = shutil.which("node")
        if not node:
            print("WARN: 'node' not found in PATH; skipping JS syntax check.")
        else:
            scripts = re.findall(r"<script>(.*?)</script>", html, flags=re.S)
            for idx, sc in enumerate(scripts):
                with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as tmp:
                    tmp.write(sc)
                    tmp_path = Path(tmp.name)
                try:
                    res = subprocess.run([node, "--check", str(tmp_path)], capture_output=True, text=True)
                    if res.returncode != 0:
                        print(f"JS syntax error in inline script #{idx}:\n{res.stderr}", file=sys.stderr)
                        failed = True
                finally:
                    tmp_path.unlink(missing_ok=True)
            print(f"Inline JS syntax checked: {len(scripts)} block(s)")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
