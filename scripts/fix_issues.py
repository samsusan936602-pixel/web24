import json

data = json.load(open('src/lib/scraped_products.json', encoding='utf-8'))

# Fix 1: p003 missing p003-1.jpg — remove missing image ref
for p in data:
    if p['id'] == 'p003':
        p['images'] = [img for img in p['images'] if img != '/images/products/p003-1.jpg']
        print('Fixed p003 images:', p['images'])

# Fix 2: duplicate slug for p121
for p in data:
    if p['id'] == 'p121' and p['slug'] == 'canvas-pocket-roll':
        p['slug'] = 'canvas-pocket-roll-deluxe'
        print('Fixed p121 slug:', p['slug'])

# Save
with open('src/lib/scraped_products.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
print('Saved.')
