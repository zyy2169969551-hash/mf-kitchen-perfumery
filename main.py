import os

RECIPE_TITLE = "Midnight Coffee Flowers (30g, ~15% oils)"
INGREDIENTS = [
    ("Top", "pink pepper oil", 0.30),
    ("Top", "pear accord", 0.60),
    ("Heart", "jasmine absolute 10%", 1.20),
    ("Heart", "orange blossom absolute 10%", 0.90),
    ("Base", "coffee CO2 extract", 0.90),
    ("Base", "vanilla absolute 10%", 1.50),
    ("Base", "patchouli oil", 0.45),
    ("Base", "cedarwood oil", 0.60),
    ("Diluent", "perfumer's alcohol", 23.55),
]
STEPS = [
    "Weigh base, heart, then top into a clean amber bottle.",
    "Add the alcohol, swirl for 1 minute, and cap tightly.",
    "Macerate 14 days cool and dark, shaking gently daily.",
    "Rest 3 more days, then filter if cloudy.",
]
SAFETY = (
    "Patch-test diluted on inner elbow for 24h; stop if irritation; "
    "keep from eyes, children and flames; not for broken skin; "
    "check each oil's IFRA/skin limit and lower if needed."
)


def build_recipe():
    total = round(sum(grams for _, _, grams in INGREDIENTS), 2)
    lines = [RECIPE_TITLE, ""]
    current_phase = None
    for phase, name, grams in INGREDIENTS:
        if phase != current_phase:
            lines.append(f"{phase}:")
            current_phase = phase
        lines.append(f"  {name} {grams:.2f}g")
    lines.append(f"Total {total:.2f}g")
    lines.append("")
    lines.append("Steps:")
    for index, step in enumerate(STEPS, start=1):
        lines.append(f"  {index}. {step}")
    lines.append("")
    lines.append(f"Safety: {SAFETY}")
    return "\n".join(lines) + "\n"


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    recipe = build_recipe()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(recipe)
    print(path, len(recipe))


if __name__ == "__main__":
    main()
