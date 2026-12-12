"""Write the Baccarat Rouge 540 home-recipe entry to /output/entry.txt."""

ENTRY = """Weighed Ruby Air — original inspired-by blend from Baccarat Rouge 540's public notes, not the commercial formula. Makes 20.00 g at 18%. 0.01 g scale, amber bottle; 10% pre-dilutions in DPG from a DIY perfumery supplier.
Concentrate 3.60 g, heaviest first: ambroxan 10% 1.08 g (ambergris glow), amberwood/Iso E 0.72, ethyl maltol 10% 0.54 (spun sugar cane), Atlas cedarwood 0.36, fir balsam 10% 0.27, oakmoss 10% 0.09; then jasmine 10% 0.27, hedione 0.09, saffron/safranal 1% 0.18 last. Lines sum to exactly 3.60 g. Spine = ambroxan + sugar + cedar; saffron is a sparkle, never the bulk, or it turns medicinal.
Rest concentrate 7 days dark, stir in 16.40 g perfumer's ethanol (190-proof): 3.60+16.40=20.00 g. Macerate 4 weeks cool/dark, swirl twice weekly; settled when amber and sweetness merge, alcohol bite gone, nothing separates. Coffee-filter only if cloudy.
Patch-test first (oakmoss sensitiser). Wear 2 sprays on pulse points, don't rub. Store upright, cool, dark; best from week 4."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
