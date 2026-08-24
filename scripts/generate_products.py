"""
EdgeCraft Product Data Generator — generates products without downloading images.
Images use Unsplash CDN URLs directly.
"""
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "src" / "lib"

CATEGORY_IMAGES = {
    "maintenance-kits": [
        "https://images.unsplash.com/photo-1624464038523-68953b4e4148?w=800&q=80",
        "https://images.unsplash.com/photo-1574976068762-5af8f00c6e23?w=800&q=80",
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1532634922-8fe0b757fb13?w=800&q=80",
        "https://images.unsplash.com/photo-1473042904451-00171c69419d?w=800&q=80",
    ],
    "sharpening-tools": [
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1532634922-8fe0b757fb13?w=800&q=80",
        "https://images.unsplash.com/photo-1606293459339-aa5d34a7b0e1?w=800&q=80",
        "https://images.unsplash.com/photo-1501166222995-3fcd8a6e3e57?w=800&q=80",
        "https://images.unsplash.com/photo-1574976068762-5af8f00c6e23?w=800&q=80",
    ],
    "storage-organization": [
        "https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?w=800&q=80",
        "https://images.unsplash.com/photo-1610701596007-11502861dcfa?w=800&q=80",
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1624464038523-68953b4e4148?w=800&q=80",
        "https://images.unsplash.com/photo-1574976068762-5af8f00c6e23?w=800&q=80",
    ],
    "display-collection": [
        "https://images.unsplash.com/photo-1610701596007-11502861dcfa?w=800&q=80",
        "https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?w=800&q=80",
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1624464038523-68953b4e4148?w=800&q=80",
        "https://images.unsplash.com/photo-1574976068762-5af8f00c6e23?w=800&q=80",
    ],
    "cleaning-tools": [
        "https://images.unsplash.com/photo-1574976068762-5af8f00c6e23?w=800&q=80",
        "https://images.unsplash.com/photo-1624464038523-68953b4e4148?w=800&q=80",
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1532634922-8fe0b757fb13?w=800&q=80",
        "https://images.unsplash.com/photo-1501166222995-3fcd8a6e3e57?w=800&q=80",
    ],
    "edc-lifestyle": [
        "https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?w=800&q=80",
        "https://images.unsplash.com/photo-1610701596007-11502861dcfa?w=800&q=80",
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1624464038523-68953b4e4148?w=800&q=80",
        "https://images.unsplash.com/photo-1574976068762-5af8f00c6e23?w=800&q=80",
    ],
}

