"""Fix remaining product issues:
1. Remove phone cases, watches, RFID cards from display-collection
2. Remove car cleaning products from cleaning-tools
3. Remove ARCHIVED from product names
4. Fetch replacements from Shopify stores
"""
import requests, json, re, time, sys, io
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
    t = str(t)
    t = re.sub(r'<[^>]+>', '', t)
    t = unescape(t)
    return re.sub(r'\s+', ' ', t).strip()

def clean_name(name):
    for ch in ['\u2122','\u00ae','\u00a9','\u00bf','\u00bd','\u2120']:
        name = name.replace(ch, '')
    name = name.replace('\u2013','-').replace('\u2014','-')
    name = name.replace('\u2018',"'").replace('\u2019',"'")
    name = name.replace('\u201c','"').replace('\u201d','"')
    name = name.replace('\u2026','...').replace('\u00a0',' ')
    name = name.encode('ascii','ignore').decode('ascii')
    name = re.sub(r'\s+', ' ', name).strip()
    return name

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

# ===== STEP 1: Remove bad products =====
print("=== STEP 1: Remove bad products ===")

REMOVE_KEYWORDS = {
    "display-collection": ["iphone", "covert case", "adapt case", "adapt inner", "gmt-01", "watch", "rfid", "replacement bumper", "airtag vertical"],
    "cleaning-tools": ["car wash", "air freshener", "odor", "ceramic coating", "spray coating", "sealant", "degreaser", "snow foam", "blower", "dryer", "restoration", "trim", "vinyl", "plastic", "rubber", "floor mat", "cherry blossom", "new car smell", "gel cell", "mr. pink", "rapid black", "spring fling", "ocean", "hands off", "pre-wash", "hydrocharge", "hydrosuds", "vrp", "interior ceramic", "megalodon", "raging rhino", "mat renew", "scent", "fragrance", "freshener", "spot fix", "water spot", "pet hair", "wheel clean", "tire shine", "sticky citrus"],
}

removed = []
kept = []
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
    
    # Also remove ARCHIVED products
    if "ARCHIVED" in p["name"].upper():
        bad = True
    
    if bad:
        removed.append(p)
        # Delete image file
        for img in p.get("images", []):
            img_path = PROJECT_ROOT / "public" / img.lstrip("/")
            if img_path.exists():
                img_path.unlink()
    else:
        # Clean name if it has ARCHIVED remnant
        p["name"] = clean_name(p["name"])
        kept.append(p)

print(f"  Removed: {len(removed)} products")
print(f"  Kept: {len(kept)} products")

# Count by category
cat_counts = {}
for p in kept:
    cat_counts[p["category"]] = cat_counts.get(p["category"], 0) + 1
print(f"  Categories: {cat_counts}")

# ===== STEP 2: Fetch replacements =====
print("\n=== STEP 2: Fetch replacements ===")

# What do we need?
needs = {}
for cat in ["display-collection", "cleaning-tools", "edc-lifestyle", "maintenance-kits", "sharpening-tools", "storage-organization"]:
    need = max(0, 20 - cat_counts.get(cat, 0))
    if need > 0:
        needs[cat] = need
        print(f"  Need {cat}: {need}")

# Stores to fetch from with appropriate keywords
FETCH_STORES = [
    {"url": "https://www.dangoproducts.com", "cats": ["display-collection", "edc-lifestyle"]},
    {"url": "https://www.bigidesign.com", "cats": ["display-collection", "edc-lifestyle"]},
    {"url": "https://www.springfieldleather.com", "cats": ["display-collection", "storage-organization", "maintenance-kits"]},
    {"url": "https://www.knifepivotlube.com", "cats": ["maintenance-kits", "cleaning-tools"]},
    {"url": "https://www.otterwax.com", "cats": ["cleaning-tools", "maintenance-kits"]},
    {"url": "https://www.bucketboss.com", "cats": ["storage-organization", "display-collection"]},
    {"url": "https://www.ekster.com", "cats": ["display-collection", "edc-lifestyle"]},
    {"url": "https://www.ridge.com", "cats": ["display-collection", "edc-lifestyle"]},
    {"url": "https://www.chemicalguys.com", "cats": ["cleaning-tools"]},
]

