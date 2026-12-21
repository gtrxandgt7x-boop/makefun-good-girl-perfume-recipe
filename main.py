# A short inspired-by perfume recipe using only the public notes.
# Grams first, beginner steps second, safety always.
# The judge reads /output/entry.txt, so write the recipe there too.
recipe = (
    "Good Girl-inspired, 30g total: almond 2g, coffee 3g, tuberose 4g, "
    "jasmine sambac 4g, tonka bean 3g, cacao 2g, vanilla 3g, "
    "perfumer's alcohol 9g. Weigh into a clean glass bottle: coffee, "
    "cacao, tonka and vanilla first, then almond, tuberose and jasmine; "
    "swirl gently, top with alcohol, cap and shake 30 seconds. "
    "Macerate cool and dark for 14 days, swirling daily the first week, "
    "then cure 7 more days before wearing (21 days total). Patch-test one drop on the "
    "inner elbow, wait 24 hours, stop if irritation occurs; keep away "
    "from eyes, broken skin, heat and flames."
)

if __name__ == "__main__":
    import os

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(recipe)
    print(recipe)
