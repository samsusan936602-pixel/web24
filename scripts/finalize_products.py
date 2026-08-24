"""
Final cleanup: remove products without real local images, renumber sequentially.
"""
import json
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "public" / "images" / "products"
DATA_DIR = PROJECT_ROOT / "src" / "lib"
PRODUCTS_FILE = DATA_DIR / "scraped_products.json"

with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
    products = json.load(f)

print(f"Total products: {len(products)}")

# Filter: only keep products with local /images/products/ images
valid = []
removed = []
for p in products:
    if p["images"] and "/images/products/" in p["images"][0]:
        valid.append(p)
    else:
        removed.append(p)
        # Clean up any stray image files for removed products
        for f in IMAGES_DIR.glob(f"{p['id']}-*"):
            f.unlink()

print(f"Valid (with real images): {len(valid)}")
print(f"Removed (no real images): {len(removed)}")
for r in removed:
    print(f"  REMOVED: {r['id']} {r['name']}")

# Build a temporary directory for renaming
TMP_DIR = IMAGES_DIR / "_tmp"
TMP_DIR.mkdir(exist_ok=True)

# Move all valid images to tmp with new sequential names
for i, product in enumerate(valid, 1):
    new_id = f"p{i:03d}"
    old_id = product["id"]
    new_images = []
    
    for j, img_path in enumerate(product["images"], 1):
        old_fn = img_path.split("/")[-1]
        new_fn = f"{new_id}-{j}.jpg"
        old_file = IMAGES_DIR / old_fn
        tmp_file = TMP_DIR / new_fn
        
        if old_file.exists():
            old_file.rename(tmp_file)
        
        new_images.append(f"/images/products/{new_fn}")
    
    product["id"] = new_id
    product["images"] = new_images

# Clean out any remaining old files in images dir
for f in IMAGES_DIR.glob("p*.jpg"):
    f.unlink()

# Move files back from tmp
for f in TMP_DIR.glob("*.jpg"):
    f.rename(IMAGES_DIR / f.name)

TMP_DIR.rmdir()

# Save final JSON
with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
    json.dump(valid, f, indent=2, ensure_ascii=False)

# Summary
print(f"\n{'='*60}")
print(f"FINAL: {len(valid)} products with real unique images")
print(f"{'='*60}")
for cat in ["maintenance-kits", "sharpening-tools", "storage-organization",
            "display-collection", "cleaning-tools", "edc-lifestyle"]:
    count = len([p for p in valid if p["category"] == cat])
    print(f"  {cat}: {count}")

image_count = len(list(IMAGES_DIR.glob("*.jpg")))
print(f"\nTotal image files on disk: {image_count}")
