#!/usr/bin/env python3
"""The Printer's Defence - one line, spoken by the printer itself.

The joke flips the usual stock printer excuse. Instead of blaming
paper, toner, or a blinking light, this printer claims it stopped
because it actually read the document and judged the writing. The
defence is that the jam was an editorial intervention: even a
machine with no taste could see the opening paragraph was not ready,
so the five minutes before the deadline were a mercy, not sabotage.
"""

import os
import sys

LINE = (
    "I didn't jam five minutes before your deadline; I read page one, "
    "and even I knew that opening paragraph needed one more draft."
)

MAX_CHARS = 200


def problems(text):
    """Return gate problems for a candidate entry text."""
    found = []
    if not text.strip():
        found.append("entry is only white space")
    if len(text) > MAX_CHARS:
        found.append("entry is longer than 200 characters")
    if "\n" in text.strip():
        found.append("entry is not one line")
    lowered = text.lower()
    for marker in ("http://", "https://", "www."):
        if marker in lowered:
            found.append("entry contains a link")
    if text != text.strip():
        found.append("entry has leading or trailing white space")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        found.append("entry is not encodable as UTF-8")
    return found


def output_path():
    """Where the harness expects the entry text."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def write_entry(path):
    """Write the line, then read it back and verify it byte for byte."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    data = LINE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("read-back mismatch: entry.txt is not the line")
    return path


def main(argv):
    issues = problems(LINE)
    if issues:
        for issue in issues:
            print("gate problem: " + issue, file=sys.stderr)
        return 1
    if "--check" in argv:
        print("check ok: %d chars, one line, no links" % len(LINE))
        print(LINE)
        return 0
    path = write_entry(output_path())
    print("wrote %s (%d chars)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
