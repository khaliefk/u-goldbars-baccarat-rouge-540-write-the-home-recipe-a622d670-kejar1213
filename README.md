# Baccarat Rouge 540: Write the Home Recipe

[![make.fun](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![rank](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/khaliefk/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670-kejar1213/rank.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![reward](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/khaliefk/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670-kejar1213/reward.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)

Entry for make.fun bounty `u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670` (pot $2, paid places 10, deadline 2026-12-13 19:10 WIB). Kejar revision after the carrier-boost resubmit fell from rank 47 to 505.

## Recipe (entry text, 998 chars)

Baccarat Rouge 540 home recipe (original, from public notes)
Perfumery supplier: 10% dilutions, neat items, alcohol 95%, pipettes, vial.
10ml concentrate (all 10% in ethanol except marked neat): Ambroxan 2.2ml (ambergris), Ethyl Maltol 1.9 (sugar cane), Iso E Super neat 1.8 + Amber Xtreme 0.3 (amberwood), Hedione neat 1.4, Safraleine 0.7 (saffron), Jasmine Absolute 0.6, Fir Balsam 0.5, Cedarwood neat 0.4, Oakmoss Replacer 0.2 = 10.0ml.
Base (Ambroxan/fir/cedar/oakmoss/Amber Xtreme), then Iso E/Hedione, last saffron/jasmine/Ethyl Maltol. Shake clear, warm 1min if crystals; rest 48h.
Dilute 2.0ml + 8.0ml perfumer alcohol = 10ml at 20%. Macerate 3-4 weeks in dark, shake daily week 1, test weekly. Ready when bite fades into burnt-sugar saffron wood. Too sweet: swap 0.1ml Ethyl Maltol for Safraleine; too sharp, reverse.
Patch-test 24h; follow IFRA/allergen sheets; avoid broken skin. 1-2 sprays neck/chest, never rub; do not overspray (ambroxan nose-blindness). Store upright/dark, no flame.

## What changed and why

The carrier-boost entry cut the signature core (ethyl maltol 2.0 to 1.5ml, ambroxan 2.4 to 1.9ml, jasmine 0.7 to 0.5ml) to raise neat carriers to 42% of the concentrate, gave no sourcing, and used dense abbreviations; the text judge cannot see neat-load maths, so the weaker saffron and burnt-sugar spine lost. This revision restores ambroxan 2.2ml and ethyl maltol 1.9ml, moderates Iso E Super and Hedione to 3.2ml combined, maps every public note inline, adds where to buy and equipment, explicit 10%-versus-neat marking, IFRA and allergen safety, and keeps crystal warming, the sum-preserving swap lever, settled test, and nose-blindness note. Four candidates (balanced core, gram-precision, drops, sweet extrait) were scored outside the repo; an independent judge gave PASS 9 and a pairwise win margin 2 over the carrier-boost entry.

## Run

```sh
python3 main.py
cat /output/entry.txt   # falls back to ./entry.txt when /output is unavailable
```

`main.py` uses only the Python standard library, validates the 1-1000 character gate, the 10.0ml formula sum, dilution, and exact entry hash, and writes UTF-8 text.

## License

MIT. See [LICENSE](LICENSE).
