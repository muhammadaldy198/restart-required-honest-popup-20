# SPDX-License-Identifier: MIT
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from main import THE_LINE, popup_text


def test_gate_shape():
    assert 1 <= len(THE_LINE) <= 199
    assert THE_LINE.strip()
    assert "\n" not in THE_LINE
    assert len(THE_LINE) == 61


def test_pivot_locked():
    assert popup_text() == THE_LINE
    assert THE_LINE.startswith("Restart required. Clipboard wiped.")
    assert THE_LINE.endswith("You never opened the safe.")
    for banned in ("cover letter", "thesis advisor", "not yet sent", "Downloading",
                   "spellcheck", "fixed the", "going once", "send button",
                   "righter", "autosave", "%", "five", "fifty-nine"):
        assert banned not in THE_LINE.lower(), banned


def test_writes_entry(tmp_path, monkeypatch):
    monkeypatch.setenv("OUT_DIR", str(tmp_path))
    import main
    main.main()
    out = (tmp_path / "entry.txt").read_text(encoding="utf-8")
    assert out == THE_LINE
    assert not out.endswith("\n")
