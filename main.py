# SPDX-License-Identifier: MIT
"""The honest restart popup, exactly as written in THE_LINE below."""
# spoken pass: say it once, flat, like a popup that does not care you copied it.

import os

THE_LINE = "Restart required. Clipboard wiped. You never opened the safe."


def popup_text() -> str:
    return THE_LINE


def main() -> None:
    out_dir = os.environ.get("OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(popup_text())


if __name__ == "__main__":
    main()
