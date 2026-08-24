"""
Topup scraper: add more products to categories below 20, scrape real images.
"""
import requests
from bs4 import BeautifulSoup
import json
import time
from pathlib import Path
from urllib.parse import quote

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "public" / "images" / "products"
DATA_DIR = PROJECT_ROOT / "src" / "lib"
PRODUCTS_FILE = DATA_DIR / "scraped_products.json"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
}
SESSION = requests.Session()
SESSION.headers.update(HEADERS)

# New products to add for categories below 20
NEW_PRODUCTS = {
    "maintenance-kits": [
        ("Essential Tool Care Kit", 49, 69),
        ("Pro Maintenance Bundle", 119, 149),
        ("Pocket Care Roll", 39, 55),
        ("Leather Care Folio", 89, 119),
        ("Compact Maintenance Pouch", 45, 62),
        ("Deluxe Tool Care Set", 139, 179),
    ],
    "sharpening-tools": [
        ("Diamond Sharpening Plate", 55, 75),
        ("Ceramic Honing Rod", 35, 49),
        ("Sharpening Stone Set Premium", 85, 115),
        ("Leather Strop Block", 28, 38),
        ("Honing Compound Kit", 22, 32),
        ("Sharpening Jig System", 65, 89),
        ("Whetstone Holder Stand", 32, 45),
        ("Angle Sharpening Guide", 26, 36),
    ],
    "display-collection": [
        ("Bamboo Display Shelf", 75, 99),
        ("Glass Display Cabinet", 165, 215),
        ("Walnut Wall Mount Rack", 89, 119),
        ("Acrylic Show Case Stand", 55, 75),
        ("Double Tier Display Stand", 110, 145),
        ("Magnetic Display Board", 68, 92),
    ],
    "cleaning-tools": [
        ("Lens Cleaning Pen", 14, 22),
        ("Anti-Static Brush Set", 18, 28),
        ("Microfiber Polishing Set", 20, 32),
        ("Dust Removal Blower", 16, 26),
        ("Screen Cleaning Kit", 22, 34),
    ],
    "edc-lifestyle": [
        ("Canvas Pocket Roll", 35, 48),
        ("Leather EDC Wallet", 42, 58),
        ("Gear Pouch Deluxe", 48, 65),
        ("Everyday Carry Sleeve", 38, 52),
        ("Pocket Insert Set", 29, 42),
        ("Mini Gear Organizer", 25, 35),
        ("Card Holder Slim", 32, 45),
    ],
}

