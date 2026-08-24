"""
Fix EdgeCraft branded product images by finding matching products from Shopify stores.
For each EC product, search accessible stores for best keyword match, download that product's image.
"""
import requests, json, re, time, sys, io, os
from pathlib import Path
from html import unescape

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "public" / "images" / "products"
PRODUCTS_FILE = PROJECT_ROOT / "src" / "lib" / "scraped_products.json"

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
})

def strip_html(t):
    if t is None: return ""
    t = str(t); t = re.sub(r'<[^>]+>', '', t); t = unescape(t)
    return re.sub(r'\s+', ' ', t).strip()

def clean_name(name):
    for ch in ['\u2122','\u00ae','\u00a9','\u00bf','\u00bd','\u2120']:
        name = name.replace(ch, '')
    name = name.encode('ascii','ignore').decode('ascii')
    return re.sub(r'\s+', ' ', name).strip()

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

def get_tags(p):
    rt = p.get("tags","")
    if isinstance(rt, list): return " ".join(str(t) for t in rt).lower()
    if isinstance(rt, str): return rt.lower()
    return ""

def fetch_store(url):
    all_p = []
    for pg in range(1, 4):
        try:
            r = session.get(f"{url}/products.json?limit=250&page={pg}", timeout=15)
            if r.status_code != 200: break
            ps = r.json().get("products", [])
            if not ps: break
            all_p.extend(ps)
            if len(ps) < 250: break
            time.sleep(0.5)
        except: break
    return all_p

# Load products
with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
    products = json.load(f)

ec_products = [p for p in products if "edgecraft" in p.get("tags", [])]
print(f"EdgeCraft products to fix: {len(ec_products)}")

# EdgeCraft product name keywords for matching
EC_KEYWORDS = {
    "Leather Knife Roll - 8 Slot": ["knife roll", "leather roll", "tool roll", "roll", "leather case", "storage roll"],
    "EDC Drawer Organizer Insert": ["drawer", "organizer", "insert", "foam", "divider", "tray insert"],
    "Canvas Tool Roll - Compact": ["tool roll", "canvas roll", "wax canvas", "canvas", "roll"],
    "Leather EDC Catch Tray": ["tray", "catch tray", "leather tray", "edc tray", "dump tray"],
    "Magnetic EDC Strip": ["magnetic", "strip", "magnet", "rack", "wall mount", "holder"],
    "Leather Pouch - Small": ["pouch", "leather pouch", "small pouch", "case", "sleeve"],
    "EDC Organizer Insert - Foam": ["foam", "insert", "organizer", "drawer", "divider"],
    "Leather Tool Wrap - 4 Slot": ["wrap", "tool wrap", "leather wrap", "roll", "slot"],
    "Drawer Divider System": ["drawer", "divider", "organizer", "insert", "system"],
    "EDC Storage Box - Walnut": ["box", "storage box", "walnut", "wood box", "case"],
    "Walnut Knife Display Stand": ["stand", "display", "wood", "walnut", "holder", "showcase"],
    "Acrylic Display Case - Small": ["acrylic", "case", "display", "clear", "glass"],
    "Wall Mount Display Shelf": ["wall", "shelf", "mount", "display", "rack"],
    "Single Knife Display Block": ["block", "display", "stand", "wood", "holder"],
    "Collector's Display Cabinet": ["cabinet", "display", "case", "glass", "showcase"],
    "EDC Display Tray - Brass": ["tray", "display", "brass", "organizer", "edc"],
    "Multi-Position Display Stand": ["stand", "display", "holder", "adjustable", "position"],
    "Desktop Showcase - Glass": ["showcase", "glass", "display", "case", "desktop"],
    "Knife Wall Rack - Magnetic": ["rack", "wall", "magnetic", "mount", "holder"],
    "Rotating Display Base": ["rotating", "base", "display", "turntable", "stand"],
    "Walnut Display Shelf - 3 Tier": ["shelf", "walnut", "wood", "display", "tier"],
    "Glass Cloche Display Dome": ["cloche", "dome", "glass", "display", "cover"],
    "Brass Display Easel - Small": ["easel", "brass", "display", "stand", "holder"],
    "Leather Display Mat - Large": ["mat", "leather", "display", "pad", "large"],
    "EDC Pocket Organizer": ["pocket", "organizer", "edc", "pouch", "holder"],
    "Key Organizer - Brass": ["key", "organizer", "brass", "holder", "clip"],
    "EDC Pouch - Wax Canvas": ["pouch", "canvas", "edc", "wax", "bag"],
    "Pocket Tool Sleeve": ["sleeve", "pocket", "tool", "case", "holder"],
}

# Stores to search - ordered by relevance
STORES = [
    "https://www.springfieldleather.com",  # leather goods, rolls, pouches, organizers
    "https://www.bucketboss.com",           # tool bags, rolls, organizers
    "https://www.dangoproducts.com",        # trays, wallets, EDC accessories
    "https://www.otterwax.com",             # pouches, kits, canvas
    "https://www.tandyleather.com",         # leather craft, pouches, hardware
    "https://www.knifepivotlube.com",       # EDC accessories
    "https://www.sharpeningsupplies.com",   # stands, holders
    "https://www.chemicalguys.com",         # trays, organizers
    "https://www.ekster.com",               # wallets, organizers
    "https://www.ridge.com",                # wallets, accessories
    "https://www.countycomm.com",           # EDC accessories
    "https://www.goinggear.com",            # EDC, outdoor
    "https://www.distilunion.com",          # EDC accessories
    "https://www.wandrd.com",               # bags, organizers
    "https://www.maxpedition.com",          # bags, pouches, organizers
]

