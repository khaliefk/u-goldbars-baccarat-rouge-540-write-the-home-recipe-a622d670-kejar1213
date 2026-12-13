#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 home recipe entry (stdlib only)."""
import os

ENTRY = """Baccarat Rouge 540 - Home Recipe (10 ml concentrate)
Mix in this order, swirling 30s between adds: Iso E Super 1.8 ml, Hedione 1.4, Cedarwood 0.4, Fir balsam 0.5, Jasmine absolute 0.6, Safraleine 0.7, Ambroxan 2.2 (pre-dissolve in warm ethanol), Amber Xtreme 0.3, Oakmoss 0.2, Ethyl Maltol 1.9 (last, pre-dissolved warm). Total 10.0 ml.
Dilute to 20%: 2 ml concentrate + 8 ml perfumer's ethanol (96%). Cap and shake.
Macerate 3-4 weeks dark and cool, shake daily in week 1, then rest; filter if cloudy. The burnt-sugar + saffron spine (Ethyl Maltol + Safraleine) over amber-woody Ambroxan/Iso E gives the BR540 glow; jasmine/fir lift, cedar/oakmoss ground it.
Safety: patch test 24h first; respect IFRA limits/allergens (oakmoss, jasmine, cedar, fir); avoid eyes/broken skin; flammable, keep from heat. Not affiliated with MFK.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
