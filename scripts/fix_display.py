"""Fix display-collection: reclassify trays from edc, remove missing-img products, fetch replacements."""
import requests, json, re, time, sys, io, os
from pathlib import Path
from html import unescape

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "public" / "images" / "products"
PRODUCTS_FILE = PROJECT_ROOT / "src" / "lib" / "scraped_products.json"

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Accept": "application/json, text/plain, */*",
})

def strip_html(t):
    if t is None: return ""
    t = str(t); t = re.sub(r'<[^>]+>', '', t); t = unescape(t)
    return re.sub(r'\s+', ' ', t).strip()

def clean_name(name):
    for ch in ['\u2122','\u00ae','\u00a9','\u00bf','\u00bd','\u2120']:
        name = name.replace(ch, '')
    name = name.replace('\u2013','-').replace('\u2014','-')
    name = name.replace('\u2018',"'").replace('\u2019',"'")
    name = name.replace('\u201c','"').replace('\u201d','"')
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

with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
    products = json.load(f)

# Step 1: Remove products with missing images
print("=== STEP 1: Remove products with missing images ===")
missing_ids = set()
for p in products:
    for img in p.get("images", []):
        path = PROJECT_ROOT / "public" / img.lstrip("/")
        if not path.exists():
            missing_ids.add(p["id"])
if missing_ids:
    products = [p for p in products if p["id"] not in missing_ids]
    print(f"  Removed {len(missing_ids)} products with missing images")

# Step 2: Reclassify tray/caddy/holder products from edc-lifestyle to display-collection
print("\n=== STEP 2: Reclassify trays to display-collection ===")
DISPLAY_KW = ["tray", "caddy", "stand", "display"]
for p in products:
    if p["category"] == "edc-lifestyle":
        name_lower = p["name"].lower()
        if any(kw in name_lower for kw in DISPLAY_KW):
            dc_count = len([x for x in products if x["category"] == "display-collection"])
            if dc_count < 20:
                p["category"] = "display-collection"
                print(f"  Moved: {p['name'][:40]} -> display-collection")

# Count categories
cat_counts = {}
for p in products:
    cat_counts[p["category"]] = cat_counts.get(p["category"], 0) + 1
print(f"\n  Categories: {cat_counts}")

needs = {}
for cat in ["edc-lifestyle","storage-organization","display-collection"]:
    n = max(0, 20 - cat_counts.get(cat, 0))
    if n > 0:
        needs[cat] = n

print(f"  Needs: {needs}")

# Step 3: Fetch replacements
print("\n=== STEP 3: Fetch replacements ===")

KW_MATCH = {
    "display-collection": ["tray","stand","holder","caddy","display","rack","mount","block","pad","keeper","capsule","case","organizer"],
    "edc-lifestyle": ["wallet","money clip","bundle","pouch","key","gear","strap","capsule","tag","pocket","carry","edc","lanyard","carabiner","shackle","bead","wrench","tether"],
    "storage-organization": ["wallet","organizer","storage","case","pouch","tray","holder","caddy","pocket","folio","bag","roll","insert","set","kit"],
}

SKIP = ["hoodie","shirt","sticker","gift card","sock","knife","blade","pistol","rifle","ammo","firearm","tactical","weapon","baton","holster","magazine","self defense","pant","jacket","hat","snapback","glove","scarf","screw","magnet","washer","refill","patch","velcro","iphone","phone case","watch","rfid","discontinued","archived","limited release","cerakote","paisley","tri-star","valentine","nuge","splatter","poster","decal"]

CAT_PRICE = {"display-collection": (20,199),"edc-lifestyle": (20,199),"storage-organization": (25,199)}
VARIANT_TEMPLATES = {
    "display-collection": {"name":"Finish","options":[{"label":"Natural","priceModifier":0},{"label":"Dark Walnut","priceModifier":10}]},
    "edc-lifestyle": {"name":"Color","options":[{"label":"Black","priceModifier":0},{"label":"Steel","priceModifier":5}]},
    "storage-organization": {"name":"Color","options":[{"label":"Black","priceModifier":0},{"label":"Brown","priceModifier":0},{"label":"Tan","priceModifier":5}]},
}

existing_titles = set(p["name"] for p in products)
used_slugs = set(p["slug"] for p in products)
idx = len(products) + 1

STORES = [
    {"url":"https://www.dangoproducts.com","cats":["display-collection","edc-lifestyle"]},
    {"url":"https://www.ridge.com","cats":["edc-lifestyle","storage-organization"]},
    {"url":"https://www.ekster.com","cats":["edc-lifestyle","storage-organization"]},
    {"url":"https://www.distilunion.com","cats":["edc-lifestyle"]},
    {"url":"https://www.countycomm.com","cats":["edc-lifestyle","storage-organization"]},
    {"url":"https://www.goinggear.com","cats":["edc-lifestyle","storage-organization"]},
    {"url":"https://www.springfieldleather.com","cats":["storage-organization","display-collection"]},
    {"url":"https://www.bucketboss.com","cats":["storage-organization","display-collection"]},
]

for store in STORES:
    if not needs: break
    url = store["url"]
    cats = [c for c in store["cats"] if c in needs]
    if not cats: continue

    print(f"\n  {url} (cats: {cats}, needs: {needs})")
    time.sleep(2)

    all_ps = []
    for pg in range(1,4):
        try:
            r = session.get(f"{url}/products.json?limit=250&page={pg}", timeout=15)
            if r.status_code != 200: break
            ps = r.json().get("products", [])
            if not ps: break
            all_ps.extend(ps)
            if len(ps) < 250: break
            time.sleep(0.5)
        except: break

    print(f"    Fetched: {len(all_ps)}")
    if not all_ps: continue

    for p in all_ps:
        if not needs: break
        title = clean_name(p.get("title","").strip())
        if not title or len(title) < 3: continue
        if title in existing_titles: continue

        tags = get_tags(p)
        body = strip_html(p.get("body_html",""))[:300].lower()
        comb = f"{title.lower()} {tags} {body}"

        skip = False
        for s in SKIP:
            if s in comb: skip = True; break
        if skip: continue

        best_cat = None
        best_score = 0
        for c in cats:
            sc = sum(1 for k in KW_MATCH.get(c,[]) if k in comb)
            if sc > best_score:
                best_score = sc
                best_cat = c
        if best_score == 0:
            if len(cats) == 1: best_cat = cats[0]
            else: continue

        if best_cat not in needs or needs[best_cat] <= 0: continue

        imgs = p.get("images",[])
        img_url = ""
        for im in imgs:
            s = im.get("src","") if isinstance(im,dict) else str(im)
            if s and s.startswith("http"): img_url = s; break
        if not img_url: continue

        fn = f"p{idx:03d}-1.jpg"
        fp = IMAGES_DIR / fn
        if not dl_img(img_url, str(fp)):
            if fp.exists(): fp.unlink()
            continue

        handle = p.get("handle","")
        desc = clean_name(strip_html(p.get("body_html","")))
        if len(desc) > 500: desc = desc[:500]
        if not desc or len(desc) < 20:
            desc = f"The {title} is a premium {best_cat.replace('-',' ')} accessory for collectors and EDC enthusiasts."

        rv = p.get("variants",[])
        opts = p.get("options",[])
        variants = []
        if opts:
            for o in opts:
                nm = o.get("name","Option")
                vals = o.get("values",[])
                if vals and len(vals) > 1:
                    variants.append({"name":nm,"options":[{"label":clean_name(v),"priceModifier":i*5 if i>0 else 0} for i,v in enumerate(vals[:5])]})
        if not variants:
            vt = VARIANT_TEMPLATES.get(best_cat)
            if vt: variants = [vt]

        price = 0
        if rv:
            try:
                pr = [float(v.get("price",0)) for v in rv if v.get("price")]
                price = min(pr) if pr else 0
            except: pass
        min_p, max_p = CAT_PRICE.get(best_cat,(20,199))
        if price < min_p: price = min_p
        if price > max_p: price = max_p
        price = round(price)
        cmp_ = round(price*1.25) if price < 150 else round(price*1.2)

        sku = rv[0].get("sku","") if rv else ""
        _rt = p.get("tags","")
        if isinstance(_rt,list): tl = [clean_name(str(t).strip()) for t in _rt if str(t).strip()][:5]
        elif isinstance(_rt,str): tl = [clean_name(t.strip()) for t in _rt.split(",") if t.strip()][:5]
        else: tl = []
        feats = [t for t in tl if t and len(t)>2] if tl else ["Premium materials","For collectors","Quality hardware"]

        vdr = clean_name(p.get("vendor",""))
        ptp = clean_name(p.get("product_type",""))
        specs = []
        if vdr: specs.append({"label":"Brand","value":vdr})
        if ptp: specs.append({"label":"Type","value":ptp})
        specs.append({"label":"Category","value":best_cat.replace("-"," ").title()})
        specs.append({"label":"Origin","value":"Designed in Colorado, USA"})
        if sku: specs.append({"label":"SKU","value":sku})

        slug = handle or re.sub(r'[^a-z0-9\s-]','',title.lower()).strip().replace(" ","-")
        if len(slug)>60: slug = slug[:60].rsplit('-',1)[0]
        bs2=slug; c2=2
        while slug in used_slugs: slug=f"{bs2}-{c2}"; c2+=1
        used_slugs.add(slug)

        sd = desc[:120]+"..." if len(desc)>120 else desc

        product = {
            "id":f"p{idx:03d}","slug":slug,"name":title,"category":best_cat,
            "price":price,"compareAtPrice":cmp_,"description":desc,"shortDescription":sd,
            "features":feats,"specifications":specs,"variants":variants if variants else None,
            "images":[f"/images/products/{fn}"],
            "rating":round(4.3+(idx%7)*0.08,1),
            "reviewCount":30+(idx*11)%400,
            "inStock":True,"isBestSeller":idx<=5,"isNew":idx>100,
            "tags":[best_cat,"premium","accessory"],
        }
        products.append(product)
        existing_titles.add(title)
        idx += 1
        needs[best_cat] -= 1
        if needs[best_cat] <= 0: del needs[best_cat]

        safe = title[:40].encode("ascii","replace").decode("ascii")
        print(f"    [{product['id']}] {safe} -> {best_cat}")

    with open(PRODUCTS_FILE,"w",encoding="utf-8") as f:
        json.dump(products, f, indent=2, ensure_ascii=False)

# Renumber
for i,p in enumerate(products,1):
    p["id"] = f"p{i:03d}"
    p["isBestSeller"] = i <= 5
    p["isNew"] = i > 100

with open(PRODUCTS_FILE,"w",encoding="utf-8") as f:
    json.dump(products, f, indent=2, ensure_ascii=False)

print(f"\n{'='*50}")
print(f"Total: {len(products)} products")
for c in ["maintenance-kits","sharpening-tools","storage-organization","display-collection","cleaning-tools","edc-lifestyle"]:
    count = len([p for p in products if p["category"]==c])
    print(f"  {c}: {count}")
print(f"Images: {len(list(IMAGES_DIR.glob('*.jpg')))}")