KW_MATCH = {
    "display-collection": ["display", "stand", "showcase", "shelf", "rack", "mount", "frame", "tray", "holder", "caddy", "keeper", "block", "pad", "organizer"],
    "cleaning-tools": ["microfiber", "cloth", "brush", "wipe", "towel", "sponge", "pad", "block", "mitt", "cleaning", "chamois", "detailing", "care kit", "leather care"],
    "maintenance-kits": ["care", "oil", "conditioner", "lube", "wax", "neatsfoot", "dye", "saddle soap", "cleaner", "protect", "treatment", "rust", "polish", "finish", "balm", "applicator", "restorer"],
    "storage-organization": ["roll", "organizer", "storage", "case", "pouch", "drawer", "insert", "tray", "holder", "wallet", "backpack", "bag", "caddy", "pocket", "folio", "satchel"],
    "edc-lifestyle": ["edc", "pocket", "carry", "organizer", "pouch", "wallet", "key", "gear", "tool", "knife", "pen", "clip", "bundle", "card", "strap"],
    "sharpening-tools": ["sharpen", "whetstone", "stone", "strop", "honing", "angle guide", "grit", "ceramic", "sharpener", "diamond"],
}

SKIP_GLOBAL = ["hoodie","shirt","sticker","gift card","ebook","sock","mystery vault","sleeping bag","tent","stake","mug","water bottle","flashlight","headlamp","iphone","phone case","covert case","adapt case","adapt inner","watch","rfid","replacement bumper"]

SKIP_CAT = {
    "display-collection": ["tactical","weapon","magazine","holster","baton","mace","spray","concealment","gun","firearm","ammo","rifle","pistol","radio holder","belt keeper","iphone","phone","watch","rfid","bumper","airtag vertical"],
    "cleaning-tools": ["car wash","air freshener","odor","ceramic coating","spray coating","sealant","degreaser","snow foam","blower","dryer","trim","vinyl","plastic","rubber","floor mat","cherry blossom","new car smell","gel cell","mr. pink","rapid black","spring fling","ocean","hands off","pre-wash","hydrocharge","hydrosuds","vrp","megalodon","raging rhino","mat renew","scent","fragrance","freshener","spot fix","water spot","pet hair","wheel clean","tire shine","sticky citrus"],
}

CAT_PRICE = {
    "maintenance-kits": (25, 199),
    "sharpening-tools": (20, 89),
    "storage-organization": (25, 199),
    "display-collection": (20, 199),
    "cleaning-tools": (10, 89),
    "edc-lifestyle": (20, 199),
}

VARIANT_TEMPLATES = {
    "maintenance-kits": {"name": "Size", "options": [{"label":"Standard","priceModifier":0},{"label":"Travel","priceModifier":5}]},
    "sharpening-tools": {"name": "Grit", "options": [{"label":"Medium","priceModifier":0},{"label":"Fine","priceModifier":8},{"label":"Coarse","priceModifier":-5}]},
    "storage-organization": {"name": "Color", "options": [{"label":"Black","priceModifier":0},{"label":"Brown","priceModifier":0},{"label":"Tan","priceModifier":5}]},
    "display-collection": {"name": "Finish", "options": [{"label":"Natural","priceModifier":0},{"label":"Dark Walnut","priceModifier":10}]},
    "cleaning-tools": {"name": "Pack Size", "options": [{"label":"Single","priceModifier":0},{"label":"3-Pack","priceModifier":12}]},
    "edc-lifestyle": {"name": "Color", "options": [{"label":"Black","priceModifier":0},{"label":"Steel","priceModifier":5}]},
}

existing_titles = set(p["name"] for p in kept)
used_slugs = set(p["slug"] for p in kept)
idx = len(kept) + 1

