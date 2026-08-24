"""
EdgeCraft Shopify Scraper v3 — all 17 working stores, balanced categories.
"""
import requests, json, re, os, time
from pathlib import Path
from html import unescape

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "public" / "images" / "products"
PRODUCTS_FILE = PROJECT_ROOT / "src" / "lib" / "scraped_products.json"

for f in IMAGES_DIR.glob("p*.jpg"):
    f.unlink()
IMAGES_DIR.mkdir(parents=True, exist_ok=True)

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
})

STORES = [
    {"url": "https://www.dangoproducts.com", "cats": ["edc-lifestyle"]},
    {"url": "https://www.quietcarry.com", "cats": ["edc-lifestyle"]},
    {"url": "https://www.bigidesign.com", "cats": ["edc-lifestyle"]},
    {"url": "https://www.sharpeningsupplies.com", "cats": ["sharpening-tools"]},
    {"url": "https://www.orbitgear.net", "cats": ["edc-lifestyle", "storage-organization"]},
    {"url": "https://www.springfieldleather.com", "cats": ["maintenance-kits", "storage-organization"]},
    {"url": "https://www.knifepivotlube.com", "cats": ["maintenance-kits", "cleaning-tools"]},
    {"url": "https://www.otterwax.com", "cats": ["maintenance-kits", "cleaning-tools"]},
    {"url": "https://www.chemicalguys.com", "cats": ["cleaning-tools"]},
    {"url": "https://www.bucketboss.com", "cats": ["storage-organization"]},
    {"url": "https://www.safariland.com", "cats": ["display-collection", "storage-organization"]},
    {"url": "https://www.maxpedition.com", "cats": ["storage-organization", "edc-lifestyle"]},
    {"url": "https://www.countycomm.com", "cats": ["edc-lifestyle"]},
    {"url": "https://www.goinggear.com", "cats": ["edc-lifestyle"]},
    {"url": "https://www.ekster.com", "cats": ["edc-lifestyle"]},
    {"url": "https://www.ridge.com", "cats": ["edc-lifestyle"]},
    {"url": "https://www.knifewear.com", "cats": ["sharpening-tools", "storage-organization"]},
]

KW = {
    "maintenance-kits": ["care", "oil", "conditioner", "leather care", "lube", "wax", "neatsfoot", "deglazer", "dye", "saddle soap", "cleaner", "protect", "treatment", "rust", "polish"],
    "sharpening-tools": ["sharpen", "whetstone", "stone", "strop", "honing", "angle guide", "grit", "ceramic", "sharpener", "hatchet"],
    "storage-organization": ["roll", "organizer", "storage", "case", "pouch", "drawer", "insert", "tray", "holder", "wallet", "backpack", "bag", "caddy", "pocket"],
    "display-collection": ["display", "stand", "showcase", "shelf", "rack", "mount", "holder", "baton"],
    "cleaning-tools": ["clean", "microfiber", "cloth", "brush", "wipe", "detail", "towel", "sponge", "soap"],
    "edc-lifestyle": ["edc", "pocket", "carry", "organizer", "pouch", "wallet", "key", "gear", "tool", "knife", "pen", "clip", "bundle", "card", "strap"],
}

SKIP = ["hoodie", "shirt", "sticker", "gift card", "ebook", "sock", "hatband", "mystery vault", "mystery bag", "sleeping bag", "tent", "stake", "mug", "bottle", "hoodie"]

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
            time.sleep(0.3)
        except: break
    return all_p

def get_tags(p):
    rt = p.get("tags","")
    if isinstance(rt, list): return " ".join(str(t) for t in rt).lower()
    if isinstance(rt, str): return rt.lower()
    return ""

def categorize(p, cats):
    title = p.get("title","").lower()
    ptype = p.get("product_type","").lower()
    tags = get_tags(p)
    body = strip_html(p.get("body_html",""))[:300].lower()
    comb = f"{title} {ptype} {tags} {body}"
    for s in SKIP:
        if s in comb: return None
    best, bs = None, 0
    for c in cats:
        sc = sum(1 for k in KW.get(c,[]) if k in comb)
        if sc > bs: bs, best = sc, c
    if bs == 0:
        best = cats[0] if len(cats)==1 else None
    return best

