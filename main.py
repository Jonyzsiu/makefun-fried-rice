"""The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried rice recipe - exact amounts for the sauce,
protein, vegetables, egg and aromatics, step-by-step cooking with times
and heat levels, two variation ideas, and three tips for grains that stay
separate, smoky and never soggy - to /output/entry.txt. Deterministic:
the same text on every run.
"""

import os
import sys

RECIPE = """Golden Garlic-Chilli Fried Rice
Rice: 3 cups day-old rice. Sauce: 1 tbsp light soy, 1 tsp dark soy, 1 tbsp oyster sauce, 1 tsp Shaoxing, 1/2 tsp sugar, pinch pepper. Protein: 2 Chinese sausages, 100 g prawns. Vegetables: 1/2 cup peas, 1 carrot, 3 spring onions. Egg: 2, 1 yolk aside. Aromatics: 4 garlic cloves, 1 tsp ginger, 1 tbsp chilli crisp.
Method: 1) Toss rice with the yolk: golden coat, fries not steams. 2) Wok, max heat, till smoking; 1 tbsp oil, sausage, prawns 1 min each, out. 3) More oil, garlic, ginger, chilli crisp, 20 sec. 4) Egg in, scramble 30 sec. 5) Rice in; toss 2 min on max heat, smoky. 6) Peas, carrot, sausage, prawns; sauce round the edge, 1 min. 7) Off heat, spring onions, sesame oil.
Variations: 1) Spam and kimchi: 150 g spam, 1/2 cup kimchi. 2) Garden: edamame, mushrooms, third egg.
Tips: 1) Day-old rice, cold: grains stay separate. 2) Wok smoking hot first; crowd it, rice steams, no char. 3) Sauce round the edge, never on the rice: caramelised, not soggy."""


def validate_recipe(text):
    """Check the entry against the gate and the brief before writing it.

    Gate: UTF-8 text, 1-1000 characters, not only white space. Brief: exact
    amounts for the sauce, protein, vegetables, egg and aromatics; step by
    step cooking with times and heat; two variation ideas; and three tips
    for grains that stay separate, smoky and never soggy.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry must be 1-1000 characters, got %d" % len(text))
    text.encode("utf-8")
    for section in ("Sauce:", "Protein:", "Vegetables:", "Egg:",
                    "Aromatics:", "Method:", "Variations:", "Tips:"):
        if section not in text:
            raise ValueError("entry is missing section %s" % section)
    for word in ("separate", "smoky", "soggy"):
        if word not in text:
            raise ValueError("entry tips must cover %r" % word)
    if "1)" not in text.split("Variations:")[1]:
        raise ValueError("entry must include two variation ideas")
    return True


def main():
    validate_recipe(RECIPE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