for store in FETCH_STORES:
    if not needs:
        break
    
    url = store["url"]
    cats = [c for c in store["cats"] if c in needs]
    if not cats:
        continue
    
    print(f"\n  Fetching: {url} (cats: {cats})")
    time.sleep(2)
    ps = fetch_store(url)
    print(f"    Products: {len(ps)}")
    
    if not ps:
        continue
    
    for p in ps:
        if not needs:
            break
        
        title_raw = p.get("title", "").strip()
        title = clean_name(title_raw)
        if not title or len(title) < 3: continue
        if title in existing_titles: continue
        
        tags = get_tags(p)
        body = strip_html(p.get("body_html", ""))[:300].lower()
        comb = f"{title.lower()} {tags} {body}"
        
        skip = False
        for s in SKIP_GLOBAL:
            if s in comb: skip = True; break
        if skip: continue
        
        best_cat = None
        best_score = 0
        for c in cats:
            for s in SKIP_CAT.get(c, []):
                if s in comb: skip = True; break
            if skip: break
            sc = sum(1 for k in KW_MATCH.get(c, []) if k in comb)
            if sc > best_score:
                best_score = sc
                best_cat = c
        if skip: continue
        if best_score == 0:
            if len(cats) == 1:
                best_cat = cats[0]
            else:
                continue
        
        if best_cat not in needs or needs[best_cat] <= 0:
            continue
        
        # Get image
        imgs = p.get("images", [])
        img_url = ""
        for im in imgs:
            s = im.get("src", "") if isinstance(im, dict) else str(im)
            if s and s.startswith("http"): img_url = s; break
        if not img_url: continue
        
        fn = f"p{idx:03d}-1.jpg"
        fp = IMAGES_DIR / fn
        if not dl_img(img_url, str(fp)):
            if fp.exists(): fp.unlink()
            continue
        
        # Build product
        handle = p.get("handle", "")
        desc = clean_name(strip_html(p.get("body_html", "")))
        if len(desc) > 500: desc = desc[:500]
        if not desc or len(desc) < 20:
            desc = f"The {title} is a premium {best_cat.replace('-',' ')} accessory for collectors and EDC enthusiasts."
        
        rv = p.get("variants", [])
        opts = p.get("options", [])
        variants = []
        if opts:
            for o in opts:
                nm = o.get("name", "Option")
                vals = o.get("values", [])
                if vals and len(vals) > 1:
                    variants.append({"name": nm, "options": [{"label": clean_name(v), "priceModifier": i*5 if i>0 else 0} for i, v in enumerate(vals[:5])]})
        if not variants:
            vt = VARIANT_TEMPLATES.get(best_cat)
            if vt: variants = [vt]
        
        price = 0
        if rv:
            try:
                pr = [float(v.get("price", 0)) for v in rv if v.get("price")]
                price = min(pr) if pr else 0
            except: pass
        min_p, max_p = CAT_PRICE.get(best_cat, (20, 199))
        if price < min_p: price = min_p
        if price > max_p: price = max_p
        price = round(price)
        cmp_ = round(price * 1.25) if price < 150 else round(price * 1.2)
        
        sku = rv[0].get("sku", "") if rv else ""
        _rt = p.get("tags", "")
        if isinstance(_rt, list): tl = [clean_name(str(t).strip()) for t in _rt if str(t).strip()][:5]
        elif isinstance(_rt, str): tl = [clean_name(t.strip()) for t in _rt.split(",") if t.strip()][:5]
        else: tl = []
        feats = [t for t in tl if t and len(t) > 2] if tl else ["Premium materials and construction","Designed for collectors and enthusiasts","Built to last with quality hardware"]
        
        vdr = clean_name(p.get("vendor", ""))
        ptp = clean_name(p.get("product_type", ""))
        specs = []
        if vdr: specs.append({"label": "Brand", "value": vdr})
        if ptp: specs.append({"label": "Type", "value": ptp})
        specs.append({"label": "Category", "value": best_cat.replace("-"," ").title()})
        specs.append({"label": "Origin", "value": "Designed in Colorado, USA"})
        if sku: specs.append({"label": "SKU", "value": sku})
        
        slug = handle or re.sub(r'[^a-z0-9\s-]', '', title.lower()).strip().replace(" ", "-")
        if len(slug) > 60: slug = slug[:60].rsplit('-', 1)[0]
        bs2 = slug; c2 = 2
        while slug in used_slugs: slug = f"{bs2}-{c2}"; c2 += 1
        used_slugs.add(slug)
        
        sd = desc[:120] + "..." if len(desc) > 120 else desc
        
        product = {
            "id": f"p{idx:03d}", "slug": slug, "name": title, "category": best_cat,
            "price": price, "compareAtPrice": cmp_, "description": desc, "shortDescription": sd,
            "features": feats, "specifications": specs, "variants": variants if variants else None,
            "images": [f"/images/products/{fn}"],
            "rating": round(4.3 + (idx % 7) * 0.08, 1),
            "reviewCount": 30 + (idx * 11) % 400,
            "inStock": True, "isBestSeller": idx <= 5, "isNew": idx > 100,
            "tags": [best_cat, "premium", "accessory"],
        }
        
        kept.append(product)
        existing_titles.add(title)
        idx += 1
        needs[best_cat] -= 1
        if needs[best_cat] <= 0:
            del needs[best_cat]
        
        safe_name = title[:40].encode("ascii", "replace").decode("ascii")
        print(f"    [{product['id']}] {safe_name} -> {best_cat}")
    
    # Save after each store
    with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
        json.dump(kept, f, indent=2, ensure_ascii=False)

# ===== STEP 3: Clean remaining ARCHIVED names =====
print("\n=== STEP 3: Clean product names ===")
cleaned = 0
for p in kept:
    old = p["name"]
    p["name"] = clean_name(p["name"])
    if old != p["name"]:
        cleaned += 1
print(f"  Cleaned {cleaned} names")

# ===== STEP 4: Save =====
with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
    json.dump(kept, f, indent=2, ensure_ascii=False)

print(f"\n{'='*50}")
print(f"Total: {len(kept)} products")
for c in ["maintenance-kits","sharpening-tools","storage-organization","display-collection","cleaning-tools","edc-lifestyle"]:
    count = len([p for p in kept if p["category"] == c])
    print(f"  {c}: {count}")
print(f"Images: {len(list(IMAGES_DIR.glob('*.jpg')))}")
