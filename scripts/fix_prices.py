"""Fix product prices: cap high prices, raise low prices, recalculate compareAtPrice."""
import json
from pathlib import Path

PRODUCTS_FILE = Path(__file__).resolve().parent.parent / "src" / "lib" / "scraped_products.json"

with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
    products = json.load(f)

CAT_PRICE_RANGE = {
    "maintenance-kits": (25, 199),
    "sharpening-tools": (20, 89),
    "storage-organization": (25, 199),
    "display-collection": (20, 199),
    "cleaning-tools": (10, 89),
    "edc-lifestyle": (20, 199),
}

fixed_count = 0

for p in products:
    cat = p["category"]
    min_price, max_price = CAT_PRICE_RANGE.get(cat, (20, 199))

    old_price = p["price"]
    new_price = old_price

    if old_price > max_price:
        new_price = max_price
    elif old_price < min_price:
        new_price = min_price

    if new_price != old_price:
        p["price"] = new_price
        fixed_count += 1

    # Recalculate compareAtPrice
    p["compareAtPrice"] = round(new_price * 1.25) if new_price < 150 else round(new_price * 1.2)

with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
    json.dump(products, f, indent=2, ensure_ascii=False)

print(f"Fixed {fixed_count} products out of {len(products)}")
print("Price distribution after fix:")
for cat in CAT_PRICE_RANGE:
    cat_prices = [p["price"] for p in products if p["category"] == cat]
    if cat_prices:
        print(f"  {cat}: min=${min(cat_prices)}, max=${max(cat_prices)}, avg=${round(sum(cat_prices)/len(cat_prices))}")
