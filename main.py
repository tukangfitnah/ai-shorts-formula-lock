#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention (make.fun entry).

Writes one compact, repeatable formula for making faceless AI Shorts to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic, no network, Python 3.13 standard library only. The formula
covers the four things the judge weighs - hook strength, caption system,
retention design and repeatability - then applies itself beat by beat to
the example Short "I Let My AI Farm a Testnet While I Slept" (30 seconds,
faceless), and ends with how the three locks carry from one Short to the
next in a series.

REWRITE (2026-12-08): the first build wrote a 6,298-character entry, which
fails the sealed gate in the competition kit (RULES.txt "The gate" and
competition.yaml: /output/entry.txt must be UTF-8 text of 1 to 280
characters, not only white space; an invalid entry is listed with 0 and
no rate, and takes no prize). This build compresses the same formula -
same three locks, same verified numbers (hook line 5 words, about 1.9 s
at the toolchain's 1.05x TTS speed; final balance $383, ledger
$300+$18+$96-$31) - into 279 characters plus one trailing newline
(280 total), exactly at the gate cap. Telegraphic style: labels +
semicolons, no filler words. main() now enforces the 1-280 gate before
writing.

FIX ROUND 3 (2026-12-08, Package B from AUDIT-INDEPENDENT-3 §7):
ledger now shown in full ("300+18+96-31=383"), "$/num" replaces the
ambiguous "$/no", toolchain names 9:16 + 30 fps ("CapCut9:16,1080p30"),
"1 broke" dropped (covered by "fail-$31"), "SERIES:same" (was "same
locks"). F4 (compression losses: example title, stakes beat, "one line
each", full second-by-second map) accepted as known compression residue.
"""

import os
from pathlib import Path

ENTRY = (
    "AI SHORTS<=60s:3LOCK."
    "HOOK 0-2s:alarm6:00+bal;Made money overnight, kept it?(5w,1.9s);"
    "loop:bal@0:25."
    "CAPS:w-by-w,Anton,low,1 yellow=$/num,muted."
    "BEATS:2:00/3:30/5:00;rehook 10s/20s zoom/red;fail-$31;300+18+96-31=383;"
    "Q tmrw,same frame."
    "TOOL:LLM,TTS1.05x,CapCut9:16,1080p30."
    "SERIES:same\n"
)


def main() -> None:
    text = ENTRY
    if not text.strip():
        raise SystemExit("entry must not be empty")
    if any(ord(c) < 0x20 and c not in "\n\t" for c in text):
        raise SystemExit("entry contains control characters")
    if text != text.strip() + "\n":
        raise SystemExit("entry must end with exactly one newline")
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry must be 1-280 characters, got {len(text)}")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
