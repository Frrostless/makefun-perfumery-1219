"""Kitchen Perfumery entry v2: no-alcohol oil roller, 10ml at 20% in jojoba, 1.80g concentrate, 7-day rest."""

import os

ENTRY = """Black Opium inspired-by oil roller, no alcohol: 10ml at 20% concentrate in jojoba, the forgiving first batch. Built only from the public notes.
YOU NEED: 0.01g scale, small glass dish, 10ml roller bottle, golden jojoba oil.
CONCENTRATE 1.80g: 0.45g vanilla absolute + 0.35g black coffee absolute + 0.25g jasmine absolute + 0.20g patchouli oil + 0.20g orange blossom absolute + 0.15g cedarwood oil + 0.10g pear accord + 0.10g pink pepper oil.
1) Weigh concentrate into dish, stir with a glass rod until one colour.
2) Add 7.20g jojoba, stir 30 sec. Total 9.00g, fills a 10ml roller.
3) Pour in, press roller ball on, cap, roll between palms 10 sec. Label date and 20%.
4) Rest dark 7 days, roll once daily; oil wears closer and softer than spray, coffee-vanilla first, white flowers after 10 min.
5) Patch test inside wrist, wait 24h before wearing; stop if red or itchy. Keep off broken skin and away from eyes and children. Weigh, never count drops: absolutes vary too much per drop."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
