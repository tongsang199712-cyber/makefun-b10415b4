"""Write an original Black Opium-inspired perfume recipe to entry.txt."""
import os

LINE = """Midnight Coffee Blossom (inspired by Black Opium notes, 30 ml)
Weigh into a clean glass bottle: perfumer's alcohol 24.0 g, coffee absolute/oil 0.90 g, vanilla absolute 1.20 g, jasmine absolute 0.60 g, orange blossom absolute 0.45 g, pear accord 0.60 g, pink pepper oil 0.15 g, patchouli oil 0.45 g, cedarwood oil 0.60 g, distilled water 1.05 g.
Add the oils and absolutes first and swirl until dissolved, then add the alcohol slowly and the water last. Cap tightly, shake gently, and label with the date.
Macerate 3-4 weeks somewhere cool and dark so the bitter coffee settles over the vanilla, shaking daily for the first week. Rest one more week, strain through a coffee filter if cloudy, then bottle.
Patch test on the inner elbow and wait 24 hours; stop if redness or itching appears. Keep away from eyes, flame and broken skin; not for children or pets."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
