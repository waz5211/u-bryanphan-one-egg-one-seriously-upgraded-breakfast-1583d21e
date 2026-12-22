"""One Egg, One Seriously Upgraded Breakfast.

Entry for the make.fun bounty
u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e.

The whole idea is a single smart addition: chili crisp. It is at once
the cooking fat, the seasoning, the crunch and the sauce, so one plain
egg needs nothing else to become a breakfast worth craving. Frying the
egg directly in the chili oil crisps its edges into lacy frills while
the yolk stays jammy, and spooning the crunchy flakes back over the
top puts smoky heat in every bite.

The program writes exactly one plain-text line to /output/entry.txt,
as the competition requires: under 180 characters, no URLs, no
hashtags, G-rated.
"""

import os
import sys

# The dish, assembled from its parts so each choice stays deliberate:
# the technique first, then the texture contrast, then the payoff.
TECHNIQUE = "Crack one egg into sizzling chili crisp"
TEXTURE = "fry until its edges are lacy-crisp and the golden yolk stays jammy"
FINISH = "then spoon every crunchy flake over top"
PAYOFF = "smoky, spicy, in 3 minutes"

MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Assemble the single-line entry text from its parts."""
    entry = f"{TECHNIQUE}, {TEXTURE}, {FINISH}: {PAYOFF}."
    return entry


def validate(entry: str) -> None:
    """Fail loudly rather than submit a line the gate would reject."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) >= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, must be under {MAX_CHARS}")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    if "http" in entry or "www." in entry:
        raise ValueError("entry must not contain a URL")
    if "#" in entry:
        raise ValueError("entry must not contain a hashtag")


def main() -> int:
    entry = build_entry()
    validate(entry)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(entry)
    print(f"({len(entry)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
