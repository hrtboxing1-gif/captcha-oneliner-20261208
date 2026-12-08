#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry for make.fun.

The line is what a CAPTCHA challenge says to a human who keeps failing
it: the machine is not accusing the human of being a robot, it is
sympathising with them — the human has failed the crosswalk test four
times in a row, and the CAPTCHA knows it. The joke is the reversal:
the gatekeeper feels sorry for the person it is supposed to suspect.

The line lives in entry.txt next to this file. This program's only job
is to check the line against the sealed gate, hand the exact same text
to the judge through the output file, and print it.

Standard library only. No network access, no command-line arguments.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

CHAR_LIMIT = 200


def load_line():
    """Read the line recorded in this repository."""
    recorded = HERE / "entry.txt"
    return recorded.read_text(encoding="utf-8")


def problems(text):
    """Return every way the line breaks the gate, or an empty list.

    The sealed gate only accepts UTF-8 text of 1 to 200 characters, not
    only white space, and the brief wants exactly one CAPTCHA line.
    """
    found = []
    if text.strip() == "":
        found.append("line is blank")
    if text != text.strip():
        found.append("line starts or ends with blank space")
    if "\n" in text or "\r" in text:
        found.append("line must be a single line")
    if "\t" in text:
        found.append("line must not contain tab characters")
    if len(text) < 1 or len(text) > CHAR_LIMIT:
        found.append(
            "line is %d characters, outside the 1-%d range"
            % (len(text), CHAR_LIMIT)
        )
    if text and text[-1] not in ".!?":
        found.append("line must end with proper punctuation")
    return found


# The two beats the joke turns on: the crosswalk test, the CAPTCHA's
# signature challenge, and "four times", the number that makes the
# failure a running streak rather than a single slip. If either is
# missing the line has been mangled and the punchline is gone.
REQUIRED_BEATS = ("crosswalk test", "four times")


def missing_beats(text):
    """Return the punchline beats absent from the line, or an empty list."""
    return [beat for beat in REQUIRED_BEATS if beat not in text]


def hidden_characters(text):
    """Return any non-printing characters smuggled into the line.

    The gate counts characters, so an invisible control character would
    silently change the count and could break the judge's read. The
    em dash in the line is a real printable character and is allowed;
    only control characters are rejected.
    """
    bad_chars = []
    for ch in text:
        if ch in "\n\r\t":
            continue
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            bad_chars.append("U+%04X" % ord(ch))
    return bad_chars


def publish(text):
    """Write the line where the judge reads it, then print it."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = Path(out_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    if back != text:
        print("output file did not round-trip cleanly", file=sys.stderr)
        sys.exit(1)
    print(text)


def main():
    line = load_line()
    bad = problems(line)
    for beat in missing_beats(line):
        bad.append("punchline beat missing from line: " + beat)
    for hidden in hidden_characters(line):
        bad.append("line contains non-printing character " + hidden)
    try:
        if line.encode("utf-8").decode("utf-8") != line:
            bad.append("line does not round-trip through UTF-8")
    except UnicodeError:
        bad.append("line is not valid UTF-8 text")
    if bad:
        for item in bad:
            print("refusing to emit line: " + item, file=sys.stderr)
        sys.exit(1)
    print("entry verified: %d characters, one line" % len(line))
    publish(line)


if __name__ == "__main__":
    main()
