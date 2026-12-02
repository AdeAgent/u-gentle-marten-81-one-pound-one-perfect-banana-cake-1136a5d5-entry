#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake - make.fun entry.

Writes a single complete banana cake recipe to /output/entry.txt.
Pure standard library and fully deterministic: every run produces the
exact same bytes.

The cake follows the brief literally - one pound (454 g) of each of
the five classic ingredients: flour, butter, sugar, eggs and very ripe
bananas. The method is timed step by step, with oven temperature, tin
size and doneness signs a beginner can follow. The twist is brown
butter with light brown sugar and a caramelised banana topping, which
gives toffee depth instead of a generic cheese or soy shortcut.
"""

import os

LINES = [
    "One-Pound Brown-Butter Banana Cake.",
    "Flour 1 lb (454 g); butter 1 lb (454 g), browned; light brown "
    "sugar 1 lb (454 g); eggs 1 lb (454 g), about 9, room temp; "
    "bananas 1 lb (454 g), mashed.",
    "Heat oven 175 C (350 F). Butter a 23 cm loaf tin, line the base.",
    "Cream butter and sugar 4 minutes, pale and fluffy. Add eggs "
    "one by one, 30 seconds each, then stir in banana.",
    "Fold flour in two batches with 1 tsp baking powder, 1 tsp salt; "
    "stop at no dry flour.",
    "Pour in, smooth the top, bake 60 minutes until a skewer "
    "shows moist crumbs and the top springs back.",
    "Cool 15 minutes in the tin, then on a rack.",
    "Variations: (1) Caramelised banana top: fry 2 sliced bananas in "
    "butter and sugar 3 minutes; lay on top. "
    "(2) Walnut crumble: swap 50 g flour for chopped walnuts, "
    "add 1 tsp cinnamon.",
    "Tips: (1) Brown the butter, don't just melt it: nutty specks keep "
    "the crumb moist. (2) Room-temp eggs mix evenly, so the rise stays "
    "level. (3) Bananas black all over: starch turned to sugar, "
    "so banana flavour shines.",
]


def recipe_text():
    """The full recipe as one string, ending with a newline."""
    return "\n".join(LINES) + "\n"


def output_path():
    """Where the grader reads the entry from."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def check_gate(text):
    """Reject anything the scorer gate would reject, before writing."""
    size = len(text)
    if size < 1 or size > 1000:
        raise SystemExit("gate: entry must be 1-1000 characters, got %d" % size)
    if not text.strip():
        raise SystemExit("gate: entry must not be whitespace only")


def main():
    text = recipe_text()
    check_gate(text)
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as out:
        out.write(text)
    with open(path, "rb") as handle:
        saved = handle.read()
    if saved != text.encode("utf-8"):
        raise SystemExit("entry.txt round-trip mismatch")
    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
