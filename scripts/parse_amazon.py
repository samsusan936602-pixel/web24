"""
EdgeCraft Real Product Scraper — uses webfetch HTML output to extract Amazon product data.
Parses saved HTML files for product titles, prices, ratings, image URLs, then downloads images.
"""
import requests
from bs4 import BeautifulSoup
import json
import re
import os
import time
from pathlib import Path
from urllib.parse import quote, urljoin

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "public" / "images" / "products"
DATA_DIR = PROJECT_ROOT / "src" / "lib"
PRODUCTS_FILE = DATA_DIR / "scraped_products.json"
HTML_DIR = PROJECT_ROOT / "scripts" / "amazon_html"

# Clean old images
for f in IMAGES_DIR.glob("p*.jpg"):
    f.unlink()

IMAGES_DIR.mkdir(parents=True, exist_ok=True)
HTML_DIR.mkdir(parents=True, exist_ok=True)

IMG_SESSION = requests.Session()
IMG_SESSION.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Accept": "image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8",
})

CNY_TO_USD = 1 / 7.2

def download_image(url, filepath):
    """Download and validate an image from m.media-amazon.com."""
    try:
        # Get highest resolution by modifying URL
        clean_url = re.sub(r'\._\w+?_\d+_\w+_', '._AC_UL1500_', url)
        clean_url = re.sub(r'\._AC_\w+_', '._AC_UL1500_', clean_url)
        clean_url = re.sub(r'\._SX\d+_', '._AC_UL1500_', clean_url)
        clean_url = re.sub(r'\._CR\d+,\d+,\d+,\d+_', '._AC_UL1500_', clean_url)
        
        for try_url in [clean_url, url]:
            r = IMG_SESSION.get(try_url, timeout=20, stream=True)
            if r.status_code == 200:
                content = b""
                for chunk in r.iter_content(8192):
                    content += chunk
                    if len(content) > 10_000_000:
                        break
                if len(content) < 3000:
                    continue
                if not (content[:3] == b'\xff\xd8\xff' or
                        content[:8] == b'\x89PNG\r\n\x1a\n' or
                        (content[:4] == b'RIFF' and content[8:12] == b'WEBP')):
                    continue
                with open(filepath, "wb") as f:
                    f.write(content)
                return True
        return False
    except:
        return False

def parse_amazon_html(html_file):
    """Parse Amazon search results HTML to extract product data."""
    with open(html_file, "r", encoding="utf-8") as f:
        html = f.read()
    
    soup = BeautifulSoup(html, "html.parser")
    products = []
    
    # Find all product items with data-asin
    items = soup.find_all("div", {"data-asin": True})
    
    for item in items:
        asin = item.get("data-asin", "")
        if not asin:
            continue
        
        # Title
        h2 = item.find("h2")
        if not h2:
            continue
        title = h2.get_text(strip=True)
        if not title or len(title) < 10:
            continue
        
        # Skip sponsored items
        sponsored = item.find(string=re.compile("Sponsored", re.I))
        if sponsored:
            # Still include, but mark
        
        # Price — look for a-price
        price = None
        price_elem = item.find("span", class_="a-price")
        if price_elem:
            offscreen = price_elem.find("span", class_="a-offscreen")
            if offscreen:
                price_text = offscreen.get_text(strip=True)
                # Extract number
                nums = re.findall(r'[\d,]+\.?\d*', price_text.replace(",", ""))
                if nums:
                    price = float(nums[0])
                    if "CNY" in price_text:
                        price = round(price * CNY_TO_USD, 2)
        
        # Rating
        rating = 4.5
        rating_elem = item.find("span", class_="a-icon-alt")
        if rating_elem:
            rating_text = rating_elem.get_text(strip=True)
            m = re.search(r'(\d+\.?\d*)\s*out of', rating_text)
            if m:
                rating = float(m.group(1))
        
        # Review count
        review_count = 0
        review_elems = item.find_all("span", class_=re.compile("a-size-base|s-underlined-color"))
        for re_elem in review_elems:
            text = re_elem.get_text(strip=True)
            if re.search(r'\d', text) and len(text) < 20:
                nums = re.findall(r'[\d,]+', text.replace(",", ""))
                if nums:
                    try:
                        review_count = int(nums[0])
                        if "K" in text:
                            review_count = int(float(nums[0]) * 1000)
                        break
                    except:
                        pass
        
        # Image URL
        img_url = ""
        img = item.find("img")
        if img:
            img_url = img.get("src", "") or img.get("data-src", "")
            if not img_url or "transparent" in img_url or "data:image" in img_url:
                img_url = ""
        
        # Product URL
        product_url = ""
        link = item.find("a", class_="a-link-normal")
        if link:
            href = link.get("href", "")
            if "/dp/" in href:
                product_url = "https://www.amazon.com" + href.split("?")[0]
        
        if title and (price or img_url):
            products.append({
                "asin": asin,
                "title": title,
                "price": price,
                "rating": rating,
                "review_count": review_count or 50,
                "image_url": img_url,
                "product_url": product_url,
            })
    
    return products

