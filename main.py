"""Seriously Upgraded Fried Rice Recipe — make.fun program/v1 entry.

Writes one complete fried rice recipe to
$MAKEFUN_OUTPUT_DIR/entry.txt (default: ./output/entry.txt).

Pure stdlib, no network, fully deterministic: the same recipe text is
written on every run.
"""

import os

RECIPE = """SERIOUSLY UPGRADED FRIED RICE
SAUCE: 2 tbsp light soy, 1 tbsp oyster sauce, 1 tsp Shaoxing wine, 1 tsp sesame oil, 1/2 tsp sugar, pinch of white pepper.
YOU NEED: 3 cups day-old jasmine rice; 150g lap cheong, diced, or 12 shrimp; 2 eggs; 1 cup peas and carrots; 3 spring onions; 3 garlic cloves; 1 tbsp ginger; 2 tbsp oil.
COOK: Heat the wok on high till it smokes. Scramble eggs in 1 tbsp oil, 30 seconds; scoop out. Fry the lap cheong 1 minute until crisp. Garlic and ginger 20 seconds, then peas and carrots 1 minute. Rice in, press flat, 45 seconds till the bottom chars — wok hei. Sauce around the rim, toss hard 2 minutes till every grain glistens. Egg and onions back in, 30 seconds.
VARIATIONS: 1) Pineapple-chilli: pineapple and red chilli instead of lap cheong. 2) Kimchi: 1/2 cup chopped kimchi with the sauce.
TIPS: 1) Day-old rice only — fresh rice steams and clumps. 2) Never crowd the wok. 3) Screaming heat, rice still between tosses — stillness makes the char."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
