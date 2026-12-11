# === Stage 34: Ключевые метрики ===
# Project: FlowerShop
def key_metrics(bouquets, flowers):
    if not bouquets:
        return {
            "total_bouquets": 0,
            "total_flowers": 0,
            "total_revenue": 0.0,
            "average_price": 0.0,
            "unique_flower_varieties": 0,
        }

    total_revenue = sum(b["price"] for b in bouquets)
    average_price = total_revenue / len(bouquets)
    unique_varieties = len(set(f["name"] for f in flowers))

    return {
        "total_bouquets": len(bouquets),
        "total_flowers": len(flowers),
        "total_revenue": round(total_revenue, 2),
        "average_price": round(average_price, 2),
        "unique_flower_varieties": unique_varieties,
    }


def print_key_metrics(metrics):
    width = 24
    print()
    print("=" * width)
    print("  PROJECT KEY METRICS".center(width))
    print("=" * width)
    print(f"  Total bouquets      : {metrics['total_bouquets']}")
    print(f"  Total flowers       : {metrics['total_flowers']}")
    print(f"  Total revenue       : {metrics['total_revenue']:.2f}")
    print(f"  Average bouquet price: {metrics['average_price']:.2f}")
    print(f"  Unique flower types : {metrics['unique_flower_varieties']}")
    print("=" * width)
    print()


if __name__ == "__main__":
    sample_bouquets = [
        {"name": "Spring", "price": 120.0},
        {"name": "Summer", "price": 95.5},
        {"name": "Autumn", "price": 140.0},
    ]
    sample_flowers = [
        {"name": "Rose"},
        {"name": "Tulip"},
        {"name": "Rose"},
        {"name": "Sunflower"},
    ]

    data = key_metrics(sample_bouquets, sample_flowers)
    print_key_metrics(data)
