"""The Pillow's Alibi: one funny line, spoken by the pillow.

Deterministic, standard library only, no network. Writes the line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

ENTRY = "Your honor, I only whispered 'five more minutes' - he's the one who negotiated it up to forty and called it my idea."


def main() -> None:
    assert "\n" not in ENTRY, "one line only"
    assert ENTRY.startswith("Your honor,"), "the pillow pleads its own case"
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
