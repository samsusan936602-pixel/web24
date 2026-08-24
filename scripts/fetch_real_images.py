"""
EdgeCraft Real Product Image Scraper
Searches Bing Images for real product photos, downloads unique images per product.
Products without downloadable images are removed.
"""
import requests
from bs4 import BeautifulSoup
import json
import os
import time
import re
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
    "Referer": "https://www.bing.com/",
}

# Search queries for each product — maps product slug to search terms
def build_search_query(name: str, category: str) -> str:
    """Build a search query for Bing Image Search."""
    # Remove generic words and add specific context
    clean_name = name.lower()
    cat_context = {
        "maintenance-kits": "knife maintenance care kit leather",
        "sharpening-tools": "sharpening stone whetstone tool",
        "storage-organization": "leather roll storage organizer drawer",
        "display-collection": "wooden display stand shelf collector",
        "cleaning-tools": "cleaning brush microfiber cloth kit",
        "edc-lifestyle": "edc organizer pouch pocket carry",
    }
    context = cat_context.get(category, "")
    return f"{clean_name} {context}"

def get_bing_images(query: str, count: int = 3) -> list:
    """Search Bing Images and return list of image URLs."""
    encoded_query = quote(query)
    url = f"https://www.bing.com/images/search?q={encoded_query}&qft=+filterui:photo-photo&form=IRFLTR"
    
    try:
        response = requests.get(url, headers=HEADERS, timeout=30)
        response.raise_for_status()
    except Exception as e:
        print(f"  Search failed for '{query}': {e}")
        return []
    
    soup = BeautifulSoup(response.text, "html.parser")
    images = []
    
    # Method 1: Extract from iusc anchors with 'm' attribute (JSON with murl)
    for a_tag in soup.find_all("a", class_="iusc"):
        m_attr = a_tag.get("m")
        if m_attr:
            try:
                data = json.loads(m_attr)
                img_url = data.get("murl", "")
                if img_url and img_url.startswith("http"):
                    # Filter out tiny thumbnails and favicons
                    if "favicon" not in img_url and "icon" not in img_url:
                        images.append(img_url)
            except (json.JSONDecodeError, ValueError):
                continue
    
    # Method 2: Fallback - extract from img tags with class mimg
    if len(images) < count:
        for img_tag in soup.find_all("img", class_="mimg"):
            src = img_tag.get("src") or img_tag.get("data-src")
            if src and src.startswith("http") and "favicon" not in src:
                if src not in images:
                    images.append(src)
    
    # Method 3: Fallback - look for data-src in lazy loaded images
    if len(images) < count:
        for img_tag in soup.find_all("img"):
            src = img_tag.get("data-src") or img_tag.get("src")
            if src and src.startswith("http") and "th?id=OIP" in src:
                full_url = "https://www.bing.com" + src if src.startswith("/") else src
                if full_url not in images:
                    images.append(full_url)
    
    return images[:count]

def download_image(url: str, filepath: str) -> bool:
    """Download an image and validate it's a real image file."""
    try:
        # Handle Bing thumbnail URLs that need conversion
        if "th?id=OIP" in url and url.startswith("http"):
            # These are Bing thumbnail redirects, try to get full size
            if "www.bing.com" not in url:
                url = "https://www.bing.com" + url
        
        response = requests.get(url, headers=HEADERS, timeout=30, stream=True, allow_redirects=True)
        response.raise_for_status()
        
        content_type = response.headers.get("content-type", "")
        if "image" not in content_type and "octet-stream" not in content_type:
            print(f"  Not an image: {content_type}")
            return False
        
        # Read the content
        content = b""
        for chunk in response.iter_content(chunk_size=8192):
            content += chunk
        
        # Validate minimum size (at least 5KB to filter out tiny placeholder images)
        if len(content) < 5000:
            print(f"  Image too small: {len(content)} bytes")
            return False
        
        # Check for image magic bytes
        if not (content[:4] == b'\xff\xd8\xff\xe0' or  # JPEG
                content[:4] == b'\xff\xd8\xff\xe1' or  # JPEG EXIF
                content[:8] == b'\x89PNG\r\n\x1a\n' or  # PNG
                content[:6] == b'GIF89a' or
                content[:6] == b'GIF87a' or
                content[:4] == b'RIFF' and content[8:12] == b'WEBP'):
            print(f"  Invalid image format")
            return False
        
        with open(filepath, "wb") as f:
            f.write(content)
        return True
        
    except Exception as e:
        print(f"  Download failed: {e}")
        return False

