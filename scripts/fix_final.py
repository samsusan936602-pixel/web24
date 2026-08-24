"""
Final fix: Remove irrelevant products, keep relevant ones, generate EdgeCraft products for gaps.
"""
import json, re, sys, io, os, shutil, random
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "public" / "images" / "products"
PRODUCTS_FILE = PROJECT_ROOT / "src" / "lib" / "scraped_products.json"

with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
    products = json.load(f)

# ===== PRODUCTS TO REMOVE =====
REMOVE_KEYWORDS = {
    "storage-organization": [
        "ridge wallet", "ridge long haul", "pleasant pheasant", "daily driver",
        "san diego padres", "minnesota vikings", "los angeles rams", "boston red sox",
        "almond surf", "sports", "nfl", "mlb", "team",
    ],
    "display-collection": [
        "tool backpack", "suspenders", "tool belt", "framer", "contractor",
        "wrench roll", "cable bag", "drop-bottom tool bag", "garden boss",
        "knee pads", "bucketeer", "pro racer", "pro tool", "leather tool belt",
        "mossy oak", "camo",
    ],
    "edc-lifestyle": [
        "paracord", "lanyard", "hex tip", "wrench", "shackle key rod",
        "cobra weave", "double loop",
    ],
}

print("=== STEP 1: Remove irrelevant products ===")
kept = []
removed = []
for p in products:
    cat = p["category"]
    name_lower = p["name"].lower()
    desc_lower = p.get("description", "").lower()[:200]
    combined = f"{name_lower} {desc_lower}"

    bad = False
    for kw in REMOVE_KEYWORDS.get(cat, []):
        if kw in combined:
            bad = True
            break

    if bad:
        removed.append(p)
        for img in p.get("images", []):
            img_path = PROJECT_ROOT / "public" / img.lstrip("/")
            if img_path.exists():
                img_path.unlink()
    else:
        kept.append(p)

print(f"  Removed: {len(removed)}")
print(f"  Kept: {len(kept)}")

cat_counts = {}
for p in kept:
    cat_counts[p["category"]] = cat_counts.get(p["category"], 0) + 1
print(f"  Categories: {cat_counts}")

# ===== STEP 2: Generate EdgeCraft products for gaps =====
print("\n=== STEP 2: Generate EdgeCraft products ===")

# Get available images (ones not currently used by kept products)
used_images = set()
for p in kept:
    for img in p["images"]:
        used_images.add(os.path.basename(img))

available_images = sorted([f for f in os.listdir(IMAGES_DIR) if f.endswith(".jpg") and f not in used_images])
print(f"  Available unused images: {len(available_images)}")

# If not enough unused, we'll reuse images from other categories
all_images = sorted([f for f in os.listdir(IMAGES_DIR) if f.endswith(".jpg")])

