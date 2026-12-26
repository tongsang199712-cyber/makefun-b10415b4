"""DIY perfume recipe inspired by Black Opium notes; writes entry.txt."""
import os

LINE = """Midnight Coffee Blossom (inspired by Black Opium notes, 30 ml)
Weigh into a clean glass bottle: perfumer's alcohol 24.0 g, coffee absolute/oil 0.90 g, vanilla absolute 1.20 g, jasmine absolute 0.60 g, orange blossom absolute 0.45 g, pear accord 0.60 g, pink pepper oil 0.15 g, patchouli oil 0.45 g, cedarwood oil 0.60 g, distilled water 1.05 g.
Add the oils and absolutes first, swirl until dissolved, then add alcohol slowly and the water last. Cap tightly, shake gently, and label with the date.
Macerate 3-4 weeks in a cool dark place, shaking daily for the first week. Rest one more week, then strain through a coffee filter if cloudy and bottle.
Patch test: spray a little on inner elbow, wait 24 hours, and stop if redness or itching appears. Keep away from eyes, flame, and broken skin; not for children or pets."""

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    print(len(LINE))

if __name__ == "__main__":
    main()
