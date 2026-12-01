#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl (remake) — writes one upgraded
instant-noodle recipe to entry.txt.

Gate: UTF-8 text of 1 to 1000 characters, not only white space. The recipe
upgrades exactly one 80g pack into a soto-style golden coconut bowl: a
turmeric-coconut broth with lemongrass and ginger, shredded chicken and tofu
puffs, bean sprouts and cabbage, a hard-boiled egg, finished with fried
shallots, sambal, lime and coriander.
"""

import os

MIN_CHARS = 1
MAX_CHARS = 1000

RECIPE = """Soto-Style Golden Coconut Bowl
Base: 1 pack instant noodles (80g) + seasoning/oil.
Broth boost: 100ml coconut milk, 300ml water, 1/2 tsp turmeric, 1 tsp grated ginger, 1 lemongrass stalk bruised, 1 garlic clove minced, 1 tsp fish sauce, 1/2 tsp sugar.
Protein: 70g chicken shredded, 4 tofu puffs (40g) halved. Veg: 50g bean sprouts, 40g cabbage shredded. Egg: 1. Toppings: 1 tbsp fried shallots, 1 tsp sambal, 1 lime wedge, 1 tbsp coriander.
Cook: 1) 400ml water high: egg 8 min; peel, halve. 2) Low: all broth boost + seasoning 3 min, never boil. 3) Medium: noodles+cabbage 2 min; sprouts+puffs last 30s. 4) Bowl: noodles, broth, chicken, egg, shallots, coriander, sambal, lime.
Variations: A) Prawn: 60g prawns 1 min in broth, no chicken. B) Veggie: 80g tofu puffs + 50g mushrooms, soy sauce for fish sauce.
Tips: 1) Noodles out 30s early; hot broth finishes, never soggy. 2) Coconut milk low + stirred: silky, not split. 3) Lime+sambal last: acid and heat over golden richness. Serve at once."""


def write_entry(output_dir: str, text: str) -> str:
    """Write ``text`` to ``entry.txt`` in ``output_dir`` after the gate check.

    The character gate (1-1000 chars, not only white space) is enforced
    before writing so a malformed recipe fails loudly instead of silently
    producing an invalid entry.
    """
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return path


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(output_dir, RECIPE)


if __name__ == "__main__":
    main()
