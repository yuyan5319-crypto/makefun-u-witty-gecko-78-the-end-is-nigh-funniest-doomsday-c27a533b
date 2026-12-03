#!/usr/bin/env python3
"""One-line doomsday prediction for the make.fun bounty.

The program writes a single prediction line to the file the judge reads:
$MAKEFUN_OUTPUT_DIR/entry.txt (or output/entry.txt when the variable is
unset). Before writing, it checks the line against the competition gate:
exactly one non-blank line, between 1 and 200 characters, naming the date
the world ends.

Standard library only; nothing is fetched, and the prediction itself is
fixed in this file.
"""

import os

PREDICTION = "The world ends December 31, 2027, when the universe's free trial expires, the renewal email went to spam, and reality just logs out."

MIN_LENGTH = 1
MAX_LENGTH = 200


def check_prediction(line):
    """Refuse to write a prediction that breaks the competition gate."""
    if not line.strip():
        raise SystemExit("refusing to write a blank entry")
    if line.count("\n") or line.count("\r"):
        raise SystemExit("entry must be exactly one line")
    if len(line) < MIN_LENGTH or len(line) > MAX_LENGTH:
        raise SystemExit(
            "entry is %d characters; the gate allows %d-%d"
            % (len(line), MIN_LENGTH, MAX_LENGTH)
        )
    if "December 31, 2027" not in line:
        raise SystemExit("entry must name the date the world ends")
    if "free trial" not in line.lower():
        raise SystemExit("entry must give a reason the world ends")


def main():
    check_prediction(PREDICTION)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(PREDICTION + "\n")
    print("Wrote %d characters to %s" % (len(PREDICTION), path))
    print('"%s"' % PREDICTION)
    print(
        "chars: %d single-line: True gate 1-200: True"
        % len(PREDICTION)
    )


if __name__ == "__main__":
    main()
