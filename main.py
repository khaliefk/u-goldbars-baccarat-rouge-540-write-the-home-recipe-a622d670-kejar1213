#!/usr/bin/env python3
"""Emit a home-perfume recipe inspired by BR540's public notes.

The printed recipe must fit the 1-1000 character gate once its trailing
newline is counted.  Amounts below are millilitres in a 10 ml concentrate;
entries flagged neat are undiluted, the rest are 10% in ethanol.
"""
from pathlib import Path

# name, millilitres, neat?
INGREDIENTS = (
    ("Ambroxan", 2.2, False),
    ("Ethyl Maltol", 1.9, False),
    ("Iso E Super", 1.8, True),
    ("Amber Xtreme", 0.3, False),
    ("Hedione", 1.4, True),
    ("Safraleine", 0.7, False),
    ("Jasmine Absolute", 0.6, False),
    ("Fir Balsam", 0.5, False),
    ("Cedarwood", 0.4, True),
    ("Oakmoss Replacer", 0.2, False),
)

RECIPE = """BR540-style home perfume (original take on public notes)
Buy pipettes, vial, 95% perfumer alcohol and materials from a perfumery supplier; unmarked = 10% in ethanol.
Concentrate (10.0ml): Ambroxan 2.2ml (ambergris), Ethyl Maltol 1.9 (sugar cane), Iso E Super neat 1.8 + Amber Xtreme 0.3 (amberwood), Hedione neat 1.4, Safraleine 0.7 (saffron), Jasmine Absolute 0.6, Fir Balsam 0.5, Cedarwood neat 0.4, Oakmoss Replacer 0.2.
Woody base first, Iso E/Hedione next, saffron/jasmine/Ethyl Maltol last. Swirl clear; hand-warm if crystals form; seal 48h.
Mix 2.0ml + 8.0ml alcohol = 10ml at 20%. Macerate dark 3-4 weeks, shake daily week 1, test weekly; ready when bite melts into burnt-sugar saffron wood. Too sweet: trade 0.1ml Ethyl Maltol for Safraleine; too sharp, reverse.
Patch-test 24h; follow IFRA/allergen sheets; avoid broken skin. 1-2 sprays neck/chest, never rub; overspraying causes ambroxan nose-blindness. Store upright/dark, no flame."""


def check():
    total = sum(amount for _name, amount, _neat in INGREDIENTS)
    assert abs(total - 10.0) < 1e-9, total
    assert RECIPE.strip()
    assert len(RECIPE) + 1 <= 1000, len(RECIPE)
    RECIPE.encode("utf-8")
    for name, amount, neat in INGREDIENTS:
        label = f"{name} neat {amount:g}" if neat else f"{name} {amount:g}"
        assert label in RECIPE, label
    for word in ("ambergris", "sugar cane", "amberwood", "saffron",
                 "perfumery supplier", "Macerate", "IFRA", "Patch-test",
                 "20%", "nose-blindness"):
        assert word in RECIPE, word


def main():
    check()
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(RECIPE + "\n", encoding="utf-8")
    except OSError:
        target = Path("entry.txt")
        target.write_text(RECIPE + "\n", encoding="utf-8")
    print(f"{target}: {len(RECIPE)} chars (+ newline = {len(RECIPE) + 1})")


if __name__ == "__main__":
    main()
