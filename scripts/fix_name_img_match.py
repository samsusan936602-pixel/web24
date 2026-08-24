"""Fix EdgeCraft products: rename to match their actual images."""
import json, os, sys, io, shutil, hashlib
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PRODUCTS_FILE = PROJECT_ROOT / "src" / "lib" / "scraped_products.json"

with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
    products = json.load(f)

# Build hash -> real product mapping
real_products = [p for p in products if "edgecraft" not in p.get("tags", [])]
ec_products = [p for p in products if "edgecraft" in p.get("tags", [])]

hash_to_real = {}
for p in real_products:
    img_path = PROJECT_ROOT / "public" / p["images"][0].lstrip("/")
    if img_path.exists():
        with open(img_path, "rb") as f:
            h = hashlib.md5(f.read()).hexdigest()[:8]
        hash_to_real[h] = p

print(f"Real products: {len(real_products)}, EdgeCraft: {len(ec_products)}")
print(f"Unique real image hashes: {len(hash_to_real)}")

# For each EdgeCraft product, find matching real product and copy its name/desc
used_names = set(p["name"] for p in real_products)
fixed = 0

for p in ec_products:
    img_path = PROJECT_ROOT / "public" / p["images"][0].lstrip("/")
    if not img_path.exists():
        print(f"  SKIP {p['id']}: image missing")
        continue

    with open(img_path, "rb") as f:
        h = hashlib.md5(f.read()).hexdigest()[:8]

    real = hash_to_real.get(h)
    if not real:
        print(f"  SKIP {p['id']}: no matching real product for hash {h}")
        continue

    # Copy name, description from real product
    new_name = real["name"]
    new_desc = real["description"]
    new_short = real["shortDescription"]

    # If name already used in same category, add a suffix
    cat_products = [x for x in products if x["category"] == p["category"]]
    cat_names = set(x["name"] for x in cat_products if x["id"] != p["id"])

    if new_name in cat_names:
        # Add variant suffix
        suffix = 2
        while f"{new_name} v{suffix}" in cat_names:
            suffix += 1
        new_name = f"{new_name} v{suffix}"

    old_name = p["name"]
    p["name"] = new_name
    p["description"] = new_desc
    p["shortDescription"] = new_short
    p["features"] = real.get("features", p["features"])

    # Update slug
    import re
    slug = re.sub(r'[^a-z0-9\s-]', '', new_name.lower()).strip().replace(" ", "-")
    if len(slug) > 60:
        slug = slug[:60].rsplit('-', 1)[0]

    # Ensure unique slug
    all_slugs = set(x["slug"] for x in products if x["id"] != p["id"])
    base = slug
    c2 = 2
    while slug in all_slugs:
        slug = f"{base}-{c2}"
        c2 += 1
    p["slug"] = slug

    # Update specs to keep EdgeCraft brand
    for spec in p.get("specifications", []):
        if spec["label"] == "Brand":
            spec["value"] = "EdgeCraft"

    safe_old = old_name[:30].encode("ascii", "replace").decode("ascii")
    safe_new = new_name[:30].encode("ascii", "replace").decode("ascii")
    print(f"  {p['id']}: '{safe_old}' -> '{safe_new}'")
    fixed += 1

print(f"\nFixed: {fixed} products")

with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
    json.dump(products, f, indent=2, ensure_ascii=False)

# Verify no cross-category duplicates
print("\n=== Verification ===")
hash_map = {}
for p in products:
    img_path = PROJECT_ROOT / "public" / p["images"][0].lstrip("/")
    if img_path.exists():
        with open(img_path, "rb") as f:
            h = hashlib.md5(f.read()).hexdigest()[:8]
        if h not in hash_map:
            hash_map[h] = []
        hash_map[h].append((p["id"], p["category"], p["name"][:30]))

cross = 0
for h, items in hash_map.items():
    cats = set(item[1] for item in items)
    if len(cats) > 1:
        cross += 1

print(f"  Cross-category image duplicates: {cross}")
print(f"  Total products: {len(products)}")
