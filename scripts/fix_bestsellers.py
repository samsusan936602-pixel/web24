import json

data = json.load(open('src/lib/scraped_products.json', encoding='utf-8'))

# Set isBestSeller on first 5 products
for i, p in enumerate(data[:5], 1):
    p['isBestSeller'] = True
    print(f'Best seller: {p["id"]} {p["name"]}')

# Remove isBestSeller from rest
for p in data[5:]:
    p['isBestSeller'] = False

with open('src/lib/scraped_products.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
print('Saved.')
