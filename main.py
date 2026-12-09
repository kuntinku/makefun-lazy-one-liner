#!/usr/bin/env python3
"""The Snooze Alarm — make.fun entry.

Writes one line to /output/entry.txt: the funniest one-liner about being lazy
"""

import os

ENTRY = (
    "I set an alarm for 6 AM, then set a second alarm to snooze the first one."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
