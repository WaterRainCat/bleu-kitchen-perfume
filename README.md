# Kitchen Perfumery: Bleu-Inspired Fresh-Woody Perfume

[![make.fun · u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![make.fun rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/WaterRainCat/bleu-kitchen-perfume/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/WaterRainCat/bleu-kitchen-perfume/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)

A short DIY perfume recipe inspired by Bleu de Chanel, written entirely
in grams, using only the allowed public notes: lemon, grapefruit, mint,
ginger, cedarwood, sandalwood, and incense (plus perfumer's alcohol as
the carrier).

## The recipe (728 characters, 129 words)

> Kitchen Perfumery: Bleu-Inspired Fresh-Woody Perfume
>
> Makes about 30 g, roughly 18% fragrance oils.
>
> Top: lemon oil 1.2 g, grapefruit oil 1.0 g
> Heart: mint oil 0.3 g, ginger oil 0.6 g
> Base: cedarwood oil 1.0 g, sandalwood oil 0.8 g, incense oil 0.4 g
> Carrier: perfumer's alcohol 24.7 g
>
> 1. Weigh base oils into a clean glass bottle; add ginger and mint, then lemon and grapefruit.
> 2. Add alcohol, cap, and shake gently for 30 seconds until clear.
> 3. Macerate cool and dark for 14 days, shaking daily the first week.
> 4. Rest 2 days, then decant into a spray bottle, leaving sediment behind.
> 5. Patch test: spray your inner elbow, wait 24 hours, and stop if redness or itching occurs. Avoid eyes and broken skin; keep from flame.

## Rationale

- **Balance:** citrus top (2.2 g) roughly matches the woody-incense base
  (2.2 g), with a ginger-led heart (0.9 g) bridging them — the fresh
  opening and dry woody dry-down that make it read as Bleu-like.
- **Restraint where it matters:** mint (0.3 g) and incense (0.4 g) are
  potent; small amounts give cool lift and smoky depth without turning
  medicinal or heavy.
- **Credible dilution:** 5.3 g fragrance oils in 24.7 g perfumer's
  alcohol = 30.0 g total, about 18% fragrance load (between eau de
  toilette and eau de parfum). Every weight is a multiple of 0.1 g,
  measurable on a kitchen gram scale.
- **Simple process:** base → heart → top → alcohol, 14 days of
  maceration, a short rest, decant, and one closing patch-test note.
  See `IDEA.md` for the full formulation reasoning and rejected blends.

## Run

```sh
python3 main.py
# writes /output/entry.txt (728 characters, UTF-8)

MAKEFUN_OUTPUT_DIR=/tmp/out-bleu python3 main.py
# writes /tmp/out-bleu/entry.txt instead
```

`main.py` is stdlib-only and deterministic. It validates the entry is
1–800 characters, non-blank, free of control characters (except
newlines), contains all seven allowed notes plus carrier, maceration,
and the closing patch test, then writes the file and reads it back to
verify byte-for-byte equality.

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 WaterRainCat.
