"""Late again: check the one-liner, then hand it to the harness.

The bounty is the funniest one-line excuse for being late, and the
line itself is entry.txt in this folder. This script is the last
mile of the submission: it reads the line, makes sure it is a
proper entry (at least 1 character, at most 159, the bounty's
limit), and writes it out unchanged to the directory the make.fun
harness names in MAKEFUN_OUTPUT_DIR.

Design notes:

* Standard library only -- pathlib, os, sys. A bare Python 3 is
  enough; nothing is installed and nothing touches the network.
* The text is validated before anything is written, so a bad
  entry fails loudly instead of being submitted half-broken.
* The output is written with the exact same bytes that were read,
  so what the author wrote is exactly what gets graded.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 159


def get_entry_text() -> str:
    """Read the late-again line from entry.txt beside this file."""
    folder = Path(__file__).resolve().parent
    return (folder / "entry.txt").read_text(encoding="utf-8")


def entry_fits(text: str) -> str | None:
    """Return None when the line is valid, else a human error line.

    Returning the message instead of raising keeps main() small:
    one place decides, one place reports.
    """
    if not text.strip():
        return "the line is empty, so there is nothing to submit"
    if len(text) > MAX_CHARS:
        # Include both numbers: the author trims faster when they
        # can see how far over the line they are.
        return (
            f"the line is {len(text)} characters, "
            f"over the {MAX_CHARS} limit"
        )
    return None


def save_entry(text: str) -> Path:
    """Write the validated line into the harness output folder."""
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(text, encoding="utf-8")
    return output_file


def main() -> int:
    text = get_entry_text()
    problem = entry_fits(text)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    output_file = save_entry(text)
    # Say where it went, so a harness run leaves a visible trail.
    print(f"late-again line written to {output_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
