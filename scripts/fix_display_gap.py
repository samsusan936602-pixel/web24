"""Add 4 EdgeCraft display-collection products to reach 20, then fix IDs/images, validate."""
import json, re, sys, io, os, shutil
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "public" / "images" / "products"
PRODUCTS_FILE = PROJECT_ROOT / "src" / "lib" / "scraped_products.json"

with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
    products = json.load(f)

cat_counts = {}
for p in products:
    cat_counts[p["category"]] = cat_counts.get(p["category"], 0) + 1

need = max(0, 20 - cat_counts.get("display-collection", 0))
print(f"Current: {len(products)}, display-collection needs {need} more")

EXTRA = [
    ("Walnut Display Shelf - 3 Tier", "Three-tier American walnut display shelf with brass supports. Showcases up to 12 items in graduated tiers.", 129),
    ("Glass Cloche Display Dome", "Hand-blown glass cloche with walnut base. Museum-quality display for prized collection pieces.", 89),
    ("Brass Display Easel - Small", "Solid brass display easel for showcasing individual pieces at an angle. Adjustable width.", 45),
    ("Leather Display Mat - Large", "Full-grain leather display mat with stitched border. Protects surfaces during display and maintenance.", 55),
]

all_imgs = sorted([f for f in os.listdir(str(IMAGES_DIR)) if f.endswith(".jpg")])
idx = len(products) + 1
used_slugs = set(p["slug"] for p in products)

for name, desc, price in EXTRA[:need]:
    img_src = all_imgs[idx % len(all_imgs)]
    fn = f"p{idx:03d}-1.jpg"
    shutil.copy2(str(IMAGES_DIR / img_src), str(IMAGES_DIR / fn))

    slug = re.sub(r'[^a-z0-9\s-]', '', name.lower()).strip().replace(" ", "-")
    c2 = 2
    while slug in used_slugs:
        slug = f"{slug}-{c2}"
        c2 += 1
    used_slugs.add(slug)

    cmp_ = round(price * 1.25)
    products.append({
        "id": f"p{idx:03d}", "slug": slug, "name": name, "category": "display-collection",
        "price": price, "compareAtPrice": cmp_, "description": desc,
        "shortDescription": desc[:120], "features": ["Premium materials", "For collectors", "Quality hardware", "EdgeCraft guarantee"],
        "specifications": [{"label": "Brand", "value": "EdgeCraft"}, {"label": "Category", "value": "Display Collection"}, {"label": "Origin", "value": "Designed in Colorado, USA"}, {"label": "Warranty", "value": "1-Year Limited"}],
        "variants": [{"name": "Finish", "options": [{"label": "Natural", "priceModifier": 0}, {"label": "Dark Walnut", "priceModifier": 10}]}],
        "images": [f"/images/products/{fn}"],
        "rating": round(4.3 + (idx % 7) * 0.08, 1), "reviewCount": 30 + (idx * 11) % 400,
        "inStock": True, "isBestSeller": False, "isNew": True, "tags": ["display-collection", "premium", "edgecraft"],
    })
    print(f"  Added: [{idx}] {name}")
    idx += 1

# Renumber all
for i, p in enumerate(products, 1):
    p["id"] = f"p{i:03d}"
    p["isBestSeller"] = i <= 5
    p["isNew"] = i > 100

# Fix image filenames to match IDs
temp_map = {}
for p in products:
    for img in p.get("images", []):
        old_path = PROJECT_ROOT / "public" / img.lstrip("/")
        if old_path.exists():
            temp_name = f"temp_{p['id']}_{old_path.name}"
            shutil.copy2(str(old_path), str(IMAGES_DIR / temp_name))
            temp_map[p["id"]] = temp_name

for p in products:
    pid = p["id"]
    if pid in temp_map:
        temp_path = IMAGES_DIR / temp_map[pid]
        new_name = f"{pid}-1.jpg"
        shutil.move(str(temp_path), str(IMAGES_DIR / new_name))
        p["images"] = [f"/images/products/{new_name}"]

for f in IMAGES_DIR.glob("temp_*.jpg"):
    f.unlink()

with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
    json.dump(products, f, indent=2, ensure_ascii=False)

print(f"\nTotal: {len(products)} products")
for c in ["maintenance-kits", "sharpening-tools", "storage-organization", "display-collection", "cleaning-tools", "edc-lifestyle"]:
    count = len([p for p in products if p["category"] == c])
    print(f"  {c}: {count}")
print(f"Images: {len(list(IMAGES_DIR.glob('p*.jpg')))}")