def build(p, cat, idx, used):
    title = p.get("title","").strip()
    if not title or len(title) < 3: return None
    handle = p.get("handle","")
    desc = strip_html(p.get("body_html",""))
    if len(desc) > 500: desc = desc[:500]
    if not desc: desc = f"The {title} is a premium {cat.replace('-',' ')} accessory for collectors and EDC enthusiasts."
    imgs = p.get("images",[])
    iu = ""
    for im in imgs:
        s = im.get("src","") if isinstance(im,dict) else str(im)
        if s and s.startswith("http"): iu = s; break
    if not iu: return None
    fn = f"p{idx:03d}-1.jpg"
    fp = IMAGES_DIR / fn
    if not dl_img(iu, str(fp)):
        if fp.exists(): fp.unlink()
        return None
    li = [f"/images/products/{fn}"]
    rv = p.get("variants",[])
    opts = p.get("options",[])
    variants = []
    if opts:
        for o in opts:
            nm = o.get("name","Option")
            vals = o.get("values",[])
            if vals and len(vals) > 1:
                variants.append({"name": nm, "options": [{"label": v, "priceModifier": i*5 if i>0 else 0} for i,v in enumerate(vals[:5])]})
    price = 0
    if rv:
        try:
            pr = [float(v.get("price",0)) for v in rv if v.get("price")]
            price = min(pr) if pr else 0
        except: pass
    if price < 5:
        cp = {"maintenance-kits":[39,49,69,89,99,129],"sharpening-tools":[25,35,45,65,85],"storage-organization":[45,69,99,129,159],"display-collection":[49,79,99,129,175],"cleaning-tools":[15,22,30,42],"edc-lifestyle":[29,39,49,65,85]}
        pl = cp.get(cat,[49,79,99])
        price = pl[(idx-1)%len(pl)]
    price = round(price)
    cmp_ = round(price*1.25) if price<200 else round(price*1.2)
    sku = rv[0].get("sku","") if rv else ""
    _rt = p.get("tags","")
    if isinstance(_rt, list): tl = [str(t).strip() for t in _rt if str(t).strip()][:5]
    elif isinstance(_rt, str): tl = [t.strip() for t in _rt.split(",") if t.strip()][:5]
    else: tl = []
    feats = tl if tl else ["Premium materials and construction","Designed for collectors and enthusiasts","Built to last with quality hardware"]
    vdr = p.get("vendor","")
    ptp = p.get("product_type","")
    specs = []
    if vdr: specs.append({"label":"Brand","value":vdr})
    if ptp: specs.append({"label":"Type","value":ptp})
    specs.append({"label":"Category","value":cat.replace("-"," ").title()})
    specs.append({"label":"Origin","value":"Designed in Colorado, USA"})
    if sku: specs.append({"label":"SKU","value":sku})
    slug = handle or re.sub(r'[^a-z0-9\s-]','',title.lower()).strip().replace(" ","-")
    if len(slug)>60: slug=slug[:60].rsplit('-',1)[0]
    bs2 = slug; c2 = 2
    while slug in used: slug=f"{bs2}-{c2}"; c2+=1
    used.add(slug)
    sd = desc[:120]+"..." if len(desc)>120 else desc
    return {"id":f"p{idx:03d}","slug":slug,"name":title,"category":cat,"price":price,"compareAtPrice":cmp_,"description":desc,"shortDescription":sd,"features":feats,"specifications":specs,"variants":variants if variants else None,"images":li,"rating":round(4.3+(idx%7)*0.08,1),"reviewCount":30+(idx*11)%400,"inStock":True,"isBestSeller":idx<=5,"isNew":idx>100,"tags":[cat,"premium","accessory"]}

def main():
    all_p = []; idx = 1; used = set()
    # Track per-category limits
    cat_max = 20
    cat_counts = {}
    for s in STORES:
        url = s["url"]; cats = s["cats"]
        print(f"\n{'='*50}")
        print(f"Store: {url}")
        ps = fetch_store(url)
        print(f"  Fetched: {len(ps)}")
        store_count = 0
        for p in ps:
            if store_count >= 20: break
            cat = categorize(p, cats)
            if not cat: continue
            if cat_counts.get(cat, 0) >= cat_max: continue
            try:
                r = build(p, cat, idx, used)
                if r:
                    all_p.append(r); idx += 1; store_count += 1
                    cat_counts[cat] = cat_counts.get(cat,0) + 1
                    sn = r["name"][:40].encode("ascii","replace").decode("ascii")
                    print(f"  [{r['id']}] {sn} -> {cat}")
            except Exception:
                pass
        print(f"  Store done: {store_count} products")
        with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
            json.dump(all_p, f, indent=2, ensure_ascii=False)
        time.sleep(0.3)
    print(f"\n{'='*50}")
    print(f"Total: {len(all_p)} products")
    for c in KW:
        print(f"  {c}: {cat_counts.get(c,0)}")
    print(f"Images: {len(list(IMAGES_DIR.glob('*.jpg')))}")

if __name__ == "__main__":
    main()
