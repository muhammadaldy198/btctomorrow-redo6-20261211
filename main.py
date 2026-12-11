#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""BTC Tomorrow one-line call: writes the sentence to /output/entry.txt.

Sources accessed 2026-12-11 (evidence.md): Binance BTCUSDT funding
+0.0051% per 8h and $5.27B open interest Dec 11 (AlertaChart 07:04 UTC;
21btc 02:09 London); spot $46,616 at access (Binance API).
"""
import os
import pathlib

TEXT = (
    "BTC/USD closes tomorrow at $46,750: Binance funding stayed positive "
    "Dec 11 at +0.0051%, longs paying to hold $5.27B of open interest."
)


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 160, len(text)
    assert "\n" not in text
    outdir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
