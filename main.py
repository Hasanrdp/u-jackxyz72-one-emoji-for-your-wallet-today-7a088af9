#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — entry program.

The wallet, today, is dead. Not resting, not charging, not bouncing back:
dead. So the entry is a headstone: one emoji, and nothing else.

The program writes exactly that one emoji to /output/entry.txt, then
checks its own output before it prints anything: the file must hold one
character, four UTF-8 bytes, matching the pinned hash below. If the check
fails the program exits non-zero and writes nothing it would stand by.
"""

import hashlib
import os
import sys

EMOJI = "\U0001faa6"  # HEADSTONE
EXPECTED_BYTES = 4
EXPECTED_SHA256 = "10ad61b5716e0a985526ac9009db386dc49aaf8ab2eb3ed3be90d2e249c49ab0"
OUTPUT_PATH = "/output/entry.txt"


def build_output() -> bytes:
    """Encode the entry and prove it is exactly one emoji."""
    data = EMOJI.encode("utf-8")
    if len(EMOJI) != 1:
        raise ValueError("entry is not exactly one character")
    if len(data) != EXPECTED_BYTES:
        raise ValueError("entry is not exactly four UTF-8 bytes")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("entry bytes do not match the pinned hash")
    return data


def main() -> int:
    data = build_output()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    # Read the file back and prove what landed on disk is the pinned
    # entry, not just what this process meant to write.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != data:
        raise ValueError("bytes on disk do not match the pinned entry")
    print("wrote " + OUTPUT_PATH + " (" + str(len(data)) + " bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
