#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent - simmer-pot recipe writer."""
import os
from pathlib import Path

RECIPE = """Vanilla-Coffee Room Scent (simmer pot, room scent only)
You need: 500ml water, 2 tbsp coarsely ground coffee, 1 tsp vanilla bean paste (or 1 split vanilla pod), 1 cinnamon stick, 3 lightly crushed cardamom pods, 2 wide strips of orange peel, 1 tsp brown sugar.
Method: 1) Add everything to a small saucepan and bring just to a bare simmer, never a rolling boil. 2) Drop to the lowest heat, lid half on, and let it breathe for 20 minutes. 3) Top up with 100ml hot water every 30 minutes; one batch perfumes a room for about 2 hours. 4) Strain, cool fully, and discard; do not apply to skin.
Scent: warm espresso softened by vanilla custard, with cinnamon and orange keeping it bright instead of heavy - like a quiet hotel lobby at check-in."""


def main() -> None:
    assert 0 < len(RECIPE) <= 800, len(RECIPE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
