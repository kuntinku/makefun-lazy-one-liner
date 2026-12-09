#!/usr/bin/env python3
"""The Snooze Alarm — a lazy one-liner for make.fun.

This entry is a single joke about laziness, written as one line of
text and saved to entry.txt for the bounty grader.

The joke: setting an alarm is already the responsible thing to do,
and this speaker immediately undermines it by setting a second alarm
whose only job is to snooze the first. Laziness, automated one step
further — the alarm clock does the avoiding for you.

The program around the joke is intentionally minimal: it validates
that the line is one sentence inside the bounty's character cap,
then writes it to the output directory the grader provides.
"""

import os
import sys

# The bounty allows up to 200 characters. This line is 73.
CHAR_LIMIT = 200

ONE_LINER = (
    "I set an alarm for 6 AM, then set a second alarm "
    "to snooze the first one."
)

ENTRY_FILENAME = "entry.txt"


def get_output_dir():
    """Where the grader expects entry.txt; /output unless overridden."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate_line():
    """Enforce the two rules the bounty actually checks.

    The line must be exactly one line of text, and it must fit inside
    the character limit. Anything else is a bug, and it is better to
    fail here with a clear message than to hand the grader a bad file.
    """
    if not ONE_LINER.strip():
        sys.exit("error: one-liner must not be empty")
    if "\n" in ONE_LINER:
        sys.exit("error: one-liner must not contain a newline")
    if len(ONE_LINER) > CHAR_LIMIT:
        sys.exit(
            f"error: one-liner is {len(ONE_LINER)} chars, "
            f"limit is {CHAR_LIMIT}"
        )


def write_entry(directory):
    """Write the one-liner plus a trailing newline to entry.txt."""
    os.makedirs(directory, exist_ok=True)
    destination = os.path.join(directory, ENTRY_FILENAME)
    with open(destination, "w", encoding="utf-8") as file_handle:
        file_handle.write(ONE_LINER + "\n")
    return destination


def main():
    validate_line()
    written_to = write_entry(get_output_dir())
    print(f"wrote {len(ONE_LINER)}-char one-liner to {written_to}")


if __name__ == "__main__":
    main()
