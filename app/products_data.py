
from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent.parent


def get_products():

    products = [
        {
            "name": "Smart LED Television 43 inch",
            "category": "Televisions",
            "price": "₹24,999",
            "old_price": "₹32,999",
            "tag": "BESTSELLER",
            "image": "https://images.unsplash.com/photo-1593359677879-a4bb92f829d1?auto=format&fit=crop&w=900&q=85"
        },
        {
            "name": "Ultra Slim Laptop",
            "category": "Laptops",
            "price": "₹54,990",
            "old_price": "₹62,990",
            "tag": "DEAL",
            "image": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?auto=format&fit=crop&w=900&q=85"
        },
        {
            "name": "Double Door Refrigerator",
            "category": "Refrigerators",
            "price": "₹28,490",
            "old_price": "₹34,990",
            "tag": "NEW",
            "image": "https://images.unsplash.com/photo-1571175443880-49e1d25b2bc5?auto=format&fit=crop&w=900&q=85"
        },
        {
            "name": "Front Load Washing Machine",
            "category": "Washing Machines",
            "price": "₹31,990",
            "old_price": "₹39,990",
            "tag": "OFFER",
            "image": "https://images.unsplash.com/photo-1626806787461-102c1bfaaea1?auto=format&fit=crop&w=900&q=85"
        },
        {
            "name": "Wireless Headphones",
            "category": "Audio",
            "price": "₹2,499",
            "old_price": "₹3,999",
            "tag": "POPULAR",
            "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30f?auto=format&fit=crop&w=900&q=85"
        },
        {
            "name": "Smart Air Conditioner",
            "category": "Air Conditioners",
            "price": "₹36,500",
            "old_price": "₹42,000",
            "tag": "DEAL",
            "image": "https://images.unsplash.com/photo-1631545806609-8b6f4a1d8c3f?auto=format&fit=crop&w=900&q=85"
        },
        {
            "name": "Android Smartphone",
            "category": "Mobiles",
            "price": "₹18,999",
            "old_price": "₹22,999",
            "tag": "NEW",
            "image": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?auto=format&fit=crop&w=900&q=85"
        },
        {
            "name": "Mixer Grinder",
            "category": "Kitchen Appliances",
            "price": "₹3,299",
            "old_price": "₹4,499",
            "tag": "VALUE",
            "image": "https://images.unsplash.com/photo-1570222094114-d054a817e56b?auto=format&fit=crop&w=900&q=85"
        },
        {
            "name": "Bluetooth Home Speaker",
            "category": "Speakers",
            "price": "₹4,499",
            "old_price": "₹5,999",
            "tag": "POPULAR",
            "image": "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?auto=format&fit=crop&w=900&q=85"
        },
        {
            "name": "Home Theatre Soundbar",
            "category": "Home Theatre",
            "price": "₹8,990",
            "old_price": "₹11,990",
            "tag": "NEW",
            "image": "https://images.unsplash.com/photo-1545454675-3531b543be5d?auto=format&fit=crop&w=900&q=85"
        }
    ]

    extras = {
        "Televisions": [
            "4K UHD Smart TV 32 inch",
            "QLED Smart TV 50 inch",
            "OLED Cinema TV 55 inch",
            "Google TV 43 inch",
            "Full HD LED TV 40 inch",
            "Mini LED Smart TV 65 inch"
        ],
        "Laptops": [
            "Everyday Student Laptop",
            "Creator Performance Laptop",
            "Business Pro Laptop",
            "Gaming Laptop 15 inch",
            "Lightweight Travel Laptop",
            "Convertible Touch Laptop"
        ],
        "Refrigerators": [
            "Single Door Refrigerator",
            "Side-by-Side Refrigerator",
            "Frost Free Refrigerator",
            "Convertible Double Door Fridge",
            "Five Star Direct Cool Fridge",
            "Large Family Refrigerator"
        ],
        "Washing Machines": [
            "Top Load Washing Machine",
            "Semi Automatic Washer",
            "Fully Automatic Washer",
            "Inverter Front Load Washer",
            "Compact 6 kg Washer",
            "Family Size 9 kg Washer"
        ],
        "Audio": [
            "Noise Cancelling Headphones",
            "Studio Over-Ear Headphones",
            "Wireless Earbuds",
            "Neckband Earphones",
            "Gaming Headset",
            "Portable Bluetooth Headphones"
        ],
        "Air Conditioners": [
            "1 Ton Split AC",
            "1.5 Ton Inverter AC",
            "Window Air Conditioner",
            "2 Ton Split AC",
            "Convertible Inverter AC",
            "Smart Wi-Fi Air Conditioner"
        ],
        "Mobiles": [
            "5G Android Smartphone",
            "Premium Camera Smartphone",
            "Long Battery 5G Phone",
            "Compact Android Phone",
            "Foldable Smartphone",
            "Performance 5G Smartphone"
        ],
        "Kitchen Appliances": [
            "Digital Air Fryer",
            "OTG Convection Oven",
            "Electric Kettle",
            "Food Processor",
            "Induction Cooktop",
            "Automatic Coffee Maker"
        ],
        "Speakers": [
            "Portable Party Speaker",
            "Compact Smart Speaker",
            "Tower Bluetooth Speaker",
            "Water Resistant Speaker",
            "Wi-Fi Home Speaker",
            "Bass Boost Sound Speaker"
        ],
        "Home Theatre": [
            "2.1 Channel Soundbar",
            "5.1 Channel Home Theatre",
            "Dolby Atmos Soundbar",
            "Wireless Surround System",
            "Compact Cinema Speaker Set",
            "Premium Home Audio System"
        ]
    }

    # Generate additional products
    for category, names in extras.items():

        base = next(
            p for p in products
            if p["category"] == category
        )

        base_price = int(
            base["price"].replace("₹", "").replace(",", "")
        )

        for index, name in enumerate(names, start=1):

            price = base_price + (index * 750)

            products.append({
                "name": name,
                "category": category,
                "price": f"₹{price:,}",
                "old_price": f"₹{int(price * 1.18):,}",
                "tag": "NEW" if index in (2, 5) else "POPULAR",
                "image": base["image"]
            })

    # Product image mapping
    image_dir = BASE_DIR / "static" / "images" / "products"

    map_file = image_dir / "product_image_map.json"

    try:
        image_map = (
            json.loads(map_file.read_text(encoding="utf-8"))
            if map_file.exists()
            else {}
        )
    except (OSError, ValueError):
        image_map = {}

    # Local images for all categories
    local_categories = {
        "Mobiles": "mobiles",
        "Televisions": "televisions",
        "Refrigerators": "refrigerators",
        "Laptops": "laptops",
        "Washing Machines": "washing-machines",
        "Audio": "headphone",
        "Air Conditioners": "air-conditioners",
        "Kitchen Appliances": "kitchen-appliances",
        "Speakers": "speakers",
        "Home Theatre": "home-theatre"
    }

    category_counts = {}

    for index, product in enumerate(products, start=1):

        category = product["category"]

        category_counts[category] = (
            category_counts.get(category, 0) + 1
        )

        count = category_counts[category]

        if category in local_categories:

            prefix = local_categories[category]

            filename = f"{prefix}-{count:02d}.jpg"

            local_file = image_dir / filename

            if local_file.is_file():
                product["image"] = (
                    f"/static/images/products/{filename}"
                )

        else:

            mapped_image = image_map.get(
                f"{category}:{count}"
            )

            if mapped_image:

                mapped_file = image_dir / Path(mapped_image).name

                if mapped_file.is_file():
                    product["image"] = (
                        "/static/" + mapped_image.lstrip("/")
                    )

        product["fallback"] = (
            f"images/products/product-{index:03d}.svg"
        )

    return products
