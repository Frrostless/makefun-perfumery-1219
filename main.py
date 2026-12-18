"""Kitchen Perfumery entry v4: note-pyramid build, 30ml at 15%, 3.60g concentrate, 14-day maceration."""

import os

ENTRY = """Black Opium inspired-by by pyramid, 30ml eau de parfum, 15% concentrate, every note weighed. Original recipe from public notes.
TOP (first 10 min): 0.25g pear accord + 0.15g pink pepper oil.
HEART (white flowers): 0.45g jasmine absolute + 0.35g orange blossom absolute.
BASE (the signature): 0.90g vanilla absolute + 0.70g black coffee absolute + 0.45g patchouli oil + 0.35g cedarwood oil.
Concentrate totals 3.60g. Add 20.40g perfumer's alcohol for 24.00g total, about 30ml.
1) Weigh base first, then heart, then top, on a 0.01g scale in glass; stir 1 min.
2) Add alcohol in a thin stream, stir 30 sec, funnel into a 30ml spray bottle, cap and shake.
3) Macerate 14 days dark and cool, shake daily the first week; the pear-pepper opening settles by day 7, coffee-vanilla by day 14.
4) Patch test one spray inside the elbow and wait 24h; do not wear if red or itchy. Keep away from flame, eyes and broken skin. Label the bottle with the date, 15%, and every gram above."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
