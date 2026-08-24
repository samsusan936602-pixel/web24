"""Check products in each category and identify irrelevant ones."""
import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

with open('src/lib/scraped_products.json', 'r', encoding='utf-8') as f:
    products = json.load(f)

for cat in ['storage-organization', 'display-collection', 'edc-lifestyle']:
    cat_products = [p for p in products if p['category'] == cat]
    print(f"\n{'='*60}")
    print(f"{cat} ({len(cat_products)} products)")
    print(f"{'='*60}")
    for p in cat_products:
        print(f"  {p['id']}: {p['name'][:55]} | ${p['price']} | {p['description'][:60]}")
