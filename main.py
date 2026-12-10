"""Emit the Sauvage-inspired home-blend recipe for this entry."""

import os
from pathlib import Path

CHARACTER_CAP = 1000

# Percentages let a blender rescale the batch; the gram weights keep a
# first attempt measurable on an ordinary kitchen scale.

RECIPE_TEXT = (
    "Bench note S-3 (inspired-by): make 10.00 g concentrate; percentages "
    "are of the concentrate, grams in brackets. Top: Calabrian bergamot "
    "FCF 18% (1.80 g), black pepper oil "
    "2% (0.20 g). Heart: lavender oil 22% (2.20 g), Sichuan pepper oil 6% "
    "(0.60 g), star anise oil 3% (0.30 g). Base: ambroxan 32% (3.20 g), "
    "vanilla absolute 10% (1.00 g), cedarwood oil 7% (0.70 g). Order: warm "
    "ambroxan and vanilla in a capped vial until fluid, add cedarwood, "
    "then heart oils, bergamot and pepper last; cap between additions. "
    "Rest concentrate 7 days in amber glass, cool and dark, swirling "
    "daily. Bottle 25 g at 18%: 4.50 g concentrate + 20.50 g perfumer's "
    "alcohol; seal, macerate 3 weeks, shake twice weekly, chill overnight, "
    "coffee-filter if hazy. Safety: patch-test on inner forearm, wait "
    "24 h; alcohol is flammable, so ventilate, no flames; FCF bergamot "
    "lowers sun-sensitivity risk; keep off broken skin and eyes; store "
    "capped, cool, dark, away from children."
)


def destination() -> Path:
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    if not 1 <= len(RECIPE_TEXT) <= CHARACTER_CAP:
        raise ValueError(
            f"recipe has {len(RECIPE_TEXT)} characters; cap is {CHARACTER_CAP}"
        )
    destination().write_text(RECIPE_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