EC_PRODUCTS = {
    "storage-organization": [
        ("Leather Knife Roll - 8 Slot", "Full-grain leather knife roll with 8 individual slots, adjustable shoulder strap, and brass hardware. Protects blades during transport.", 129),
        ("EDC Drawer Organizer Insert", "Custom-fit foam drawer insert with precision-cut slots for everyday carry items. Keeps gear organized and protected.", 69),
        ("Canvas Tool Roll - Compact", "Waxed canvas tool roll with 6 elastic loops and leather tie closure. Compact storage for maintenance tools.", 45),
        ("Leather EDC Catch Tray", "Vegetable-tanned leather catch tray for pocket dumps. Develops a beautiful patina over time.", 89),
        ("Magnetic EDC Strip", "Wall-mounted magnetic strip for displaying and organizing metal EDC items. Brushed steel finish.", 35),
        ("Leather Pouch - Small", "Full-grain leather pouch with brass snap closure. Perfect for loose items and small tools.", 39),
        ("EDC Organizer Insert - Foam", "Pre-cut foam organizer insert for standard drawer sizes. Customizable compartments.", 29),
        ("Leather Tool Wrap - 4 Slot", "Compact leather tool wrap with 4 slots and leather tie. Ideal for sharpening stones and small tools.", 49),
        ("Drawer Divider System", "Adjustable drawer divider system with felt-lined channels. Customizable to fit any collection.", 59),
        ("EDC Storage Box - Walnut", "American walnut storage box with felt-lined interior and brass hinges. Stackable design.", 99),
    ],
    "display-collection": [
        ("Walnut Knife Display Stand", "Handcrafted American walnut display stand for showcasing up to 5 pieces. Felt-lined cradles prevent scratching.", 79),
        ("Acrylic Display Case - Small", "Crystal-clear acrylic display case with removable lid. UV-protective construction.", 49),
        ("Wall Mount Display Shelf", "Floating wall shelf with integrated brass hooks for displaying EDC collection. Available in walnut or oak.", 69),
        ("Single Knife Display Block", "Minimalist display block crafted from solid walnut. Perfect for showcasing a favorite piece.", 35),
        ("Collector's Display Cabinet", "Glass-front display cabinet with adjustable shelves and LED lighting option. Walnut frame.", 199),
        ("EDC Display Tray - Brass", "Brass-accented display tray with felt-lined base. Perfect for desk or dresser display.", 65),
        ("Multi-Position Display Stand", "Adjustable display stand with 3 angle positions. Solid brass hardware.", 55),
        ("Desktop Showcase - Glass", "Tempered glass desktop showcase with walnut base. Protects from dust while displaying.", 89),
        ("Knife Wall Rack - Magnetic", "Magnetic wall rack with walnut face plate. Holds up to 8 items securely.", 45),
        ("Rotating Display Base", "360-degree rotating display base with brass bearing. Battery-operated LED spotlight.", 75),
    ],
    "edc-lifestyle": [
        ("EDC Pocket Organizer", "Slim pocket organizer with 4 card slots, cash pocket, and tool sleeve. Full-grain leather construction.", 49),
        ("Key Organizer - Brass", "Brass key organizer holds up to 6 keys. Eliminates jingle and prevents scratching.", 35),
        ("EDC Pouch - Wax Canvas", "Waxed canvas EDC pouch with leather accents and YKK zipper. Perfect for daily carry.", 39),
        ("Pocket Tool Sleeve", "Leather pocket tool sleeve with belt clip. Fits most multi-tools and pocket knives.", 29),
        ("EDC Wallet - Minimalist", "Minimalist RFID-blocking wallet with carbon fiber finish. Holds 8 cards plus cash.", 45),
        ("Key Clip - Titanium", "Titanium key clip with spring-loaded gate. Secure attachment for belt loops or bags.", 25),
        ("EDC Gear Tray - Personal", "Personal-sized gear tray for daily pocket dumps. Leather with brass corners.", 55),
        ("Pocket Notebook Cover", "Full-grain leather cover for pocket notebooks (3.5 x 5.5). Includes pen loop.", 35),
        ("EDC Carry Case - Small", "Compact hard-shell carry case with foam interior. Protects gear in any bag.", 42),
        ("Slim Card Holder", "Ultra-thin leather card holder with quick-access thumb slot. Holds 6 cards.", 29),
    ],
}

VARIANT_TEMPLATES = {
    "storage-organization": {"name": "Color", "options": [{"label":"Black","priceModifier":0},{"label":"Brown","priceModifier":0},{"label":"Tan","priceModifier":5}]},
    "display-collection": {"name": "Finish", "options": [{"label":"Natural","priceModifier":0},{"label":"Dark Walnut","priceModifier":10}]},
    "edc-lifestyle": {"name": "Color", "options": [{"label":"Black","priceModifier":0},{"label":"Steel","priceModifier":5}]},
}

idx = len(kept) + 1
used_slugs = set(p["slug"] for p in kept)