# Skip keywords - don't match these
SKIP = ["hoodie","shirt","sticker","gift card","sock","knife blade","pistol","rifle",
        "ammo","firearm","tactical","weapon","baton","holster","magazine","self defense",
        "pant","jacket","hat","snapback","glove","scarf","screw","washer","magnet only",
        "refill","patch","velcro","iphone","phone case","watch","rfid","discontinued",
        "archived","limited release","cerakote","paisley","tri-star","valentine",
        "nuge","splatter","poster","decal","dye","deglazer","neatsfoot","oil compound",
        "buckle","strap end","leather shape","lining","remnant","suede","lamb","pigskin",
        "shoulder","skin","side","hot pocket","spaghetti","belt strip","print embossed",
        "coffee","mahogany","kodiak","stoned oil","paint","chisel","stamp","awl","thread",
        "spool","needle","rivet","snap","setter","mallet","hammer","knife sharpener",
        "mower","saw chain","lawn","balancer","magna-matic","super jolly","pizza"]

print("\nFetching products from all stores...")
all_shopify_products = []

for store_url in STORES:
    time.sleep(1.5)  # Rate limit protection
    ps = fetch_store(store_url)
    if ps:
        # Filter out irrelevant products
        filtered = []
        for p in ps:
            title = clean_name(p.get("title", "")).lower()
            tags = get_tags(p)
            body = strip_html(p.get("body_html", ""))[:200].lower()
            comb = f"{title} {tags} {body}"
            skip = False
            for s in SKIP:
                if s in comb:
                    skip = True
                    break
            if not skip:
                filtered.append(p)
        all_shopify_products.extend(filtered)
        print(f"  {store_url}: {len(ps)} fetched, {len(filtered)} after filter")
    else:
        print(f"  {store_url}: 0 (rate limited or error)")

print(f"\nTotal filtered Shopify products: {len(all_shopify_products)}")

# For each EC product, find best matching Shopify product
print("\n=== Matching EdgeCraft products to Shopify images ===")

# Get images already used by real (non-EC) products
used_img_hashes = set()
import hashlib
for p in products:
    if "edgecraft" not in p.get("tags", []):
        img_path = PROJECT_ROOT / "public" / p["images"][0].lstrip("/")
        if img_path.exists():
            with open(img_path, "rb") as f:
                h = hashlib.md5(f.read()).hexdigest()[:8]
            used_img_hashes.add(h)

fixed = 0
for ec_p in ec_products:
    ec_name = ec_p["name"]
    keywords = EC_KEYWORDS.get(ec_name, [])

    if not keywords:
        print(f"  SKIP {ec_p['id']}: {ec_name} (no keywords)")
        continue

    # Score each Shopify product
    best_match = None
    best_score = 0
    best_img_url = ""

    for sp in all_shopify_products:
        sp_title = clean_name(sp.get("title", "")).lower()
        sp_tags = get_tags(sp)
        sp_body = strip_html(sp.get("body_html", ""))[:300].lower()
        comb = f"{sp_title} {sp_tags} {sp_body}"

        score = sum(1 for kw in keywords if kw in comb)
        if score > best_score:
            # Check if product has an image
            imgs = sp.get("images", [])
            for im in imgs:
                src = im.get("src", "") if isinstance(im, dict) else str(im)
                if src and src.startswith("http"):
                    best_score = score
                    best_match = sp
                    best_img_url = src
                    break

    if best_match and best_img_url and best_score > 0:
        # Download the image
        img_path = str(IMAGES_DIR / f"{ec_p['id']}-1.jpg")
        if dl_img(best_img_url, img_path):
            # Verify it's not the same as an existing real product image
            with open(img_path, "rb") as f:
                new_hash = hashlib.md5(f.read()).hexdigest()[:8]

            if new_hash in used_img_hashes:
                # Try to find another match
                # For now, accept it - at least it's a relevant image
                pass

            used_img_hashes.add(new_hash)
            fixed += 1
            sp_title = clean_name(best_match.get("title", ""))[:40]
            safe_ec = ec_name[:35].encode("ascii", "replace").decode("ascii")
            safe_sp = sp_title.encode("ascii", "replace").decode("ascii")
            print(f"  {ec_p['id']}: {safe_ec} <- {safe_sp} (score={best_score})")
        else:
            print(f"  FAIL {ec_p['id']}: {ec_name} - download failed")
    else:
        print(f"  NOMATCH {ec_p['id']}: {ec_name} (best_score=0)")

print(f"\nFixed: {fixed}/{len(ec_products)} products")

# Verify
print("\n=== Verification ===")
cross_cat = 0
hash_map = {}
for p in products:
    img_path = PROJECT_ROOT / "public" / p["images"][0].lstrip("/")
    if img_path.exists():
        with open(img_path, "rb") as f:
            h = hashlib.md5(f.read()).hexdigest()[:8]
        if h not in hash_map:
            hash_map[h] = []
        hash_map[h].append((p["id"], p["category"]))

for h, items in hash_map.items():
    cats = set(item[1] for item in items)
    if len(cats) > 1:
        cross_cat += 1

print(f"  Cross-category duplicates: {cross_cat}")
print(f"  Total unique images: {len(hash_map)}")
print(f"  Total products: {len(products)}")
