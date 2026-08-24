"""
Fix EC product images v3: fetch from accessible Shopify stores, match by keywords.
For unmatched EC products, replace with real Shopify products entirely.
"""
import requests, json, re, time, sys, io, os, hashlib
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
real_products = [p for p in products if "edgecraft" not in p.get("tags", [])]
print(f"Real: {len(real_products)}, EdgeCraft: {len(ec_products)}")

# EC product keyword mapping
EC_KW = {
    "Leather Knife Roll - 8 Slot": ["roll", "leather roll", "tool roll", "knife roll", "wrap"],
    "EDC Drawer Organizer Insert": ["drawer", "organizer", "insert", "divider", "foam"],
    "Canvas Tool Roll - Compact": ["roll", "canvas", "tool roll", "wrench roll"],
    "Leather EDC Catch Tray": ["tray", "catch", "dump", "organizer"],
    "Magnetic EDC Strip": ["magnetic", "strip", "holder", "mount", "rack"],
    "Leather Pouch - Small": ["pouch", "leather", "case", "sleeve", "small"],
    "EDC Organizer Insert - Foam": ["organizer", "insert", "foam", "drawer", "divider"],
    "Leather Tool Wrap - 4 Slot": ["wrap", "tool", "roll", "leather", "slot"],
    "Drawer Divider System": ["drawer", "divider", "organizer", "system"],
    "EDC Storage Box - Walnut": ["box", "storage", "case", "wood", "walnut"],
    "Walnut Knife Display Stand": ["stand", "display", "wood", "walnut", "holder"],
    "Acrylic Display Case - Small": ["case", "acrylic", "display", "clear", "glass"],
    "Wall Mount Display Shelf": ["wall", "shelf", "mount", "display", "rack"],
    "Single Knife Display Block": ["block", "display", "stand", "holder", "wood"],
    "Collector's Display Cabinet": ["cabinet", "display", "case", "glass", "showcase"],
    "EDC Display Tray - Brass": ["tray", "display", "brass", "organizer"],
    "Multi-Position Display Stand": ["stand", "display", "holder", "adjustable"],
    "Desktop Showcase - Glass": ["showcase", "glass", "display", "case", "desktop"],
    "Knife Wall Rack - Magnetic": ["rack", "wall", "magnetic", "mount", "holder"],
    "Rotating Display Base": ["rotating", "base", "display", "turntable", "stand"],
    "Walnut Display Shelf - 3 Tier": ["shelf", "walnut", "wood", "display", "tier"],
    "Glass Cloche Display Dome": ["cloche", "dome", "glass", "display", "cover"],
    "Brass Display Easel - Small": ["easel", "brass", "display", "stand", "holder"],
    "Leather Display Mat - Large": ["mat", "leather", "display", "pad", "large"],
    "EDC Pocket Organizer": ["pocket", "organizer", "pouch", "edc", "holder"],
    "Key Organizer - Brass": ["key", "organizer", "brass", "holder", "clip"],
    "EDC Pouch - Wax Canvas": ["pouch", "canvas", "edc", "wax", "bag"],
    "Pocket Tool Sleeve": ["sleeve", "pocket", "tool", "case", "holder"],
}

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
        "mower","saw chain","lawn","balancer","magna-matic","super jolly","pizza",
        "car wash","air freshener","odor","ceramic coating","spray coating","sealant",
        "degreaser","snow foam","blower","dryer","trim","vinyl","plastic","rubber",
        "floor mat","cherry blossom","new car smell","gel cell","mr. pink","rapid black",
        "spring fling","ocean","hands off","pre-wash","hydrocharge","hydrosuds","vrp",
        "interior ceramic","megalodon","raging rhino","mat renew","scent","fragrance",
        "freshener","spot fix","water spot","pet hair","wheel clean","tire shine",
        "sticky citrus","power bank","neon tiger","liquid death","spa-francorchamps",
        "sports","nfl","mlb","padres","vikings","rams","red sox","almond surf"]

# Fetch from accessible stores
STORES = [
    "https://www.bucketboss.com",
    "https://www.ridge.com",
    "https://www.countycomm.com",
    "https://www.wandrd.com",
    "https://www.knifepivotlube.com",
    "https://www.dangoproducts.com",
    "https://www.otterwax.com",
    "https://www.springfieldleather.com",
    "https://www.ekster.com",
    "https://www.distilunion.com",
    "https://www.goinggear.com",
    "https://www.maxpedition.com",
]

