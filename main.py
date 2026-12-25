#!/usr/bin/env python3
"""Write one 160-character text from an empty mug at 3 PM.

The joke is a callback: the owner promised at 9:12 that one last
coffee would make them "lock in". By 3 PM the mug is empty, the
lock-in has expired, and the spreadsheet is winning the afternoon.
The text uses a casual lowercase texting voice, with the specific
morning timestamp doing the setup, the "unlocked" reversal as the
turn, and a one-word plea as the final punch.
"""

import os
import sys

TEXT = (
    "hi, your mug. at 9:12 you said 'last one, then we lock in.' "
    "it's 3 PM, i'm empty, we're unlocked, and the spreadsheet "
    "just lapped us. refill?"
)

MAX_CHARS = 160
REQUIRED = ("mug", "3 PM", "empty", "refill")


def validate(text):
    """Check the text against the competition gate and the brief."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("text must be a non-blank string")
    if len(text) > MAX_CHARS:
        raise ValueError(f"text is {len(text)} characters, over {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("text must be a single message on one line")
    if text != text.strip():
        raise ValueError("text must not have leading or trailing space")
    for needed in REQUIRED:
        if needed not in text:
            raise ValueError(f"text must mention {needed!r}")
    # The whole message must survive a UTF-8 round trip unchanged.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("text is not clean UTF-8")
    return text


def self_test():
    """Exercise validate() on the entry and on known-bad inputs."""
    assert validate(TEXT) == TEXT
    assert 1 <= len(TEXT) <= MAX_CHARS
    for bad in ("", "   ", "x" * (MAX_CHARS + 1), "mug\n3 PM empty refill"):
        try:
            validate(bad)
        except ValueError:
            continue
        raise AssertionError(f"validate accepted bad input: {bad!r}")
    return True


def output_path():
    """Prefer /output/entry.txt, fall back to ./entry.txt locally."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main(argv):
    self_test()
    text = validate(TEXT)
    if "--check" in argv:
        print(f"ok: {len(text)} characters, self-test passed")
        print(text)
        return 0
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
