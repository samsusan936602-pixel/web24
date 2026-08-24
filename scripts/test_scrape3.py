import requests
from bs4 import BeautifulSoup
import json
import re

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
}

# 1. Use cn.bing.com to search for AliExpress product pages
print("=== cn.bing.com search for AliExpress products ===")
queries = [
    "site:aliexpress.com leather knife roll storage",
    "site:aliexpress.com knife maintenance care kit",
    "site:aliexpress.com sharpening stone whetstone set",
]

for q in queries:
    url = f"https://cn.bing.com/search?q={requests.utils.quote(q)}&count=10"
    try:
        r = requests.get(url, headers=headers, timeout=15)
        soup = BeautifulSoup(r.text, 'html.parser')
        # Get search result links
        results = soup.find_all('a', href=True)
        ali_links = []
        for a in results:
            href = a['href']
            if 'aliexpress.com/item/' in href or 'aliexpress.com/i/' in href:
                ali_links.append(href)
        print(f"\n  Query: {q}")
        print(f"  Status: {r.status_code}, AliExpress links: {len(ali_links)}")
        for l in ali_links[:3]:
            print(f"    {l[:120]}")
    except Exception as e:
        print(f"  FAIL: {e}")

# 2. Try accessing a direct AliExpress product page
print("\n=== AliExpress product page test ===")
# Use a known AliExpress item URL pattern
test_urls = [
    "https://www.aliexpress.com/item/1005006000000000.html",
]
# First, try to find real product URLs via bing
url = f"https://cn.bing.com/search?q={requests.utils.quote('site:aliexpress.com leather knife roll')}&count=5"
r = requests.get(url, headers=headers, timeout=15)
soup = BeautifulSoup(r.text, 'html.parser')
for a in soup.find_all('a', href=True):
    if 'aliexpress.com/item/' in a['href']:
        test_urls.append(a['href'])
        if len(test_urls) >= 3:
            break

for test_url in test_urls[:3]:
    try:
        r = requests.get(test_url, headers=headers, timeout=15, allow_redirects=True)
        print(f"\n  URL: {test_url[:80]}")
        print(f"  Status: {r.status_code}, Length: {len(r.text)}")
        
        # Look for embedded product data (AliExpress embeds JSON in script tags)
        soup = BeautifulSoup(r.text, 'html.parser')
        scripts = soup.find_all('script')
        for s in scripts:
            text = s.string or s.text or ''
            # AliExpress stores product data in window.__INITIAL_STATE__ or similar
            if 'productInfo' in text or 'imageList' in text or 'skuList' in text:
                print(f"  Found product data in script: {len(text)} chars")
                # Try to extract key fields
                for field in ['title', 'productTitle', 'imageList', 'skuList', 'specifications']:
                    if field in text:
                        idx = text.index(field)
                        print(f"    {field}: found at pos {idx}")
                break
        
        # Also check for images
        imgs = soup.find_all('img')
        product_imgs = [img for img in imgs if img.get('src', '').startswith('http') and 'ae-pic' in img.get('src', '')]
        print(f"  Product images: {len(product_imgs)}")
        if product_imgs:
            print(f"    First: {product_imgs[0].get('src', '')[:100]}")
    except Exception as e:
        print(f"  FAIL: {e}")