CAT_TERMS = {
    "maintenance-kits": "knife care maintenance kit leather",
    "sharpening-tools": "sharpening stone whetstone angle guide",
    "storage-organization": "leather knife roll storage organizer",
    "display-collection": "wooden knife display stand shelf",
    "cleaning-tools": "cleaning brush microfiber cloth kit",
    "edc-lifestyle": "edc organizer pouch pocket carry",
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
    {"label": "Dimensions", "value": '8" x 4" x 2"'},
    {"label": "Dimensions", "value": '14" x 9" (open)'},
    {"label": "Dimensions", "value": '6" x 4" x 1.5"'},
    {"label": "Dimensions", "value": '12" x 8" x 3"'},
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

def search_bing(query, count=5):
    encoded = quote(query)
    url = f"https://www.bing.com/images/search?q={encoded}&qft=+filterui:photo-photo&form=IRFLTR"
    try:
        resp = SESSION.get(url, timeout=12)
        if resp.status_code != 200:
            return []
        soup = BeautifulSoup(resp.text, "html.parser")
        images = []
        for a in soup.find_all("a", class_="iusc"):
            m = a.get("m")
            if m:
                try:
                    data = json.loads(m)
                    img_url = data.get("murl", "")
                    if img_url and img_url.startswith("http") and "favicon" not in img_url and "icon" not in img_url:
                        images.append(img_url)
                except:
                    continue
            if len(images) >= count:
                break
        return images
    except:
        return []

def download_one(url, filepath):
    try:
        resp = SESSION.get(url, timeout=15, stream=True, allow_redirects=True)
        if resp.status_code != 200:
            return False
        ct = resp.headers.get("content-type", "")
        if "image" not in ct and "octet-stream" not in ct:
            return False
        content = b""
        for chunk in resp.iter_content(8192):
            content += chunk
            if len(content) > 8_000_000:
                break
        if len(content) < 3000:
            return False
        if not (content[:3] == b'\xff\xd8\xff' or
                content[:8] == b'\x89PNG\r\n\x1a\n' or
                (content[:4] == b'RIFF' and content[8:12] == b'WEBP')):
            return False
        with open(filepath, "wb") as f:
            f.write(content)
        return True
    except:
        return False

def make_product(pid, name, price, compare_at, category):
    import random
    random.seed(hash(pid + name) & 0xFFFFFFFF)
    slug = name.lower().replace(" ", "-")
    features = random.sample(FEATURES_POOL, 5)
    specs = random.sample(SPECS_POOL, min(5, len(SPECS_POOL)))
    specs.append({"label": "Category", "value": category.replace("-", " ").title()})

    variants = []
    if category in ["maintenance-kits", "storage-organization", "edc-lifestyle"]:
        variants.append({"name": "Color", "options": VARIANT_TEMPLATES["Color"]})
    if category in ["storage-organization", "display-collection"]:
        variants.append({"name": "Size", "options": VARIANT_TEMPLATES["Size"]})

    return {
        "id": pid,
        "slug": slug,
        "name": name,
        "category": category,
        "price": price,
        "compareAtPrice": compare_at,
        "description": f"The {name} is a premium maintenance and organization accessory designed for collectors and EDC enthusiasts. Crafted with attention to detail using quality materials, this product represents the EdgeCraft commitment to preserving what you carry.",
        "shortDescription": f"Premium {category.replace('-', ' ')} accessory for collectors",
        "features": features,
        "specifications": specs,
        "variants": variants if variants else None,
        "images": [],
        "rating": round(4.5 + (random.random() * 0.4), 1),
        "reviewCount": 50 + random.randint(0, 250),
        "inStock": True,
        "isBestSeller": False,
        "isNew": True,
        "tags": [category, "premium", "accessory"],
    }

def main():
    # Load existing products
    with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
        products = json.load(f)

    # Count per category
    cat_counts = {}
    for p in products:
        cat_counts[p["category"]] = cat_counts.get(p["category"], 0) + 1

    print("Current counts:")
    for cat, count in cat_counts.items():
        print(f"  {cat}: {count}")

    # Get max existing ID number
    max_num = 0
    for p in products:
        try:
            num = int(p["id"][1:])
            if num > max_num:
                max_num = num
        except:
            pass

    next_num = max_num + 1
    used_urls = set()

    # Also collect existing image URLs to avoid reuse
    for p in products:
        for img in p.get("images", []):
            if img.startswith("http"):
                used_urls.add(img)

    new_products_added = []

    for category, new_items in NEW_PRODUCTS.items():
        current = cat_counts.get(category, 0)
        needed = max(0, 20 - current)
        if needed == 0:
            print(f"\n{category}: already has {current}, skipping")
            continue

        to_add = new_items[:needed]
        print(f"\n{category}: has {current}, adding {len(to_add)} new products")

        for name, price, compare_at in to_add:
            pid = f"p{next_num:03d}"
            product = make_product(pid, name, price, compare_at, category)

            # Search for images
            context = CAT_TERMS.get(category, "")
            query = f"{name} {context}"
            img_urls = search_bing(query, count=5)

            # Filter unused
            available = [u for u in img_urls if u not in used_urls]

            local_images = []
            downloaded = 0

            for img_url in available[:4]:
                ext = ".jpg"
                local_fn = f"{pid}-{downloaded+1}{ext}"
                local_path = IMAGES_DIR / local_fn

                if download_one(img_url, str(local_path)):
                    local_images.append(f"/images/products/{local_fn}")
                    used_urls.add(img_url)
                    downloaded += 1
                    if downloaded >= 3:
                        break
                else:
                    if local_path.exists():
                        local_path.unlink()

            if downloaded == 0:
                print(f"  [{pid}] FAILED: {name}")
                # Clean up
                for f in IMAGES_DIR.glob(f"{pid}-*"):
                    f.unlink()
                continue

            product["images"] = local_images
            products.append(product)
            new_products_added.append(product)
            print(f"  [{pid}] OK ({downloaded} imgs): {name}")

            next_num += 1
            time.sleep(1.0)

    # Save updated products
    with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
        json.dump(products, f, indent=2, ensure_ascii=False)

    # Final count
    print(f"\n{'='*60}")
    print(f"Added {len(new_products_added)} new products with real images")
    print(f"Total products now: {len(products)}")

    # Recount
    cat_counts2 = {}
    for p in products:
        if p["images"] and "/images/products/" in p["images"][0]:
            cat_counts2[p["category"]] = cat_counts2.get(p["category"], 0) + 1

    print("\nFinal counts (with real images only):")
    for cat in ["maintenance-kits", "sharpening-tools", "storage-organization",
                "display-collection", "cleaning-tools", "edc-lifestyle"]:
        count = cat_counts2.get(cat, 0)
        status = "OK" if count >= 20 else "BELOW 20"
        print(f"  {cat}: {count} [{status}]")

    total_with_images = sum(cat_counts2.values())
    print(f"\nTotal with real images: {total_with_images}")

if __name__ == "__main__":
    main()
