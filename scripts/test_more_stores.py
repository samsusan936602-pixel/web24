"""Find more Shopify stores for missing categories: storage, display, cleaning."""
import requests
import json

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
}

stores = [
    # Display stands / cases
    "https://www.displays4sale.com",
    "https://www.displays2go.com",
    "https://www.shopfittingsstore.com",
    "https://www.noveltydisplay.com",
    "https://www.collectorsupplies.com",
    "https://www.bcw.com",
    "https://www.ulpro.com",
    "https://www.museumcovers.com",
    "https://www.guncases.com",
    "https://www.knifecase.com",
    "https://www.safariland.com",
    # Cleaning tools
    "https://www.microfiberproducts.com",
    "https://www.thecleanteam.com",
    "https://www.detaildirect.com",
    "https://www.chemicalguys.com",
    "https://www.griotsgarage.com",
    "https://www.autogeek.net",
    "https://www.detailedimage.com",
    "https://www.pinnaclewax.com",
    # Storage / organization
    "https://www.containerstore.com",
    "https://www.organize.com",
    "https://www.stacksandstacks.com",
    "https://www.shelving.com",
    "https://www.binstore.com",
    "https://www.toolstorage.com",
    "https://www.harbortools.com",
    # Leather goods / knife rolls
    "https://www.leatherman.com",
    "https://www.leatherwrap.com",
    "https://www.leathersmithdesign.com",
    "https://www.customleathercraft.com",
    "https://www.bucketboss.com",
    "https://www.kingtool.com",
    # More knife/EDC accessory stores
    "https://www.countycomm.com",
    "https://www.goinggear.com",
    "https://www.threadwallets.com",
    "https://www.distilunion.com",
    "https://www.formergoods.com",
    "https://www.goodsandhusbandry.com",
    "https://www.trayvax.com",
    "https://www.wandrd.com",
    "https://www.peoplesupplyco.com",
    "https://www.ridge.com",
    "https://www.suprashop.com",
    "https://www.ekster.com",
    # Retest rate-limited stores
    "https://www.dangoproducts.com",
    "https://www.bigidesign.com",
    "https://www.tandyleather.com",
    "https://www.knife-depot.com",
    "https://www.otterwax.com",
    # More leather/tool storage
    "https://www.theportableleather.com",
    "https://www.leatherworker.net",
    "https://www.brettunsleather.com",
    # Sharpening extras
    "https://www.sharpeningshop.com",
    "https://www.knifewear.com",
    "https://www.chefknivestogo.com",
    "https://www.japaneseknifeimports.com",
    # EDC pouches/bags
    "https://www.tuffpossumgear.com",
    "https://www.hazardfour.com",
    "https://www.maxpedition.com",
    "https://www.mysteryranch.com",
    "https://www.gossamergear.com",
    "https://www.hyperlitemountaingear.com",
]

working = []
for base in stores:
    url = base + "/products.json?limit=5"
    try:
        r = requests.get(url, headers=headers, timeout=10)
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
                    safe_title = title[:60].encode("ascii", "replace").decode("ascii")
                    print(f"[OK] {base}")
                    print(f"     Products: {len(products)}, First: {safe_title}")
                    if img_src:
                        print(f"     Img: {img_src[:100]}")
                    working.append(base)
            except json.JSONDecodeError:
                print(f"[--] {base}: not JSON")
        else:
            print(f"[--] {base}: {r.status_code}")
    except Exception as e:
        print(f"[XX] {base}: {type(e).__name__}")

print(f"\n=== {len(working)} working stores ===")
for w in working:
    print(f"  {w}")