print("\nFetching from stores...")
all_sp = []
for url in STORES:
    time.sleep(1.5)
    ps = fetch_store(url)
    if ps:
        filtered = []
        for p in ps:
            title = clean_name(p.get("title","")).lower()
            tags = get_tags(p)
            body = strip_html(p.get("body_html",""))[:200].lower()
            comb = f"{title} {tags} {body}"
            skip = any(s in comb for s in SKIP)
            if not skip:
                filtered.append(p)
        all_sp.extend(filtered)
        print(f"  {url}: {len(ps)} -> {len(filtered)} filtered")
    else:
        print(f"  {url}: 0")

print(f"\nTotal filtered: {len(all_sp)}")

# Get existing real product image hashes
used_hash = set()
for p in real_products:
    img_path = PROJECT_ROOT / "public" / p["images"][0].lstrip("/")
    if img_path.exists():
        with open(img_path, "rb") as f:
            h = hashlib.md5(f.read()).hexdigest()[:8]
        used_hash.add(h)

# Also get EC product names already used
existing_names = set(p["name"] for p in real_products)
used_slugs = set(p["slug"] for p in real_products)

# For each EC product, find best Shopify match
print("\n=== Matching ===")
matched = 0
unmatched = []
replacement_products = []

for ec_p in ec_products:
    ec_name = ec_p["name"]
    keywords = EC_KW.get(ec_name, [])
    ec_cat = ec_p["category"]

    best_match = None
    best_score = 0
    best_img = ""

    for sp in all_sp:
        sp_title = clean_name(sp.get("title","")).lower()
        sp_tags = get_tags(sp)
        sp_body = strip_html(sp.get("body_html",""))[:300].lower()
        comb = f"{sp_title} {sp_tags} {sp_body}"
        score = sum(1 for kw in keywords if kw in comb)
        if score > best_score:
            imgs = sp.get("images",[])
            for im in imgs:
                src = im.get("src","") if isinstance(im,dict) else str(im)
                if src and src.startswith("http"):
                    best_score = score
                    best_match = sp
                    best_img = src
                    break

    if best_match and best_img and best_score >= 2:
        img_path = str(IMAGES_DIR / f"{ec_p['id']}-1.jpg")
        if dl_img(best_img, img_path):
            with open(img_path, "rb") as f:
                new_h = hashlib.md5(f.read()).hexdigest()[:8]
            used_hash.add(new_h)
            matched += 1
            sp_name = clean_name(best_match.get("title",""))[:35]
            safe_ec = ec_name[:30].encode("ascii","replace").decode("ascii")
            safe_sp = sp_name.encode("ascii","replace").decode("ascii")
            print(f"  {ec_p['id']}: {safe_ec} <- {safe_sp} (score={best_score})")
        else:
            unmatched.append(ec_p)
            print(f"  FAIL {ec_p['id']}: {ec_name} - download failed")
    else:
        unmatched.append(ec_p)
        print(f"  NOMATCH {ec_p['id']}: {ec_name} (best={best_score})")

print(f"\nMatched: {matched}/{len(ec_products)}")
print(f"Unmatched: {len(unmatched)}")

