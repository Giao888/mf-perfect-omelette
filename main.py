"""One pan, one perfect omelette recipe — a make.fun entry.

Writes the recipe to entry.txt.
"""
import os

TEXT = 'One Pan, One Perfect Omelette (serves 1)\nIngredients: 3 large eggs; 1 tbsp milk; 15g butter; 30g grated cheddar; 2 tbsp diced bell pepper; 1 tbsp chopped chives; salt and black pepper.\nSteps: 1) Whisk eggs, milk, salt and pepper until no streaks remain. 2) Melt butter in a 20cm non-stick pan over medium-low heat until foaming, 1 minute. 3) Add pepper, cook 1 minute. 4) Pour in eggs; draw the edges to the centre with a spatula for 30 seconds, tilting the pan to fill the gaps. 5) When the top is just set but glossy (about 2 minutes), scatter cheddar and chives. 6) Fold in half, slide onto a warm plate, rest 30 seconds.\nVariations: (a) Mushroom-thyme: swap pepper for 40g sliced mushrooms, sauteed first. (b) Smoked salmon-dill: swap cheddar for 30g salmon flakes and fresh dill.\nTips: 1) Low heat is everything; high heat makes rubber. 2) Take the pan off the heat while the top still glistens - carryover finishes it. 3) Warm the plate, so the omelette stays silky, never sweaty.'

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
