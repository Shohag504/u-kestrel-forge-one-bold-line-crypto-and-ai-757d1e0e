"""One Bold Line: Crypto and AI Predictions for 2027.

Writes exactly one bold, specific, falsifiable prediction for 2027 to
``entry.txt`` in the harness output directory (``$MAKEFUN_OUTPUT_DIR``,
default ``/output``).

The prediction is written byte-exact with no trailing newline, so the
file holds one line of 1-200 UTF-8 characters, as the gate requires.
Before writing, the program validates its own line against the gate:
single line, non-blank, 1-200 characters. If the line ever failed the
gate, the program would fail loudly instead of submitting an invalid
entry.
"""

import os
import sys

# One sharp, checkable call: a named chain, a named amount, a deadline,
# and a mechanism (agent-to-agent funding) that ties crypto and AI
# together. No hedge, no list, no slogan.
PREDICTION = (
    "By the end of 2027, an AI agent with no human founder will raise "
    "$100 million on Base, funded mostly by other AI agents."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    """Enforce the gate locally: 1-200 chars, one line, not blank."""
    if not line.strip():
        raise ValueError("prediction must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("prediction must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"prediction is {len(line)} characters; gate allows 1-{MAX_CHARS}"
        )
    line.encode("utf-8")  # must be valid UTF-8 text


def main() -> int:
    try:
        validate(PREDICTION)
    except ValueError as exc:
        print(f"invalid prediction: {exc}", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PREDICTION)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
