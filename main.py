import os
TEXT = 'Greek yogurt and cottage cheese, tuna pouch, cucumber, cherry tomatoes, edamame, everything-bagel seasoning, lemon squeeze: 45g protein, zero cooking.'
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
dest = os.path.join(out_dir, "entry.txt")
with open(dest, "w", encoding="utf-8") as fh:
    fh.write(TEXT)
os.chmod(dest, 0o644)
