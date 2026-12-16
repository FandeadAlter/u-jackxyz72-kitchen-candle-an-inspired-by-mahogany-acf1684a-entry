# Concepts — Kitchen Candle: Inspired-by Mahogany Teakwood

Brief constraints (public notes only): rich mahogany, black teakwood, dark oak,
frosted lavender. Must be an original inspired-by blend, never a proprietary
formula. Recipe <=1000 characters: wax amount, fragrance load, wick size,
amounts in grams, short melt/mix/pour steps for a first-timer, curing time,
one burn-safety note. Judged pairwise: fit to subject first, faithful notes,
weighable amounts that add up to a pourable candle, followable steps, safety.

## 12 divergent angles (unrelated domains)

1. **Bakery mise en place** — weigh everything first like pastry; grams table
   up front, then 5 numbered moves. Legible, beginner-proof.
2. **Darkroom photography** — "develop" the scent: temperatures as development
   times, lavender as the fixer that stops the woods going muddy.
3. **Indonesian warung after rain** — wet teak bench, kitchen steam; lavender
   as cool evening air. Evocative but risks drifting from the four notes.
4. **Library archive** — mahogany shelves, oak desk, lavender sachet in a
   drawer; recipe framed as a catalogue card. Specific, quiet.
5. **Tailor's fitting** — wick sized to jar diameter like a collar size;
   fragrance load as fabric weight. Good for wick justification.
6. **Boat varnish / boatyard** — teak deck, oak keel, mahogany cabin; pour
   temperature like varnish flow. Strong woods, weak lavender/kitchen fit.
7. **Coffee roasting curve** — heat, cool, add, pour as a roast profile with
   exact temperatures at each stage. Very followable.
8. **Jazz quartet** — four notes as four instruments with gram "solos";
   lavender on brushes. Memorable proportions, but steps may feel gimmicky.
9. **Mountain cabin kitchen** — wood stove, frosted window (lavender), oak
   table. Direct kitchen + frosted link, concrete scene.
10. **Bureaucracy / form-filling** — recipe as a stamped form: total, load %,
    cure days as waiting period. Funny, arithmetic-forward, low warmth.
11. **Perfumer's organ, kitchen scale** — blend built note-by-note on a 0.1g
    scale, heaviest wood first, lavender last so it stays frosty. Precise.
12. **Family kitchen after dinner** — candle lit to clear cooking smells;
    woods ground the room, lavender freshens. Direct use-case fit.
13. **Chess endgame** — few pieces, exact moves, patience (cure) wins.
    Clever but cold; safety note would jar.

## Scoring (1-5: novelty / specificity / instant legibility / twist / feasibility)

| # | Angle | Nov | Spec | Legib | Twist | Feas | Total |
|---|-------|-----|------|-------|-------|------|-------|
| 1 | Bakery mise en place | 3 | 5 | 5 | 3 | 5 | 21 |
| 2 | Darkroom | 4 | 4 | 3 | 4 | 4 | 19 |
| 3 | Warung after rain | 5 | 4 | 3 | 5 | 3 | 20 |
| 4 | Library archive | 4 | 5 | 4 | 3 | 5 | 21 |
| 5 | Tailor's fitting | 4 | 4 | 4 | 4 | 4 | 20 |
| 6 | Boatyard varnish | 4 | 4 | 3 | 3 | 4 | 18 |
| 7 | Roast curve | 3 | 5 | 5 | 3 | 5 | 21 |
| 8 | Jazz quartet | 5 | 4 | 3 | 5 | 3 | 20 |
| 9 | Cabin kitchen | 3 | 5 | 5 | 4 | 5 | 22 |
| 10 | Bureaucracy form | 5 | 4 | 4 | 4 | 4 | 21 |
| 11 | Perfumer's organ | 3 | 5 | 5 | 3 | 5 | 21 |
| 12 | After-dinner kitchen | 3 | 5 | 5 | 4 | 5 | 22 |
| 13 | Chess endgame | 5 | 3 | 3 | 4 | 4 | 19 |

## Best two developed

**A. Cabin kitchen / after-dinner (9+12 merged).** One concrete scene: lit
after cooking, woods settle the room, frosted lavender keeps it fresh not
heavy. Structure: title line, weigh list (wax + 4 fragrance parts = total,
load %), jar + wick, 5 steps with temperatures, cure, safety. Every judge
criterion visible in one scan; arithmetic checkable at a glance.

**B. Bakery mise en place + roast curve (1+7).** Weigh-first table, then a
temperature curve 75C melt -> 65C add -> 57C pour. Extremely followable, but
purely procedural: no scene, weaker "kitchen candle" identity, lavender's
role unexplained.

## Chosen

**A**, borrowing B's temperature curve inside the steps. It fits the subject
(kitchen use + all four public notes named with gram weights), amounts sum
exactly, a first-timer can follow five steps, and the safety note lands
naturally. Rejected: warung/jazz/chess (memorable but note fidelity or
followability suffers), boatyard/darkroom (lavender and kitchen fit weak),
bureaucracy (arithmetic clear, warmth absent).

## Arithmetic plan (verified by running main.py)

- Total pour: 200.0 g = 182.0 g soy-coconut wax + 18.0 g fragrance oils.
- Fragrance load: 18 / 200 = 9.0% of total pour.
- Blend: mahogany 6.5 + black teakwood 5.5 + dark oak 4.0 + frosted
  lavender 2.0 = 18.0 g. Woods dominate (16/18), lavender is the frost.
- Jar: 220 ml, 70 mm inner diameter; wick ECO 14 (cotton, for ~70 mm soy).
- Melt 75C, add fragrance at 65C, pour at 57C, cure 10 days (7 minimum).
