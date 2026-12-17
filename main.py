"""The Perfect Iced Matcha Latte in Grams — entry program.

Revision note: the first draft said "warm water" and skipped sifting,
so it read like any recipe. This version fixes the ratios that matter
(4g matcha to 40g water, 150g milk), gives the 75C whisking temperature
that keeps ceremonial matcha sweet instead of bitter, and layers the
matcha over the milk so the first sip is not diluted by melting ice.

Writes the recipe (1-500 characters) to /output/entry.txt.
"""

import os

RECIPE = (
    "Iced matcha latte, in grams: sift 4g ceremonial matcha into a bowl, "
    "add 40g water at 75C (hotter turns it bitter), and whisk in a fast "
    "M motion for 20 seconds until glossy with fine foam. Stir 12g honey "
    "into 150g cold milk, pour over 120g ice in a tall glass, then slowly "
    "float the matcha over the back of a spoon so it layers green on "
    "white. Sip through the layers first, then stir: the 1:10 whisking "
    "ratio keeps it vivid, never chalky."
)
LIMIT = 500


def main() -> None:
    assert 1 <= len(RECIPE) <= LIMIT, f"recipe is {len(RECIPE)} chars, limit {LIMIT}"
    for needed in ("4g ceremonial matcha", "40g water", "150g cold milk", "12g honey"):
        assert needed in RECIPE, f"missing ingredient: {needed}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
