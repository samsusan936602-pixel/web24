import json, os

data = json.load(open('src/lib/scraped_products.json', encoding='utf-8'))

# 1. Check every image file exists
missing = []
for p in data:
    for img in p['images']:
        fp = 'public' + img
        if not os.path.exists(fp):
            missing.append((p['id'], p['name'], img))
print(f'Missing image files: {len(missing)}')
for m in missing:
    print(f'  {m[0]} {m[1]} -> {m[2]}')

# 2. Check for duplicate images (same file used by multiple products)
all_imgs = {}
for p in data:
    for img in p['images']:
        all_imgs.setdefault(img, []).append(p['id'])
dupes = {k: v for k, v in all_imgs.items() if len(v) > 1}
print(f'Duplicate images (same file, multiple products): {len(dupes)}')
for k, v in list(dupes.items())[:10]:
    print(f'  {k}: {v}')

# 3. Check product slugs are unique
slugs = {}
for p in data:
    slugs.setdefault(p['slug'], []).append(p['id'])
dupe_slugs = {k: v for k, v in slugs.items() if len(v) > 1}
print(f'Duplicate slugs: {len(dupe_slugs)}')
for k, v in dupe_slugs.items():
    print(f'  {k}: {v}')

# 4. Check all categories valid
valid_cats = {'maintenance-kits', 'sharpening-tools', 'storage-organization', 'display-collection', 'cleaning-tools', 'edc-lifestyle'}
bad_cats = [p['id'] for p in data if p['category'] not in valid_cats]
print(f'Invalid categories: {len(bad_cats)} {bad_cats}')

# 5. Check required fields
missing_fields = []
for p in data:
    for field in ['id', 'slug', 'name', 'category', 'price', 'description', 'images', 'rating', 'reviewCount']:
        if field not in p:
            missing_fields.append((p.get('id', '?'), field))
print(f'Missing required fields: {len(missing_fields)}')
for m in missing_fields:
    print(f'  {m[0]}: {m[1]}')

# 6. Check price issues
price_issues = []
for p in data:
    if p['price'] <= 0:
        price_issues.append((p['id'], p['name'], 'price <= 0'))
    cap = p.get('compareAtPrice')
    if cap and cap <= p['price']:
        price_issues.append((p['id'], p['name'], f'compareAt {cap} <= price {p["price"]}'))
print(f'Price issues: {len(price_issues)}')
for pi in price_issues[:10]:
    print(f'  {pi}')

# 7. Check each product has at least 1 image
no_images = [p['id'] for p in data if not p.get('images') or len(p['images']) == 0]
print(f'Products with no images: {len(no_images)} {no_images}')

# 8. Count images per product
img_counts = {}
for p in data:
    n = len(p['images'])
    img_counts[n] = img_counts.get(n, 0) + 1
print(f'Image count distribution: {dict(sorted(img_counts.items()))}')

# 9. Check for any http URLs (should all be local)
http_imgs = []
for p in data:
    for img in p['images']:
        if img.startswith('http'):
            http_imgs.append((p['id'], img))
print(f'Non-local (http) image URLs: {len(http_imgs)}')
for h in http_imgs[:5]:
    print(f'  {h[0]}: {h[1][:80]}')

print(f'\nTotal products: {len(data)}')
