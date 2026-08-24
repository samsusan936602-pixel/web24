"""Fix image filenames to match product IDs after renumbering."""
import json, os, sys, io, shutil
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PRODUCTS_FILE = PROJECT_ROOT / "src" / "lib" / "scraped_products.json"
IMAGES_DIR = PROJECT_ROOT / "public" / "images" / "products"

with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
    products = json.load(f)

# First, copy all images to temp names to avoid conflicts
temp_map = {}
for p in products:
    for img in p.get("images", []):
        old_path = PROJECT_ROOT / "public" / img.lstrip("/")
        if old_path.exists():
            temp_name = f"temp_{p['id']}_{old_path.name}"
            temp_path = IMAGES_DIR / temp_name
            shutil.copy2(old_path, temp_path)
            temp_map[p["id"]] = (img, temp_name)

# Now rename temp files to match product IDs
for p in products:
    pid = p["id"]
    if pid in temp_map:
        old_img, temp_name = temp_map[pid]
        temp_path = IMAGES_DIR / temp_name
        new_name = f"{pid}-1.jpg"
        new_path = IMAGES_DIR / new_name
        # Move temp to final
        shutil.move(str(temp_path), str(new_path))
        p["images"] = [f"/images/products/{new_name}"]

# Clean up any remaining temp files
for f in IMAGES_DIR.glob("temp_*.jpg"):
    f.unlink()

with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
    json.dump(products, f, indent=2, ensure_ascii=False)

print(f"Fixed {len(products)} products")
img_count = len(list(IMAGES_DIR.glob("p*.jpg")))
print(f"Images on disk: {img_count}")
