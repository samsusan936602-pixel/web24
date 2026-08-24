"""Check all images: find missing, small, or placeholder images."""
import os, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

# 1. Check category images
print("=== Category images (referenced in data.ts) ===")
cats = ['maintenance-kits','sharpening-tools','storage-organization','display-collection','cleaning-tools','edc-lifestyle']
for c in cats:
    path = f'public/images/categories/{c}.jpg'
    exists = os.path.exists(path)
    size = os.path.getsize(path) // 1024 if exists else 0
    print(f"  {c}.jpg: {'OK' if exists else 'MISSING'} ({size}KB)")

# 2. Check display images
print("\n=== Display images ===")
others = ['hero-bg.jpg','about-hero.jpg','brand-story.jpg',
          'cat-maintenance.jpg','cat-sharpening.jpg','cat-storage.jpg',
          'cat-display.jpg','cat-cleaning.jpg','cat-edc.jpg',
          'bundle-starter.jpg','bundle-premium.jpg','bundle-travel.jpg']
for o in others:
    path = f'public/images/{o}'
    exists = os.path.exists(path)
    size = os.path.getsize(path) // 1024 if exists else 0
    print(f"  {o}: {'OK' if exists else 'MISSING'} ({size}KB)")

# 3. Check blog images
print("\n=== Blog images ===")
for i in range(1, 7):
    path = f'public/images/blog/blog-{i}.jpg'
    exists = os.path.exists(path)
    size = os.path.getsize(path) // 1024 if exists else 0
    print(f"  blog-{i}.jpg: {'OK' if exists else 'MISSING'} ({size}KB)")

# 4. Check for SVG files
print("\n=== SVG files in public/ ===")
svg_count = 0
for root, dirs, files in os.walk('public'):
    for f in files:
        if f.endswith('.svg'):
            print(f"  {os.path.join(root, f)}")
            svg_count += 1
if svg_count == 0:
    print("  None found")

# 5. Check product image sizes
print("\n=== Product image size distribution ===")
sizes = []
small_files = []
for f in sorted(os.listdir('public/images/products')):
    if f.endswith('.jpg'):
        s = os.path.getsize(f'public/images/products/{f}')
        sizes.append((f, s))
        if s < 5000:
            small_files.append((f, s))

if sizes:
    print(f"  Count: {len(sizes)}")
    print(f"  Min: {min(s for _,s in sizes)//1024}KB, Max: {max(s for _,s in sizes)//1024}KB, Avg: {sum(s for _,s in sizes)//len(sizes)//1024}KB")
    if small_files:
        print(f"  Small (<5KB, possible placeholders): {len(small_files)}")
        for f, s in small_files[:10]:
            print(f"    {f}: {s//1024}KB")
    else:
        print("  No small images found")

# 6. Check for CSS background without real images
print("\n=== Files referencing /images/categories/ ===")
import json
with open('src/lib/scraped_products.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
print(f"  Products: {len(data)}")
print(f"  All images start with /images/products/: {all(p['images'][0].startswith('/images/products/') for p in data)}")
