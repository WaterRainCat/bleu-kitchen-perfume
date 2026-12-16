# IDEA — Kitchen Perfumery: Inspired-by Bleu de Chanel

## Brief constraints

- One short, simple DIY recipe, all weights in grams.
- Notes only from: lemon, grapefruit, mint, ginger, cedarwood,
  sandalwood, incense. No other fragrance notes may appear.
- Mixing and maceration steps, ending with one patch-test safety note.
- Output gate: `/output/entry.txt`, UTF-8, 1–800 characters total.
  Aim 650–760 so the text is complete but comfortably inside the gate.

## Why these ratios read as "Bleu-like"

Bleu de Chanel's public character is fresh citrus over a spicy-aromatic
heart on a dry woody-incense base. With only the seven allowed notes:

- **Top (citrus, ~42% of oils):** lemon 1.2 g + grapefruit 1.0 g. Lemon
  gives the bright opening; grapefruit adds a slightly bitter, dry
  citrus that keeps it masculine/fresh rather than sweet. Citrus is the
  largest block because top notes evaporate fastest — a home blend needs
  extra to still smell fresh after maceration.
- **Heart (~17%):** ginger 0.6 g + mint 0.3 g. Ginger supplies the warm
  spice bridge between citrus and woods. Mint is potent and can turn
  toothpaste-like, so it is kept to half the ginger: a cool lift, not a
  headline.
- **Base (~42%):** cedarwood 1.0 g + sandalwood 0.8 g + incense 0.4 g.
  Cedarwood is the dry woody spine; sandalwood softens and rounds it;
  incense at 0.4 g adds the smoky depth without making the blend
  churchy. Base roughly equals top by weight, which is what makes the
  dry-down last instead of vanishing after the citrus.

Total fragrance oils: 1.2 + 1.0 + 0.3 + 0.6 + 1.0 + 0.8 + 0.4 = **5.3 g**.

## Dilution math

- Perfumer's alcohol 24.7 g + 5.3 g oils = **30.0 g total**.
- 5.3 / 30.0 ≈ **17.7%** fragrance load — between eau de toilette and
  eau de parfum strength, credible for a spray and strong enough that
  the woody base survives. (The recipe text says "roughly 18%" to stay
  honest; see final text.)
- All weights are multiples of 0.1 g, measurable on an ordinary kitchen
  gram scale — no drops, no 0.01 g lab weights.
- Perfumer's alcohol (not fractionated coconut oil) is the carrier
  because the brief is a fresh spray-style perfume; an oil carrier
  would mute the citrus top and change the character. The carrier is
  not a "note", so listing it does not break the notes-only rule.

## Candidate blends considered

1. **Citrus-heavy (lemon 1.6, grapefruit 1.4, base halved):** bright but
   fleeting; dry-down too thin to read as Bleu-like. Rejected.
2. **Incense-forward (incense 0.9 g):** smoky and heavy, loses the
   fresh opening. Rejected.
3. **Mint-forward (mint 0.8 g):** cool but medicinal/toothpaste.
   Rejected.
4. **Chosen blend:** top ≈ base by weight, ginger-led heart, restrained
   mint and incense. Balanced fresh-woody arc in one small bottle.

## Process choices

- Add base → heart → top, then alcohol: heaviest oils first is the
  standard home-perfumery order and helps everything dissolve evenly.
- 14 days maceration, cool and dark, shake daily the first week: long
  enough for citrus/woods to marry, short enough to stay "simple".
- 2-day rest + decant leaving sediment: a realistic finishing step.
- Ends with exactly one patch-test safety note (inner elbow, 24 h,
  stop on redness/itching), plus brief flame/eyes caution in the same
  note — sensible for alcohol + essential oils without bloating length.

## Length budget

Title + yield line + four ingredient lines + five numbered steps.
Drafted to land in the 650–760 character window; `main.py` validates
1–800 and the test run reports the exact count.
