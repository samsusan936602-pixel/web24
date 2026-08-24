"""
EdgeCraft Shopify Product Scraper v2
Fast: 1 image per product, 15 products per store, error-tolerant.
"""
import requests
import json
import re
import os
import time
from pathlib import Path
from html import unescape

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "public" / "images" / "products"
DATA_DIR = PROJECT_ROOT / "src" / "lib"
PRODUCTS_FILE = DATA_DIR / "scraped_products.json"

for f in IMAGES_DIR.glob("p*.jpg"):
    f.unlink()
IMAGES_DIR.mkdir(parents=True, exist_ok=True)

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
})

SHOPIFY_STORES = [
    {"url": "https://www.dangoproducts.com", "cats": ["edc-lifestyle"]},
    {"url": "https://www.quietcarry.com", "cats": ["edc-lifestyle"]},
    {"url": "https://www.bigidesign.com", "cats": ["edc-lifestyle"]},
    {"url": "https://www.tandyleather.com", "cats": ["maintenance-kits", "storage-organization"]},
    {"url": "https://www.sharpeningsupplies.com", "cats": ["sharpening-tools"]},
    {"url": "https://www.orbitgear.net", "cats": ["edc-lifestyle", "storage-organization"]},
    {"url": "https://www.knife-depot.com", "cats": ["sharpening-tools", "maintenance-kits", "storage-organization"]},
    {"url": "https://www.springfieldleather.com", "cats": ["maintenance-kits", "storage-organization"]},
    {"url": "https://www.knifepivotlube.com", "cats": ["maintenance-kits"]},
    {"url": "https://www.otterwax.com", "cats": ["maintenance-kits", "cleaning-tools"]},
]

CATEGORY_KEYWORDS = {
    "maintenance-kits": ["care kit", "maintenance", "oil", "conditioner", "leather care", "knife care", "lube", "protect", "treatment", "wax", "neatsfoot", "deglazer", "dye", "saddle soap", "cleaner"],
    "sharpening-tools": ["sharpen", "whetstone", "stone", "strop", "honing", "angle guide", "grit", "ceramic rod", "sharpener"],
    "storage-organization": ["roll", "organizer", "storage", "case", "pouch", "drawer", "insert", "tray", "holder", "wallet", "bifold"],
    "display-collection": ["display", "stand", "showcase", "shelf", "rack", "mount", "frame"],
    "cleaning-tools": ["clean", "microfiber", "cloth", "brush", "wipe", "polish", "detail"],
    "edc-lifestyle": ["edc", "pocket", "carry", "organizer", "pouch", "wallet", "key", "gear", "tray", "tool", "knife", "pen", "clip", "bundle"],
}

SKIP_WORDS = ["hoodie", "shirt", "sticker", "gift card", "ebook", "sock", "hat band", "hatband"]

