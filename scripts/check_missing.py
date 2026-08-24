import json, os, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
d = json.load(open('src/lib/scraped_products.json', 'r', encoding='utf-8'))
missing = []
for p in d:
    for img in p['images']:
        path = 'public' + img
        if not os.path.exists(path):
            missing.append((p['id'], p['name'][:40], img))
print(f'Missing images: {len(missing)}')
for m in missing:
    print(f'  {m[0]}: {m[2]}')
# Also check total images on disk
imgs = [f for f in os.listdir('public/images/products') if f.endswith('.jpg')]
print(f'Total images on disk: {len(imgs)}')
print(f'Total products: {len(d)}')
