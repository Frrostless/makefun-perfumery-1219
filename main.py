"""Kitchen Perfumery entry v1 (champion): alcohol EDP checklist, 30ml at 15%, 3.60g concentrate, 14-day maceration."""

import os

ENTRY = """Black Opium inspired-by, beginner batch: 30ml eau de parfum at 15% concentrate. Original blend from the public notes only, not the proprietary formula.
YOU NEED: 0.01g kitchen scale, glass beaker, 30ml spray bottle, perfumer's alcohol (or 190-proof grain alcohol).
CONCENTRATE 3.60g: 0.90g vanilla absolute + 0.70g black coffee absolute + 0.45g jasmine absolute + 0.45g patchouli oil + 0.35g orange blossom absolute + 0.35g cedarwood oil + 0.25g pear accord + 0.15g pink pepper oil.
1) Weigh concentrate into beaker in that order, heaviest first; stir 1 min until no streaks.
2) Add 20.40g alcohol slowly, stir 30 sec. Total 24.00g, about 30ml.
3) Funnel into bottle, cap, shake 10 sec. Label with date and 15%.
4) Macerate dark and cool 14 days, shake daily week 1; rest 48h before first wear. Coffee and vanilla round out in week 2, so do not judge day 1.
5) Patch test: 1 spray inner elbow, wait 24h; stop if red or itchy. Keep away from eyes, broken skin, flame; alcohol is flammable."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
