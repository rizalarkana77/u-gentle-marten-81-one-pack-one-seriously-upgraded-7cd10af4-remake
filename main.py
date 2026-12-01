# Soto-style golden coconut bowl: one upgraded instant-noodle recipe,
# written to entry.txt for the make.fun bounty gate (UTF-8, 1-1000 chars).

from os import environ
from pathlib import Path

LOWER = 1
UPPER = 1000

LINES = (
    "Soto-Style Golden Coconut Bowl",
    "Base: one 80g pack instant noodles + seasoning/oil.",
    "Broth boost: 100ml coconut milk, 300ml water, 1/2 tsp turmeric, 1 tsp grated ginger, 1 lemongrass stalk bruised, 1 garlic clove minced, 1 tsp fish sauce, 1/2 tsp sugar.",
    "Protein: 70g chicken shredded, 4 tofu puffs (40g) halved. Veg: 50g bean sprouts, 40g cabbage shredded. Egg: 1. Toppings: 1 tbsp fried shallots, 1 tsp sambal, 1 lime wedge, 1 tbsp coriander.",
    "Cook: 1) 400ml water high: egg 8 min; peel, halve. 2) Low: all broth boost + seasoning 3 min, never boil. 3) Medium: noodles+cabbage 2 min; sprouts+puffs last 30s. 4) Bowl: noodles, broth, chicken, egg, shallots, coriander, sambal, lime.",
    "Variations: A) Prawn: 60g prawns 1 min in broth, no chicken. B) Veggie: 80g tofu puffs + 50g mushrooms, soy sauce for fish sauce.",
    "Tips: 1) Noodles out 30s early; hot broth finishes, never soggy. 2) Coconut milk low + stirred: silky, never split. 3) Lime+sambal last: acid and heat over golden richness. Serve at once.",
)

TEXT = "\n".join(LINES)


def emit(folder):
    size = len(TEXT)
    if size < LOWER or size > UPPER:
        raise SystemExit("recipe length outside the 1-1000 gate")
    if not TEXT.strip():
        raise SystemExit("recipe is blank")
    target = Path(folder)
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(TEXT + chr(10), encoding="utf-8")


def run():
    emit(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == '__main__':
    run()
