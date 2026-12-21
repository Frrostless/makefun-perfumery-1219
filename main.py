"""Kitchen Perfumery entry v6 challenger: 2 sprays, 9 ingredients, 14 days.

Resin-first 30ml eau de parfum at 15%: thick base materials dissolve in
perfumer's alcohol before the heart-top goes in. Grams are weighed to
0.01g and sum-checked: 2.40g base + 1.20g heart-top = 3.60g concentrate,
plus 20.40g alcohol = 24.00g total. Public notes only.
"""

import os

ENTRY = """2 sprays, 8am: black coffee and pear over warm vanilla, still glowing at lunch. A 30ml, 15% Black Opium inspired-by from 9 weighed ingredients, blended in 15 minutes.
BASE 2.40g: 0.85g vanilla absolute, 0.65g black coffee absolute, 0.30g benzoin resinoid, 0.35g patchouli oil, 0.25g cedarwood oil.
HEART-TOP 1.20g: 0.40g jasmine absolute, 0.30g orange blossom absolute, 0.35g pear accord, 0.15g pink pepper oil.
1) Weigh on a 0.01g scale into a glass beaker; add 20.40g perfumer's alcohol to the base first, stir 2 min until dissolved.
2) Stir in heart-top, funnel into a 30ml spray bottle: 24.00g total, 3.60g concentrate = 15%.
3) Macerate dark 14 days, shake daily week 1, rest 48h; judge only on strips at day 7 and 14.
4) Patch test inner elbow 24h; stop if red/itchy. Flammable: no flame, avoid eyes, children, broken skin. Store boxed, upright; light/heat fade pear first.
Public notes only, not the proprietary formula."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
