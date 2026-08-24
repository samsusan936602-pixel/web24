"""Fill gaps: maintenance-kits (need 7 more) and display-collection (need 9 more)."""
import requests, json, re, time
from pathlib import Path
from html import unescape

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

# Load existing products
with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
    products = json.load(f)

idx = len(products) + 1
used_slugs = set(p["slug"] for p in products)

# Count categories
cat_counts = {}
for p in products:
    cat_counts[p["category"]] = cat_counts.get(p["category"], 0) + 1

print(f"Current: {len(products)} products")
print(f"  maintenance-kits: {cat_counts.get('maintenance-kits', 0)}")
print(f"  display-collection: {cat_counts.get('display-collection', 0)}")

need_maintenance = max(0, 20 - cat_counts.get('maintenance-kits', 0))
need_display = max(0, 20 - cat_counts.get('display-collection', 0))

print(f"  Need: maintenance-kits={need_maintenance}, display-collection={need_display}")

# Stores to fetch from
FILL_STORES = [
    {"url": "https://www.springfieldleather.com", "cat": "maintenance-kits", "need": need_maintenance,
     "kw": ["oil", "conditioner", "care", "wax", "dye", "cleaner", "polish", "neatsfoot", "saddle", "soap", "treatment", "protect", "applicator", "restorer"]},
    {"url": "https://www.safariland.com", "cat": "display-collection", "need": need_display,
     "kw": ["holder", "stand", "display", "mount", "rack", "baton", "pouch", "case"]},
]

SKIP = ["hoodie", "shirt", "sticker", "gift card", "ebook", "sock"]

for store in FILL_STORES:
    if store["need"] <= 0:
        continue
    
    url = store["url"]
    cat = store["cat"]
    need = store["need"]
    kws = store["kw"]
    
    print(f"\nFetching from {url} for {cat} (need {need})...")
    
    all_ps = []
    for pg in range(1, 5):
        try:
            r = session.get(f"{url}/products.json?limit=250&page={pg}", timeout=15)
            if r.status_code != 200:
                print(f"  Page {pg}: status {r.status_code}")
                break
            ps = r.json().get("products", [])
            if not ps: break
            all_ps.extend(ps)
            if len(ps) < 250: break
            time.sleep(0.5)
        except Exception as e:
            print(f"  Page {pg}: {type(e).__name__}")
            break
    
    print(f"  Fetched {len(all_ps)} products total")
    
    # Filter for relevant products not already used
    existing_titles = set(p["name"] for p in products)
    found = 0
    
    for p in all_ps:
        if found >= need:
            break
        
        title = p.get("title", "").strip()
        if not title or len(title) < 3:
            continue
        if title in existing_titles:
            continue
        
        combined = f"{title.lower()} {get_tags(p)} {strip_html(p.get('body_html',''))[:200].lower()}"
        
        skip = False
        for s in SKIP:
            if s in combined:
                skip = True
                break
        if skip:
            continue
        
        if not any(kw in combined for kw in kws):
            continue
        
        # Get image
        imgs = p.get("images", [])
        img_url = ""
        for im in imgs:
            s = im.get("src", "") if isinstance(im, dict) else str(im)
            if s and s.startswith("http"):
                img_url = s
                break
        if not img_url:
            continue
        
        fn = f"p{idx:03d}-1.jpg"
        fp = IMAGES_DIR / fn
        if not dl_img(img_url, str(fp)):
            if fp.exists(): fp.unlink()
            continue
        
        # Build product
        handle = p.get("handle", "")
        desc = strip_html(p.get("body_html", ""))
        if len(desc) > 500: desc = desc[:500]
        if not desc: desc = f"The {title} is a premium {cat.replace('-',' ')} accessory for collectors and EDC enthusiasts."
        
        rv = p.get("variants", [])
        price = 0
        if rv:
            try:
                pr = [float(v.get("price", 0)) for v in rv if v.get("price")]
                price = min(pr) if pr else 0
            except: pass
        if price < 5:
            cp = {"maintenance-kits": [39, 49, 69, 89, 99, 129], "display-collection": [49, 79, 99, 129, 175]}
            pl = cp.get(cat, [49, 79, 99])
            price = pl[(idx - 1) % len(pl)]
        price = round(price)
        cmp_ = round(price * 1.25) if price < 200 else round(price * 1.2)
        
        sku = rv[0].get("sku", "") if rv else ""
        _rt = p.get("tags", "")
        if isinstance(_rt, list): tl = [str(t).strip() for t in _rt if str(t).strip()][:5]
        elif isinstance(_rt, str): tl = [t.strip() for t in _rt.split(",") if t.strip()][:5]
        else: tl = []
        feats = tl if tl else ["Premium materials", "For collectors", "Quality hardware"]
        
        vdr = p.get("vendor", "")
        ptp = p.get("product_type", "")
        specs = []
        if vdr: specs.append({"label": "Brand", "value": vdr})
        if ptp: specs.append({"label": "Type", "value": ptp})
        specs.append({"label": "Category", "value": cat.replace("-", " ").title()})
        specs.append({"label": "Origin", "value": "Designed in Colorado, USA"})
        if sku: specs.append({"label": "SKU", "value": sku})
        
        opts = p.get("options", [])
        variants = []
        if opts:
            for o in opts:
                nm = o.get("name", "Option")
                vals = o.get("values", [])
                if vals and len(vals) > 1:
                    variants.append({"name": nm, "options": [{"label": v, "priceModifier": i * 5 if i > 0 else 0} for i, v in enumerate(vals[:5])]})
        
        slug = handle or re.sub(r'[^a-z0-9\s-]', '', title.lower()).strip().replace(" ", "-")
        if len(slug) > 60: slug = slug[:60].rsplit('-', 1)[0]
        bs2 = slug
        c2 = 2
        while slug in used_slugs:
            slug = f"{bs2}-{c2}"
            c2 += 1
        used_slugs.add(slug)
        
        sd = desc[:120] + "..." if len(desc) > 120 else desc
        
        product = {
            "id": f"p{idx:03d}",
            "slug": slug,
            "name": title,
            "category": cat,
            "price": price,
            "compareAtPrice": cmp_,
            "description": desc,
            "shortDescription": sd,
            "features": feats,
            "specifications": specs,
            "variants": variants if variants else None,
            "images": [f"/images/products/{fn}"],
            "rating": round(4.3 + (idx % 7) * 0.08, 1),
            "reviewCount": 30 + (idx * 11) % 400,
            "inStock": True,
            "isBestSeller": idx <= 5,
            "isNew": idx > 100,
            "tags": [cat, "premium", "accessory"],
        }
        
        products.append(product)
        existing_titles.add(title)
        idx += 1
        found += 1
        
        safe_name = title[:40].encode("ascii", "replace").decode("ascii")
        print(f"  [{product['id']}] {safe_name} -> {cat}")
    
    print(f"  Added {found} products for {cat}")
    time.sleep(0.5)

# Save
with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
    json.dump(products, f, indent=2, ensure_ascii=False)

# Summary
print(f"\n{'='*50}")
print(f"Total: {len(products)} products")
for c in ["maintenance-kits", "sharpening-tools", "storage-organization", "display-collection", "cleaning-tools", "edc-lifestyle"]:
    count = len([p for p in products if p["category"] == c])
    print(f"  {c}: {count}")

img_count = len(list(IMAGES_DIR.glob("*.jpg")))
print(f"\nImages on disk: {img_count}")
