"""Topup edc-lifestyle by 1 product to reach 20."""
import requests
from bs4 import BeautifulSoup
import json
import time
import hashlib
from pathlib import Path
from urllib.parse import quote

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "public" / "images" / "products"
PRODUCTS_FILE = PROJECT_ROOT / "src" / "lib" / "scraped_products.json"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
}
SESSION = requests.Session()
SESSION.headers.update(HEADERS)

def file_hash(filepath):
    return hashlib.md5(Path(filepath).read_bytes()).hexdigest()

def search_bing(query, count=10):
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
                    if img_url and img_url.startswith("http") and "favicon" not in img_url:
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
        if len(content) < 5000:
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

def main():
    with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
        products = json.load(f)

    # Count current
    edc_count = len([p for p in products if p["category"] == "edc-lifestyle"])
    print(f"Current edc-lifestyle: {edc_count}")
    if edc_count >= 20:
        print("Already at 20, nothing to do.")
        return

    # Get max ID
    max_num = max(int(p["id"][1:]) for p in products)
    new_id = f"p{max_num + 1:03d}"

    # Build existing hash set
    existing_hashes = set()
    for f in IMAGES_DIR.glob("*.jpg"):
        existing_hashes.add(file_hash(f))

    # New product
    name = "Leather Pocket Folio"
    price = 44
    compare_at = 59
    category = "edc-lifestyle"
    slug = "leather-pocket-folio"
    query = f"{name} edc organizer pouch pocket carry wallet product"

    print(f"Searching for: {query}")
    img_urls = search_bing(query, count=10)
    print(f"Found {len(img_urls)} candidate images")

    local_images = []
    downloaded = 0
    for img_url in img_urls:
        if downloaded >= 3:
            break
        local_fn = f"{new_id}-{downloaded+1}.jpg"
        local_path = IMAGES_DIR / local_fn
        tmp_path = IMAGES_DIR / f"{new_id}_tmp.jpg"

        if download_one(img_url, str(tmp_path)):
            h = file_hash(tmp_path)
            if h not in existing_hashes:
                tmp_path.rename(local_path)
                existing_hashes.add(h)
                local_images.append(f"/images/products/{local_fn}")
                downloaded += 1
                print(f"  OK: {local_fn} ({local_path.stat().st_size:,} bytes)")
            else:
                tmp_path.unlink()
                print(f"  SKIP (duplicate hash)")
        else:
            if tmp_path.exists():
                tmp_path.unlink()

    if downloaded == 0:
        print("FAILED: Could not download any unique images")
        return

    import random
    random.seed(hash(new_id + name) & 0xFFFFFFFF)
    features = random.sample([
        "Premium full-grain leather construction",
        "Handcrafted with attention to detail",
        "Brass hardware with antique finish",
        "Compact and travel-friendly design",
        "Designed for collectors and enthusiasts",
        "Ages beautifully with use",
        "Precision stitching for durability",
        "Quick-access design",
    ], 5)

    product = {
        "id": new_id,
        "slug": slug,
        "name": name,
        "category": category,
        "price": price,
        "compareAtPrice": compare_at,
        "description": f"The {name} is a premium maintenance and organization accessory designed for collectors and EDC enthusiasts. Crafted with attention to detail using quality materials.",
        "shortDescription": f"Premium {category.replace('-', ' ')} accessory for collectors",
        "features": features,
        "specifications": [
            {"label": "Material", "value": "Full-grain leather / Brass hardware"},
            {"label": "Dimensions", "value": '5" x 3" x 0.5"'},
            {"label": "Weight", "value": "6 oz"},
            {"label": "Origin", "value": "Designed in Colorado, USA"},
        ],
        "variants": [{"name": "Color", "options": [
            {"label": "Tan", "priceModifier": 0},
            {"label": "Brown", "priceModifier": 10},
            {"label": "Black", "priceModifier": 15},
        ]}],
        "images": local_images,
        "rating": round(4.5 + random.random() * 0.4, 1),
        "reviewCount": 50 + random.randint(0, 250),
        "inStock": True,
        "isBestSeller": False,
        "isNew": True,
        "tags": [category, "premium", "accessory"],
    }

    products.append(product)

    with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
        json.dump(products, f, indent=2, ensure_ascii=False)

    print(f"\nAdded: {new_id} {name} ({downloaded} images)")
    edc_count = len([p for p in products if p["category"] == "edc-lifestyle"])
    print(f"edc-lifestyle now: {edc_count}")
    print(f"Total products: {len(products)}")

if __name__ == "__main__":
    main()
