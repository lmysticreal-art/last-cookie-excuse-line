"""Last Cookie Excuse: A One-Line Comedy Bout — make.fun entry.

Writes one funny excuse for eating the last Christmas cookie to
/output/entry.txt. Deterministic: no randomness, no network, no clock.
The same line is written on every run.
"""

import os

# Final revision: "fairly" is the excuse — a shameless confession that the
# shares were fair while wife/son/dog get the smell, one crumb and one lick
# and the speaker gets all 4 bites. "the dog" trimmed to "dog" to stay
# inside the 120-character gate with the punchline as the last words.
LINE = (
    "At 2:13 a.m. I shared the last cookie fairly: my wife got the smell, "
    "our son one crumb, dog one lick, I got all 4 bites."
)


def check_line(text: str) -> None:
    """Fail loudly instead of writing an entry that breaks the gate:
    UTF-8 text of 1 to 120 characters, not only whitespace."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1 to 120 characters")


def main() -> None:
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
