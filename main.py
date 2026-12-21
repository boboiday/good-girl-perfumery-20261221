#!/usr/bin/env python3
"""Write a fresh DIY inspired-by kitchen perfumery recipe to /output/entry.txt."""
import os

TEXT = """Good Girl, Inspired: Kitchen Perfumery (100 g batch)
Inspired-by only, not the original: bright tuberose and jasmine sambac heart, coffee and cacao middle, sweet almond, tonka bean and vanilla base. Cosmetic-grade fragrance oils/absolutes only; never bitter almond essential oil. Follow supplier skin-safe maximums.
Weigh (kitchen scale, grams): perfumer's alcohol 78 g, tuberose 6 g, jasmine sambac 5 g, almond 3 g, coffee 2 g, cacao 2 g, tonka bean 2 g, vanilla 2 g. Total: 100 g (78+6+5+3+2+2+2+2).
1. Gloves on, clean dry glass: weigh the seven oils into a beaker and stir gently.
2. Add alcohol slowly, stirring; funnel into a clean amber spray bottle; label date + ingredients.
3. Macerate/cure 3 weeks, cool and dark; shake gently daily in week 1, then every few days. Rest 2 days before first use.
Safety: flammable, keep from flame/heat. Patch-test inside elbow 24 hours before wearing; stop if irritation occurs. Avoid eyes and broken skin.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
