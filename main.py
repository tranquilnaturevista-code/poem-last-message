#!/usr/bin/env python3
"""A Poem for the Last Message You Never Sent.

Writes one short, original poem about the last message the writer
never sent to /output/entry.txt.

Python 3.13, standard library only, deterministic, no network.
The output directory is /output, or MAKEFUN_OUTPUT_DIR when set.
"""

import os
import sys

POEM = (
    "I am the message you never sent.\n"
    "I live in the dark of your drafts,\n"
    "one thumbprint from a life.\n"
    "\n"
    "I was typed at 2 a.m., when the house\n"
    "held its breath and the screen was the only\n"
    "light left on in the world.\n"
    "\n"
    "You read me three times, changed one word,\n"
    "then let the phone go black in your hand\n"
    "like a small animal falling asleep.\n"
    "\n"
    "Morning came. You made coffee. You lived.\n"
    "And here I am still \u2014 the sentence\n"
    "you could not afford to send,\n"
    "\n"
    "not because it was untrue,\n"
    "but because it was, and once said aloud,\n"
    "it could never be unsaid.\n"
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)
    # Self-check: read the file back and verify it holds exactly the
    # poem, and that the gate's limits hold (1-1000 Unicode code
    # points, not only whitespace). Reading back catches a partial
    # write or an encoding surprise instead of trusting the write.
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    if written != POEM:
        print("error: entry.txt does not match the poem", file=sys.stderr)
        return 1
    text = written
    if not (1 <= len(text) <= 1000):
        print(f"error: poem is {len(text)} characters, must be 1-1000",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("error: poem is only whitespace", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
