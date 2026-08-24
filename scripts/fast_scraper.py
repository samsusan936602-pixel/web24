"""
Fast parallel image scraper using DuckDuckGo Image Search.
Downloads unique real product images. Removes products without images.
"""
import requests
from bs4 import BeautifulSoup
import json
import os
import time
import re
from pathlib import Path
from urllib.parse import quote
from concurrent.futures import ThreadPoolExecutor, as_completed
import threading

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "public" / "images" / "products"
DATA_DIR = PROJECT_ROOT / "src" / "lib"

IMAGES_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
}

used_urls = set()
used_urls_lock = threading.Lock()
session = requests.Session()
session.headers.update(HEADERS)

def search_ddg_images(query: str, count: int = 5) -> list:
    """Search DuckDuckGo Image Search."""
    encoded = quote(query)
    url = f"https://duckduckgo.com/?q={encoded}&iax=images&ia=images"
    
    try:
        resp = session.get(url, timeout=15)
        resp.raise_for_status()
        
        # Extract vqd token from page
        vqd_match = re.search(r'vqd=["\'](\d+(?:\.\d+)?)["\']', resp.text)
        if not vqd_match:
            vqd_match = re.search(r'vqd=([0-9\-]+)', resp.text)
        if not vqd_match:
            return []
        
        vqd = vqd_match.group(1)
        
        # Request image results
        img_url = f"https://duckduckgo.com/i.js?q={encoded}&o=json&p=1&s=0&u=bing&vqd={vqd}&f=,,,&l=us-en"
        img_resp = session.get(img_url, timeout=15)
        img_resp.raise_for_status()
        
        data = img_resp.json()
        results = []
        for item in data.get("results", []):
            img = item.get("image") or item.get("thumbnail")
            if img and img.startswith("http"):
                results.append(img)
            if len(results) >= count:
                break
        
        return results
    except Exception as e:
        print(f"  DDG search error: {e}")
        return []

def search_bing_images(query: str, count: int = 5) -> list:
    """Search Bing Images."""
    encoded = quote(query)
    url = f"https://www.bing.com/images/search?q={encoded}&qft=+filterui:photo-photo&form=IRFLTR"
    
    try:
        resp = session.get(url, timeout=15)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        
        images = []
        for a_tag in soup.find_all("a", class_="iusc"):
            m_attr = a_tag.get("m")
            if m_attr:
                try:
                    data = json.loads(m_attr)
                    img_url = data.get("murl", "")
                    if img_url and img_url.startswith("http") and "favicon" not in img_url:
                        images.append(img_url)
                except:
                    continue
            if len(images) >= count:
                break
        
        return images
    except Exception as e:
        print(f"  Bing search error: {e}")
        return []

def download_image(url: str, filepath: str) -> bool:
    """Download and validate image."""
    try:
        resp = session.get(url, timeout=20, stream=True, allow_redirects=True)
        resp.raise_for_status()
        
        ct = resp.headers.get("content-type", "")
        if "image" not in ct and "octet-stream" not in ct:
            return False
        
        content = b""
        for chunk in resp.iter_content(chunk_size=8192):
            content += chunk
            if len(content) > 10_000_000:  # 10MB limit
                break
        
        if len(content) < 3000:
            return False
        
        # Check magic bytes
        if not (content[:3] == b'\xff\xd8\xff' or
                content[:8] == b'\x89PNG\r\n\x1a\n' or
                content[:6] in [b'GIF89a', b'GIF87a'] or
                (content[:4] == b'RIFF' and content[8:12] == b'WEBP')):
            return False
        
        with open(filepath, "wb") as f:
            f.write(content)
        return True
    except:
        return False

