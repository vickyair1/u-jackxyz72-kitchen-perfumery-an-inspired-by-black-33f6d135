from pathlib import Path

ENTRY = """Kitchen Perfumery: Black Opium-style perfume, 30.0 g batch (about 35 ml)

Weigh with a 0.1 g scale, using a clean pipette for each material:
Black coffee CO2 extract 1.2 g; vanilla absolute 1.3 g; jasmine absolute 0.5 g; orange blossom absolute 0.5 g; pear accord (ethyl decadienoate 10%) 0.3 g; pink pepper essential oil 0.2 g; patchouli essential oil 0.7 g; cedarwood essential oil 0.7 g. Scent total 5.4 g (18%).
Put the scent materials in a 50 ml glass bottle first. Add 190-proof perfumer's alcohol 24.6 g in two parts, swirling after each part until clear. Cap and label with name and date.
Macerate 14 days in a cool dark place, shaking gently daily for the first week, then cure 7 more days undisturbed. Filter only if cloudy.
Work slowly and keep notes of each weight. Patch test: 1 drop inside the elbow, wait 24-48 hours; stop if red, itchy, or sore. Do not spray until the patch test passes. Avoid eyes and broken skin. Flammable: keep away from flame."""


def validate(text):
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry length {len(text)} outside 1-1000 chars")
    lowered = text.lower()
    notes = [
        "black coffee",
        "vanilla",
        "jasmine",
        "orange blossom",
        "pear",
        "pink pepper",
        "patchouli",
        "cedarwood",
    ]
    missing = [note for note in notes if note not in lowered]
    if missing:
        raise ValueError(f"entry missing notes: {', '.join(missing)}")
    text.encode("utf-8")
    return text


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(validate(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
