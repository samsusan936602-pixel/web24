"""
Test cn.bing.com image search — extract image URLs + source page URLs + titles.
"""
import requests
from bs4 import BeautifulSoup
import json
from urllib.parse import quote

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
}

queries = [
    ("maintenance-kits", "leather knife care maintenance kit"),
    ("sharpening-tools", "whetstone sharpening stone set"),
    ("storage-organization", "leather knife roll storage organizer"),
    ("display-collection", "wooden knife display stand collector"),
    ("cleaning-tools", "microfiber cleaning cloth brush kit"),
    ("edc-lifestyle", "edc organizer pouch pocket carry"),
]

for cat, query in queries:
    url = f"https://cn.bing.com/images/search?q={quote(query)}&form=IRFLTR&qft=+filterui:photo-photo&count=10"
    try:
        r = requests.get(url, headers=headers, timeout=15)
        soup = BeautifulSoup(r.text, 'html.parser')
        results = []
        for a in soup.find_all('a', class_='iusc'):
            m = a.get('m')
            if m:
                try:
                    data = json.loads(m)
                    img_url = data.get('murl', '')
                    page_url = data.get('purl', '')
                    title = data.get('t', '')
                    if img_url and img_url.startswith('http'):
                        results.append({
                            'img': img_url,
                            'page': page_url,
                            'title': title,
                        })
                except:
                    continue
        print(f"\n=== {cat}: {len(results)} results ===")
        for r in results[:3]:
            print(f"  title: {r['title'][:70]}")
            print(f"  img:   {r['img'][:80]}")
            print(f"  page:  {r['page'][:80]}")
            print()
    except Exception as e:
        print(f"{cat}: FAIL - {e}")
