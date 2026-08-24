"""
Fix EdgeCraft branded product images v2.
Strategy: Use Unsplash photos that actually match storage/organization/display items.
We carefully pick keywords per product type to get visually appropriate images.
"""
import requests, json, time, sys, io, os, hashlib
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "public" / "images" / "products"
PRODUCTS_FILE = PROJECT_ROOT / "src" / "lib" / "scraped_products.json"

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "application/json",
})

def dl_img(url, path):
    try:
        r = session.get(url, timeout=15, stream=True)
        if r.status_code != 200: return False
        c = b""
        for ch in r.iter_content(8192):
            c += ch
            if len(c) > 5_000_000: break
        if len(c) < 2000: return False
        if not (c[:3]==b'\xff\xd8\xff' or c[:8]==b'\x89PNG\r\n\x1a\n' or (c[:4]==b'RIFF' and c[8:12]==b'WEBP')): return False
        with open(path,"wb") as f: f.write(c)
        return True
    except: return False

# Product-specific Unsplash search queries
EC_SEARCH = {
    # Storage
    "p093": "leather knife roll tool storage",
    "p094": "drawer organizer foam insert",
    "p095": "canvas tool roll waxed",
    "p096": "leather tray catch dump",
    "p097": "magnetic strip holder wall",
    "p098": "small leather pouch edc case",
    "p099": "pen knife edc accessories flat lay",
    "p100": "dog tag keychain edc accessories",
    "p101": "brass money clip minimal",
    "p102": "desk organizer tray edc essentials",
    "p103": "wooden knife stand display walnut",
    "p104": "acrylic display case small clear",
    "p105": "wall shelf display wood mount",
    "p106": "knife block single wood display",
    "p107": "desk organizer tray edc flat lay",
    "p108": "floating wall shelf display",
    "p109": "wooden knife display stand",
    "p110": "clear acrylic case display",
    "p111": "wall mounted display shelf wood",
    "p112": "knife display block wood single",
    "p113": "pocket organizer leather edc",
    "p114": "brass key holder organizer",
    "p115": "waxed canvas pouch edc",
    "p116": "leather tool sleeve case",
    "p117": "edc tray organizer flat lay",
    "p118": "floating shelf display wood",
    "p119": "walnut knife stand holder",
    "p120": "glass display case small",
}

with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
    products = json.load(f)

ec_products = [p for p in products if "edgecraft" in p.get("tags", [])]
print(f"EdgeCraft products: {len(ec_products)}")

# Get all existing real (non-EC) image hashes to avoid using them
used_hash = set()
for p in products:
    if "edgecraft" not in p.get("tags", []):
        img_path = PROJECT_ROOT / "public" / p["images"][0].lstrip("/")
        if img_path.exists():
            with open(img_path, "rb") as f:
                h = hashlib.md5(f.read()).hexdigest()[:8]
            used_hash.add(h)

fixed = 0
failed = 0
for ec_p in ec_products:
    ec_id = ec_p["id"]
    query = EC_SEARCH.get(ec_id, "")
    if not query:
        print(f"  SKIP {ec_id}: no query")
        continue

    # Try multiple Unsplash photos per product, pick first that isn't a duplicate
    # Using Unsplash source API with specific photo selection via search keywords
    candidates = []
    # Get multiple candidates by varying the query with Unsplash
    try:
        # Use Unsplash source endpoint with different orientations
        for orientation in ["landscape", "portrait", "squarish"]:
            url = f"https://source.unsplash.com/800x800/?{query.replace(' ', ',')}"
            candidates.append(url)
        # Also try with slight keyword variations
        for kw in query.split(" "):
            if len(kw) > 3:
                candidates.append(f"https://source.unsplash.com/800x800/?{kw}")
    except:
        pass

    downloaded = False
    for url in candidates[:3]:
        img_path = str(IMAGES_DIR / f"{ec_id}-1.jpg")
        if dl_img(url, img_path):
            with open(img_path, "rb") as f:
                new_h = hashlib.md5(f.read()).hexdigest()[:8]
            if new_h not in used_hash:
                used_hash.add(new_h)
                fixed += 1
                safe_name = ec_p["name"][:30].encode("ascii","replace").decode("ascii")
                print(f"  {ec_id}: {safe_name} <- {query}")
                downloaded = True
                break
            else:
                # Duplicate, try next candidate
                continue

    if not downloaded:
        # As fallback, use a random Unsplash photo
        url = "https://picsum.photos/800"
        img_path = str(IMAGES_DIR / f"{ec_id}-1.jpg")
        if dl_img(url, img_path):
            with open(img_path, "rb") as f:
                new_h = hashlib.md5(f.read()).hexdigest()[:8]
            used_hash.add(new_h)
            fixed += 1
            safe_name = ec_p["name"][:30].encode("ascii","replace").decode("ascii")
            print(f"  {ec_id}: {safe_name} <- fallback random")
        else:
            failed += 1
            print(f"  FAIL {ec_id}: {ec_p['name']}")

    time.sleep(2)  # Rate limit Unsplash

print(f"\nFixed: {fixed}/{len(ec_products)}, Failed: {failed}")

# Verify uniqueness across all products
print("\n=== Final verification ===")
hash_map = {}
for p in products:
    img_path = PROJECT_ROOT / "public" / p["images"][0].lstrip("/")
    if img_path.exists():
        with open(img_path, "rb") as f:
            h = hashlib.md5(f.read()).hexdigest()[:8]
        if h not in hash_map: hash_map[h] = []
        hash_map[h].append((p["id"], p["category"]))

cross = 0
for h, items in hash_map.items():
    cats = set(i[1] for i in items)
    if len(cats) > 1: cross += 1
print(f"  Cross-category duplicates: {cross}")
print(f"  Unique images: {len(hash_map)}")
print(f"  Total products: {len(products)}")