def process_product(product: dict) -> dict | None:
    """Process a single product: search + download images."""
    pid = product["id"]
    name = product["name"]
    category = product["category"]
    
    # Build search query
    cat_terms = {
        "maintenance-kits": "knife care maintenance kit",
        "sharpening-tools": "sharpening stone whetstone",
        "storage-organization": "leather knife roll storage",
        "display-collection": "wooden display stand shelf",
        "cleaning-tools": "cleaning brush microfiber cloth",
        "edc-lifestyle": "edc organizer pouch pocket",
    }
    context = cat_terms.get(category, "")
    query = f"{name} {context}"
    
    # Try DuckDuckGo first, then Bing
    image_urls = search_ddg_images(query, count=5)
    if not image_urls:
        image_urls = search_bing_images(query, count=5)
    
    if not image_urls:
        print(f"  [{pid}] No images found: {name}")
        return None
    
    local_images = []
    downloaded = 0
    
    with used_urls_lock:
        available_urls = [u for u in image_urls if u not in used_urls]
    
    for img_url in available_urls:
        if downloaded >= 3:
            break
        ext = ".jpg"
        local_filename = f"{pid}-{downloaded+1}{ext}"
        local_path = IMAGES_DIR / local_filename
        
        if download_image(img_url, str(local_path)):
            local_images.append(f"/images/products/{local_filename}")
            with used_urls_lock:
                used_urls.add(img_url)
            downloaded += 1
        else:
            if local_path.exists():
                local_path.unlink()
    
    if downloaded == 0:
        print(f"  [{pid}] No images downloaded: {name}")
        return None
    
    product["images"] = local_images
    print(f"  [{pid}] OK: {name} ({downloaded} images)")
    return product

def main():
    products_path = DATA_DIR / "scraped_products.json"
    with open(products_path, "r", encoding="utf-8") as f:
        products = json.load(f)
    
    print(f"Loaded {len(products)} products")
    print(f"Searching and downloading real product images...\n")
    
    valid_products = []
    
    # Process in batches of 10 with ThreadPoolExecutor
    BATCH_SIZE = 10
    for batch_start in range(0, len(products), BATCH_SIZE):
        batch = products[batch_start:batch_start + BATCH_SIZE]
        batch_num = batch_start // BATCH_SIZE + 1
        total_batches = (len(products) + BATCH_SIZE - 1) // BATCH_SIZE
        print(f"\n--- Batch {batch_num}/{total_batches} ---")
        
        with ThreadPoolExecutor(max_workers=5) as executor:
            futures = {executor.submit(process_product, p): p for p in batch}
            for future in as_completed(futures):
                result = future.result()
                if result:
                    valid_products.append(result)
        
        time.sleep(1)  # Brief pause between batches
    
    # Sort by original order
    id_order = {p["id"]: i for i, p in enumerate(products)}
    valid_products.sort(key=lambda p: id_order.get(p["id"], 999))
    
    # Renumber sequentially
    for i, product in enumerate(valid_products, 1):
        old_id = product["id"]
        new_id = f"p{i:03d}"
        if old_id != new_id:
            for j, img_path in enumerate(product["images"], 1):
                old_fn = img_path.split("/")[-1]
                new_fn = f"{new_id}-{j}.jpg"
                old_file = IMAGES_DIR / old_fn
                new_file = IMAGES_DIR / new_fn
                if old_file.exists():
                    old_file.rename(new_file)
                product["images"][j-1] = f"/images/products/{new_fn}"
            product["id"] = new_id
    
    with open(products_path, "w", encoding="utf-8") as f:
        json.dump(valid_products, f, indent=2, ensure_ascii=False)
    
    print(f"\n{'='*60}")
    print(f"DONE: {len(valid_products)} products with real images")
    print(f"Removed: {len(products) - len(valid_products)} products without images")
    print(f"Unique images: {len(used_urls)}")
    
    for cat in ["maintenance-kits", "sharpening-tools", "storage-organization",
                "display-collection", "cleaning-tools", "edc-lifestyle"]:
        count = len([p for p in valid_products if p["category"] == cat])
        print(f"  {cat}: {count}")
    
    image_files = list(IMAGES_DIR.glob("*.jpg"))
    print(f"\nImage files on disk: {len(image_files)}")

if __name__ == "__main__":
    main()
