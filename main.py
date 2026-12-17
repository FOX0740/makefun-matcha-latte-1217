import os

ENTRY = """Iced Matcha Latte (1 glass)
4g ceremonial matcha, 60g water, 180g cold milk, 10g honey (sweetener), 120g ice.
1. Sift matcha into a bowl, add water, whisk in a fast W motion 20 seconds until smooth, frothy, clump-free.
2. Stir in honey while warm so it dissolves.
3. Fill a glass with ice, add milk, then slowly pour matcha over a spoon's back so it layers on top. Stir to drink.
Tip: use 75°C water — hotter makes matcha bitter and dull.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
