"""Grandma's Funniest One-Liner entry.

Three candidate lines were drafted from different angles and judged on:
(1) how unmistakably they sound like a grandma texting, (2) originality
(no stock "eat more" / "call me" / caps-lock / emoji / "dear" cliches),
and (3) whether the turn lands in a single read.

Candidates considered:
  A. "I put my hearing aids in the fridge again, so if the leftovers
     start gossiping, tell them I said hi."
     Warm and very grandma, but the joke is a gentle absurdity rather
     than a sharp turn, so it reads cute more than funny.
  B. "I told the doctor I still feel 25, and he said that was my blood
     pressure, so now we are both worried."
     Clean setup/punchline, but the age-and-doctor angle is well worn
     and the voice could belong to almost any older person.
  C. "I let the bingo ladies win once in a while so they keep bringing
     lunch money for me to take home."
     Chosen: bingo fixes the speaker instantly, the sweet-grandma image
     flips into quiet hustle in the last few words, the mischief stays
     gentle, and the whole thing is understood in one pass.
"""

import os
import sys

LINE = (
    "I let the bingo ladies win once in a while so they keep "
    "bringing lunch money for me to take home."
)

DEFAULT_OUTPUT = "/output/entry.txt"
MAX_LENGTH = 120


def validate(line):
    """Return the line unchanged, or raise ValueError if it breaks a rule."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in line):
        raise ValueError("entry must be a single line of printable text")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters; the limit is %d" % (len(line), MAX_LENGTH)
        )
    return line


def write_entry(output_path):
    """Write the validated one-liner to output_path and return the line."""
    line = validate(LINE)
    parent = os.path.dirname(os.path.abspath(output_path))
    if not os.path.isdir(parent):
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return line


def main():
    output_path = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    try:
        write_entry(output_path)
    except (OSError, ValueError) as error:
        print("failed to write entry: %s" % error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