PRODUCT_TEMPLATES = {
    "maintenance-kits": [
        ("Premium Maintenance Kit", 129, 159),
        ("Travel Maintenance Kit", 59, 79),
        ("Deluxe Care Set", 149, 189),
        ("Compact Care Kit", 39, 55),
        ("Professional Maintenance Set", 179, 219),
        ("EDC Care Kit", 49, 69),
        ("Leather Maintenance Kit", 99, 129),
        ("Tool Care Essentials", 69, 89),
        ("Premium Oil Applicator Set", 45, 65),
        ("Maintenance Tool Set", 89, 119),
        ("Complete Care Collection", 199, 259),
        ("Pocket Maintenance Kit", 35, 49),
        ("Artisan Care Kit", 119, 149),
        ("Refined Maintenance Set", 139, 169),
        ("Travel Care Roll Kit", 79, 99),
        ("Precision Care Kit", 95, 125),
        ("Heritage Maintenance Set", 159, 199),
        ("Everyday Care Kit", 42, 59),
        ("Premium Brush Set Kit", 55, 75),
        ("Collector Maintenance Kit", 175, 215),
    ],
    "sharpening-tools": [
        ("Sharpening Stone Set", 65, 89),
        ("Angle Guide Pro", 25, 35),
        ("Honing Accessory Kit", 45, 65),
        ("Sharpening Stone Holder", 35, 49),
        ("Precision Angle Guide", 30, 42),
        ("Work Mat for Sharpening", 28, 38),
        ("Sharpening Stone Storage Case", 40, 55),
        ("Honing Guide Set", 50, 70),
        ("Sharpening Accessory Kit", 55, 75),
        ("Stone Organizer Tray", 32, 45),
        ("Premium Sharpening Stone", 75, 99),
        ("Sharpening Tool Roll", 45, 62),
        ("Angle Guide Set", 22, 32),
        ("Honing Stone Holder", 38, 52),
        ("Sharpening Station Mat", 26, 36),
        ("Stone Storage Box", 42, 58),
        ("Sharpening Guide Rail", 24, 34),
        ("Premium Honing Set", 60, 82),
        ("Sharpening Organization Kit", 48, 66),
        ("Tool Sharpening Accessories", 52, 72),
    ],
    "storage-organization": [
        ("Leather Storage Roll", 129, 159),
        ("Canvas Tool Roll", 79, 99),
        ("Drawer Organization System", 95, 129),
        ("Foam Insert Set", 45, 65),
        ("Collector Tray Divider", 55, 75),
        ("Premium Knife Roll", 149, 189),
        ("Travel Storage Case", 69, 89),
        ("Drawer Divider System", 65, 85),
        ("Leather Organizer Roll", 119, 149),
        ("Collector Storage Box", 89, 119),
        ("Premium Drawer Insert", 72, 95),
        ("Storage Cabinet Insert", 110, 145),
        ("Tool Organization Tray", 48, 65),
        ("Leather Travel Roll", 99, 129),
        ("Adjustable Drawer System", 85, 115),
        ("Collector Drawer Set", 125, 165),
        ("Premium Storage Case", 79, 105),
        ("Organization Insert Kit", 52, 72),
        ("Leather Gear Roll", 139, 179),
        ("Drawer Organizer Kit", 62, 82),
        ("Travel Organization Roll", 89, 115),
        ("Collector Storage System", 155, 199),
        ("Premium Tool Drawer", 98, 128),
        ("Leather Collection Roll", 165, 205),
        ("Storage Divider Kit", 42, 58),
        ("Canvas Storage Roll", 69, 92),
        ("Drawer Foam Kit", 38, 52),
        ("Premium Organization Case", 115, 149),
        ("Leather Drawer Insert", 88, 115),
        ("Collector Organization Tray", 68, 92),
        ("Travel Gear Organizer", 75, 99),
        ("Storage Roll Premium", 145, 185),
        ("Drawer System Deluxe", 135, 175),
        ("Organization Cabinet Set", 180, 230),
        ("Leather Storage System", 195, 245),
    ],
    "display-collection": [
        ("Walnut Display Stand", 89, 119),
        ("Acrylic Display Case", 65, 89),
        ("Collector Display Box", 120, 159),
        ("Wall Display System", 95, 129),
        ("Magnetic Display Strip", 55, 75),
        ("Wooden Display Stand", 79, 105),
        ("Premium Display Cabinet", 199, 259),
        ("Collector Showcase", 145, 189),
        ("Tabletop Display Stand", 69, 92),
        ("Wall Mount Display", 85, 115),
        ("Acrylic Display Stand", 49, 65),
        ("Display Shelf System", 110, 145),
        ("Magnetic Wall Organizer", 62, 85),
        ("Premium Walnut Stand", 99, 129),
        ("Collector Wall Display", 125, 165),
        ("Display Case Premium", 175, 225),
        ("Hanging Display System", 72, 98),
        ("Wooden Showcase Box", 135, 179),
        ("Acrylic Collector Case", 89, 115),
        ("Display Stand Deluxe", 105, 139),
    ],
    "cleaning-tools": [
        ("Microfiber Cloth Set", 15, 25),
        ("Detail Brush Set", 22, 32),
        ("Cleaning Kit Essential", 34, 49),
        ("Premium Microfiber Pack", 18, 28),
        ("Soft Brush Collection", 25, 35),
        ("Cleaning Solution Set", 20, 30),
        ("Detail Cleaning Brushes", 28, 42),
        ("Microfiber Towel Pack", 14, 22),
        ("Maintenance Cleaning Kit", 38, 52),
        ("Small Tool Brush Set", 16, 26),
        ("Premium Cleaning Cloth", 12, 20),
        ("Cleaning Accessory Pack", 30, 45),
        ("Soft Detail Brush Kit", 24, 36),
        ("Microfiber Care Pack", 19, 29),
        ("Cleaning Tool Set", 42, 55),
        ("Polishing Cloth Premium", 16, 24),
        ("Crevice Brush Pro", 21, 31),
        ("Maintenance Wipe Pack", 18, 28),
        ("Tool Cleaning Bundle", 36, 48),
        ("Detail Cleaning Kit Deluxe", 44, 58),
    ],
    "edc-lifestyle": [
        ("Pocket Organizer Pro", 45, 65),
        ("Key Organizer Deluxe", 35, 49),
        ("Cable Organizer Kit", 25, 35),
        ("Small Gear Pouch", 39, 55),
        ("Belt Pouch Premium", 49, 69),
        ("Wallet Organizer", 32, 45),
        ("Travel Pouch Set", 42, 58),
        ("Pocket Gear Tray", 28, 40),
        ("EDC Drawer Insert", 38, 52),
        ("Compact Carry Pouch", 35, 48),
        ("Key Storage Clip", 22, 32),
        ("Gear Organization Pack", 45, 62),
        ("Pocket Utility Pouch", 41, 56),
        ("Mini Organizer Pouch", 29, 42),
        ("EDC Tray Premium", 36, 50),
        ("Leather Card Holder", 38, 52),
        ("Pocket Tool Sleeve", 33, 46),
        ("Everyday Carry Folio", 55, 75),
        ("Gear Roll Compact", 42, 58),
        ("Pocket Accessory Case", 31, 44),
    ],
}

