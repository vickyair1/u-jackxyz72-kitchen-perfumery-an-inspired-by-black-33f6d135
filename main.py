"""Kitchen Perfumery entry: writes the recipe text to /output/entry.txt."""

import os

ENTRY = """Black Opium-inspired coffee-vanilla perfume: 30.0 g, about 35 ml
On a 0.1 g scale, weigh these scent materials into a 50 ml glass bottle, separate pipette for each:
1.2 g coffee CO2 extract
1.3 g vanilla absolute
0.5 g jasmine absolute
0.5 g orange blossom absolute
0.3 g pear accord (ethyl decadienoate, 10% in perfumer's alcohol)
0.2 g pink pepper essential oil
0.7 g patchouli essential oil
0.7 g cedarwood essential oil
They total 5.4 g. Add 24.6 g perfumer's alcohol (190-proof ethanol) in two halves, capping and swirling well after each; absolutes dissolve slowly, so keep swirling until clear. Scent is 18% of the 30.0 g batch. Label and date it. Macerate 14 days in a dark, cool cupboard, shaking daily the first week, then cure undisturbed 7 more days. Filter into a spray bottle only if cloudy.
Patch test first: 1 drop inside the elbow, wait 24-48 hours; do not use if red, itchy or sore. Avoid eyes and broken skin. Flammable: keep away from flames."""


def validate(text: str) -> str:
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise ValueError("entry must be 1-1000 characters of real text")
    text.encode("utf-8")
    return text


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
