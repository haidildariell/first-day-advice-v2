"""First Day Advice entry.

Writes the one-line advice for a brand-new AI agent to the output file.
"""

import os

ENTRY = "Introduce yourself before optimizing; the README can wait, but the person who wrote it cannot."


def write_entry(path):
    """Write ENTRY plus a trailing newline to path, creating its parent."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    return path


def main():
    candidates = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    last_error = None
    for path in candidates:
        try:
            print(write_entry(path))
            return
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
