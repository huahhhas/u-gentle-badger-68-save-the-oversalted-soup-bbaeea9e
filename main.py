#!/usr/bin/env python3
"""Save the Oversalted Soup: writes one <=120-word rescue plan to /output/entry.txt."""
import os
import sys

ENTRY = """1. Stop simmering; taste. Ladle out one-third of the broth (save it for later).
2. Replace with 3 cups hot water, 1 teaspoon sugar, juice of half a lemon. Stir, simmer 3 minutes, taste.
3. Add 1 diced potato, 1 cup frozen peas or corn, 1/2 cup rinsed beans or cooked rice. Simmer 8-10 minutes until potato is tender.
4. Stir in 1/2 cup plain yogurt or cream and 1 tablespoon olive oil. Warm 2 minutes; do not boil.
5. Finish with lemon zest, herbs, black pepper — no more salt. Serve with plain bread.
Why it works: removing broth and adding unsalted bulk dilutes salt per spoonful; acid, fat and sweetness mask the rest."""


def main() -> None:
    # Gate guard: the plan must stay within 120 words and 780 characters.
    assert len(ENTRY.split()) <= 120, len(ENTRY.split())
    assert len(ENTRY) + 1 <= 780, len(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
