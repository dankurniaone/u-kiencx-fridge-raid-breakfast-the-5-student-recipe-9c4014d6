"""Fridge Raid Breakfast: writes one recipe to /output/entry.txt.

Gate: UTF-8 text of 1 to 1000 characters, not only white space.
Run: python3 main.py [output_path]  (default /output/entry.txt)
"""
import os
import sys

RECIPE = """FRIDGE-RAID CHEESY EGG OATS
A 10-minute, one-pan breakfast from oats, eggs and the frozen peas at the back of the freezer.

You need (1 serving):
- 40g rolled oats, 120ml water
- 2 eggs
- 30g grated cheddar
- 60g frozen peas
- 1 tsp soy sauce, a pinch of chilli flakes, salt and pepper

1. Boil the kettle. Pour 120ml boiled water over the oats in a small pan, medium heat, 2 minutes.
2. Stir in the peas, cook 1 minute more.
3. Beat the eggs, pour in, stir slowly for 2 minutes until just set and creamy.
4. Take off the heat. Stir in the cheddar and soy sauce, season, eat from the pan.

Protein: about 27g per serving (2 eggs 12g, oats 5g, cheddar 7g, peas 3g). Cost: about $0.80 (oats 5c, eggs 50c, cheddar 20c, peas 5c). Swap peas for frozen spinach or sweetcorn; add hot sauce if you want it fiery."""

out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
text = RECIPE.strip() + "\n"
if not (1 <= len(text) <= 1000) or not text.strip():
    raise SystemExit(f"gate fail: entry is {len(text)} chars")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(text)
print(f"wrote {len(text)} chars to {out}")
