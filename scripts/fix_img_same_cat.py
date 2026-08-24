"""Fix: EdgeCraft products must use images from SAME category only."""
import json, os, sys, io, shutil, hashlib
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "public" / "images" / "products"
PRODUCTS_FILE = PROJECT_ROOT / "src" / "lib" / "scraped_products.json"

with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
    products = json.load(f)

# Separate real and EdgeCraft products
real_products = [p for p in products if "edgecraft" not in p.get("tags", [])]
ec_products = [p for p in products if "edgecraft" in p.get("tags", [])]

print(f"Real: {len(real_products)}, EdgeCraft: {len(ec_products)}")

# Get unique images per category from real products only
cat_images = {}
for p in real_products:
    cat = p["category"]
    if cat not in cat_images:
        cat_images[cat] = []
    for img in p["images"]:
        src_path = PROJECT_ROOT / "public" / img.lstrip("/")
        if src_path.exists():
            cat_images[cat].append(img)

print("\nReal images per category:")
for cat, imgs in cat_images.items():
    print(f"  {cat}: {len(imgs)} unique images")

# Assign same-category images to EdgeCraft products
cat_idx = {}
fixed = 0

for p in ec_products:
    cat = p["category"]
    available = cat_images.get(cat, [])

    if not available:
        print(f"  WARNING: No real images for {cat}, skipping {p['id']}")
        continue

    if cat not in cat_idx:
        cat_idx[cat] = 0

    src_img = available[cat_idx[cat] % len(available)]
    cat_idx[cat] += 1

    src_path = PROJECT_ROOT / "public" / src_img.lstrip("/")
    dest_path = PROJECT_ROOT / "public" / p["images"][0].lstrip("/")

    if src_path != dest_path and src_path.exists():
        shutil.copy2(str(src_path), str(dest_path))
        fixed += 1
        safe = p["name"][:35].encode("ascii", "replace").decode("ascii")
        print(f"  {p['id']}: {safe} <- {src_img}")

print(f"\nFixed: {fixed} products")

# Verify: count cross-category duplicates
print("\n=== Verification ===")
hash_map = {}
for p in products:
    img_path = PROJECT_ROOT / "public" / p["images"][0].lstrip("/")
    if img_path.exists():
        with open(img_path, "rb") as f:
            h = hashlib.md5(f.read()).hexdigest()[:8]
        if h not in hash_map:
            hash_map[h] = []
        hash_map[h].append((p["id"], p["category"]))

cross = 0
same = 0
for h, items in hash_map.items():
    cats = set(item[1] for item in items)
    if len(cats) > 1:
        cross += 1
    elif len(items) > 1:
        same += 1

print(f"  Cross-category duplicates: {cross}")
print(f"  Same-category duplicates: {same} (acceptable)")
