import csv


def parse_stock(value: str) -> int:
    cleaned = (value or "").strip().lower()
    if cleaned in ("", "out of stock"):
        return 0
    return int(float(cleaned))


def main() -> None:
    with open("inventory_data.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            stock = parse_stock(row.get("stock_level", ""))
            threshold = parse_stock(row.get("reorder_threshold", ""))
            status = "REORDER" if stock <= threshold else "OK"
            print(f"{row['product_id']}: stock={stock}, threshold={threshold} -> {status}")


if __name__ == "__main__":
    main()
