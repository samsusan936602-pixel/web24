"""Check if product images in JSON match actual files on disk."""
import json, os, sys, io, hashlib
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

with open('src/lib/scraped_products.json', 'r', encoding='utf-8') as f:
    products = json.load(f)

# Check if all product images exist and match
mismatches = []
for p in products:
    for img in p['images']:
        path = 'public/' + img.lstrip('/')
        if not os.path.exists(path):
            mismatches.append((p['id'], p['name'][:40], img, 'MISSING'))
        else:
            # Check file hash to detect duplicates
            with open(path, 'rb') as f2:
                h = hashlib.md5(f2.read()).hexdigest()[:8]
            mismatches.append((p['id'], p['name'][:40], img, f'OK hash={h}'))

# Print results
print(f"Total products: {len(products)}")
print(f"Entries: {len(mismatches)}")

# Find duplicate hashes (same image used by multiple products)
hash_map = {}
for pid, name, img, status in mismatches:
    if 'hash=' in status:
        h = status.split('hash=')[1]
        if h not in hash_map:
            hash_map[h] = []
        hash_map[h].append((pid, name, img))

dupes = {h: v for h, v in hash_map.items() if len(v) > 1}
print(f"\nDuplicate images (same file content, different products): {len(dupes)}")
for h, items in list(dupes.items())[:10]:
    print(f"\n  Hash {h}:")
    for pid, name, img in items:
        print(f"    {pid}: {name} -> {img}")

# Check if JSON image path matches product ID
print(f"\n=== ID vs Image filename mismatch ===")
id_mismatches = 0
for p in products:
    expected_img = f"/images/products/{p['id']}-1.jpg"
    actual_img = p['images'][0] if p['images'] else ""
    if expected_img != actual_img:
        print(f"  {p['id']}: expected {expected_img}, got {actual_img}")
        id_mismatches += 1
if id_mismatches == 0:
    print("  All image filenames match product IDs")
else:
    print(f"  {id_mismatches} mismatches found")
