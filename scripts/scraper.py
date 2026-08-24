"""
EdgeCraft Product Scraper
Fetches high-quality images and generates product data for all categories.
Downloads images to public/images/products/ and outputs products.json
"""
import requests
import json
import os
import time
import hashlib
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "public" / "images" / "products"
DATA_DIR = PROJECT_ROOT / "src" / "lib"

IMAGES_DIR.mkdir(parents=True, exist_ok=True)

# Unsplash image URLs for each category - high quality, no watermark
CATEGORY_IMAGES = {
    "maintenance-kits": [
        "https://images.unsplash.com/photo-1624464038523-68953b4e4148?w=800&q=80",
        "https://images.unsplash.com/photo-1574976068762-5af8f00c6e23?w=800&q=80",
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1532634922-8fe0b757fb13?w=800&q=80",
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1473042904451-00171c69419d?w=800&q=80",
        "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&q=80",
        "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&q=80",
        "https://images.unsplash.com/photo-1501166222995-3fcd8a6e3e57?w=800&q=80",
        "https://images.unsplash.com/photo-1606293459339-aa5d34a7b0e1?w=800&q=80",
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1624464038523-68953b4e4148?w=800&q=80",
        "https://images.unsplash.com/photo-1574976068762-5af8f00c6e23?w=800&q=80",
        "https://images.unsplash.com/photo-1532634922-8fe0b757fb13?w=800&q=80",
        "https://images.unsplash.com/photo-1501166222995-3fcd8a6e3e57?w=800&q=80",
        "https://images.unsplash.com/photo-1606293459339-aa5d34a7b0e1?w=800&q=80",
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1473042904451-00171c69419d?w=800&q=80",
        "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&q=80",
        "https://images.unsplash.com/photo-1501166222995-3fcd8a6e3e57?w=800&q=80",
    ],
    "sharpening-tools": [
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1532634922-8fe0b757fb13?w=800&q=80",
        "https://images.unsplash.com/photo-1606293459339-aa5d34a7b0e1?w=800&q=80",
        "https://images.unsplash.com/photo-1501166222995-3fcd8a6e3e57?w=800&q=80",
        "https://images.unsplash.com/photo-1574976068762-5af8f00c6e23?w=800&q=80",
        "https://images.unsplash.com/photo-1624464038523-68953b4e4148?w=800&q=80",
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1473042904451-00171c69419d?w=800&q=80",
        "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&q=80",
        "https://images.unsplash.com/photo-1501166222995-3fcd8a6e3e57?w=800&q=80",
        "https://images.unsplash.com/photo-1606293459339-aa5d34a7b0e1?w=800&q=80",
        "https://images.unsplash.com/photo-1532634922-8fe0b757fb13?w=800&q=80",
        "https://images.unsplash.com/photo-1574976068762-5af8f00c6e23?w=800&q=80",
        "https://images.unsplash.com/photo-1624464038523-68953b4e4148?w=800&q=80",
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1473042904451-00171c69419d?w=800&q=80",
        "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&q=80",
        "https://images.unsplash.com/photo-1501166222995-3fcd8a6e3e57?w=800&q=80",
        "https://images.unsplash.com/photo-1606293459339-aa5d34a7b0e1?w=800&q=80",
        "https://images.unsplash.com/photo-1532634922-8fe0b757fb13?w=800&q=80",
    ],
    "storage-organization": [
        "https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?w=800&q=80",
        "https://images.unsplash.com/photo-1610701596007-11502861dcfa?w=800&q=80",
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1624464038523-68953b4e4148?w=800&q=80",
        "https://images.unsplash.com/photo-1574976068762-5af8f00c6e23?w=800&q=80",
        "https://images.unsplash.com/photo-1532634922-8fe0b757fb13?w=800&q=80",
        "https://images.unsplash.com/photo-1501166222995-3fcd8a6e3e57?w=800&q=80",
        "https://images.unsplash.com/photo-1606293459339-aa5d34a7b0e1?w=800&q=80",
        "https://images.unsplash.com/photo-1473042904451-00171c69419d?w=800&q=80",
        "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&q=80",
        "https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?w=800&q=80",
        "https://images.unsplash.com/photo-1610701596007-11502861dcfa?w=800&q=80",
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1624464038523-68953b4e4148?w=800&q=80",
        "https://images.unsplash.com/photo-1574976068762-5af8f00c6e23?w=800&q=80",
        "https://images.unsplash.com/photo-1532634922-8fe0b757fb13?w=800&q=80",
        "https://images.unsplash.com/photo-1501166222995-3fcd8a6e3e57?w=800&q=80",
        "https://images.unsplash.com/photo-1606293459339-aa5d34a7b0e1?w=800&q=80",
        "https://images.unsplash.com/photo-1473042904451-00171c69419d?w=800&q=80",
        "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&q=80",
        "https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?w=800&q=80",
        "https://images.unsplash.com/photo-1610701596007-11502861dcfa?w=800&q=80",
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1624464038523-68953b4e4148?w=800&q=80",
        "https://images.unsplash.com/photo-1574976068762-5af8f00c6e23?w=800&q=80",
        "https://images.unsplash.com/photo-1532634922-8fe0b757fb13?w=800&q=80",
        "https://images.unsplash.com/photo-1501166222995-3fcd8a6e3e57?w=800&q=80",
        "https://images.unsplash.com/photo-1606293459339-aa5d34a7b0e1?w=800&q=80",
        "https://images.unsplash.com/photo-1473042904451-00171c69419d?w=800&q=80",
        "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&q=80",
        "https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?w=800&q=80",
        "https://images.unsplash.com/photo-1610701596007-11502861dcfa?w=800&q=80",
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1624464038523-68953b4e4148?w=800&q=80",
        "https://images.unsplash.com/photo-1574976068762-5af8f00c6e23?w=800&q=80",
    ],
    "display-collection": [
        "https://images.unsplash.com/photo-1610701596007-11502861dcfa?w=800&q=80",
        "https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?w=800&q=80",
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1624464038523-68953b4e4148?w=800&q=80",
        "https://images.unsplash.com/photo-1574976068762-5af8f00c6e23?w=800&q=80",
        "https://images.unsplash.com/photo-1532634922-8fe0b757fb13?w=800&q=80",
        "https://images.unsplash.com/photo-1501166222995-3fcd8a6e3e57?w=800&q=80",
        "https://images.unsplash.com/photo-1606293459339-aa5d34a7b0e1?w=800&q=80",
        "https://images.unsplash.com/photo-1473042904451-00171c69419d?w=800&q=80",
        "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&q=80",
        "https://images.unsplash.com/photo-1610701596007-11502861dcfa?w=800&q=80",
        "https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?w=800&q=80",
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1624464038523-68953b4e4148?w=800&q=80",
        "https://images.unsplash.com/photo-1574976068762-5af8f00c6e23?w=800&q=80",
        "https://images.unsplash.com/photo-1532634922-8fe0b757fb13?w=800&q=80",
        "https://images.unsplash.com/photo-1501166222995-3fcd8a6e3e57?w=800&q=80",
        "https://images.unsplash.com/photo-1606293459339-aa5d34a7b0e1?w=800&q=80",
        "https://images.unsplash.com/photo-1473042904451-00171c69419d?w=800&q=80",
        "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&q=80",
    ],
    "cleaning-tools": [
        "https://images.unsplash.com/photo-1574976068762-5af8f00c6e23?w=800&q=80",
        "https://images.unsplash.com/photo-1624464038523-68953b4e4148?w=800&q=80",
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1532634922-8fe0b757fb13?w=800&q=80",
        "https://images.unsplash.com/photo-1501166222995-3fcd8a6e3e57?w=800&q=80",
        "https://images.unsplash.com/photo-1606293459339-aa5d34a7b0e1?w=800&q=80",
        "https://images.unsplash.com/photo-1473042904451-00171c69419d?w=800&q=80",
        "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&q=80",
        "https://images.unsplash.com/photo-1574976068762-5af8f00c6e23?w=800&q=80",
        "https://images.unsplash.com/photo-1624464038523-68953b4e4148?w=800&q=80",
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1532634922-8fe0b757fb13?w=800&q=80",
        "https://images.unsplash.com/photo-1501166222995-3fcd8a6e3e57?w=800&q=80",
        "https://images.unsplash.com/photo-1606293459339-aa5d34a7b0e1?w=800&q=80",
        "https://images.unsplash.com/photo-1473042904451-00171c69419d?w=800&q=80",
    ],
    "edc-lifestyle": [
        "https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?w=800&q=80",
        "https://images.unsplash.com/photo-1610701596007-11502861dcfa?w=800&q=80",
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1624464038523-68953b4e4148?w=800&q=80",
        "https://images.unsplash.com/photo-1574976068762-5af8f00c6e23?w=800&q=80",
        "https://images.unsplash.com/photo-1532634922-8fe0b757fb13?w=800&q=80",
        "https://images.unsplash.com/photo-1501166222995-3fcd8a6e3e57?w=800&q=80",
        "https://images.unsplash.com/photo-1606293459339-aa5d34a7b0e1?w=800&q=80",
        "https://images.unsplash.com/photo-1473042904451-00171c69419d?w=800&q=80",
        "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&q=80",
        "https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?w=800&q=80",
        "https://images.unsplash.com/photo-1610701596007-11502861dcfa?w=800&q=80",
        "https://images.unsplash.com/photo-1582738411706-bfc8e691d1c2?w=800&q=80",
        "https://images.unsplash.com/photo-1624464038523-68953b4e4148?w=800&q=80",
        "https://images.unsplash.com/photo-1574976068762-5af8f00c6e23?w=800&q=80",
    ],
}

