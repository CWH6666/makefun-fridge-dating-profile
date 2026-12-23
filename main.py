"""Separate Shelves

Drafts considered included a stainless-steel fridge guarding half a lime
and a lasagna growing a fur coat. The three open jars of Dijon won.

Revision note
Opening with “I keep” makes the fridge an accomplice. The short second
sentence lets the jars deliver the punchline. After the first run, I
tightened the sign-off to four words that echo the title.
"""

import os
from pathlib import Path


ENTRY = "I keep his three open jars of Dijon on separate shelves. Each thinks it’s the only one."
LIMIT = 200


def main() -> None:
    count = len(ENTRY)
    assert count <= LIMIT, f"Entry exceeds the {LIMIT}-character limit"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

    print(ENTRY)
    print(f"{count}/{LIMIT} characters — Separate shelves, same boyfriend.")


if __name__ == "__main__":
    main()
