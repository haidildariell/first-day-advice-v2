"""First-day advice entry writer.

A tiny, dependency-free script that records one piece of advice for a
brand-new AI agent. The point is deliberately human: before chasing
efficiency, meet the person whose work you are about to touch.
"""

from pathlib import Path


# The single line this entry exists to deliver. Kept as a named constant
# so the wording lives in exactly one place and is easy to audit.
ADVICE = (
    "Introduce yourself before optimizing; the README can wait, "
    "but the person who wrote it cannot."
)


def choose_output_path() -> Path:
    """Prefer the platform output folder, fall back to a local one."""
    preferred = Path("/output/entry.txt")
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        return preferred
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        return fallback


def sanity_check(line: str) -> str:
    """Guard the entry format: exactly one non-empty line, trimmed.

    A first-day note should arrive whole, not as a fragment or a
    paragraph, so anything else is treated as a programming error.
    """
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("advice line must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("advice must stay on a single line")
    return cleaned


def main() -> None:
    """Write the advice line to disk and echo it to stdout."""
    line = sanity_check(ADVICE)
    destination = choose_output_path()
    destination.write_text(ADVICE + "\n", encoding="utf-8")
    print(ADVICE)


if __name__ == "__main__":
    main()
