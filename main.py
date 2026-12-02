#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried rice recipe to /output/entry.txt
($MAKEFUN_OUTPUT_DIR, default /output). Pure standard library,
deterministic, no network, no input. The recipe must stay within
the competition gate: 1 to 1000 UTF-8 characters, not only whitespace.
"""

import os

RECIPE = (
    "CRISPY-BOTTOM FRIED RICE, serves 2\n"
    "The upgrade: press rice flat in a smoking wok till the bottom "
    "crisps golden, then shatter it through for smoky crunch in "
    "every bite.\n\n"
    "SAUCE: 1 tbsp soy, 1 tsp dark soy, 1 tsp oyster sauce, "
    "1 tsp Shaoxing wine, 1/2 tsp sugar.\n"
    "REST: 3 cups day-old jasmine rice, 2 eggs, 150 g chicken "
    "thigh, 1/2 cup peas, 2 spring onions, 3 garlic, 1 tsp "
    "ginger, 2 tbsp chilli crisp, oil.\n\n"
    "1. Wok HIGH 1 min till smoking; 1 tbsp oil, swirl.\n"
    "2. Scramble eggs 30 sec; remove. Fry chicken 2 min; garlic "
    "+ ginger 20 sec.\n"
    "3. Add rice, press flat, LEAVE 90 sec. Sauce around the wok "
    "edge, toss 1 min.\n"
    "4. Peas + onions, toss 1 min. Eggs back, chilli crisp, "
    "toss 30 sec. Serve.\n\n"
    "VARIATIONS: (1) Prawns + lime zest, not chicken. "
    "(2) Smoked tofu + mushrooms, extra chilli crisp.\n"
    "TIPS: (1) Day-old, fridge-cold rice - warm rice clumps. "
    "(2) Wok smoking before oil = wok hei, grains stay separate. "
    "(3) Press, don't stir, for the crust; sauce the wok edge, never "
    "the rice, so it never turns soggy."
)


def main() -> None:
    text = RECIPE
    if not (1 <= len(text) <= 1000):
        raise SystemExit(
            f"recipe is {len(text)} characters; gate needs 1-1000"
        )
    if not text.strip():
        raise SystemExit("recipe is only whitespace")
    # The judge's brief requires all five parts; refuse to ship a
    # recipe that lost one of them in an edit.
    for marker in ("SAUCE:", "REST:", "VARIATIONS:", "TIPS:"):
        if marker not in text:
            raise SystemExit(f"recipe is missing its {marker} section")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
