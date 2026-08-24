import json

d = json.load(open('src/lib/scraped_products.json', 'r', encoding='utf-8'))

print("=== DATA QUALITY CHECK ===")

# Special characters in names
specials = []
for p in d:
    for ch in ['\u2122', '\u00ae', '\u00bf', '\u2120']:
        if ch in p['name']:
            specials.append((p['id'], p['name'][:60], hex(ord(ch))))
if specials:
    print(f"Special chars in {len(specials)} products:")
    for sid, name, ch in specials[:10]:
        safe_name = name.encode("ascii", "replace").decode("ascii")
    print(f"  {sid}: {safe_name} (char {ch})")
else:
    print("No special chars found")

# Missing/short descriptions
short_desc = [(p['id'], p['name'][:40], len(p.get('description',''))) for p in d if len(p.get('description','')) < 20]
if short_desc:
    print(f"\nShort descriptions: {len(short_desc)}")
    for sid, name, length in short_desc[:5]:
        print(f"  {sid}: {name} (desc len={length})")

# Price issues
price_issues = [(p['id'], p['price'], p['name'][:40]) for p in d if p['price'] < 10 or p['price'] > 500]
if price_issues:
    print(f"\nPrice issues: {len(price_issues)}")
    for sid, price, name in price_issues[:5]:
        print(f"  {sid}: ${price} {name}")

# No variants
no_vars = [p['id'] for p in d if not p.get('variants')]
print(f"\nNo variants: {len(no_vars)} products")

# Categories
cats = {}
for p in d:
    cats[p['category']] = cats.get(p['category'], 0) + 1
print(f"\nCategories: {cats}")

# Check display-collection (SafariLand = tactical gear, violates brand policy)
print("\n=== DISPLAY-COLLECTION PRODUCTS ===")
for p in d:
    if p['category'] == 'display-collection':
        print(f"  {p['id']}: {p['name'][:50]} | ${p['price']}")

# Check cleaning-tools (ChemicalGuys = car care, not knife/EDC)
print("\n=== CLEANING-TOOLS PRODUCTS ===")
for p in d:
    if p['category'] == 'cleaning-tools':
        print(f"  {p['id']}: {p['name'][:50]} | ${p['price']}")

# Check maintenance-kits
print("\n=== MAINTENANCE-KITS PRODUCTS ===")
for p in d:
    if p['category'] == 'maintenance-kits':
        print(f"  {p['id']}: {p['name'][:50]} | ${p['price']}")

# Brand policy violations
print("\n=== BRAND POLICY CHECK ===")
violations = []
bad_words = ['tactical', 'weapon', 'self defense', 'magazine', 'holster', 'baton', 'mace', 'spray', 'oc spray', 'holster', 'concealment', 'tactical holster', 'magazine pouch']
for p in d:
    text = (p['name'] + ' ' + p.get('description', '')).lower()
    for bw in bad_words:
        if bw in text:
            violations.append((p['id'], p['name'][:50], p['category'], bw))
            break
if violations:
    print(f"Found {len(violations)} potential brand policy violations:")
    for v in violations[:15]:
        print(f"  {v[0]}: {v[1]} | cat={v[2]} | keyword={v[3]}")
else:
    print("No brand policy violations found")
