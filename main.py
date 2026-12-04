#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week (make.fun).

Writes one line - next week's horoscope for a crypto wallet - to
/output/entry.txt. The line is a forecast with a twist: the coin you
sold moons, the one you kept flatlines, and the gas fees file for
custody. Three small pains every tired degen recognises, compressed
into one horoscope line.
"""

import os

LINE = (
    "Next week: the coin you sold moons, the one you kept flatlines, "
    "and your gas fees file for custody."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Self-check the gate before writing: 1-140 characters, at most
    # 20 words, exactly one line, no trailing newline.
    assert 1 <= len(LINE) <= 140, "gate: entry must be 1-140 characters"
    assert len(LINE.split()) <= 20, "gate: entry must be at most 20 words"
    assert "\n" not in LINE and LINE == LINE.strip(), "gate: one line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads /output as another user: leave the file
    # world-readable whatever the sandbox umask is.
    os.chmod(os.path.join(out_dir, "entry.txt"), 0o644)


if __name__ == "__main__":
    main()