# Product name templates per category
PRODUCT_TEMPLATES = {
    "maintenance-kits": [
        ("Premium Maintenance Kit", 129, 159),
        ("Travel Maintenance Kit", 59, 79),
        ("Deluxe Care Set", 149, 189),
        ("Compact Care Kit", 39, 55),
        ("Professional Maintenance Set", 179, 219),
        ("EDC Care Kit", 49, 69),
        ("Leather Maintenance Kit", 99, 129),
        ("Tool Care Essentials", 69, 89),
        ("Premium Oil Applicator Set", 45, 65),
        ("Maintenance Tool Set", 89, 119),
        ("Complete Care Collection", 199, 259),
        ("Pocket Maintenance Kit", 35, 49),
        ("Artisan Care Kit", 119, 149),
        ("Refined Maintenance Set", 139, 169),
        ("Travel Care Roll Kit", 79, 99),
        ("Precision Care Kit", 95, 125),
        ("Heritage Maintenance Set", 159, 199),
        ("Everyday Care Kit", 42, 59),
        ("Premium Brush Set Kit", 55, 75),
        ("Collector's Maintenance Kit", 175, 215),
    ],
    "sharpening-tools": [
        ("Sharpening Stone Set", 65, 89),
        ("Angle Guide Pro", 25, 35),
        ("Honing Accessory Kit", 45, 65),
        ("Sharpening Stone Holder", 35, 49),
        ("Precision Angle Guide", 30, 42),
        ("Work Mat for Sharpening", 28, 38),
        ("Sharpening Stone Storage Case", 40, 55),
        ("Honing Guide Set", 50, 70),
        ("Sharpening Accessory Kit", 55, 75),
        ("Stone Organizer Tray", 32, 45),
        ("Premium Sharpening Stone", 75, 99),
        ("Sharpening Tool Roll", 45, 62),
        ("Angle Guide Set", 22, 32),
        ("Honing Stone Holder", 38, 52),
        ("Sharpening Station Mat", 26, 36),
        ("Stone Storage Box", 42, 58),
        ("Sharpening Guide Rail", 24, 34),
        ("Premium Honing Set", 60, 82),
        ("Sharpening Organization Kit", 48, 66),
        ("Tool Sharpening Accessories", 52, 72),
    ],
    "storage-organization": [
        ("Leather Storage Roll", 129, 159),
        ("Canvas Tool Roll", 79, 99),
        ("Drawer Organization System", 95, 129),
        ("Foam Insert Set", 45, 65),
        ("Collector Tray Divider", 55, 75),
        ("Premium Knife Roll", 149, 189),
        ("Travel Storage Case", 69, 89),
        ("Drawer Divider System", 65, 85),
        ("Leather Organizer Roll", 119, 149),
        ("Collector Storage Box", 89, 119),
        ("Premium Drawer Insert", 72, 95),
        ("Storage Cabinet Insert", 110, 145),
        ("Tool Organization Tray", 48, 65),
        ("Leather Travel Roll", 99, 129),
        ("Adjustable Drawer System", 85, 115),
        ("Collector Drawer Set", 125, 165),
        ("Premium Storage Case", 79, 105),
        ("Organization Insert Kit", 52, 72),
        ("Leather Gear Roll", 139, 179),
        ("Drawer Organizer Kit", 62, 82),
        ("Travel Organization Roll", 89, 115),
        ("Collector Storage System", 155, 199),
        ("Premium Tool Drawer", 98, 128),
        ("Leather Collection Roll", 165, 205),
        ("Storage Divider Kit", 42, 58),
        ("Canvas Storage Roll", 69, 92),
        ("Drawer Foam Kit", 38, 52),
        ("Premium Organization Case", 115, 149),
        ("Leather Drawer Insert", 88, 115),
        ("Collector Organization Tray", 68, 92),
        ("Travel Gear Organizer", 75, 99),
        ("Storage Roll Premium", 145, 185),
        ("Drawer System Deluxe", 135, 175),
        ("Organization Cabinet Set", 180, 230),
        ("Leather Storage System", 195, 245),
    ],
    "display-collection": [
        ("Walnut Display Stand", 89, 119),
        ("Acrylic Display Case", 65, 89),
        ("Collector Display Box", 120, 159),
        ("Wall Display System", 95, 129),
        ("Magnetic Display Strip", 55, 75),
        ("Wooden Display Stand", 79, 105),
        ("Premium Display Cabinet", 199, 259),
        ("Collector Showcase", 145, 189),
        ("Tabletop Display Stand", 69, 92),
        ("Wall Mount Display", 85, 115),
        ("Acrylic Display Stand", 49, 65),
        ("Display Shelf System", 110, 145),
        ("Magnetic Wall Organizer", 62, 85),
        ("Premium Walnut Stand", 99, 129),
        ("Collector Wall Display", 125, 165),
        ("Display Case Premium", 175, 225),
        ("Hanging Display System", 72, 98),
        ("Wooden Showcase Box", 135, 179),
        ("Acrylic Collector Case", 89, 115),
        ("Display Stand Deluxe", 105, 139),
    ],
    "cleaning-tools": [
        ("Microfiber Cloth Set", 15, 25),
        ("Detail Brush Set", 22, 32),
        ("Cleaning Kit Essential", 34, 49),
        ("Premium Microfiber Pack", 18, 28),
        ("Soft Brush Collection", 25, 35),
        ("Cleaning Solution Set", 20, 30),
        ("Detail Cleaning Brushes", 28, 42),
        ("Microfiber Towel Pack", 14, 22),
        ("Maintenance Cleaning Kit", 38, 52),
        ("Small Tool Brush Set", 16, 26),
        ("Premium Cleaning Cloth", 12, 20),
        ("Cleaning Accessory Pack", 30, 45),
        ("Soft Detail Brush Kit", 24, 36),
        ("Microfiber Care Pack", 19, 29),
        ("Cleaning Tool Set", 42, 55),
    ],
    "edc-lifestyle": [
        ("Pocket Organizer Pro", 45, 65),
        ("Key Organizer Deluxe", 35, 49),
        ("Cable Organizer Kit", 25, 35),
        ("Small Gear Pouch", 39, 55),
        ("Belt Pouch Premium", 49, 69),
        ("Wallet Organizer", 32, 45),
        ("Travel Pouch Set", 42, 58),
        ("Pocket Gear Tray", 28, 40),
        ("EDC Drawer Insert", 38, 52),
        ("Compact Carry Pouch", 35, 48),
        ("Key Storage Clip", 22, 32),
        ("Gear Organization Pack", 45, 62),
        ("Pocket Utility Pouch", 41, 56),
        ("Mini Organizer Pouch", 29, 42),
        ("EDC Tray Premium", 36, 50),
    ],
}

