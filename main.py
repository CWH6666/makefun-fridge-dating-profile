"""Title: Separate Shelves

Drafts considered (GPT multi-draft, critique, judge rounds directed by me):
1. 6'2", stainless steel, makes his own ice. Sorry, that's me. He's
   5'9" and owns half a lime. - funny, identity twist arrives early.
2. Says he'll take you out. The lasagna grew a fur coat waiting. -
   mold-as-fur is refrigerator boilerplate, last word drains it.
3. Winner below: three Dijon jars kept apart like secret partners,
   and the fridge is the accomplice holding the lie together.

Revision note: first draft opened "Monogamous, he says."; cutting it
lets "Each thinks it's the only one" carry the whole dating joke.
"""

import os
from pathlib import Path

ENTRY = "I keep his three open jars of Dijon on separate shelves. Each thinks it\u2019s the only one."
LIMIT = 200


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, limit {LIMIT}, the fridge keeps his secrets cold)")


if __name__ == "__main__":
    main()
