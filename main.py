#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes one single-line doomsday prediction to $MAKEFUN_OUTPUT_DIR/entry.txt
(or ./output/entry.txt when that variable is unset).

The line names the day the world ends and gives a short, funny reason:
New Year's Eve 2027, when the universe's free trial runs out and nobody
remembered to renew the subscription, so reality just logs out.
"""

import os
from pathlib import Path

# The prediction itself: one line, 147 characters, inside the 1-200 gate.
PREDICTION = (
    "The world ends December 31, 2027, when the universe's free trial "
    "expires and nobody remembered to renew the subscription, so reality "
    "just logs out."
)


def resolve_output_dir() -> Path:
    """Return the directory the entry file goes in.

    make.fun sets MAKEFUN_OUTPUT_DIR for its runs; for a local run we
    fall back to ./output so the same command works on any machine.
    """
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw) if raw else Path("output")


def validate_prediction(line: str) -> str:
    """Return the line the scorer will read, or fail loudly.

    The sealed scorer only accepts UTF-8 text of 1 to 200 characters,
    so an over-long or blank line must never be written silently.
    """
    cleaned = line.strip()
    if not 1 <= len(cleaned) <= 200:
        raise ValueError(
            f"prediction must be 1-200 characters, got {len(cleaned)}"
        )
    if "\n" in cleaned:
        raise ValueError("prediction must be a single line")
    return cleaned


def write_prediction(directory: Path) -> Path:
    """Write the prediction line to entry.txt inside directory."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(validate_prediction(PREDICTION) + "\n", encoding="utf-8")
    return target


def main() -> None:
    target = write_prediction(resolve_output_dir())
    print(f"Wrote {len(PREDICTION)} characters to {target}")


if __name__ == "__main__":
    main()