def fetch_product_detail(asin, product_url):
    """Fetch product detail page for specs, variants, additional images."""
    if not product_url:
        return None
    
    try:
        r = IMG_SESSION.get(product_url, timeout=20, headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        })
        if r.status_code != 200:
            return None
        
        soup = BeautifulSoup(r.text, "html.parser")
        
        # Images
        images = []
        main_img = soup.find("img", id="landingImage")
        if main_img:
            src = main_img.get("data-old-hires", "") or main_img.get("src", "")
            if src and "m.media-amazon.com" in src:
                images.append(src)
        
        # Thumbnail images
        thumbs = soup.find_all("img", class_=re.compile("a-button-thumbnail|a-dynamic-image"))
        for thumb in thumbs:
            src = thumb.get("src", "")
            if src and "m.media-amazon.com" in src and src not in images:
                images.append(src)
        
        # Look for colorImages data in scripts
        if not images:
            for script in soup.find_all("script"):
                text = script.string or ""
                matches = re.findall(r'"(https://m\.media-amazon\.com/images/I/[^"]+)"', text)
                for m in matches:
                    if m not in images:
                        images.append(m)
                if len(images) >= 5:
                    break
        
        # Specs
        specs = []
        for table in soup.find_all("table", class_="a-normal"):
            for row in table.find_all("tr"):
                cells = row.find_all(["th", "td"])
                if len(cells) >= 2:
                    label = cells[0].get_text(strip=True)
                    value = cells[1].get_text(strip=True)
                    if label and value and len(label) < 50:
                        specs.append({"label": label, "value": value})
        
        # Detail bullets
        if not specs:
            detail = soup.find("div", id="detailBullets_feature_div")
            if detail:
                for li in detail.find_all("li"):
                    text = li.get_text(strip=True)
                    if ":" in text:
                        parts = text.split(":", 1)
                        if len(parts) == 2 and len(parts[0].strip()) < 50:
                            specs.append({"label": parts[0].strip(), "value": parts[1].strip()})
        
        # Product overview table
        if not specs:
            overview = soup.find("table", id="productOverview_feature_div")
            if overview:
                for row in overview.find_all("tr"):
                    cells = row.find_all(["th", "td"])
                    if len(cells) >= 2:
                        specs.append({"label": cells[0].get_text(strip=True), "value": cells[1].get_text(strip=True)})
        
        # Variants
        variants = []
        # Swatch buttons
        swatches = soup.find_all("li", class_=re.compile("swatchAvailable|swatchSelect"))
        if swatches:
            var_groups = {}
            for sw in swatches:
                # Find label
                label_elem = sw.find_previous("span", class_=re.compile("a-form-label|label"))
                var_name = "Option"
                if label_elem:
                    var_name = label_elem.get_text(strip=True).rstrip(":")
                    if len(var_name) > 30:
                        var_name = "Option"
                
                title_attr = sw.get("title", "") or sw.get_text(strip=True)
                if title_attr:
                    if var_name not in var_groups:
                        var_groups[var_name] = []
                    if title_attr not in var_groups[var_name]:
                        var_groups[var_name].append(title_attr)
            
            for name, opts in var_groups.items():
                options = []
                for i, opt in enumerate(opts[:5]):
                    options.append({"label": opt, "priceModifier": i * 5 if i > 0 else 0})
                variants.append({"name": name, "options": options})
        
        # Variation selects
        if not variants:
            for sel in soup.find_all("select", id=re.compile("variation")):
                var_name = sel.get("name", "Option").replace("variation_", "").title()
                options = []
                for i, opt in enumerate(sel.find_all("option")):
                    val = opt.get_text(strip=True)
                    if val and val != "Select" and len(val) < 50:
                        options.append({"label": val, "priceModifier": i * 5 if i > 0 else 0})
                if options:
                    variants.append({"name": var_name, "options": options[:5]})
        
        # Features
        features = []
        feat_div = soup.find("div", id="feature-bullets")
        if feat_div:
            for li in feat_div.find_all("li", class_="a-list-item"):
                text = li.get_text(strip=True)
                if text and len(text) > 10:
                    features.append(text)
        
        # Description
        description = ""
        desc_div = soup.find("div", id="productDescription")
        if desc_div:
            description = desc_div.get_text(strip=True)
        if not description:
            meta_desc = soup.find("meta", {"name": "description"})
            if meta_desc:
                description = meta_desc.get("content", "")
        
        return {
            "images": images[:5],
            "specifications": specs[:8],
            "variants": variants[:3],
            "features": features[:5],
            "description": description[:500] if description else "",
        }
    except Exception as e:
        print(f"    Detail error: {e}")
        return None

