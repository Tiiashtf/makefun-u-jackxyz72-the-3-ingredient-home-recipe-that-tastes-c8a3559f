#!/usr/bin/env python3
"""Write one 3-ingredient recipe line to /output/entry.txt.

The 3-Ingredient Home Recipe That Tastes Expensive (make.fun).
Spaghetti cacio e pepe: three cheap ingredients, one small trick --
tossing the pasta off the heat with starchy pasta water so the
Pecorino melts into silk instead of clumping.
"""

import os

RECIPE = (
    "Spaghetti cacio e pepe: spaghetti, Pecorino Romano, black pepper "
    "— toss off the heat with starchy pasta water until the cheese "
    "turns to silk. Tastes like Rome."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = RECIPE.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("recipe must be a single line, no line breaks")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} chars, must be 1-160")
    # Create the output directory if needed; never delete it, the
    # grader may run us with a root-owned output dir in a sticky parent.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
