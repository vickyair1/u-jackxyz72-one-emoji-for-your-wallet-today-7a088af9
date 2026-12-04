#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — entry program (v2 push).

Writes exactly one emoji to /output/entry.txt: the shaking face,
a wallet trembling at today's volatility.
"""

import os
from pathlib import Path

EMOJI = "\U0001FAE8"  # shaking face


def validate(emoji: str) -> bytes:
    # Brief criterion 5: exactly one single emoji and nothing else.
    # U+1FAE8 is one codepoint: no ZWJ sequence, no variation selector,
    # no second emoji, no words, letters, numbers, punctuation or padding.
    assert len(emoji) == 1, f"codepoint count {len(emoji)} != 1"
    assert ord(emoji) == 0x1FAE8, f"unexpected codepoint U+{ord(emoji):04X}"
    assert emoji.strip() == emoji and emoji, "padding or empty entry"
    data = emoji.encode("utf-8")
    assert data == b"\xf0\x9f\xab\xa8", f"unexpected bytes {data.hex()}"
    # Sealed gate: UTF-8 text of 1 to 280 characters, not only white space.
    assert data.decode("utf-8") == emoji
    assert 1 <= len(emoji) <= 280
    return data


def main() -> None:
    data = validate(EMOJI)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
