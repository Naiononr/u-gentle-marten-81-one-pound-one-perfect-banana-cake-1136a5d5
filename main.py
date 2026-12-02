"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes one complete classic banana cake recipe to /output/entry.txt.
Pure stdlib, no network, deterministic: the recipe is a fixed literal.
"""

import os

RECIPE = """One-Pound Banana Cake — golden, buttery, deeply banana; tender, moist crumb.

INGREDIENTS
Flour 1 lb (454 g); butter 1 lb (454 g), softened; sugar 1 lb (454 g); eggs 1 lb (454 g), 8 large, room temp; very ripe bananas 1 lb (454 g), 4 black-spotted.

METHOD
1. Heat oven to 175°C (350°F). Grease and line a 23 cm (9 in) loaf tin.
2. Beat butter and sugar 5 min until pale and fluffy.
3. Add eggs one at a time, beating well after each.
4. Mash bananas, then stir in.
5. Fold in flour in two batches, just combined.
6. Bake 60-70 min until a skewer comes out clean and the top springs back. Cool 10 min in the tin, then on a rack.

VARIATIONS
1. Chocolate swirl: fold in 100 g dark chocolate chips.
2. Spiced walnut: add 1 tsp cinnamon and 75 g chopped walnuts.

TIPS
1. Moist crumb: stop the moment the flour disappears — overmixing dries it.
2. Even rise: room-temp eggs and butter, fully preheated oven.
3. Banana flavour: black-spotted soft bananas only; pale ones taste of nothing."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
