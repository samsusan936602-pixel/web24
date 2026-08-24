"""
EdgeCraft Amazon Product Scraper
Fetches real product data (images, specs, variants, SKU) from Amazon.
Each product's images and data come from the same Amazon product page.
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

# Clean old images
for f in IMAGES_DIR.glob("p*.jpg"):
    f.unlink()

IMAGES_DIR.mkdir(parents=True, exist_ok=True)

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br, zstd",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "none",
    "Sec-Fetch-User": "?1",
    "Cache-Control": "max-age=0",
    "sec-ch-ua": '"Google Chrome";v="131", "Chromium";v="131", "Not_A Brand";v="24"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
    "Priority": "u=0, i",
})

# Get cookies from homepage first with retry
for attempt in range(3):
    try:
        r = session.get("https://www.amazon.com", timeout=20)
        print(f"Got Amazon cookies (status {r.status_code})")
        time.sleep(2)
        break
    except Exception as e:
        print(f"Cookie attempt {attempt+1} failed: {e}")
        time.sleep(3)

CATEGORY_QUERIES = {
    "maintenance-kits": [
        "knife maintenance care kit leather",
        "leather care kit knife",
        "knife oil lubricant care",
        "pocket knife maintenance kit",
    ],
    "sharpening-tools": [
        "sharpening stone whetstone set",
        "knife sharpening stone kit",
        "leather strop sharpening",
        "angle guide sharpening",
    ],
    "storage-organization": [
        "leather knife roll storage organizer",
        "knife roll bag leather",
        "drawer organizer knife storage",
        "tool roll pouch leather",
    ],
    "display-collection": [
        "wooden knife display stand collector",
        "knife display case wooden",
        "pocket knife display stand",
        "knife collection display shelf",
    ],
    "cleaning-tools": [
        "microfiber cleaning cloth kit",
        "detail cleaning brush set",
        "knife cleaning brush kit",
        "polishing cloth microfiber",
    ],
    "edc-lifestyle": [
        "edc organizer pouch pocket carry",
        "pocket organizer edc pouch",
        "edc pouch leather organizer",
        "everyday carry organizer",
    ],
}

CNY_TO_USD = 1 / 7.2

def search_amazon(query, max_results=8):
    """Search Amazon and extract product data from search results page."""
    url = f"https://www.amazon.com/s?k={quote(query)}&s=featured&ref=sr_st_featured"
    for attempt in range(3):
        try:
            r = session.get(url, timeout=25)
            if r.status_code == 200:
                break
            print(f"  Amazon search returned {r.status_code} (attempt {attempt+1})")
            time.sleep(5)
            # Re-get cookies
            session.get("https://www.amazon.com", timeout=15)
            time.sleep(2)
        except Exception as e:
            print(f"  Search attempt {attempt+1} error: {e}")
            time.sleep(5)
    else:
        return []
    
    try:
        soup = BeautifulSoup(r.text, "html.parser")
        
        soup = BeautifulSoup(r.text, "html.parser")
        products = []
        
        # Amazon search result items
        items = soup.find_all("div", {"data-asin": True})
        if not items:
            # Try alternative selectors
            items = soup.find_all("div", class_="s-result-item")
        
        for item in items:
            asin = item.get("data-asin", "")
            if not asin or asin == "":
                continue
            
            # Title
            title_elem = item.find("h2")
            if not title_elem:
                continue
            title = title_elem.get_text(strip=True)
            if not title or len(title) < 10:
                continue
            
            # Skip sponsored
            sponsored = item.find("span", string=re.compile("Sponsored", re.I))
            
            # Price
            price_elem = item.find("span", class_="a-price")
            price = None
            if price_elem:
                price_text = price_elem.find("span", class_="a-offscreen")
                if price_text:
                    price_text = price_text.get_text(strip=True)
                    # Extract number from CNY or $ format
                    price_match = re.search(r'[\d,]+\.?\d*', price_text.replace(",", ""))
                    if price_match:
                        price = float(price_match.group())
                        # If CNY, convert
                        if "CNY" in price_text:
                            price = round(price * CNY_TO_USD, 2)
            
            # Rating
            rating_elem = item.find("span", class_="a-icon-alt")
            rating = None
            if rating_elem:
                rating_text = rating_elem.get_text(strip=True)
                rating_match = re.search(r'(\d+\.?\d*)', rating_text)
                if rating_match:
                    rating = float(rating_match.group(1))
            
            # Review count
            review_elem = item.find("span", class_="a-size-base")
            review_count = 0
            if review_elem:
                review_text = review_elem.get_text(strip=True)
                review_match = re.search(r'([\d,]+)', review_text.replace(",", ""))
                if review_match:
                    try:
                        review_count = int(review_match.group(1))
                    except:
                        review_count = 0
                # Handle K notation
                if "K" in review_text:
                    review_match = re.search(r'(\d+\.?\d*)K', review_text)
                    if review_match:
                        review_count = int(float(review_match.group(1)) * 1000)
            
            # Image URL
            img_elem = item.find("img")
            image_url = ""
            if img_elem:
                image_url = img_elem.get("src", "") or img_elem.get("data-src", "")
                if image_url and "m.media-amazon.com" in image_url:
                    # Get higher resolution by modifying URL
                    # Replace _AC_UL_ patterns with larger size
                    image_url = re.sub(r'\._AC_UL_\d+_\d+_', '._AC_UL1500_', image_url)
                    image_url = re.sub(r'\._AC_SR\d+,\d+_', '._AC_UL1500_', image_url)
            
            # Product URL
            link_elem = item.find("a", class_="a-link-normal")
            product_url = ""
            if link_elem:
                href = link_elem.get("href", "")
                if "/dp/" in href:
                    product_url = urljoin("https://www.amazon.com", href.split("?")[0])
            
            if title and (price or image_url):
                products.append({
                    "asin": asin,
                    "title": title,
                    "price": price,
                    "rating": rating or 4.5,
                    "review_count": review_count,
                    "image_url": image_url,
                    "product_url": product_url,
                })
                
                if len(products) >= max_results:
                    break
        
        return products
    except Exception as e:
        print(f"  Search error: {e}")
        return []

def fetch_product_detail(url, asin):
    """Fetch individual product page for specs, variants, and additional images."""
    try:
        r = session.get(url, timeout=20)
        if r.status_code != 200:
            return None
        
        soup = BeautifulSoup(r.text, "html.parser")
        
        # Extract all product images
        images = []
        # Main image
        main_img = soup.find("img", id="landingImage")
        if main_img:
            src = main_img.get("src", "") or main_img.get("data-old-hires", "")
            if src and "m.media-amazon.com" in src:
                images.append(src)
        
        # Thumbnail images
        thumbs = soup.find_all("img", class_="a-button-thumbnail")
        for thumb in thumbs:
            src = thumb.get("src", "")
            if src and "m.media-amazon.com" in src:
                # Get high-res version
                src = re.sub(r'\._AC_US\d+_', '._AC_UL1500_', src)
                if src not in images:
                    images.append(src)
        
        # Also check for image data in script tags
        if not images:
            for script in soup.find_all("script"):
                text = script.string or ""
                # Look for 'hiRes' or 'large' image URLs
                matches = re.findall(r'"(https://m\.media-amazon\.com/images/I/[^"]+)"', text)
                for m in matches:
                    if m not in images:
                        images.append(m)
                if len(images) >= 5:
                    break
        
        # Extract specifications
        specs = []
        # Method 1: Product information table
        spec_tables = soup.find_all("table", class_="a-normal")
        for table in spec_tables:
            rows = table.find_all("tr")
            for row in rows:
                cells = row.find_all(["th", "td"])
                if len(cells) >= 2:
                    label = cells[0].get_text(strip=True)
                    value = cells[1].get_text(strip=True)
                    if label and value and len(label) < 50:
                        specs.append({"label": label, "value": value})
        
        # Method 2: Detail bullets
        if not specs:
            detail_bullets = soup.find("div", id="detailBullets_feature_div")
            if detail_bullets:
                for li in detail_bullets.find_all("li"):
                    text = li.get_text(strip=True)
                    if ":" in text:
                        parts = text.split(":", 1)
                        if len(parts) == 2:
                            label = parts[0].strip()
                            value = parts[1].strip()
                            if len(label) < 50:
                                specs.append({"label": label, "value": value})
        
        # Method 3: Product overview
        if not specs:
            overview = soup.find("table", id="productOverview_feature_div")
            if overview:
                for row in overview.find_all("tr"):
                    cells = row.find_all(["th", "td"])
                    if len(cells) >= 2:
                        specs.append({
                            "label": cells[0].get_text(strip=True),
                            "value": cells[1].get_text(strip=True)
                        })
        
        # Extract variants (color, size options)
        variants = []
        # Color/size variation buttons
        variation_elems = soup.find_all("li", class_=re.compile("swatchAvailable|swatchSelect"))
        if variation_elems:
            # Group by variant type
            var_groups = {}
            for elem in variation_elems:
                # Get variant name from parent
                parent_label = elem.find_previous("span", class_=re.compile("a-form-label|label"))
                var_name = "Option"
                if parent_label:
                    var_name = parent_label.get_text(strip=True).replace(":", "")
                
                option_title = elem.get("title", "") or elem.get_text(strip=True)
                if option_title:
                    if var_name not in var_groups:
                        var_groups[var_name] = []
                    if option_title not in var_groups[var_name]:
                        var_groups[var_name].append(option_title)
            
            for name, options in var_groups.items():
                opts = []
                for i, opt in enumerate(options[:5]):
                    opts.append({"label": opt, "priceModifier": i * 5 if i > 0 else 0})
                variants.append({"name": name, "options": opts})
        
        # Also check for variation selects
        if not variants:
            var_selects = soup.find_all("select", id=re.compile("variation"))
            for sel in var_selects:
                var_name = sel.get("name", "Option").replace("variation_", "").title()
                options = []
                for i, opt in enumerate(sel.find_all("option")):
                    val = opt.get_text(strip=True)
                    if val and val != "Select" and len(val) < 50:
                        options.append({"label": val, "priceModifier": i * 5 if i > 0 else 0})
                if options:
                    variants.append({"name": var_name, "options": options[:5]})
        
        # Extract features (bullet points)
        features = []
        feature_div = soup.find("div", id="feature-bullets")
        if feature_div:
            for li in feature_div.find_all("li", class_="a-list-item"):
                text = li.get_text(strip=True)
                if text and len(text) > 10:
                    features.append(text)
        
        # Extract description
        description = ""
        desc_div = soup.find("div", id="productDescription")
        if desc_div:
            description = desc_div.get_text(strip=True)
        
        if not description:
            # Try meta description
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
        print(f"    Detail fetch error: {e}")
        return None

def download_image(url, filepath):
    """Download and validate an image."""
    try:
        # Clean URL (remove Amazon thumbnail params)
        clean_url = re.sub(r'\._AC_\w+_', '._AC_UL1500_', url)
        clean_url = re.sub(r'\._SX\d+_', '._AC_UL1500_', clean_url)
        clean_url = re.sub(r'\._CR\d+,\d+,\d+,\d+_', '._AC_UL1500_', clean_url)
        
        r = session.get(clean_url, timeout=20, stream=True)
        if r.status_code != 200:
            # Try original URL
            r = session.get(url, timeout=20, stream=True)
            if r.status_code != 200:
                return False
        
        content = b""
        for chunk in r.iter_content(8192):
            content += chunk
            if len(content) > 10_000_000:
                break
        
        if len(content) < 3000:
            return False
        
        # Check magic bytes
        if not (content[:3] == b'\xff\xd8\xff' or
                content[:8] == b'\x89PNG\r\n\x1a\n' or
                (content[:4] == b'RIFF' and content[8:12] == b'WEBP')):
            return False
        
        with open(filepath, "wb") as f:
            f.write(content)
        return True
    except:
        return False

def generate_slug(title):
    """Generate URL-friendly slug from product title."""
    slug = title.lower()
    slug = re.sub(r'[^a-z0-9\s-]', '', slug)
    slug = re.sub(r'[\s_-]+', '-', slug)
    slug = slug.strip('-')
    # Truncate to reasonable length
    if len(slug) > 60:
        slug = slug[:60].rsplit('-', 1)[0]
    return slug

def main():
    all_products = []
    product_idx = 1
    used_slugs = set()
    used_image_urls = set()
    
    # Brand-safe category descriptions
    cat_descriptions = {
        "maintenance-kits": "Premium care kits for keeping your tools in pristine condition",
        "sharpening-tools": "Precision sharpening accessories for the discerning enthusiast",
        "storage-organization": "Organize and protect your collection with premium storage solutions",
        "display-collection": "Showcase your collection with elegant display solutions",
        "cleaning-tools": "Keep your gear clean with specialized cleaning accessories",
        "edc-lifestyle": "Everyday carry organization and lifestyle accessories",
    }
    
    for category, queries in CATEGORY_QUERIES.items():
        print(f"\n{'='*60}")
        print(f"Category: {category}")
        print(f"{'='*60}")
        
        cat_products = []
        seen_asins = set()
        
        for query in queries:
            if len(cat_products) >= 20:
                break
            
            print(f"\n  Search: {query}")
            results = search_amazon(query, max_results=10)
            print(f"  Found {len(results)} results")
            
            for result in results:
                if len(cat_products) >= 20:
                    break
                
                asin = result["asin"]
                if asin in seen_asins:
                    continue
                seen_asins.add(asin)
                
                title = result["title"]
                # Clean up title (remove brand prefixes, etc.)
                # Remove common Amazon suffixes
                title = re.sub(r'\s*\|\s*.*$', '', title)
                title = re.sub(r'\s*-\s*\d+\s*(Slot|Pack|Piece|Set).*$', '', title)
                
                # Skip irrelevant products
                skip_words = ["shoe", "boot", "car ", "windshield", "camera lens", "vinyl record", 
                              "hearing aid", "keyboard", "guitar", "flute", "shaving", "razor",
                              "horse tack", "saddle", "espresso", "coffee"]
                if any(w in title.lower() for w in skip_words):
                    continue
                
                print(f"    [{product_idx}] {title[:60]}")
                
                # Fetch product detail page
                detail = None
                if result["product_url"]:
                    print(f"    Fetching detail page...")
                    detail = fetch_product_detail(result["product_url"], asin)
                    time.sleep(1.5)  # Be polite
                
                # Determine images
                images = []
                if detail and detail["images"]:
                    for img_url in detail["images"][:3]:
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
                
                # Fallback to search result image
                if not images and result["image_url"] and result["image_url"] not in used_image_urls:
                    local_fn = f"p{product_idx:03d}-1.jpg"
                    local_path = IMAGES_DIR / local_fn
                    if download_image(result["image_url"], str(local_path)):
                        images.append(f"/images/products/{local_fn}")
                        used_image_urls.add(result["image_url"])
                    else:
                        if local_path.exists():
                            local_path.unlink()
                
                if not images:
                    print(f"    SKIP: No images downloaded")
                    continue
                
                # Build product data
                slug = generate_slug(title)
                # Ensure unique slug
                base_slug = slug
                counter = 2
                while slug in used_slugs:
                    slug = f"{base_slug}-{counter}"
                    counter += 1
                used_slugs.add(slug)
                
                price = result["price"]
                if not price or price < 5:
                    # Assign reasonable price based on category
                    cat_prices = {
                        "maintenance-kits": [49, 79, 99, 129, 159],
                        "sharpening-tools": [25, 45, 65, 85],
                        "storage-organization": [69, 99, 129, 159, 195],
                        "display-collection": [49, 89, 129, 175, 199],
                        "cleaning-tools": [15, 25, 35, 45],
                        "edc-lifestyle": [35, 49, 65, 85],
                    }
                    prices = cat_prices.get(category, [49, 79, 99])
                    price = prices[(product_idx - 1) % len(prices)]
                
                compare_price = round(price * 1.25, 2) if price < 200 else round(price * 1.2, 2)
                
                # Specifications
                specs = detail["specifications"] if detail and detail["specifications"] else []
                if not specs:
                    specs = [
                        {"label": "Material", "value": "Premium materials"},
                        {"label": "Category", "value": category.replace("-", " ").title()},
                        {"label": "Origin", "value": "Designed in Colorado, USA"},
                    ]
                # Ensure Category spec
                if not any(s["label"] == "Category" for s in specs):
                    specs.append({"label": "Category", "value": category.replace("-", " ").title()})
                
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
                    description = f"The {title} is a premium {category.replace('-', ' ')} accessory designed for collectors and EDC enthusiasts. Crafted with attention to detail using quality materials."
                
                short_desc = description[:120] + "..." if len(description) > 120 else description
                
                product = {
                    "id": f"p{product_idx:03d}",
                    "slug": slug,
                    "name": title,
                    "category": category,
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
                    "tags": [category, "premium", "accessory"],
                }
                
                all_products.append(product)
                cat_products.append(product)
                product_idx += 1
                
                print(f"    OK: {len(images)} images, ${price}, {result['rating']} stars ({result['review_count']} reviews)")
                
                time.sleep(1)  # Rate limiting
        
        print(f"\n  {category}: {len(cat_products)} products")
    
    # Save final JSON
    print(f"\n{'='*60}")
    print(f"Total products: {len(all_products)}")
    print(f"{'='*60}")
    
    with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
        json.dump(all_products, f, indent=2, ensure_ascii=False)
    
    # Summary
    for cat in CATEGORY_QUERIES:
        count = len([p for p in all_products if p["category"] == cat])
        print(f"  {cat}: {count}")
    
    image_count = len(list(IMAGES_DIR.glob("*.jpg")))
    print(f"\nImages on disk: {image_count}")

if __name__ == "__main__":
    main()
