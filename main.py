from pathlib import Path

TEXT = """CITRUS ROSE, AT HOME
An original DIY perfume inspired by the public note family of Coco
Mademoiselle — not a copy of its formula.

You need: a 30 ml dark spray bottle, perfumer's alcohol, a small funnel,
and fragrance/essential oils: Sicilian orange, bergamot, May rose,
jasmine, lychee, patchouli, vetiver, vanilla, and white musk.

For 30 ml (about 20% scent concentrate):
1. Add 24 ml perfumer's alcohol to the bottle.
2. Base first: patchouli 14 drops, vetiver 6, vanilla 10, white musk 16.
3. Heart: May rose 18 drops, jasmine 12, lychee 8.
4. Top last: Sicilian orange 22 drops, bergamot 14. Cap and shake gently.
5. Rest it in a dark drawer 2-3 weeks, shaking once a day for the first
   week. The sharp alcohol edge softens and the rose comes forward.
6. Spray once on a paper strip, wait 10 minutes, then judge. Too sweet?
   Next batch, cut vanilla by 3 drops. Too flat? Add 4 drops bergamot.

Wear: one spray per wrist, never rub. Use bergaptene-free (FCF) bergamot,
patch-test first, keep away from eyes and broken skin, stop if it
irritates, and label the bottle with the date you mixed it. Bright citrus first,
rosy-jasmine heart, warm patchouli-musk dry-down — made by you."""


def main() -> None:
    assert len(TEXT) <= 1500, len(TEXT)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
