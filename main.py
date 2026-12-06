"""A short ETH forecast for tomorrow: $1,480 from ~$1,400, on an oversold bounce plus short-squeeze fuel, invalidated by a daily close below $1,330.

Deterministic: the same line, byte for byte, on every run. No network,
no extra files, no randomness. The line must be exactly one line:
no internal newline, no trailing whitespace.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"
MAX_CHARS = 600

LINE = "Call: ETH $1,480 by tomorrow's close (from ~$1,400). Thesis: after a -37% month and a flush to $1,254, dip buyers reclaimed $1,400 on heavy volume while shorts stacked up near $1,494 — a squeeze has more fuel left than a fade. Invalidation: a daily close below $1,330 kills the bounce."


def build_line():
    """The entry line, ending with a newline."""
    return LINE + "\n"


def validate_line(text):
    """The gate needs UTF-8 text of 1 to 600 characters, not only whitespace."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    text.encode("utf-8")
    if "\n" in text.rstrip("\n"):
        raise ValueError("line must be a single line")
    if text.rstrip("\n") != text.rstrip():
        raise ValueError("line must not have trailing whitespace")


def output_path():
    return os.path.join(OUTPUT_DIR, OUTPUT_FILE)


def write_entry(text):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader reads /output as another user: the file must be world-readable.
    os.chmod(path, 0o644)


def main():
    line = build_line()
    validate_line(line)
    write_entry(line)


if __name__ == "__main__":
    main()
