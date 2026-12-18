"""Kitchen Perfumery entry v5: two-accord beginner build, 30ml at 15%, 3.60g concentrate, 14-day maceration."""

import os

ENTRY = """Black Opium inspired-by in two accords, 30ml eau de parfum at 15%: mix each accord, then marry them. Public notes only, beginner-proof.
ACCORD 1 coffee-vanilla base 2.40g: 0.90g vanilla absolute + 0.70g black coffee absolute + 0.45g patchouli oil + 0.35g cedarwood oil.
ACCORD 2 bright top-heart 1.20g: 0.45g jasmine absolute + 0.35g orange blossom absolute + 0.25g pear accord + 0.15g pink pepper oil.
1) Weigh each accord on a 0.01g scale in its own glass cup; stir each 30 sec.
2) Pour accord 2 into accord 1, stir 1 min: 3.60g concentrate.
3) Add 20.40g perfumer's alcohol slowly, stir, funnel into 30ml spray bottle. Total 24.00g, about 30ml.
4) Macerate dark 14 days, shake once a day week 1, rest 48h; sniff a strip at day 7 and day 14 before judging.
5) Patch test inner elbow, wait 24h, stop if red or itchy. Flammable liquid: no flame, keep from eyes, children and broken skin. Store upright in its box; light and heat fade the pear first."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
