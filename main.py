"""Keys locked inside — one-sentence excuse for make.fun.

The keys speak for themselves: a year of the same morning checklist,
then the one morning only two of the three got checked. The program
writes that single sentence to /output/entry.txt, where the grader
reads it (UTF-8, 1-200 characters).
"""

import os

EXCUSE = (
    "In our defence, you pat your pockets and say 'keys, phone, "
    "wallet' in that order every morning, so when you only checked "
    "two of us today, we took the hint and stayed home."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200, "excuse outside the character limit"
    assert EXCUSE.count(".") == 1 and EXCUSE.endswith("."), "one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
