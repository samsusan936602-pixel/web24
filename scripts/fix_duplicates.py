"""
Fix duplicate images: 
1. Remove same-product duplicates (where -1.jpg == -2.jpg)
2. For cross-product duplicates, re-scrape unique images
3. Remove tiny/corrupt files (< 5KB)
4. Update product JSON
"""
import json
import hashlib
import os
import time
import requests
from bs4 import BeautifulSoup
from pathlib import Path
from urllib.parse import quote
from collections import defaultdict

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "public" / "images" / "products"
PRODUCTS_FILE = PROJECT_ROOT / "src" / "lib" / "scraped_products.json"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
}
SESSION = requests.Session()
SESSION.headers.update(HEADERS)

CAT_TERMS = {
    "maintenance-kits": "knife care maintenance kit leather oil applicator",
    "sharpening-tools": "sharpening stone whetstone angle guide honing",
    "storage-organization": "leather knife roll storage organizer drawer",
    "display-collection": "wooden knife display stand shelf collector",
    "cleaning-tools": "cleaning brush microfiber cloth kit detail",
    "edc-lifestyle": "edc organizer pouch pocket carry wallet",
}

def file_hash(filepath):
    return hashlib.md5(Path(filepath).read_bytes()).hexdigest()

def search_bing(query, count=8):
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
        resp = SESSION.get(url, timeout=15, stream=True, allow_redirects=True)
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
        if len(content) < 5000:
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
    with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
        products = json.load(f)

    # Step 1: Build hash map of all existing image files
    print("Step 1: Building hash map of existing images...")
    existing_hashes = {}  # hash -> filepath
    for f in IMAGES_DIR.glob("*.jpg"):
        h = file_hash(f)
        existing_hashes[str(f)] = h

    # Step 2: Identify same-product duplicates and tiny files
    print("\nStep 2: Cleaning same-product duplicates and tiny files...")
    for p in products:
        unique_imgs = []
        seen_hashes = set()
        removed_any = False
        
        for img_path in p["images"]:
            local_file = IMAGES_DIR / img_path.split("/")[-1]
            if not local_file.exists():
                print(f"  SKIP (missing): {p['id']} {img_path}")
                continue
            
            sz = local_file.stat().st_size
            if sz < 5000:
                print(f"  REMOVE (tiny {sz}B): {p['id']} {img_path}")
                local_file.unlink()
                removed_any = True
                continue
            
            h = file_hash(local_file)
            if h in seen_hashes:
                print(f"  REMOVE (dup in product): {p['id']} {img_path}")
                local_file.unlink()
                removed_any = True
                continue
            
            seen_hashes.add(h)
            unique_imgs.append(img_path)
        
        if removed_any or len(unique_imgs) != len(p["images"]):
            p["images"] = unique_imgs

    # Step 3: Identify cross-product duplicates
    print("\nStep 3: Finding cross-product duplicates...")
    # Rebuild hash map after cleanup
    product_by_hash = {}  # hash -> list of (product_id, image_path, local_file)
    for p in products:
        for img_path in p["images"]:
            local_file = IMAGES_DIR / img_path.split("/")[-1]
            if local_file.exists():
                h = file_hash(local_file)
                product_by_hash.setdefault(h, []).append((p["id"], img_path, str(local_file)))

    # Find which products need new images
    cross_dupes = {}
    for h, entries in product_by_hash.items():
        if len(entries) > 1:
            # Keep the first product's image, flag the rest
            keeper = entries[0]
            for pid, img_path, local_file in entries[1:]:
                if pid not in cross_dupes:
                    cross_dupes[pid] = []
                cross_dupes[pid].append((img_path, local_file, h))

    print(f"Products with cross-product duplicate images: {len(cross_dupes)}")
    for pid, dupes in cross_dupes.items():
        product = next(p for p in products if p["id"] == pid)
        print(f"  {pid} {product['name'][:30]}: {len(dupes)} duplicate image(s)")

    # Step 4: Re-scrape unique images for affected products
    print("\nStep 4: Re-scraping unique images for affected products...")
    
    # Build set of all existing unique hashes (that we want to keep)
    kept_hashes = set()
    for p in products:
        for img_path in p["images"]:
            local_file = IMAGES_DIR / img_path.split("/")[-1]
            if local_file.exists():
                kept_hashes.add(file_hash(local_file))

    fixed_count = 0
    for pid, dupes in cross_dupes.items():
        product = next(p for p in products if p["id"] == pid)
        name = product["name"]
        category = product["category"]
        
        # For each duplicate image, try to find a replacement
        for dup_img_path, dup_local_file, dup_hash in dupes:
            # Delete the duplicate file
            if os.path.exists(dup_local_file):
                os.remove(dup_local_file)
            
            # Search with more specific query to get different results
            context = CAT_TERMS.get(category, "")
            # Add product-specific terms to differentiate
            extra_terms = name.lower()
            # Remove common words
            for w in ["premium", "deluxe", "pro", "kit", "set", "compact", "travel"]:
                extra_terms = extra_terms.replace(w, "")
            query = f"{extra_terms.strip()} {context} product photo"
            
            print(f"  [{pid}] Searching: {query[:60]}...")
            img_urls = search_bing(query, count=10)
            
            found_replacement = False
            for img_url in img_urls:
                # Try to download
                tmp_path = IMAGES_DIR / f"{pid}_tmp.jpg"
                if download_one(img_url, str(tmp_path)):
                    new_hash = file_hash(tmp_path)
                    if new_hash not in kept_hashes:
                        # Unique! Rename to replace the deleted file
                        new_filename = dup_img_path.split("/")[-1]
                        new_path = IMAGES_DIR / new_filename
                        tmp_path.rename(new_path)
                        kept_hashes.add(new_hash)
                        print(f"    OK: Replaced with unique image ({new_path.stat().st_size:,} bytes)")
                        found_replacement = True
                        break
                    else:
                        tmp_path.unlink()
                else:
                    if tmp_path.exists():
                        tmp_path.unlink()
            
            if not found_replacement:
                # Remove this image from the product's image list
                print(f"    FAILED: Could not find unique replacement, removing image")
                product["images"] = [img for img in product["images"] if img != dup_img_path]
            
            time.sleep(1.0)
        
        fixed_count += 1

    # Step 5: Remove products with no images left
    print("\nStep 5: Removing products with no images...")
    before_count = len(products)
    products = [p for p in products if p["images"] and len(p["images"]) > 0]
    removed = before_count - len(products)
    print(f"Removed {removed} products with no images")

    # Step 6: Renumber sequentially
    print("\nStep 6: Renumbering...")
    TMP_DIR = IMAGES_DIR / "_tmp"
    TMP_DIR.mkdir(exist_ok=True)
    
    for i, product in enumerate(products, 1):
        new_id = f"p{i:03d}"
        old_id = product["id"]
        new_images = []
        for j, img_path in enumerate(product["images"], 1):
            old_fn = img_path.split("/")[-1]
            new_fn = f"{new_id}-{j}.jpg"
            old_file = IMAGES_DIR / old_fn
            tmp_file = TMP_DIR / new_fn
            if old_file.exists():
                old_file.rename(tmp_file)
            new_images.append(f"/images/products/{new_fn}")
        product["id"] = new_id
        product["images"] = new_images

    # Clean old files and move back
    for f in IMAGES_DIR.glob("p*.jpg"):
        f.unlink()
    for f in TMP_DIR.glob("*.jpg"):
        f.rename(IMAGES_DIR / f.name)
    TMP_DIR.rmdir()

    # Save
    with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
        json.dump(products, f, indent=2, ensure_ascii=False)

    # Final summary
    print(f"\n{'='*60}")
    print(f"FINAL: {len(products)} products")
    from collections import Counter
    cats = Counter(p["category"] for p in products)
    for cat in ["maintenance-kits", "sharpening-tools", "storage-organization",
                "display-collection", "cleaning-tools", "edc-lifestyle"]:
        print(f"  {cat}: {cats.get(cat, 0)}")
    
    image_count = len(list(IMAGES_DIR.glob("*.jpg")))
    print(f"  Total image files: {image_count}")

if __name__ == "__main__":
    main()
