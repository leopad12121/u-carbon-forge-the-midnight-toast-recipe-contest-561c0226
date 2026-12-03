#!/usr/bin/env python3
"""Midnight Churro Toast - one slice, four pantry staples, five minutes.

Writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
and prints it to stdout. Deterministic: same bytes every run.
"""

import os
import sys

RECIPE = """Midnight Churro Toast

One thick slice of white bread. Four pantry staples: 1 tbsp salted butter, 2 tbsp sugar, 1/2 tsp ground cinnamon, 1/4 tsp vanilla extract.

Melt the butter and vanilla in a small pan over medium heat, about 1 minute, until foaming. Fry the bread 90 seconds a side until deep gold, crisp at the edges. While it fries, mix the sugar and cinnamon on a plate. Press the hot toast into the cinnamon sugar, both sides, so it crackles and coats. Eat it standing in the kitchen at 1 a.m., still warm, sugar on your fingers - a churro in five minutes, no fryer, no queue, no regrets.
"""

TEXT = RECIPE.strip() + "\n"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    sys.stdout.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
