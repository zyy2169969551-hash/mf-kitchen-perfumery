import os
RECIPE = """Midnight Coffee Flowers (30g, ~15% oils)
Top: pink pepper oil 0.30g, pear accord 0.60g.
Heart: jasmine absolute 10% 1.20g, orange blossom absolute 10% 0.90g.
Base: coffee CO2 extract 0.90g, vanilla absolute 10% 1.50g, patchouli oil 0.45g, cedarwood oil 0.60g.
Diluent: perfumer's alcohol 23.55g. Total 30.00g.
Steps: weigh base, heart, then top into a clean amber bottle; add alcohol; swirl 1 minute; cap.
Macerate 14 days cool and dark, shaking gently daily; rest 3 more days, then filter if cloudy.
Safety: patch-test diluted on inner elbow 24h; stop if irritation; keep from eyes, children, flames; not for broken skin; check each oil's IFRA/skin limit and lower if needed."""
def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(path, len(RECIPE))
if __name__ == "__main__":
    main()