def generate_slug(title):
    slug = title.lower()
    slug = re.sub(r'[^a-z0-9\s-]', '', slug)
    slug = re.sub(r'[\s_-]+', '-', slug)
    slug = slug.strip('-')
    if len(slug) > 60:
        slug = slug[:60].rsplit('-', 1)[0]
    return slug

SKIP_WORDS = ["shoe", "boot", "car ", "windshield", "camera lens", "vinyl record", 
              "hearing aid", "keyboard cleaner", "guitar", "flute", "shaving", "razor",
              "horse tack", "saddle", "espresso", "coffee", "duster", "squeegee",
              "window clean", "shoe brush", "polishing cloth kit", "silver polishing",
              "hearing aid", "earbud", "airpod", "dryer vent", "record cleaner"]

def is_relevant(title, category):
    title_lower = title.lower()
    
    # Skip irrelevant
    for w in SKIP_WORDS:
        if w in title_lower:
            return False
    
    # Category relevance check
    cat_keywords = {
        "maintenance-kits": ["knife", "leather", "care", "maintenance", "oil", "strop", "conditioner", "cleaner"],
        "sharpening-tools": ["sharpen", "stone", "whetstone", "strop", "honing", "angle guide", "grit"],
        "storage-organization": ["knife roll", "storage", "organizer", "roll", "case", "pouch", "drawer", "holder"],
        "display-collection": ["display", "stand", "showcase", "shelf", "case", "holder", "block"],
        "cleaning-tools": ["microfiber", "cloth", "brush", "cleaning", "polishing", "detail"],
        "edc-lifestyle": ["edc", "organizer", "pouch", "pocket", "carry", "wallet", "tool pouch"],
    }
    
    keywords = cat_keywords.get(category, [])
    return any(kw in title_lower for kw in keywords)

CAT_PRICE_RANGES = {
    "maintenance-kits": [39, 49, 69, 89, 99, 129, 149, 175, 199],
    "sharpening-tools": [22, 25, 35, 45, 55, 65, 75, 85, 99],
    "storage-organization": [45, 69, 79, 99, 119, 129, 149, 165, 195],
    "display-collection": [49, 65, 79, 89, 99, 120, 145, 175, 199],
    "cleaning-tools": [12, 15, 18, 22, 25, 30, 35, 42, 45],
    "edc-lifestyle": [22, 29, 35, 39, 45, 49, 55, 65, 85],
}

