"""Fix EdgeCraft-branded product images: assign same-category real product images."""
import json, os, sys, io, shutil, hashlib
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "public" / "images" / "products"
PRODUCTS_FILE = PROJECT_ROOT / "src" / "lib" / "scraped_products.json"

with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
    products = json.load(f)

# Identify EdgeCraft-branded products (generated, not from Shopify)
ec_products = [p for p in products if "edgecraft" in p.get("tags", [])]
real_products = [p for p in products if "edgecraft" not in p.get("tags", [])]

print(f"EdgeCraft products: {len(ec_products)}")
print(f"Real products: {len(real_products)}")

# Group real product images by category
cat_images = {}
for p in real_products:
    cat = p["category"]
    if cat not in cat_images:
        cat_images[cat] = []
    for img in p["images"]:
        cat_images[cat].append((img, p["name"][:30]))

print("\nReal images per category:")
for cat, imgs in cat_images.items():
    print(f"  {cat}: {len(imgs)} images")

# For each EdgeCraft product, assign a same-category image
# Use round-robin to avoid too many duplicates within the same category
cat_img_idx = {}
fixed = 0

for p in ec_products:
    cat = p["category"]
    available = cat_images.get(cat, [])

    if not available:
        # No real images in this category, try any category
        all_imgs = [(img, name) for rp in real_products for img in rp["images"]]
        available = all_imgs

    if not available:
        print(f"  WARNING: No images available for {p['id']} {p['name']}")
        continue

    # Round-robin through available images
    if cat not in cat_img_idx:
        cat_img_idx[cat] = 0

    # Find an image that's not already used by this product
    src_img, src_name = available[cat_img_idx[cat] % len(available)]
    cat_img_idx[cat] += 1

    # Copy the image
    src_path = PROJECT_ROOT / "public" / src_img.lstrip("/")
    old_img_path = PROJECT_ROOT / "public" / p["images"][0].lstrip("/")

    if src_path.exists():
        # Replace the image file
        shutil.copy2(str(src_path), str(old_img_path))
        fixed += 1
        safe_name = p["name"][:40].encode("ascii", "replace").decode("ascii")
        safe_src = src_name.encode("ascii", "replace").decode("ascii")
        print(f"  {p['id']}: {safe_name} <- {src_img} ({safe_src})")

print(f"\nFixed: {fixed} products")

# Verify no cross-category duplicates remain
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

dupes = {h: v for h, v in hash_map.items() if len(v) > 1}
cross_cat_dupes = 0
for h, items in dupes.items():
    cats = set(item[1] for item in items)
    if len(cats) > 1:
        cross_cat_dupes += 1
        safe_items = [(i[0], i[1], i[2].encode("ascii","replace").decode("ascii")) for i in items]
        print(f"  CROSS-CAT DUP {h}: {safe_items}")

if cross_cat_dupes == 0:
    print("  No cross-category duplicates!")
else:
    print(f"  {cross_cat_dupes} cross-category duplicates remain")

# Save (JSON paths unchanged, only image files were replaced)
print(f"\nDone! {len(products)} products, images fixed.")