VARIANT_TEMPLATES = {
    "Color": [
        {"label": "Tan", "priceModifier": 0},
        {"label": "Brown", "priceModifier": 10},
        {"label": "Black", "priceModifier": 15},
    ],
    "Size": [
        {"label": "Standard", "priceModifier": 0},
        {"label": "Large", "priceModifier": 20},
        {"label": "XL", "priceModifier": 40},
    ],
    "Material": [
        {"label": "Leather", "priceModifier": 0},
        {"label": "Canvas", "priceModifier": -15},
        {"label": "Synthetic", "priceModifier": -25},
    ],
}

FEATURES_POOL = [
    "Premium full-grain leather construction",
    "Handcrafted with attention to detail",
    "Brass hardware with antique finish",
    "Compact and travel-friendly design",
    "Designed for collectors and enthusiasts",
    "Ages beautifully with use",
    "Precision stitching for durability",
    "Felt-lined for protection",
    "Non-slip base for stability",
    "Modular design for customization",
    "Water-resistant exterior",
    "YKK zipper closure",
    "Quick-access design",
    "Reinforced stress points",
    "Lifetime craftsmanship guarantee",
]

SPECS_POOL = [
    {"label": "Material", "value": "Full-grain leather / Brass hardware"},
    {"label": "Material", "value": "American Walnut / Wool felt"},
    {"label": "Material", "value": "500D Ripstop Nylon"},
    {"label": "Material", "value": "Premium canvas / Leather trim"},
    {"label": "Material", "value": "Acrylic / Aluminum"},
    {"label": "Dimensions", "value": "8\" x 4\" x 2\""},
    {"label": "Dimensions", "value": "14\" x 9\" (open)"},
    {"label": "Dimensions", "value": "6\" x 4\" x 1.5\""},
    {"label": "Dimensions", "value": "12\" x 8\" x 3\""},
    {"label": "Weight", "value": "12 oz"},
    {"label": "Weight", "value": "14 oz"},
    {"label": "Weight", "value": "8 oz"},
    {"label": "Weight", "value": "16 oz"},
    {"label": "Origin", "value": "Designed in Colorado, USA"},
    {"label": "Finish", "value": "Hand-rubbed oil finish"},
    {"label": "Hardware", "value": "Solid brass"},
    {"label": "Closure", "value": "YKK Zipper"},
    {"label": "Warranty", "value": "Lifetime craftsmanship"},
]

def generate_product(idx, name, price, compare_at, category):
    slug = name.lower().replace(" ", "-")
    product_id = f"p{idx:03d}"

    images = CATEGORY_IMAGES[category]
    img_list = [images[i % len(images)] for i in range(3)]

    variants = []
    if category in ["maintenance-kits", "storage-organization", "edc-lifestyle"]:
        variants.append({"name": "Color", "options": VARIANT_TEMPLATES["Color"]})
    if category in ["storage-organization", "display-collection"]:
        variants.append({"name": "Size", "options": VARIANT_TEMPLATES["Size"]})
    if category == "storage-organization":
        variants.append({"name": "Material", "options": VARIANT_TEMPLATES["Material"]})

    import random
    random.seed(idx)
    features = random.sample(FEATURES_POOL, 5)
    specs = random.sample(SPECS_POOL, min(5, len(SPECS_POOL)))
    specs.append({"label": "Category", "value": category.replace("-", " ").title()})

    return {
        "id": product_id,
        "slug": slug,
        "name": name,
        "category": category,
        "price": price,
        "compareAtPrice": compare_at,
        "description": f"The {name} is a premium maintenance and organization accessory designed for collectors and EDC enthusiasts. Crafted with attention to detail using quality materials, this product represents the EdgeCraft commitment to preserving what you carry. Perfect for organizing, maintaining, and showcasing your collection.",
        "shortDescription": f"Premium {category.replace('-', ' ')} accessory for collectors and enthusiasts",
        "features": features,
        "specifications": specs,
        "variants": variants if variants else None,
        "images": img_list,
        "rating": round(4.5 + (idx % 5) * 0.08, 1),
        "reviewCount": 50 + (idx * 7) % 300,
        "inStock": True,
        "isBestSeller": idx <= 5,
        "isNew": idx > 100,
        "tags": [category, "premium", "accessory"],
    }

def main():
    all_products = []
    idx = 1

    for category, templates in PRODUCT_TEMPLATES.items():
        for name, price, compare_at in templates:
            product = generate_product(idx, name, price, compare_at, category)
            all_products.append(product)
            idx += 1

    json_path = DATA_DIR / "scraped_products.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(all_products, f, indent=2, ensure_ascii=False)

    print(f"Total products: {len(all_products)}")
    print(f"Written to: {json_path}")
    for cat in PRODUCT_TEMPLATES.keys():
        count = len([p for p in all_products if p["category"] == cat])
        print(f"  {cat}: {count} products")

if __name__ == "__main__":
    main()
