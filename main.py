"""Entry generator: one emoji for the wallet.

Writes the shaking-face emoji to the entry output file so the
judge reads exactly one emoji and nothing else.
"""

import os
import sys
import unicodedata

WALLET_EMOJI = "\U0001FAE8"  # shaking face
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def entry_bytes():
    """Return the exact bytes that belong in the entry file."""
    return WALLET_EMOJI.encode("utf-8")


def looks_like_single_emoji(text):
    """True when text holds one emoji codepoint and nothing more."""
    if len(text) != 1:
        return False
    category = unicodedata.category(text)
    return category.startswith("S") or ord(text) > 0xFFFF


def write_entry():
    """Validate the payload, then write it with no trailing newline."""
    if not looks_like_single_emoji(WALLET_EMOJI):
        raise ValueError("entry payload is not a single emoji")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(path, "wb") as handle:
        handle.write(entry_bytes())
    return path


def main(argv=None):
    """Write the entry file and report where it landed."""
    path = write_entry()
    print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
