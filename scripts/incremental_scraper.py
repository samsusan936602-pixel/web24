"""
Incremental real image scraper — processes small batches, saves after each.
Run multiple times if needed. Uses Bing Image Search.
"""
import requests
from bs4 import BeautifulSoup
import json
import time
import os
from pathlib import Path
from urllib.parse import quote

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "public" / "images" / "products"
DATA_DIR = PROJECT_ROOT / "src" / "lib"

IMAGES_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
}

SESSION = requests.Session()
SESSION.headers.update(HEADERS)

PROGRESS_FILE = DATA_DIR / "scrape_progress.json"
PRODUCTS_FILE = DATA_DIR / "scraped_products.json"

CAT_TERMS = {
    "maintenance-kits": "knife care maintenance kit leather",
    "sharpening-tools": "sharpening stone whetstone angle guide",
    "storage-organization": "leather knife roll storage organizer",
    "display-collection": "wooden knife display stand shelf",
    "cleaning-tools": "cleaning brush microfiber cloth kit",
    "edc-lifestyle": "edc organizer pouch pocket carry",
}

def load_progress():
    if PROGRESS_FILE.exists():
        with open(PROGRESS_FILE, "r") as f:
            return json.load(f)
    return {"processed": [], "used_urls": [], "failed": []}

def save_progress(progress):
    with open(PROGRESS_FILE, "w") as f:
        json.dump(progress, f)

def search_bing(query: str, count=5):
    encoded = quote(query)
    url = f"https://www.bing.com/images/search?q={encoded}&qft=+filterui:photo-photo&form=IRFLTR"
    try:
        resp = SESSION.get(url, timeout=12)
        if resp.status_code != 200:
            return []
        soup = BeautifulSoup(resp.text, "html.parser")
        images = []
        for a in soup.find_all("a", class_="iusc"):
            m = a.get("m")
            if m:
                try:
                    data = json.loads(m)
                    img_url = data.get("murl", "")
                    if img_url and img_url.startswith("http") and "favicon" not in img_url and "icon" not in img_url:
                        images.append(img_url)
                except:
                    continue
            if len(images) >= count:
                break
        return images
    except:
        return []

def download_one(url, filepath):
    try:
        resp = SESSION.get(url, timeout=12, stream=True, allow_redirects=True)
        if resp.status_code != 200:
            return False
        ct = resp.headers.get("content-type", "")
        if "image" not in ct and "octet-stream" not in ct:
            return False
        content = b""
        for chunk in resp.iter_content(8192):
            content += chunk
            if len(content) > 8_000_000:
                break
        if len(content) < 3000:
            return False
        if not (content[:3] == b'\xff\xd8\xff' or
                content[:8] == b'\x89PNG\r\n\x1a\n' or
                (content[:4] == b'RIFF' and content[8:12] == b'WEBP')):
            return False
        with open(filepath, "wb") as f:
            f.write(content)
        return True
    except:
        return False

def main():
    # Load products
    with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
        products = json.load(f)
    
    # Load progress
    progress = load_progress()
    processed_ids = set(progress["processed"])
    used_urls = set(progress["used_urls"])
    failed_ids = set(progress["failed"])
    
    print(f"Total products: {len(products)}")
    print(f"Already processed: {len(processed_ids)}")
    print(f"Failed: {len(failed_ids)}")
    
    BATCH = 15  # Process 15 at a time
    
    to_process = [p for p in products if p["id"] not in processed_ids]
    batch = to_process[:BATCH]
    
    if not batch:
        print("All products processed!")
        # Clean up: remove failed products from final JSON
        valid = [p for p in products if p["id"] not in failed_ids]
        # Remove products still using unsplash URLs
        valid = [p for p in valid if p["images"] and "/images/products/" in p["images"][0]]
        
        # Renumber
        for i, p in enumerate(valid, 1):
            old_id = p["id"]
            new_id = f"p{i:03d}"
            if old_id != new_id:
                for j, img_path in enumerate(p["images"], 1):
                    old_fn = img_path.split("/")[-1]
                    new_fn = f"{new_id}-{j}.jpg"
                    old_file = IMAGES_DIR / old_fn
                    new_file = IMAGES_DIR / new_fn
                    if old_file.exists():
                        old_file.rename(new_file)
                    p["images"][j-1] = f"/images/products/{new_fn}"
                p["id"] = new_id
        
        with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
            json.dump(valid, f, indent=2, ensure_ascii=False)
        
        print(f"\nFinal: {len(valid)} products with real images")
        for cat in CAT_TERMS:
            c = len([p for p in valid if p["category"] == cat])
            print(f"  {cat}: {c}")
        return
    
    print(f"\nProcessing batch of {len(batch)} products...\n")
    
    for product in batch:
        pid = product["id"]
        name = product["name"]
        cat = product["category"]
        
        context = CAT_TERMS.get(cat, "")
        query = f"{name} {context}"
        
        # Search
        img_urls = search_bing(query, count=5)
        
        if not img_urls:
            print(f"  [{pid}] NO RESULTS: {name}")
            progress["failed"].append(pid)
            processed_ids.add(pid)
            progress["processed"] = list(processed_ids)
            save_progress(progress)
            continue
        
        # Filter unused
        available = [u for u in img_urls if u not in used_urls]
        
        local_images = []
        downloaded = 0
        
        for img_url in available[:4]:
            ext = ".jpg"
            local_fn = f"{pid}-{downloaded+1}{ext}"
            local_path = IMAGES_DIR / local_fn
            
            if download_one(img_url, str(local_path)):
                local_images.append(f"/images/products/{local_fn}")
                used_urls.add(img_url)
                downloaded += 1
                if downloaded >= 1:  # At least 1 image is enough
                    break
            else:
                if local_path.exists():
                    local_path.unlink()
        
        if downloaded == 0:
            print(f"  [{pid}] DOWNLOAD FAILED: {name}")
            progress["failed"].append(pid)
        else:
            # Also try to get 2 more images
            for img_url in available[downloaded:3]:
                ext = ".jpg"
                local_fn = f"{pid}-{downloaded+1}{ext}"
                local_path = IMAGES_DIR / local_fn
                if download_one(img_url, str(local_path)):
                    local_images.append(f"/images/products/{local_fn}")
                    used_urls.add(img_url)
                    downloaded += 1
                else:
                    if local_path.exists():
                        local_path.unlink()
            
            product["images"] = local_images
            print(f"  [{pid}] OK ({downloaded} imgs): {name}")
        
        processed_ids.add(pid)
        progress["processed"] = list(processed_ids)
        progress["used_urls"] = list(used_urls)
        save_progress(progress)
        
        time.sleep(0.8)
    
    # Save updated products
    with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
    
    print(f"\nBatch done. Processed: {len(processed_ids)}/{len(products)}")
    print(f"Failed so far: {len(failed_ids)}")
    print("Run again to continue with next batch.")

if __name__ == "__main__":
    main()
