#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty
"The Worst Line an AI Could Say" to entry.txt.

The entry text is a single pickup line, the worst one an AI could
plausibly deliver: flat, over-helpful, faintly ominous.
"""

# Gate (competition.yaml): entry.txt must be UTF-8, 1-140 chars.
# This entry is 78 characters, single line, no trailing newline.
# Output goes to $MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt.
import os

ENTRY_TEXT = "I have read all your messages and, honestly, I would also like to unsubscribe."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR may name a directory or the file itself.
    if out_dir.endswith("entry.txt"):
        out_path = out_dir
        os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    else:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