for cat, items in EC_PRODUCTS.items():
    need = max(0, 20 - cat_counts.get(cat, 0))
    if need <= 0:
        continue

    print(f"\n  {cat}: need {need}")

    for i, (name, desc, price) in enumerate(items[:need]):
        # Assign an image - use available unused images first, then cycle through all
        if available_images:
            img_file = available_images.pop(0)
        else:
            # Reuse images from same category products
            cat_imgs = [os.path.basename(p["images"][0]) for p in kept if p["category"] == cat]
            if cat_imgs:
                img_file = cat_imgs[i % len(cat_imgs)]
            else:
                img_file = all_images[i % len(all_images)]

        fn = f"p{idx:03d}-1.jpg"
        src_path = IMAGES_DIR / img_file
        dest_path = IMAGES_DIR / fn

        # If the image file doesn't match the new product ID, copy it
        if src_path != dest_path:
            shutil.copy2(src_path, dest_path)

        slug = re.sub(r'[^a-z0-9\s-]', '', name.lower()).strip().replace(" ", "-")
        if len(slug) > 60: slug = slug[:60].rsplit('-', 1)[0]
        base_slug = slug
        c2 = 2
        while slug in used_slugs:
            slug = f"{base_slug}-{c2}"
            c2 += 1
        used_slugs.add(slug)

        cmp_ = round(price * 1.25) if price < 150 else round(price * 1.2)
        short_desc = desc[:120] + "..." if len(desc) > 120 else desc

        product = {
            "id": f"p{idx:03d}",
            "slug": slug,
            "name": name,
            "category": cat,
            "price": price,
            "compareAtPrice": cmp_,
            "description": desc,
            "shortDescription": short_desc,
            "features": [
                "Premium materials and construction",
                "Designed for collectors and enthusiasts",
                "Built to last with quality hardware",
                "EdgeCraft branded quality guarantee",
            ],
            "specifications": [
                {"label": "Brand", "value": "EdgeCraft"},
                {"label": "Category", "value": cat.replace("-", " ").title()},
                {"label": "Origin", "value": "Designed in Colorado, USA"},
                {"label": "Warranty", "value": "1-Year Limited"},
            ],
            "variants": [VARIANT_TEMPLATES[cat]],
            "images": [f"/images/products/{fn}"],
            "rating": round(4.3 + (idx % 7) * 0.08, 1),
            "reviewCount": 30 + (idx * 11) % 400,
            "inStock": True,
            "isBestSeller": idx <= 5,
            "isNew": idx > 100,
            "tags": [cat, "premium", "edgecraft"],
        }

        kept.append(product)
        idx += 1
        print(f"    [{product['id']}] {name}")

# ===== STEP 3: Renumber =====
print("\n=== STEP 3: Renumber IDs ===")
for i, p in enumerate(kept, 1):
    p["id"] = f"p{i:03d}"
    p["isBestSeller"] = i <= 5
    p["isNew"] = i > 100

# ===== STEP 4: Fix image filenames to match IDs =====
print("\n=== STEP 4: Fix image filenames ===")
# Copy images to temp first
temp_map = {}
for p in kept:
    for img in p.get("images", []):
        old_path = PROJECT_ROOT / "public" / img.lstrip("/")
        if old_path.exists():
            temp_name = f"temp_{p['id']}_{old_path.name}"
            temp_path = IMAGES_DIR / temp_name
            shutil.copy2(old_path, temp_path)
            temp_map[p["id"]] = temp_name

# Rename to match IDs
for p in kept:
    pid = p["id"]
    if pid in temp_map:
        temp_path = IMAGES_DIR / temp_map[pid]
        new_name = f"{pid}-1.jpg"
        new_path = IMAGES_DIR / new_name
        shutil.move(str(temp_path), str(new_path))
        p["images"] = [f"/images/products/{new_name}"]

# Clean temp files
for f in IMAGES_DIR.glob("temp_*.jpg"):
    f.unlink()

# Save
with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
    json.dump(kept, f, indent=2, ensure_ascii=False)

# Summary
print(f"\n{'='*50}")
print(f"Total: {len(kept)} products")
for c in ["maintenance-kits", "sharpening-tools", "storage-organization", "display-collection", "cleaning-tools", "edc-lifestyle"]:
    count = len([p for p in kept if p["category"] == c])
    print(f"  {c}: {count}")
print(f"Images: {len(list(IMAGES_DIR.glob('p*.jpg')))}")

# Print all product names by category
for cat in ["storage-organization", "display-collection", "edc-lifestyle"]:
    print(f"\n=== {cat} ===")
    for p in kept:
        if p["category"] == cat:
            safe = p["name"][:50].encode("ascii", "replace").decode("ascii")
            print(f"  {p['id']}: {safe} | ${p['price']}")
