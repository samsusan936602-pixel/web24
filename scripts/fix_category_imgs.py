"""Fix category images to match their actual category content."""
import json, shutil, os, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

with open('src/lib/scraped_products.json', 'r', encoding='utf-8') as f:
    products = json.load(f)

# For each category, find the best matching product image
# based on keywords in product name
CATEGORY_MATCH = {
    'maintenance-kits': ['oil', 'conditioner', 'care kit', 'wax', 'balm', 'leather care', 'polish', 'treatment', 'finish', 'dye', 'soap', 'applicator', 'restorer'],
    'sharpening-tools': ['sharpen', 'whetstone', 'stone', 'strop', 'honing', 'ceramic', 'sharpener', 'diamond', 'turnbox', 'precision'],
    'storage-organization': ['roll', 'organizer', 'storage', 'case', 'pouch', 'tray', 'holder', 'wallet', 'backpack', 'bag', 'caddy', 'folio'],
    'display-collection': ['display', 'stand', 'showcase', 'shelf', 'rack', 'mount', 'frame', 'tray', 'holder', 'caddy', 'block', 'pad'],
    'cleaning-tools': ['microfiber', 'cloth', 'brush', 'wipe', 'towel', 'sponge', 'pad', 'block', 'mitt', 'cleaning'],
    'edc-lifestyle': ['edc', 'pocket', 'carry', 'organizer', 'pouch', 'wallet', 'key', 'gear', 'tool', 'knife', 'pen', 'clip', 'bundle', 'card'],
}

os.makedirs('public/images/categories', exist_ok=True)

for cat, keywords in CATEGORY_MATCH.items():
    cat_products = [p for p in products if p['category'] == cat]
    
    # Score each product by keyword matches
    best_product = None
    best_score = 0
    for p in cat_products:
        name_lower = p['name'].lower()
        score = sum(1 for kw in keywords if kw in name_lower)
        if score > best_score:
            best_score = score
            best_product = p
    
    # If no keyword match, use first product in category
    if not best_product and cat_products:
        best_product = cat_products[0]
    
    if best_product:
        src_img = best_product['images'][0]  # e.g. /images/products/p046-1.jpg
        src_path = 'public' + src_img
        dest_path = f'public/images/categories/{cat}.jpg'
        
        # Also update cat-*.jpg used by CategoryGrid
        cat_short = cat.replace('-kits', '').replace('-tools', '').replace('-organization', '').replace('-collection', '').replace('-lifestyle', '')
        dest_short = f'public/images/cat-{cat_short}.jpg'
        
        if os.path.exists(src_path):
            shutil.copy2(src_path, dest_path)
            shutil.copy2(src_path, dest_short)
            safe_name = best_product['name'][:50].encode('ascii', 'replace').decode('ascii')
            print(f'{cat}: {safe_name} (score={best_score}) -> {dest_path} + {dest_short}')
        else:
            print(f'{cat}: SOURCE MISSING {src_path}')
    else:
        print(f'{cat}: NO PRODUCTS FOUND')

print('\nDone!')
