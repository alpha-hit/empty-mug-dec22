#!/usr/bin/env python3
"""Format test: one text, at most 160 characters, empty mug at 3 PM."""

import subprocess
import sys
import tempfile
from pathlib import Path

from main import LINE


def test_line_format() -> None:
    assert 1 <= len(LINE) <= 160, f"{len(LINE)} chars exceeds the 160 limit"
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert "mug" in LINE and "3:04 PM" in LINE


def test_program_output() -> None:
    here = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory() as tmp:
        result = subprocess.run(
            [sys.executable, str(here / "main.py")],
            capture_output=True, text=True, check=True,
            env={"MAKEFUN_OUTPUT_DIR": tmp, "PATH": "/usr/bin:/bin"},
        )
        assert result.stdout.strip() == LINE
        assert (Path(tmp) / "entry.txt").read_text(encoding="utf-8") == LINE + "\n"


if __name__ == "__main__":
    test_line_format()
    test_program_output()
    print(f"OK: {len(LINE)}/160 chars, single text, program output matches")
