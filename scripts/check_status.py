import json, os
d = json.load(open('src/lib/scraped_products.json', 'r', encoding='utf-8'))
print(f'JSON products: {len(d)}')
p0 = d[0]
print(f'First: {p0["name"][:50]}')
print(f'First imgs: {p0["images"]}')
plast = d[-1]
print(f'Last: {plast["name"][:50]}')
print(f'Last imgs: {plast["images"]}')
imgs = [f for f in os.listdir('public/images/products') if f.endswith('.jpg')]
print(f'Images on disk: {len(imgs)}')
if imgs:
    print(f'Sample: {sorted(imgs)[:5]}')