def main():
    all_products = []
    product_idx = 1
    used_slugs = set()
    used_image_urls = set()
    
    for html_file in sorted(HTML_DIR.glob("*.html")):
        # Parse category from filename: amazon_<category>.html
        cat_name = html_file.stem.replace("amazon_", "")
        
        print(f"\n{'='*60}")
        print(f"Processing: {cat_name}")
        print(f"{'='*60}")
        
        raw_products = parse_amazon_html(html_file)
        print(f"  Found {len(raw_products)} raw products")
        
        # Filter relevant products
        relevant = [p for p in raw_products if is_relevant(p["title"], cat_name)]
        # Deduplicate by ASIN
        seen_asins = set()
        unique = []
        for p in relevant:
            if p["asin"] not in seen_asins:
                seen_asins.add(p["asin"])
                unique.append(p)
        
        print(f"  After filter+dedup: {len(unique)} products")
        
        cat_count = 0
        for result in unique:
            if cat_count >= 20:
                break
            
            title = result["title"]
            # Clean title
            title = re.sub(r'\s*\|\s*.*$', '', title)
            title = re.sub(r'\s*-\s*\d+\s*(Slot|Pack|Piece|Set).*$', '', title)
            title = title.strip()
            if len(title) > 80:
                title = title[:80].rsplit(' ', 1)[0]
            
            print(f"\n  [{product_idx}] {title[:60]}")
            
            # Try to fetch detail page
            detail = None
            if result["product_url"]:
                print(f"    Fetching detail...")
                detail = fetch_product_detail(result["asin"], result["product_url"])
                time.sleep(1.5)
            
            # Download images
            images = []
            img_sources = []
            if detail and detail["images"]:
                img_sources = detail["images"][:3]
            elif result["image_url"] and "m.media-amazon.com" in result["image_url"]:
                img_sources = [result["image_url"]]
            
            for img_url in img_sources:
                if img_url in used_image_urls:
                    continue
                local_fn = f"p{product_idx:03d}-{len(images)+1}.jpg"
                local_path = IMAGES_DIR / local_fn
                if download_image(img_url, str(local_path)):
                    images.append(f"/images/products/{local_fn}")
                    used_image_urls.add(img_url)
                else:
                    if local_path.exists():
                        local_path.unlink()
            
            if not images:
                print(f"    SKIP: No images")
                continue
            
            # Build slug
            slug = generate_slug(title)
            base_slug = slug
            counter = 2
            while slug in used_slugs:
                slug = f"{base_slug}-{counter}"
                counter += 1
            used_slugs.add(slug)
            
            # Price
            price = result["price"]
            if not price or price < 5:
                prices = CAT_PRICE_RANGES.get(cat_name, [49, 79, 99])
                price = prices[(product_idx - 1) % len(prices)]
            price = round(price)
            
            compare_price = round(price * 1.25) if price < 200 else round(price * 1.2)
            
            # Specs
            specs = detail["specifications"] if detail and detail["specifications"] else []
            if not specs:
                specs = [
                    {"label": "Material", "value": "Premium materials"},
                    {"label": "Category", "value": cat_name.replace("-", " ").title()},
                    {"label": "Origin", "value": "Designed in Colorado, USA"},
                ]
            if not any(s["label"] == "Category" for s in specs):
                specs.append({"label": "Category", "value": cat_name.replace("-", " ").title()})
            
            # Features
            features = detail["features"] if detail and detail["features"] else []
            if not features:
                features = [
                    "Premium materials and construction",
                    "Designed for collectors and enthusiasts",
                    "Built to last with quality hardware",
                ]
            features = features[:5]
            
            # Variants
            variants = detail["variants"] if detail and detail["variants"] else []
            
            # Description
            description = detail["description"] if detail and detail["description"] else ""
            if not description:
                description = f"The {title} is a premium {cat_name.replace('-', ' ')} accessory designed for collectors and EDC enthusiasts. Crafted with attention to detail using quality materials."
            
            short_desc = description[:120] + "..." if len(description) > 120 else description
            
            product = {
                "id": f"p{product_idx:03d}",
                "slug": slug,
                "name": title,
                "category": cat_name,
                "price": price,
                "compareAtPrice": compare_price,
                "description": description,
                "shortDescription": short_desc,
                "features": features,
                "specifications": specs,
                "variants": variants if variants else None,
                "images": images,
                "rating": result["rating"],
                "reviewCount": result["review_count"],
                "inStock": True,
                "isBestSeller": product_idx <= 5,
                "isNew": product_idx > 100,
                "tags": [cat_name, "premium", "accessory"],
            }
            
            all_products.append(product)
            product_idx += 1
            cat_count += 1
            
            print(f"    OK: {len(images)} imgs, ${price}, {result['rating']} stars ({result['review_count']} reviews)")
            time.sleep(0.5)
        
        print(f"\n  {cat_name}: {cat_count} products")
    
    # Save
    print(f"\n{'='*60}")
    print(f"Total: {len(all_products)} products")
    print(f"{'='*60}")
    
    with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
        json.dump(all_products, f, indent=2, ensure_ascii=False)
    
    for cat in CAT_PRICE_RANGES:
        count = len([p for p in all_products if p["category"] == cat])
        print(f"  {cat}: {count}")
    
    image_count = len(list(IMAGES_DIR.glob("*.jpg")))
    print(f"\nImages: {image_count}")

if __name__ == "__main__":
    main()
