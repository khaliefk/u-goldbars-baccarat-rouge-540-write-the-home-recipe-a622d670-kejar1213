# BR540 at home: a small-batch recipe

[![make.fun](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![rank](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/khaliefk/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670-kejar1213/rank.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![reward](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/khaliefk/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670-kejar1213/reward.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)

Written for the make.fun bounty `u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670`. The idea is simple: rebuild the saffron, burnt sugar and amberwood character from the publicly listed notes, in a batch small enough to make on a kitchen table.

## The entry

BR540-style home perfume (original take on public notes)
Buy pipettes, vial, 95% perfumer alcohol and materials from a perfumery supplier; unmarked = 10% in ethanol.
Concentrate (10.0ml): Ambroxan 2.2ml (ambergris), Ethyl Maltol 1.9 (sugar cane), Iso E Super neat 1.8 + Amber Xtreme 0.3 (amberwood), Hedione neat 1.4, Safraleine 0.7 (saffron), Jasmine Absolute 0.6, Fir Balsam 0.5, Cedarwood neat 0.4, Oakmoss Replacer 0.2.
Woody base first, Iso E/Hedione next, saffron/jasmine/Ethyl Maltol last. Swirl clear; hand-warm if crystals form; seal 48h.
Mix 2.0ml + 8.0ml alcohol = 10ml at 20%. Macerate dark 3-4 weeks, shake daily week 1, test weekly; ready when bite melts into burnt-sugar saffron wood. Too sweet: trade 0.1ml Ethyl Maltol for Safraleine; too sharp, reverse.
Patch-test 24h; follow IFRA/allergen sheets; avoid broken skin. 1-2 sprays neck/chest, never rub; overspraying causes ambroxan nose-blindness. Store upright/dark, no flame.

## Why these proportions

Ambroxan and ethyl maltol carry the recognisable spine, so they get the largest shares. Iso E Super and hedione give lift and diffusion without drowning that spine. Safraleine stands in for the saffron facet, jasmine softens the middle, and fir, cedar and the oakmoss replacer keep the drydown woody. Every public note is mapped next to the material that supplies it, and the 0.1 ml swap lets a maker nudge sweetness against sharpness while the total stays at 10.0 ml.

Safety is part of the recipe rather than an afterthought: a 24 hour patch test, the IFRA and allergen sheets for each material, and a warning about nose-blindness, which is the usual reason people over-apply ambroxan-heavy scents.

## Running it

```sh
python3 main.py
cat /output/entry.txt
```

When `/output` is not writable the script writes `./entry.txt` instead. It checks the ingredient total, that each amount appears in the text, and that the recipe plus its trailing newline stays within 1000 characters. Standard library only.

## License

MIT, see [LICENSE](LICENSE).