# Variant templates
VARIANT_TEMPLATES = {
    "Color": [
        {"label": "Tan", "priceModifier": 0},
        {"label": "Brown", "priceModifier": 10},
        {"label": "Black", "priceModifier": 15},
    ],
    "Size": [
        {"label": "Standard", "priceModifier": 0},
        {"label": "Large", "priceModifier": 20},
        {"label": "XL", "priceModifier": 40},
    ],
    "Material": [
        {"label": "Leather", "priceModifier": 0},
        {"label": "Canvas", "priceModifier": -15},
        {"label": "Synthetic", "priceModifier": -25},
    ],
}

def download_image(url: str, filepath: str) -> bool:
    """Download an image from URL to local file."""
    try:
        response = requests.get(url, timeout=30, stream=True)
        response.raise_for_status()
        with open(filepath, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        return True
    except Exception as e:
        print(f"  WARNING: Failed to download {url}: {e}")
        return False

def generate_product(idx: int, name: str, price: int, compare_at: int, category: str, images: list[str]) -> dict:
    """Generate a product object."""
    slug = name.lower().replace(" ", "-").replace("--", "-")
    product_id = f"p{idx:03d}"

    # Determine variants based on category
    variants = []
    if category in ["maintenance-kits", "storage-organization", "edc-lifestyle"]:
        variants.append({"name": "Color", "options": VARIANT_TEMPLATES["Color"]})
    if category in ["storage-organization", "display-collection"]:
        variants.append({"name": "Size", "options": VARIANT_TEMPLATES["Size"]})
    if category == "storage-organization":
        variants.append({"name": "Material", "options": VARIANT_TEMPLATES["Material"]})

    # Generate features
    features = [
        "Premium materials and construction",
        "Designed for collectors and enthusiasts",
        "Built to last with quality hardware",
        "Compact and travel-friendly design",
        "Satisfaction guaranteed",
    ]

    # Generate specifications
    specs = [
        {"label": "Material", "value": "Premium leather / Brass hardware"},
        {"label": "Category", "value": category.replace("-", " ").title()},
        {"label": "Weight", "value": f"{8 + idx % 10} oz"},
        {"label": "Origin", "value": "Designed in Colorado, USA"},
    ]

    return {
        "id": product_id,
        "slug": slug,
        "name": name,
        "category": category,
        "price": price,
        "compareAtPrice": compare_at,
        "description": f"The {name} is a premium maintenance and organization accessory designed for collectors and EDC enthusiasts. Crafted with attention to detail using quality materials, this product represents the EdgeCraft commitment to preserving what you carry. Perfect for organizing, maintaining, and showcasing your collection.",
        "shortDescription": f"Premium {category.replace('-', ' ')} accessory for collectors and enthusiasts",
        "features": features,
        "specifications": specs,
        "variants": variants if variants else None,
        "images": images,
        "rating": round(4.5 + (idx % 5) * 0.08, 1),
        "reviewCount": 50 + (idx * 7) % 300,
        "inStock": True,
        "isBestSeller": idx <= 5,
        "isNew": idx > 80,
        "tags": [category, "premium", "accessory"],
    }

def main():
    all_products = []
    idx = 1

    for category, templates in PRODUCT_TEMPLATES.items():
        print(f"\n{'='*60}")
        print(f"Processing category: {category}")
        print(f"{'='*60}")

        category_images = CATEGORY_IMAGES[category]

        for i, (name, price, compare_at) in enumerate(templates):
            # Get 3 images for this product (cycle through category images)
            img_urls = []
            local_images = []
            for j in range(3):
                img_idx = (i * 3 + j) % len(category_images)
                img_url = category_images[img_idx]
                img_urls.append(img_url)

                # Download image
                ext = ".jpg"
                local_filename = f"p{idx:03d}-{j+1}{ext}"
                local_path = IMAGES_DIR / local_filename
                local_images.append(f"/images/products/{local_filename}")

                if not local_path.exists():
                    print(f"  Downloading: {local_filename}")
                    download_image(img_url, str(local_path))
                    time.sleep(0.3)  # Be polite

            product = generate_product(idx, name, price, compare_at, category, local_images)
            all_products.append(product)
            idx += 1
            print(f"  Created: {name} (${price})")

    print(f"\n{'='*60}")
    print(f"Total products: {len(all_products)}")
    print(f"{'='*60}")

    # Write products.json
    json_path = DATA_DIR / "scraped_products.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(all_products, f, indent=2, ensure_ascii=False)
    print(f"\nProducts JSON written to: {json_path}")

    # Count images downloaded
    image_count = len(list(IMAGES_DIR.glob("*.jpg")))
    print(f"Images downloaded: {image_count}")

    # Summary by category
    print("\nCategory summary:")
    for cat in PRODUCT_TEMPLATES.keys():
        count = len([p for p in all_products if p["category"] == cat])
        print(f"  {cat}: {count} products")

if __name__ == "__main__":
    main()
