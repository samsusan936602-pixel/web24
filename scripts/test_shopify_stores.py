"""Find accessible Shopify stores with knife/EDC/maintenance products."""
import requests
import json

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
}

stores = [
    # Known working from previous test
    "https://www.dangoproducts.com",
    "https://www.quietcarry.com",
    "https://www.bigidesign.com",
    "https://www.tandyleather.com",
    "https://www.sharpeningsupplies.com",
    "https://www.knifemule.com",
    # EDC / Everyday Carry brands
    "https://www.bellroy.com",
    "https://www.orbitgear.net",
    "https://www.everyman.cc",
    "https://www.gearinfluence.com",
    "https://www.architecht.com",
    "https://www.peakdesign.com",
    # Knife maintenance/storage
    "https://www.dlttrading.com",
    "https://www.knifeoutfitters.com",
    "https://www.the-knife-connection.com",
    "https://www.knife-depot.com",
    "https://www.knifecenter.com",
    "https://www.knivesshipfree.com",
    "https://www.bladehq.com",
    "https://www.bladeops.com",
    "https://www.gpknives.com",
    "https://www.knifeworks.com",
    "https://www.knivesplus.com",
    "https://www.midwayusa.com",
    "https://www.knifemule.com",
    "https://www.sharpeningsupplies.com",
    "https://www.tandyleather.com",
    # Leather goods / storage
    "https://www.leathercrafters.com",
    "https://www.springfieldleather.com",
    "https://www.buckleguy.com",
    "https://www.montanaleathercompany.com",
    # Sharpening
    "https://www.sharpeningshop.com",
    "https://www.knifewear.com",
    "https://www.chefknivestogo.com",
    "https://www.japaneseknifeimports.com",
    # Display
    "https://www.displays4sale.com",
    "https://www.displaycasecompany.com",
    # EDC pouches
    "https://www.maxpedition.com",
    "https://www.hazardfour.com",
    "https://www.tuffpossumgear.com",
    "https://www.yellowjacketpouches.com",
    # Cleaning
    "https://www.knifepivotlube.com",
    "https://www.otterwax.com",
    "https://www.bickmore.com",
]

working = []

for base in stores:
    url = base + "/products.json?limit=5"
    try:
        r = requests.get(url, headers=headers, timeout=12)
        if r.status_code == 200:
            try:
                data = r.json()
                products = data.get("products", [])
                if products:
                    p0 = products[0]
                    title = p0.get("title", "")
                    imgs = p0.get("images", [])
                    img_src = ""
                    if imgs and isinstance(imgs[0], dict):
                        img_src = imgs[0].get("src", "")
                    elif imgs:
                        img_src = str(imgs[0])
                    print(f"[OK] {base}")
                    print(f"     Products: {len(products)}, First: {title[:60]}")
                    if img_src:
                        print(f"     Img: {img_src[:100]}")
                    working.append({"store": base, "count": len(products)})
                else:
                    print(f"[--] {base}: 200 but no products")
            except json.JSONDecodeError:
                print(f"[--] {base}: 200 but not JSON (len={len(r.text)})")
        else:
            print(f"[--] {base}: {r.status_code}")
    except Exception as e:
        print(f"[XX] {base}: {type(e).__name__}")

print(f"\n=== {len(working)} working stores ===")
for w in working:
    print(f"  {w['store']} ({w['count']} products)")
