"""Deep audit: check image uniqueness by file hash, verify image file sizes are real."""
import json
import hashlib
import os
from pathlib import Path
from collections import Counter

IMAGES_DIR = Path("public/images/products")
PRODUCTS_FILE = "src/lib/scraped_products.json"

data = json.load(open(PRODUCTS_FILE, encoding="utf-8"))

# 1. Hash every image file on disk
print("=" * 60)
print("1. Image file hash audit (detect same image, different filename)")
print("=" * 60)

file_hashes = {}
for f in sorted(IMAGES_DIR.glob("*.jpg")):
    content = f.read_bytes()
    h = hashlib.md5(content).hexdigest()
    file_hashes[str(f)] = h

# Group by hash
hash_groups = {}
for filepath, h in file_hashes.items():
    hash_groups.setdefault(h, []).append(filepath)

dup_hash_count = sum(1 for h, files in hash_groups.items() if len(files) > 1)
print(f"Total image files: {len(file_hashes)}")
print(f"Unique image hashes: {len(hash_groups)}")
print(f"Duplicate hash groups (same image, different file): {dup_hash_count}")

if dup_hash_count > 0:
    print("\nDuplicate images found:")
    for h, files in hash_groups.items():
        if len(files) > 1:
            # Find which products use these files
            product_ids = []
            for f in files:
                fname = Path(f).name
                for p in data:
                    for img in p["images"]:
                        if img.endswith(fname):
                            product_ids.append(f'{p["id"]}({p["name"][:20]})')
            print(f"  Hash {h[:8]}: {files}")
            print(f"    Used by: {product_ids}")

# 2. Check image file sizes (real images should be > 5KB)
print("\n" + "=" * 60)
print("2. Image file size audit")
print("=" * 60)
sizes = []
tiny_files = []
for f in sorted(IMAGES_DIR.glob("*.jpg")):
    sz = f.stat().st_size
    sizes.append(sz)
    if sz < 5000:
        tiny_files.append((f.name, sz))

print(f"Total files: {len(sizes)}")
print(f"Min size: {min(sizes):,} bytes")
print(f"Max size: {max(sizes):,} bytes")
print(f"Avg size: {sum(sizes)//len(sizes):,} bytes")
print(f"Files under 5KB (suspicious): {len(tiny_files)}")
for name, sz in tiny_files:
    print(f"  {name}: {sz} bytes")

# 3. Check product-to-image mapping
print("\n" + "=" * 60)
print("3. Product image mapping audit")
print("=" * 60)
all_product_images = []
for p in data:
    for img in p["images"]:
        all_product_images.append((p["id"], p["name"][:25], img))

# Check each product image file exists and is unique to that product
image_to_products = {}
for pid, pname, img in all_product_images:
    image_to_products.setdefault(img, []).append(pid)

shared_images = {k: v for k, v in image_to_products.items() if len(v) > 1}
print(f"Total product-image mappings: {len(all_product_images)}")
print(f"Unique image paths: {len(image_to_products)}")
print(f"Images shared by multiple products: {len(shared_images)}")

# 4. Spot check: show 10 random products with their image filenames
print("\n" + "=" * 60)
print("4. Spot check: 10 products with images")
print("=" * 60)
import random
random.seed(42)
sample = random.sample(data, min(10, len(data)))
for p in sample:
    print(f"  {p['id']} | {p['name'][:30]:30s} | {p['category'][:20]:20s} | imgs: {len(p['images'])} | {p['images'][0].split('/')[-1]}")

# 5. Category distribution
print("\n" + "=" * 60)
print("5. Final summary")
print("=" * 60)
cats = Counter(p["category"] for p in data)
for cat, count in sorted(cats.items()):
    print(f"  {cat}: {count}")
print(f"  TOTAL: {len(data)} products, {len(file_hashes)} image files")
