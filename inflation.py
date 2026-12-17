import pandas as pd

def price_change_percent(old_price: float, new_price: float):
    """Return percentage price change; None when the starting price is zero."""
    if old_price == 0:
        return None
    return ((new_price - old_price) / old_price) * 100

def product_price_trends(records):
    """Summarize observed price changes for products with at least two dated purchases."""
    df = pd.DataFrame(records)
    if df.empty or not {"product", "price", "purchase_date"}.issubset(df.columns):
        return pd.DataFrame()
    df = df.dropna(subset=["purchase_date"])
    if df.empty:
        return pd.DataFrame()
    df["purchase_date"] = pd.to_datetime(df["purchase_date"], errors="coerce")
    df = df.dropna(subset=["purchase_date"]).sort_values("purchase_date")
    rows = []
    for product, group in df.groupby("product"):
        if len(group) >= 2:
            first, last = group.iloc[0], group.iloc[-1]
            change = price_change_percent(float(first.price), float(last.price))
            rows.append({"product": product, "first_price": first.price,
                         "latest_price": last.price, "change_percent": change})
    return pd.DataFrame(rows)
