import requests
from bs4 import BeautifulSoup
import json

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
}

queries = [
    ("maintenance-kits", "knife maintenance care kit leather"),
    ("sharpening-tools", "sharpening stone whetstone set"),
    ("storage-organization", "leather knife roll storage organizer"),
    ("display-collection", "wooden knife display stand shelf"),
    ("cleaning-tools", "cleaning brush microfiber cloth kit"),
    ("edc-lifestyle", "edc organizer pouch pocket carry"),
]

for cat, query in queries:
    url = f"https://www.ebay.com/sch/i.html?_nkw={query.replace(' ', '+')}"
    try:
        r = requests.get(url, headers=headers, timeout=15)
        soup = BeautifulSoup(r.text, 'html.parser')
        items = soup.find_all('div', class_='s-item')
        print(f"\n=== {cat}: {len(items)} items ===")
        for item in items[:2]:
            title = item.find('h3', class_='s-item__title')
            price = item.find('span', class_='s-item__price')
            img = item.find('img')
            link = item.find('a', class_='s-item__link')
            if title and price:
                print(f"  Title: {title.text[:70]}")
                print(f"  Price: {price.text}")
                if img:
                    src = img.get('src', '') or img.get('data-src', '')
                    print(f"  Img: {src[:100]}")
                if link:
                    print(f"  Link: {link['href'][:100]}")
    except Exception as e:
        print(f"{cat}: FAIL - {e}")
