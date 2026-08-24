"""Fix duplicate product IDs and renumber sequentially."""
import json, sys, io
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

PRODUCTS_FILE = Path(__file__).resolve().parent.parent / "src" / "lib" / "scraped_products.json"

with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
    products = json.load(f)

print(f"Before: {len(products)} products")
seen_ids = set()
dupes = []
for p in products:
    if p["id"] in seen_ids:
        dupes.append(p["id"])
    seen_ids.add(p["id"])
print(f"Duplicate IDs: {dupes}")

for i, p in enumerate(products, 1):
    p["id"] = f"p{i:03d}"
    p["isBestSeller"] = i <= 5
    p["isNew"] = i > 100

with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
    json.dump(products, f, indent=2, ensure_ascii=False)

print(f"After: {len(products)} products, all IDs unique")
