"""Restore EdgeCraft product names to proper descriptions. Keep images as-is."""
import json, re, sys, io
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

PRODUCTS_FILE = Path(__file__).resolve().parent.parent / "src" / "lib" / "scraped_products.json"

with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
    products = json.load(f)

# Original EdgeCraft product definitions
EC_DATA = {
    # storage-organization
    "DANGO Dry Pouch": ("Leather Knife Roll - 8 Slot", "Full-grain leather knife roll with 8 individual slots, adjustable shoulder strap, and brass hardware. Protects blades during transport.", 129),
    "SK1 Titanium Money Clip": ("EDC Drawer Organizer Insert", "Custom-fit foam drawer insert with precision-cut slots for everyday carry items. Keeps gear organized and protected.", 69),
    "Carabiner XL & Shackle": ("Canvas Tool Roll - Compact", "Waxed canvas tool roll with 6 elastic loops and leather tie closure. Compact storage for maintenance tools.", 45),
    "Carabiner & Shackle": ("Leather EDC Catch Tray", "Vegetable-tanned leather catch tray for pocket dumps. Develops a beautiful patina over time.", 89),
    "Coin Capsule": ("Magnetic EDC Strip", "Wall-mounted magnetic strip for displaying and organizing metal EDC items. Brushed steel finish.", 35),
    "DANGO Quick Release Tether": ("Leather Pouch - Small", "Full-grain leather pouch with brass snap closure. Perfect for loose items and small tools.", 39),
    # display-collection
    "Coin Capsule + Tether Bundle": ("Walnut Knife Display Stand", "Handcrafted American walnut display stand for showcasing up to 5 pieces. Felt-lined cradles prevent scratching.", 79),
    "DANGO EDC Bead": ("Acrylic Display Case - Small", "Crystal-clear acrylic display case with removable lid. UV-protective construction.", 49),
    "DANGO Mini Pen": ("Wall Mount Display Shelf", "Floating wall shelf with integrated brass hooks for displaying EDC collection. Available in walnut or oak.", 69),
    "SK1 Fully Loaded Bundle Deal": ("Single Knife Display Block", "Minimalist display block crafted from solid walnut. Perfect for showcasing a favorite piece.", 35),
    # edc-lifestyle
    "SK1 1776 Bundle": ("EDC Pocket Organizer", "Slim pocket organizer with 4 card slots, cash pocket, and tool sleeve. Full-grain leather construction.", 49),
    "SK1 Special Edition Burple Titanium Clip": ("Key Organizer - Brass", "Brass key organizer holds up to 6 keys. Eliminates jingle and prevents scratching.", 35),
    "Limited Edition Ultem Capsule": ("EDC Pouch - Wax Canvas", "Waxed canvas EDC pouch with leather accents and YKK zipper. Perfect for daily carry.", 39),
    "MT01 DTEX Strap Only": ("Pocket Tool Sleeve", "Leather pocket tool sleeve with belt clip. Fits most multi-tools and pocket knives.", 29),
}

# Also handle v2, v3, v4 suffixes
for base_name, (new_name, desc, price) in list(EC_DATA.items()):
    for suffix in [" v2", " v3", " v4", " v5"]:
        EC_DATA[base_name + suffix] = (new_name, desc, price)

restored = 0
used_slugs = set()

# First, collect all slugs from non-EC products
for p in products:
    if "edgecraft" not in p.get("tags", []):
        used_slugs.add(p["slug"])

for p in products:
    if "edgecraft" not in p.get("tags", []):
        continue

    old_name = p["name"]
    if old_name in EC_DATA:
        new_name, desc, price = EC_DATA[old_name]
        p["name"] = new_name
        p["description"] = desc
        p["shortDescription"] = desc[:120] + "..." if len(desc) > 120 else desc
        p["price"] = price
        p["compareAtPrice"] = round(price * 1.25) if price < 150 else round(price * 1.2)

        # Regenerate slug
        slug = re.sub(r'[^a-z0-9\s-]', '', new_name.lower()).strip().replace(" ", "-")
        if len(slug) > 60:
            slug = slug[:60].rsplit('-', 1)[0]
        base = slug
        c2 = 2
        while slug in used_slugs:
            slug = f"{base}-{c2}"
            c2 += 1
        used_slugs.add(slug)
        p["slug"] = slug

        # Restore features
        p["features"] = [
            "Premium materials and construction",
            "Designed for collectors and enthusiasts",
            "Built to last with quality hardware",
            "EdgeCraft branded quality guarantee",
        ]

        # Restore specs with EdgeCraft brand
        for spec in p.get("specifications", []):
            if spec["label"] == "Brand":
                spec["value"] = "EdgeCraft"

        safe_old = old_name[:30].encode("ascii", "replace").decode("ascii")
        safe_new = new_name[:30].encode("ascii", "replace").decode("ascii")
        print(f"  {p['id']}: '{safe_old}' -> '{safe_new}'")
        restored += 1

print(f"\nRestored: {restored} products")

with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
    json.dump(products, f, indent=2, ensure_ascii=False)

print("Saved!")
