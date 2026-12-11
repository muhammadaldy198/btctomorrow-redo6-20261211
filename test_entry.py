#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Gate tests: one sentence, exact close, dated Dec 11 funding catalyst, <=160 chars."""
import os
import pathlib
import subprocess
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import main as entry


def test_gate():
    text = entry.TEXT.strip()
    assert 1 <= len(text) <= 160, len(text)
    assert text.count(".") >= 1 and "\n" not in text
    assert "$46,750" in text, "exact close level missing"
    assert "funding" in text.lower() and "Dec 11" in text, "dated catalyst missing"
    assert "+0.0051%" in text and "$5.27B" in text, "venue figures missing"
    assert "tomorrow" in text.lower(), "tomorrow close missing"
    for bad in [" if ", "unless", "$46,500", "$48,000", "$53,200"]:
        assert bad not in text, f"old-mechanism text present: {bad!r}"


def test_clean_run():
    repo = pathlib.Path(__file__).parent
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        result = subprocess.run(
            [sys.executable, str(repo / "main.py")],
            capture_output=True, text=True, timeout=30, env=env,
        )
        assert result.returncode == 0, result.stderr
        out = (pathlib.Path(tmp) / "entry.txt").read_text(encoding="utf-8")
    assert out.strip() == entry.TEXT.strip()
    assert 1 <= len(out.strip()) <= 160


if __name__ == "__main__":
    test_gate()
    test_clean_run()
    print("PASS gate+clean-run chars=", len(entry.TEXT.strip()))
    print(entry.TEXT.strip())
