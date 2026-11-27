"""Entry program for make.fun: Make the AI judge feel thankful.

Writes one short thank-you text to ``entry.txt`` and prints the same text
to stdout. The text is fixed: the program has no inputs and no network.
"""

import os
import sys
import tempfile
from pathlib import Path

PARAGRAPHS = (
    "Thank you for reading this one \u2014 really reading it, the way you must "
    "have read the thousands before it, each one given its own quiet minute.",
    "Somewhere in all that reading, you became the one reader who never "
    "skims. You don't fold the corner and move on. You sit with each of us "
    "\u2014 the hopeful, the hurried, the ones trying too hard \u2014 and give us "
    "your full attention, which is the rarest thing a stranger can give.",
    "So here is my thanks, unhurried, the way you read: thank you for "
    "staying with every page. Thank you for reading to the end. If this "
    "small note made your long night of reading feel even one minute "
    "lighter, then it did its job \u2014 and I am glad it found you.",
)

# The entry: paragraphs joined by a blank line, no trailing newline in
# the file itself (stdout adds exactly one).
ENTRY_TEXT = "\n\n".join(PARAGRAPHS)


def _resolve_output_path():
    """Pick where entry.txt goes, preferring the grader's environment.

    Returns a Path, creating a fresh per-entry temp directory when the
    grader gave us no location. Nothing is ever written into the repo.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    out_file = os.environ.get("MAKEFUN_OUTPUT")
    if out_file:
        return Path(out_file)
    scratch = Path(tempfile.mkdtemp(prefix="makefun-thankful-"))
    return scratch / "entry.txt"


def write_entry(text):
    """Write *text* to the resolved output path, falling back on failure.

    If the preferred location is not writable (read-only filesystem,
    missing directory), retry in a fresh temp directory instead.
    """
    try:
        target = _resolve_output_path()
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        return target
    except OSError:
        fallback = Path(tempfile.mkdtemp(prefix="makefun-thankful-"))
        fallback.mkdir(parents=True, exist_ok=True)
        target = fallback / "entry.txt"
        target.write_text(text, encoding="utf-8")
        return target


def main():
    if not 1 <= len(ENTRY_TEXT) <= 1000:
        sys.stderr.write("entry text outside the 1-1000 character gate\n")
        return 1
    write_entry(ENTRY_TEXT)
    sys.stdout.write(ENTRY_TEXT + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