def strip_html(text):
    if text is None:
        return ""
    text = str(text)
    text = re.sub(r'<[^>]+>', '', text)
    text = unescape(text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def download_image(url, filepath):
    try:
        r = session.get(url, timeout=15, stream=True)
        if r.status_code != 200:
            return False
        content = b""
        for chunk in r.iter_content(8192):
            content += chunk
            if len(content) > 5_000_000:
                break
        if len(content) < 2000:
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

def fetch_store_products(store_url):
    all_p = []
    for page in range(1, 4):
        url = f"{store_url}/products.json?limit=250&page={page}"
        try:
            r = session.get(url, timeout=15)
            if r.status_code != 200:
                break
            data = r.json()
            products = data.get("products", [])
            if not products:
                break
            all_p.extend(products)
            if len(products) < 250:
                break
            time.sleep(0.3)
        except:
            break
    return all_p

def get_tags(product):
    rt = product.get("tags", "")
    if isinstance(rt, list):
        return " ".join(str(t) for t in rt).lower()
    if isinstance(rt, str):
        return rt.lower()
    return ""

def categorize(product, store_cats):
    title = product.get("title", "").lower()
    ptype = product.get("product_type", "").lower()
    tags = get_tags(product)
    body = strip_html(product.get("body_html", ""))[:300].lower()
    combined = f"{title} {ptype} {tags} {body}"

    for skip in SKIP_WORDS:
        if skip in combined:
            return None

    best_cat = None
    best_score = 0
    for cat in store_cats:
        kws = CATEGORY_KEYWORDS.get(cat, [])
        score = sum(1 for kw in kws if kw in combined)
        if score > best_score:
            best_score = score
            best_cat = cat

    if best_score == 0:
        if len(store_cats) == 1:
            best_cat = store_cats[0]
        else:
            return None

    return best_cat

def build_product(product, category, idx, used_slugs):
    title = product.get("title", "").strip()
    if not title or len(title) < 3:
        return None

    handle = product.get("handle", "")
    body_html = product.get("body_html", "")
    desc = strip_html(body_html)
    if len(desc) > 500:
        desc = desc[:500]
    if not desc:
        desc = f"The {title} is a premium {category.replace('-', ' ')} accessory for collectors and EDC enthusiasts."

    # Get first image only (fast)
    raw_images = product.get("images", [])
    img_url = ""
    for img in raw_images:
        src = img.get("src", "") if isinstance(img, dict) else str(img)
        if src and src.startswith("http"):
            img_url = src
            break

    if not img_url:
        return None

    local_fn = f"p{idx:03d}-1.jpg"
    local_path = IMAGES_DIR / local_fn
    if not download_image(img_url, str(local_path)):
        if local_path.exists():
            local_path.unlink()
        return None
    local_images = [f"/images/products/{local_fn}"]

    # Variants
    raw_vars = product.get("variants", [])
    options = product.get("options", [])
    variants = []
    if options:
        for opt in options:
            opt_name = opt.get("name", "Option")
            opt_vals = opt.get("values", [])
            if opt_vals and len(opt_vals) > 1:
                opts = []
                for i, val in enumerate(opt_vals[:5]):
                    pm = 0
                    if i > 0:
                        pm = i * 5
                    opts.append({"label": val, "priceModifier": pm})
                variants.append({"name": opt_name, "options": opts})

    # Price
    price = 0
    if raw_vars:
        try:
            prices = [float(v.get("price", 0)) for v in raw_vars if v.get("price")]
            price = min(prices) if prices else 0
        except:
            price = 0
    if price < 5:
        cat_prices = {
            "maintenance-kits": [39, 49, 69, 89, 99, 129],
            "sharpening-tools": [25, 35, 45, 65, 85],
            "storage-organization": [45, 69, 99, 129, 159],
            "display-collection": [49, 79, 99, 129, 175],
            "cleaning-tools": [15, 22, 30, 42],
            "edc-lifestyle": [29, 39, 49, 65, 85],
        }
        pl = cat_prices.get(category, [49, 79, 99])
        price = pl[(idx - 1) % len(pl)]
    price = round(price)
    compare_price = round(price * 1.25) if price < 200 else round(price * 1.2)

    # SKU
    sku = ""
    if raw_vars:
        sku = raw_vars[0].get("sku", "") or ""

    # Tags as features
    _rt = product.get("tags", "")
    if isinstance(_rt, list):
        tags_list = [str(t).strip() for t in _rt if str(t).strip()][:5]
    elif isinstance(_rt, str):
        tags_list = [t.strip() for t in _rt.split(",") if t.strip()][:5]
    else:
        tags_list = []
    features = tags_list if tags_list else [
        "Premium materials and construction",
        "Designed for collectors and enthusiasts",
        "Built to last with quality hardware",
    ]

    vendor = product.get("vendor", "")
    ptype = product.get("product_type", "")
    specs = []
    if vendor:
        specs.append({"label": "Brand", "value": vendor})
    if ptype:
        specs.append({"label": "Type", "value": ptype})
    specs.append({"label": "Category", "value": category.replace("-", " ").title()})
    specs.append({"label": "Origin", "value": "Designed in Colorado, USA"})
    if sku:
        specs.append({"label": "SKU", "value": sku})

    # Slug
    slug = handle or re.sub(r'[^a-z0-9\s-]', '', title.lower()).strip().replace(" ", "-")
    if len(slug) > 60:
        slug = slug[:60].rsplit('-', 1)[0]
    base_slug = slug
    c = 2
    while slug in used_slugs:
        slug = f"{base_slug}-{c}"
        c += 1
    used_slugs.add(slug)

    short_desc = desc[:120] + "..." if len(desc) > 120 else desc

    return {
        "id": f"p{idx:03d}",
        "slug": slug,
        "name": title,
        "category": category,
        "price": price,
        "compareAtPrice": compare_price,
        "description": desc,
        "shortDescription": short_desc,
        "features": features,
        "specifications": specs,
        "variants": variants if variants else None,
        "images": local_images,
        "rating": round(4.3 + (idx % 7) * 0.08, 1),
        "reviewCount": 30 + (idx * 11) % 400,
        "inStock": True,
        "isBestSeller": idx <= 5,
        "isNew": idx > 100,
        "tags": [category, "premium", "accessory"],
    }

def main():
    all_products = []
    idx = 1
    used_slugs = set()

    for store in SHOPIFY_STORES:
        store_url = store["url"]
        store_cats = store["cats"]

        print(f"\n{'='*50}")
        print(f"Store: {store_url}")

        products = fetch_store_products(store_url)
        print(f"  Fetched: {len(products)} products")

        cat_count = {}
        for product in products:
            if sum(cat_count.values()) >= 15:
                break

            category = categorize(product, store_cats)
            if not category:
                continue
            if cat_count.get(category, 0) >= 15:
                continue

            try:
                result = build_product(product, category, idx, used_slugs)
                if result:
                    all_products.append(result)
                    idx += 1
                    cat_count[category] = cat_count.get(category, 0) + 1
                    safe_name = result["name"][:40].encode("ascii", "replace").decode("ascii")
                    print(f"  [{result['id']}] {safe_name} -> {category}")
            except Exception as e:
                print(f"  SKIP: {type(e).__name__}")

        print(f"  Done: {cat_count}")

        # Save after each store
        with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
            json.dump(all_products, f, indent=2, ensure_ascii=False)

        time.sleep(0.5)

    # Summary
    print(f"\n{'='*50}")
    print(f"Total: {len(all_products)} products")

    for cat in CATEGORY_KEYWORDS:
        count = len([p for p in all_products if p["category"] == cat])
        print(f"  {cat}: {count}")

    img_count = len(list(IMAGES_DIR.glob("*.jpg")))
    print(f"\nImages on disk: {img_count}")

if __name__ == "__main__":
    main()
