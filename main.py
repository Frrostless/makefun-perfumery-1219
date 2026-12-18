"""Kitchen Perfumery entry v3: test-batch diagnostic, one 10ml trial at 15%, strip reads on days 3/7/10."""

import os

ENTRY = """Black Opium inspired-by, test first: make ONE 10ml trial, read it like a report card, then scale up. Public notes only.
TRIAL: 1.20g concentrate + 6.80g perfumer's alcohol = 8.00g, about 10ml at 15%.
CONCENTRATE: 0.30g vanilla absolute + 0.25g black coffee absolute + 0.15g jasmine absolute + 0.15g patchouli oil + 0.10g orange blossom absolute + 0.10g cedarwood oil + 0.10g pear accord + 0.05g pink pepper oil = 1.20g.
1) Weigh on a 0.01g scale into a glass vial, stir, add alcohol, cap, shake 10 sec.
2) Macerate dark 10 days, shake daily; spray a paper strip on days 3, 7 and 10, sniff at 5 min and 2h, write down coffee, flowers, dry-down.
READ IT: coffee harsh at 2h = cut coffee 0.05g next batch; flowers gone by 5 min = add 0.05g jasmine; too sweet = vanilla down 0.05g, cedar up 0.05g. Change one thing only.
3) Patch test inner elbow 24h before skin wear; stop if red or itchy. Flammable: no flame, keep from eyes and children. Scale x3 for 30ml once it reads right."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
