import requests
from bs4 import BeautifulSoup
import json
import re

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
}

# Test eBay - check what we actually get back
r = requests.get('https://www.ebay.com/sch/i.html?_nkw=leather+knife+roll', headers=headers, timeout=15)
print(f"eBay status: {r.status_code}, length: {len(r.text)}")

soup = BeautifulSoup(r.text, 'html.parser')

# Check various possible item containers
for cls in ['s-item', 'srp-results', 'x-item', 'item', 'listing']:
    found = soup.find_all(class_=cls)
    if found:
        print(f"  class={cls}: {len(found)} elements")

# Check for any product links
all_links = soup.find_all('a', href=True)
ebay_item_links = [a for a in all_links if '/itm/' in a.get('href', '')]
print(f"  /itm/ links: {len(ebay_item_links)}")

# Print a sample of the HTML to understand structure
items = soup.find_all('li', class_='s-item') or soup.find_all('div', class_='s-item')
if not items:
    # Try finding by data attributes
    items = soup.find_all(attrs={'data-testid': True})
    print(f"  data-testid elements: {len(items)}")
    
    # Try finding li elements with s-item
    items = soup.select('li.s-item, div.s-item, li[data-viewport]')
    print(f"  CSS select: {len(items)}")

# Maybe eBay uses different structure now - look for any product-like elements
if not items and ebay_item_links:
    print("  Found item links, examining first:")
    link = ebay_item_links[0]
    # Get parent containers
    parent = link.parent
    while parent and parent.name != 'body':
        if parent.get('class'):
            print(f"    Parent: <{parent.name} class='{parent.get('class')}'>")
        parent = parent.parent
    print(f"  Link text: {link.text[:80]}")
    print(f"  Link href: {link['href'][:100]}")

# Also try AliExpress search API
print("\n--- AliExpress ---")
try:
    # AliExpress uses a frontend API
    api_url = "https://www.aliexpress.com/gw/pc-search/search"
    params = {
        'SearchText': 'leather knife roll storage',
        'page': '1',
        'pageSize': '10',
    }
    r2 = requests.get(api_url, params=params, headers=headers, timeout=15)
    print(f"AliExpress API: {r2.status_code}, length: {len(r2.text)}")
    # Try to parse JSON
    try:
        data = r2.json()
        print(f"  JSON keys: {list(data.keys())[:10] if isinstance(data, dict) else 'not dict'}")
        if 'resultList' in data:
            print(f"  Results: {len(data['resultList'])}")
    except:
        print(f"  Not JSON, first 200 chars: {r2.text[:200]}")
except Exception as e:
    print(f"  AliExpress API FAIL: {e}")

# Try AliExpress regular search page
try:
    r3 = requests.get('https://www.aliexpress.com/wholesale?SearchText=leather+knife+roll', headers=headers, timeout=15)
    print(f"\nAliExpress search page: {r3.status_code}, length: {len(r3.text)}")
    # Look for product data in script tags
    soup3 = BeautifulSoup(r3.text, 'html.parser')
    scripts = soup3.find_all('script')
    for s in scripts:
        text = s.string or ''
        if 'productId' in text or 'product_id' in text:
            print(f"  Found product data in script: {len(text)} chars")
            # Extract first few product IDs
            ids = re.findall(r'"productId":(\d+)', text)
            print(f"  Product IDs: {ids[:5]}")
            break
except Exception as e:
    print(f"  AliExpress page FAIL: {e}")
