#!/usr/bin/env python3
"""Kitchen Candle: an original inspired-by Mahogany Teakwood recipe.

Writes the recipe (<=1000 characters) to /output/entry.txt and prints it.
Public notes only: rich mahogany, black teakwood, dark oak, frosted lavender.
"""

import os

ENTRY = """Kitchen Candle — Inspired-by Mahogany Teakwood (original blend)

One 220 ml jar (70 mm wide), lit after cooking: deep woods settle the room,
frosted lavender keeps it fresh, never heavy.

Weigh (grams, kitchen scale):
- Soy-coconut wax: 182.0 g
- Fragrance oils, 18.0 g total (9.0% load): rich mahogany 6.5 g,
  black teakwood 5.5 g, dark oak 4.0 g, frosted lavender 2.0 g
- Wick: ECO 14 cotton, stuck to jar centre
Total pour: 182.0 + 18.0 = 200.0 g

Make it:
1. Melt wax in a jug standing in simmering water to 75C; never direct heat.
2. Off the heat, cool to 65C, add all fragrance oils, stir slowly 2 minutes.
3. At 57C pour steadily into the warmed jar; centre wick with a peg on top.
4. Cool undisturbed 24 hours, then lid. Cure 10 days before first burn
   (7 minimum) so woods and lavender bind. Trim wick to 5 mm each burn.

Safety: burn on a heatproof surface away from drafts, curtains, children and
pets; never leave unattended or burn over 4 hours at a time.
"""


def main() -> None:
    assert len(ENTRY) <= 1000, f"entry too long: {len(ENTRY)} chars"
    # Arithmetic guards: blend sums to the load, load is 9.0% of the pour.
    assert abs((6.5 + 5.5 + 4.0 + 2.0) - 18.0) < 1e-9
    assert abs((182.0 + 18.0) - 200.0) < 1e-9
    assert abs(18.0 / 200.0 - 0.09) < 1e-9
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass  # printing below still delivers the entry
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
