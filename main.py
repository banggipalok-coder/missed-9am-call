#!/usr/bin/env python3
"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes one line, an excuse for missing a 9 AM call, to entry.txt
in the output directory and validates it against the bounty brief:
one line only, plain ASCII, at most 200 characters, specific
timestamps whose arithmetic adds up.
"""

import os
import stat
import sys
from pathlib import Path

TITLE = "8:58 Join, 4 Minutes to 3 Strangers, 9:02 Wrong Meeting"

ENTRY_TEXT = (
    "I joined at 8:58, presented 4 minutes to 3 nodding strangers, "
    "and at 9:02 realised I was in last week's meeting, not ours."
)

MAX_CHARS = 200
REQUIRED_DETAILS = [
    "8:58",
    "presented 4 minutes",
    "3 nodding strangers",
    "9:02",
    "last week's meeting, not ours",
]
# The brief explicitly punishes the usual alarm-clock and traffic
# excuses, so the validator enforces the dodge: none of this wording
# may appear anywhere in the line, in any case.
BANNED_WORDS = [
    "alarm",
    "snooze",
    "snoozed",
    "traffic",
    "oversleep",
    "overslept",
    "woke up late",
    "slept in",
]


def validate(text):
    errors = []

    if not text:
        errors.append("entry text is empty")
        return errors

    if "\n" in text or "\r" in text:
        errors.append("entry text is not one line")

    if len(text) > MAX_CHARS:
        errors.append(f"entry text is {len(text)} chars, over the {MAX_CHARS} limit")

    if any(ord(ch) > 127 for ch in text):
        errors.append("entry text is not plain ASCII")

    for detail in REQUIRED_DETAILS:
        if detail not in text:
            errors.append(f"required detail {detail!r} missing from entry text")

    lowered = text.lower()
    for banned in BANNED_WORDS:
        if banned in lowered:
            errors.append(
                f"banned excuse wording {banned!r} present; "
                "the line must dodge alarm-clock and traffic excuses"
            )

    # The numbers in the title must actually appear in the line.
    for token in ["8:58", "4", "3", "9:02"]:
        if token not in TITLE or token not in text:
            errors.append(f"title number {token!r} not backed by the line")
    if len(TITLE) > MAX_CHARS:
        errors.append(f"title is {len(TITLE)} chars, over the {MAX_CHARS} limit")

    # The story must run in clock order: join first, realise last,
    # with the sting closing the line where the judge reads it.
    if text.find("8:58") >= text.find("9:02"):
        errors.append("timestamps out of order: 8:58 must come before 9:02")
    if not text.rstrip().endswith("last week's meeting, not ours."):
        errors.append("sting 'last week's meeting, not ours.' must close the line")
    if "  " in text:
        errors.append("entry text contains a double space")

    # Arithmetic must add up: joining at 8:58 and presenting for
    # 4 minutes lands exactly on 9:02, two minutes into the 9 AM call.
    start_minutes = 8 * 60 + 58
    end_minutes = start_minutes + 4
    if (end_minutes // 60, end_minutes % 60) != (9, 2):
        errors.append("clock arithmetic does not land on 9:02")

    if not text.rstrip().endswith("."):
        errors.append("entry text should end with a full stop")

    return errors


def output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir).expanduser().resolve()
    if len(sys.argv) > 1:
        return Path(sys.argv[1]).expanduser().resolve()
    if Path("/output").is_dir():
        return Path("/output")
    return (Path(__file__).resolve().parent / "output").resolve()


def main():
    errors = validate(ENTRY_TEXT)

    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY_TEXT + "\n", encoding="ascii")
    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    read_back = out_path.read_text(encoding="ascii")
    if read_back != ENTRY_TEXT + "\n":
        errors.append("output entry.txt does not match ENTRY_TEXT on read-back")

    committed_path = Path(__file__).resolve().parent / "entry.txt"
    committed_note = "committed entry.txt not present yet"
    if committed_path.exists():
        committed = committed_path.read_text(encoding="ascii")
        if committed != ENTRY_TEXT + "\n":
            errors.append("committed entry.txt beside main.py does not match ENTRY_TEXT")
        else:
            committed_note = "committed entry.txt matches ENTRY_TEXT"

    print(f"Title: {TITLE}")
    print(f"Entry: {ENTRY_TEXT}")
    print(f"Characters: {len(ENTRY_TEXT)} / {MAX_CHARS}")
    print(f"Output: {out_path}")
    print(f"Committed check: {committed_note}")
    banned_found = [b for b in BANNED_WORDS if b in ENTRY_TEXT.lower()]
    print(f"Banned-wording dodge check: {banned_found or 'clean (no alarm/snooze/traffic wording)'}")

    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        print("RESULT: FAIL")
        return 1

    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
