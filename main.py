"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single late-for-work excuse line (1-120 characters) to the
output file. Pure Python 3.13 stdlib, no network, no external files.
"""

import os

ENTRY = "Sorry I'm late \u2014 a toddler at the bus stop appointed me his lawyer and I had to argue his snack case."


def validate_entry(text: str) -> str:
    """Return the stripped entry, or exit if it breaks the 1-120 rule."""
    cleaned = text.strip()
    if not cleaned:
        raise SystemExit("entry must not be blank")
    if not 1 <= len(cleaned) <= 120:
        raise SystemExit(f"entry must be 1-120 characters, got {len(cleaned)}")
    return cleaned


def write_entry(text: str, out_path: str) -> None:
    """Write one line plus a trailing newline to the output file."""
    out_dir = os.path.dirname(out_path) or "."
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def resolve_output_path() -> str:
    """Honour $OUTPUT_PATH (file or directory), defaulting to /output."""
    out = os.environ.get("OUTPUT_PATH", "/output")
    if out.endswith(".txt"):
        return out
    return os.path.join(out, "entry.txt")


def main() -> None:
    text = validate_entry(ENTRY)
    out_path = resolve_output_path()
    write_entry(text, out_path)
    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
