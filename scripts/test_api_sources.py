"""Test AliExpress, Shopee, DHgate, and other accessible e-commerce APIs."""
import requests
from bs4 import BeautifulSoup
import json
import re

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}

json_headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "en-US,en;q=0.9",
    "Content-Type": "application/json",
}

tests = [
    # 1. AliExpress mobile API (less protected)
    ("AliExpress Mobile Search", "https://api.aliexpress.com/router"),
    ("AliExpress Search HTML", "https://www.aliexpress.com/wholesale?SearchText=leather+knife+roll"),

    # 2. DHgate - Chinese wholesale, usually accessible
    ("DHgate Search", "https://www.dhgate.com/wholesale/search.do?act=search&searchkey=leather+knife+roll"),
    ("DHgate JSON API", "https://www.dhgate.com/prodsearch/ajax/search.do?searchkey=knife+roll&page=1&pagesize=5"),

    # 3. Shopee - Southeast Asian e-commerce
    ("Shopee Search", "https://shopee.com/api/v4/search/search_items?by=price&keyword=knife+roll&limit=5&newest=0&order=desc&page_type=search"),

    # 4. Made-in-China.com - B2B platform
    ("MadeInChina", "https://www.made-in-china.com/products-search/hot-china-products/Knife_Roll.html"),

    # 5. Banggood
    ("Banggood", "https://www.banggood.com/search/leather-knife-roll.html"),

    # 6. GearBest
    ("GearBest", "https://www.gearbest.com/search/keyword/leather-knife-roll/"),

    # 7. FastTech
    ("FastTech", "https://www.fasttech.com/search?keyword=knife+roll"),

    # 8. Shopify stores (expose products.json)
    ("KnifeCenter JSON", "https://www.knifecenter.com/products.json?limit=5"),
    ("KnifeDepot JSON", "https://www.knifedepot.com/products.json?limit=5"),
    ("GPKnives JSON", "https://www.gpknives.com/products.json?limit=5"),
    ("BladeHQ JSON", "https://www.bladehq.com/products.json?limit=5"),
    ("KnivesShipFree JSON", "https://www.knivesshipfree.com/products.json?limit=5"),
    ("BladeOps JSON", "https://www.bladeops.com/products.json?limit=5"),
    ("KnifeWorks JSON", "https://www.knifeworks.com/products.json?limit=5"),
    ("DangoProducts JSON", "https://www.dangoproducts.com/products.json?limit=5"),
    ("QuietCarry JSON", "https://www.quietcarry.com/products.json?limit=5"),
    ("BigIDesign JSON", "https://www.bigidesign.com/products.json?limit=5"),
    ("TandyLeather JSON", "https://www.tandyleather.com/products.json?limit=5"),
    ("SharpeningSupplies JSON", "https://www.sharpeningsupplies.com/products.json?limit=5"),
    ("KnifeMule JSON", "https://www.knifemule.com/products.json?limit=5"),
    ("KnivesPlus JSON", "https://www.knivesplus.com/products.json?limit=5"),
    ("MidwayUSA JSON", "https://www.midwayusa.com/products.json?limit=5"),

    # 9. AliExpress product page (try direct item URL)
    ("AliExpress Item", "https://www.aliexpress.com/item/1005006000000000.html"),

    # 10. Temu
    ("Temu Search", "https://www.temu.com/search_result.html?search_key=leather+knife+roll"),

    # 11. Wish
    ("Wish Search", "https://www.wish.com/search/leather-knife-roll"),

    # 12. LightInTheBox
    ("LightInTheBox", "https://www.lightinthebox.com/search?keyword=knife+roll+leather"),

    # 13. MiniInTheBox
    ("MiniInTheBox", "https://www.miniinthebox.com/search?keyword=knife+roll+leather"),
]

for name, url in tests:
    try:
        use_headers = json_headers if "api" in url.lower() or url.endswith(".json") else headers
        r = requests.get(url, headers=use_headers, timeout=12, allow_redirects=True)
        ct = r.headers.get("content-type", "")

        product_count = 0
        sample_title = ""
        sample_img = ""
        is_json = "json" in ct

        if r.status_code == 200 and len(r.text) > 3000:
            if is_json:
                try:
                    data = r.json()
                    if isinstance(data, dict):
                        products = data.get("products", [])
                        if not products:
                            products = data.get("resultList", [])
                        if not products:
                            products = data.get("data", {}).get("products", []) if isinstance(data.get("data"), dict) else []
                        product_count = len(products)
                        if products:
                            p0 = products[0]
                            sample_title = p0.get("title", "") or p0.get("productTitle", "") or ""
                            imgs = p0.get("images", [])
                            if imgs and isinstance(imgs[0], dict):
                                sample_img = imgs[0].get("src", "") or imgs[0].get("url", "")
                            elif imgs:
                                sample_img = str(imgs[0])
                except:
                    pass
            else:
                soup = BeautifulSoup(r.text, "html.parser")
                items = soup.find_all("div", class_=re.compile("product|item|listing|goods", re.I))
                product_count = len(items)
                if not items:
                    links = soup.find_all("a", href=True)
                    product_count = len([a for a in links if "/product/" in a.get("href","") or "/item/" in a.get("href","")])

        status_icon = "[OK]" if r.status_code == 200 and len(r.text) > 3000 else "[--]"
        print(f"{status_icon} {name}: {r.status_code}, len={len(r.text)}, json={is_json}, products={product_count}")
        if sample_title:
            print(f"     Title: {sample_title[:70]}")
        if sample_img:
            print(f"     Img: {sample_img[:100]}")
    except Exception as e:
        print(f"[XX] {name}: {type(e).__name__}")