def main():
    # Load existing product data
    products_path = DATA_DIR / "scraped_products.json"
    with open(products_path, "r", encoding="utf-8") as f:
        products = json.load(f)
    
    print(f"Loaded {len(products)} products")
    print(f"Need real images for each product\n")
    
    valid_products = []
    used_image_urls = set()  # Track used URLs to prevent reuse
    failed_count = 0
    
    for idx, product in enumerate(products, 1):
        pid = product["id"]
        name = product["name"]
        category = product["category"]
        
        print(f"\n[{idx}/{len(products)}] Processing: {name} ({category})")
        
        # Build search query
        query = build_search_query(name, category)
        print(f"  Searching: {query}")
        
        # Get image URLs from Bing
        image_urls = get_bing_images(query, count=5)
        
        if not image_urls:
            print(f"  No images found — product will be removed")
            failed_count += 1
            continue
        
        # Download images (try to get at least 1, prefer 3)
        local_images = []
        downloaded = 0
        for img_url in image_urls:
            if img_url in used_image_urls:
                print(f"  Skipping reused URL")
                continue
            
            ext = ".jpg"
            local_filename = f"{pid}-{downloaded+1}{ext}"
            local_path = IMAGES_DIR / local_filename
            
            print(f"  Downloading: {local_filename}")
            if download_image(img_url, str(local_path)):
                local_images.append(f"/images/products/{local_filename}")
                used_image_urls.add(img_url)
                downloaded += 1
                if downloaded >= 3:
                    break
            else:
                # Clean up failed download
                if local_path.exists():
                    local_path.unlink()
        
        if downloaded == 0:
            print(f"  No images downloaded — product will be removed")
            failed_count += 1
            # Clean up any partial files
            for f in IMAGES_DIR.glob(f"{pid}-*"):
                f.unlink()
            continue
        
        # Update product with real local images
        product["images"] = local_images
        valid_products.append(product)
        print(f"  Success: {downloaded} image(s) downloaded")
        
        # Be polite to Bing
        time.sleep(1.5)
    
    # Renumber products sequentially
    for i, product in enumerate(valid_products, 1):
        old_id = product["id"]
        new_id = f"p{i:03d}"
        if old_id != new_id:
            # Rename image files
            for j, img_path in enumerate(product["images"], 1):
                old_filename = img_path.split("/")[-1]
                new_filename = f"{new_id}-{j}.jpg"
                old_file = IMAGES_DIR / old_filename
                new_file = IMAGES_DIR / new_filename
                if old_file.exists():
                    old_file.rename(new_file)
                product["images"][j-1] = f"/images/products/{new_filename}"
            product["id"] = new_id
    
    # Save updated product data
    with open(products_path, "w", encoding="utf-8") as f:
        json.dump(valid_products, f, indent=2, ensure_ascii=False)
    
    print(f"\n{'='*60}")
    print(f"RESULTS")
    print(f"{'='*60}")
    print(f"Total products: {len(valid_products)} (removed {failed_count})")
    print(f"Unique images downloaded: {len(used_image_urls)}")
    
    # Category summary
    for cat in ["maintenance-kits", "sharpening-tools", "storage-organization", 
                "display-collection", "cleaning-tools", "edc-lifestyle"]:
        count = len([p for p in valid_products if p["category"] == cat])
        print(f"  {cat}: {count} products")
    
    # Count actual image files
    image_files = list(IMAGES_DIR.glob("*.jpg"))
    print(f"\nImage files on disk: {len(image_files)}")

if __name__ == "__main__":
    main()