# For unmatched EC products, replace with real Shopify products
if unmatched:
    print(f"\n=== Replacing {len(unmatched)} unmatched EC products ===")
    
    # Group unmatched by category
    cat_needs = {}
    for ec_p in unmatched:
        cat = ec_p["category"]
        if cat not in cat_needs:
            cat_needs[cat] = []
        cat_needs[cat].append(ec_p)

    for cat, ec_list in cat_needs.items():
        print(f"\n  Category: {cat} (need {len(ec_list)} replacements)")
        
        # Find Shopify products for this category that aren't already used
        cat_kws = {
            "storage-organization": ["roll","organizer","storage","case","pouch","tray","holder","bag","caddy","pocket","folio","wrap","insert","drawer"],
            "display-collection": ["tray","stand","holder","caddy","display","rack","mount","block","pad","case","shelf"],
            "edc-lifestyle": ["pocket","organizer","pouch","key","gear","clip","strap","capsule","tag","carry","edc","holder"],
        }
        kws = cat_kws.get(cat, [])
        
        cat_matches = []
        for sp in all_sp:
            sp_title = clean_name(sp.get("title",""))
            if sp_title in existing_names:
                continue
            sp_title_lower = sp_title.lower()
            sp_tags = get_tags(sp)
            sp_body = strip_html(sp.get("body_html",""))[:300].lower()
            comb = f"{sp_title_lower} {sp_tags} {sp_body}"
            
            skip = any(s in comb for s in SKIP)
            if skip:
                continue
            
            score = sum(1 for k in kws if k in comb)
            if score >= 1:
                imgs = sp.get("images",[])
                img_url = ""
                for im in imgs:
                    src = im.get("src","") if isinstance(im,dict) else str(im)
                    if src and src.startswith("http"):
                        img_url = src
                        break
                if img_url:
                    cat_matches.append((sp, score, img_url, sp_title))
        
        # Sort by score descending
        cat_matches.sort(key=lambda x: x[1], reverse=True)
        
        for i, ec_p in enumerate(ec_list):
            if i >= len(cat_matches):
                print(f"    {ec_p['id']}: NO REPLACEMENT AVAILABLE")
                continue
            
            sp, score, img_url, sp_title = cat_matches[i]
            
            # Download image
            img_path = str(IMAGES_DIR / f"{ec_p['id']}-1.jpg")
            if dl_img(img_url, img_path):
                # Replace EC product with real Shopify product data
                desc = clean_name(strip_html(sp.get("body_html","")))
                if len(desc) > 500: desc = desc[:500]
                if not desc or len(desc) < 20:
                    desc = f"The {sp_title} is a premium {cat.replace('-',' ')} accessory for collectors and EDC enthusiasts."
                
                rv = sp.get("variants",[])
                price = 0
                if rv:
                    try:
                        pr = [float(v.get("price",0)) for v in rv if v.get("price")]
                        price = min(pr) if pr else 0
                    except: pass
                min_p, max_p = {"storage-organization":(25,199),"display-collection":(20,199),"edc-lifestyle":(20,199)}.get(cat,(20,199))
                if price < min_p: price = min_p
                if price > max_p: price = max_p
                price = round(price)
                cmp_ = round(price*1.25) if price < 150 else round(price*1.2)
                
                sku = rv[0].get("sku","") if rv else ""
                _rt = sp.get("tags","")
                if isinstance(_rt,list): tl = [clean_name(str(t).strip()) for t in _rt if str(t).strip()][:5]
                elif isinstance(_rt,str): tl = [clean_name(t.strip()) for t in _rt.split(",") if t.strip()][:5]
                else: tl = []
                feats = [t for t in tl if t and len(t)>2] if tl else ["Premium materials","For collectors","Quality hardware"]
                
                vdr = clean_name(sp.get("vendor",""))
                ptp = clean_name(sp.get("product_type",""))
                specs = []
                if vdr: specs.append({"label":"Brand","value":vdr})
                if ptp: specs.append({"label":"Type","value":ptp})
                specs.append({"label":"Category","value":cat.replace("-"," ").title()})
                specs.append({"label":"Origin","value":"Designed in Colorado, USA"})
                if sku: specs.append({"label":"SKU","value":sku})
                
                opts = sp.get("options",[])
                variants = []
                if opts:
                    for o in opts:
                        nm = o.get("name","Option")
                        vals = o.get("values",[])
                        if vals and len(vals) > 1:
                            variants.append({"name":nm,"options":[{"label":clean_name(v),"priceModifier":i2*5 if i2>0 else 0} for i2,v in enumerate(vals[:5])]})
                if not variants:
                    vt = {"storage-organization":{"name":"Color","options":[{"label":"Black","priceModifier":0},{"label":"Brown","priceModifier":0},{"label":"Tan","priceModifier":5}]},"display-collection":{"name":"Finish","options":[{"label":"Natural","priceModifier":0},{"label":"Dark Walnut","priceModifier":10}]},"edc-lifestyle":{"name":"Color","options":[{"label":"Black","priceModifier":0},{"label":"Steel","priceModifier":5}]}}.get(cat)
                    if vt: variants = [vt]
                
                handle = sp.get("handle","")
                slug = handle or re.sub(r'[^a-z0-9\s-]','',sp_title.lower()).strip().replace(" ","-")
                if len(slug)>60: slug=slug[:60].rsplit('-',1)[0]
                bs2=slug; c2=2
                while slug in used_slugs: slug=f"{bs2}-{c2}"; c2+=1
                used_slugs.add(slug)
                existing_names.add(sp_title)
                
                ec_p["name"] = sp_title
                ec_p["slug"] = slug
                ec_p["description"] = desc
                ec_p["shortDescription"] = desc[:120]+"..." if len(desc)>120 else desc
                ec_p["price"] = price
                ec_p["compareAtPrice"] = cmp_
                ec_p["features"] = feats
                ec_p["specifications"] = specs
                ec_p["variants"] = variants if variants else None
                ec_p["tags"] = [cat, "premium", "accessory"]
                
                safe = sp_title[:35].encode("ascii","replace").decode("ascii")
                print(f"    {ec_p['id']}: -> {safe} (score={score})")
            else:
                print(f"    {ec_p['id']}: DOWNLOAD FAILED")

# Save
with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
    json.dump(products, f, indent=2, ensure_ascii=False)

# Verify
print("\n=== Verification ===")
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
