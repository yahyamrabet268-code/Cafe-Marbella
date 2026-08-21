import pandas as pd
import matplotlib.pyplot as plt
import os

def daily_transaction_count(df: pd.DataFrame) -> pd.Series:
    """Returns count of unique transactions per day."""
    return df.groupby("date")["transaction_id"].nunique()

def plot_daily_transactions(daily_counts: pd.Series) -> None:
    """Plots daily transaction counts over time."""
    daily_counts.plot(figsize=(12, 5), title="Daily Transactions")
    plt.xlabel("Date")
    plt.ylabel("Number of Transactions")
    plt.show()

def daily_revenue(df: pd.DataFrame) -> pd.Series:
    """Returns total revenue per day."""
    return df.groupby("date")["total_price"].sum()


def plot_daily_revenue(daily_rev: pd.Series) -> None:
    """Plots daily revenue over time."""
    daily_rev.plot(figsize=(12, 5), title="Daily Revenue", color="green")
    plt.xlabel("Date")
    plt.ylabel("Revenue (MAD)")
    plt.show()

def rolling_daily_transactions(df: pd.DataFrame, window: int = 7) -> pd.Series:
    """Returns 7-day rolling average of daily transaction counts, to smooth noise."""
    daily = df.groupby("date")["transaction_id"].nunique()
    return daily.rolling(window).mean()


def plot_rolling_transactions(rolling_series: pd.Series) -> None:
    """Plots the smoothed transaction trend."""
    rolling_series.plot(figsize=(12, 5), title="7-Day Rolling Avg - Daily Transactions", color="orange")
    plt.xlabel("Date")
    plt.ylabel("Avg Transactions")
    plt.show()

def transactions_around_date(df: pd.DataFrame, start: str, end: str) -> pd.Series:
    """Returns daily transaction counts for a specific date range."""
    daily = df.groupby("date")["transaction_id"].nunique()
    return daily.loc[start:end]
    
def compare_before_after(df: pd.DataFrame, split_date: str) -> tuple[float, float]:
    """Returns avg daily transactions before and after a split date."""
    daily = df.groupby("date")["transaction_id"].nunique()
    before = daily.loc[:split_date].mean()
    after = daily.loc[split_date:].mean()
    return before, after

def category_trend(df: pd.DataFrame) -> pd.DataFrame:
    """Returns daily transaction count per category."""
    return df.groupby(["date", "category"])["transaction_id"].nunique().unstack()

def category_before_after(df: pd.DataFrame, split_date: str) -> pd.DataFrame:
    """Returns avg daily transactions per category, before and after a split date."""
    cat_trend = df.groupby(["date", "category"])["transaction_id"].nunique().unstack()
    before = cat_trend.loc[:split_date].mean()
    after = cat_trend.loc[split_date:].mean()
    result = pd.DataFrame({"before": before, "after": after})
    result["pct_change"] = (result["after"] - result["before"]) / result["before"] * 100
    return result

def item_price_over_time(df: pd.DataFrame, item_name: str) -> pd.DataFrame:
    """Returns unit_price values with dates for a specific item, to check for price changes."""
    return df[df["item_name"] == item_name][["date", "unit_price"]].drop_duplicates().sort_values("date")

def find_price_change_date(df: pd.DataFrame, item_name: str) -> pd.DataFrame:
    """Returns the distinct unit_price values and the first date each price appears."""
    item_df = df[df["item_name"] == item_name][["date", "unit_price"]].dropna()
    return item_df.groupby("unit_price")["date"].min().sort_index()

def price_change_summary(df: pd.DataFrame, items: list[str]) -> dict:
    """Returns the price-change date info for a list of items."""
    result = {}
    for item in items:
        result[item] = find_price_change_date(df, item)
    return result

def basket_size_before_after(df: pd.DataFrame, split_date: str) -> pd.DataFrame:
    """Returns avg items per receipt, before and after a split date."""
    basket = df.groupby("transaction_id").agg(
        date=("date", "first"),
        item_count=("item_name", "count")
    )
    before = basket[basket["date"] < split_date]["item_count"].mean()
    after = basket[basket["date"] >= split_date]["item_count"].mean()
    return pd.DataFrame({"avg_items_per_receipt": [before, after]}, index=["before", "after"])

def hourly_trend_before_after(df: pd.DataFrame, split_date: str) -> pd.DataFrame:
    """Returns avg transactions per hour, before and after a split date."""
    df = df.copy()
    df["hour"] = pd.to_datetime(df["time"], format="%H:%M").dt.hour

    before = df[df["date"] < split_date]
    after = df[df["date"] >= split_date]

    before_hourly = before.groupby("hour")["transaction_id"].nunique() / before["date"].nunique()
    after_hourly = after.groupby("hour")["transaction_id"].nunique() / after["date"].nunique()

    return pd.DataFrame({"before": before_hourly, "after": after_hourly})

def weekday_trend_before_after(df: pd.DataFrame, split_date: str) -> pd.DataFrame:
    """Returns avg transactions per weekday, before and after a split date."""
    df = df.copy()
    df["weekday"] = df["date"].dt.day_name()

    before = df[df["date"] < split_date]
    after = df[df["date"] >= split_date]

    before_wd = before.groupby("weekday")["transaction_id"].nunique() / before["date"].nunique()
    after_wd = after.groupby("weekday")["transaction_id"].nunique() / after["date"].nunique()

    order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    return pd.DataFrame({"before": before_wd, "after": after_wd}).reindex(order)

def order_type_before_after(df: pd.DataFrame, split_date: str) -> pd.DataFrame:
    """Returns share of each order_type, before and after a split date."""
    before = df[df["date"] < split_date]["order_type"].value_counts(normalize=True) * 100
    after = df[df["date"] >= split_date]["order_type"].value_counts(normalize=True) * 100
    return pd.DataFrame({"before": before, "after": after})
def refund_rate_before_after(df: pd.DataFrame, split_date: str) -> pd.DataFrame:
    """Returns refund rate (%) before and after a split date."""
    before = df[df["date"] < split_date]["is_refund"].mean() * 100
    after = df[df["date"] >= split_date]["is_refund"].mean() * 100
    return pd.DataFrame({"refund_rate_%": [before, after]}, index=["before", "after"])


def hourly_trend_before_after(df: pd.DataFrame, split_date: str) -> pd.DataFrame:
    """Returns avg transactions per hour, before and after a split date."""
    df = df.copy()
    df["hour"] = pd.to_datetime(df["time"], format="%H:%M").dt.hour
    before = df[df["date"] < split_date]
    after = df[df["date"] >= split_date]
    before_hourly = before.groupby("hour")["transaction_id"].nunique() / before["date"].nunique()
    after_hourly = after.groupby("hour")["transaction_id"].nunique() / after["date"].nunique()
    return pd.DataFrame({"before": before_hourly, "after": after_hourly})


def weekday_trend_before_after(df: pd.DataFrame, split_date: str) -> pd.DataFrame:
    """Returns avg transactions per weekday, before and after a split date."""
    df = df.copy()
    df["weekday"] = df["date"].dt.day_name()
    before = df[df["date"] < split_date]
    after = df[df["date"] >= split_date]
    before_wd = before.groupby("weekday")["transaction_id"].nunique() / before["date"].nunique()
    after_wd = after.groupby("weekday")["transaction_id"].nunique() / after["date"].nunique()
    order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    return pd.DataFrame({"before": before_wd, "after": after_wd}).reindex(order)


def order_type_before_after(df: pd.DataFrame, split_date: str) -> pd.DataFrame:
    """Returns share of each order_type, before and after a split date."""
    before = df[df["date"] < split_date]["order_type"].value_counts(normalize=True) * 100
    after = df[df["date"] >= split_date]["order_type"].value_counts(normalize=True) * 100
    return pd.DataFrame({"before": before, "after": after})


def generate_full_report(df: pd.DataFrame, split_date: str = "2026-04-15") -> str:
    """Builds a full findings summary combining all key checks, returns it as Markdown text."""
    txn_before, txn_after = compare_before_after(df, split_date)
    basket = basket_size_before_after(df, split_date)
    refund = refund_rate_before_after(df, split_date)
    cat = category_before_after(df, split_date)
    order_type = order_type_before_after(df, split_date)
    items = item_before_after(df, split_date)

    lines = []
    lines.append("# Café Marbella — Full Report\n")
    lines.append(f"**Split date:** {split_date}\n")

    lines.append("## Transactions\n")
    lines.append(f"- Before: **{txn_before:.1f}/day**")
    lines.append(f"- After: **{txn_after:.1f}/day**")
    lines.append(f"- Change: **{(txn_after - txn_before) / txn_before * 100:.1f}%**\n")

    lines.append("## Basket Size\n")
    lines.append("```")
    lines.append(str(basket))
    lines.append("```\n")

    lines.append("## Refund Rate\n")
    lines.append("```")
    lines.append(str(refund))
    lines.append("```\n")

    lines.append("## Category Change\n")
    lines.append("```")
    lines.append(str(cat))
    lines.append("```\n")

    lines.append("## Order Type Shift\n")
    lines.append("```")
    lines.append(str(order_type))
    lines.append("```\n")

    lines.append("## Item-Level Change\n")
    lines.append("```")
    lines.append(str(items))
    lines.append("```\n")

    return "\n".join(lines)

def item_before_after(df: pd.DataFrame, split_date: str) -> pd.DataFrame:
    """Returns avg daily quantity sold per item, before and after a split date, sorted by % change."""
    item_trend = df.groupby(["date", "item_name"])["quantity_abs"].sum().unstack()
    before = item_trend.loc[:split_date].mean()
    after = item_trend.loc[split_date:].mean()
    result = pd.DataFrame({"before": before, "after": after})
    result["pct_change"] = (result["after"] - result["before"]) / result["before"] * 100
    return result.sort_values("pct_change")

def save_output(content, filename: str) -> None:
    """Saves text/DataFrame output to a file inside the 'outputs' folder."""
    os.makedirs("outputs", exist_ok=True)
    path = os.path.join("outputs", filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(str(content))
    print(f"Saved to {path}")

def revenue_by_category_before_after(df: pd.DataFrame, split_date: str) -> pd.DataFrame:
    """Returns avg daily revenue per category, before and after a split date."""
    cat_rev = df.groupby(["date", "category"])["total_price"].sum().unstack()
    before = cat_rev.loc[:split_date].mean()
    after = cat_rev.loc[split_date:].mean()
    result = pd.DataFrame({"before": before, "after": after})
    result["pct_change"] = (result["after"] - result["before"]) / result["before"] * 100
    return result.sort_values("pct_change")


def avg_transaction_value_before_after(df: pd.DataFrame, split_date: str) -> pd.DataFrame:
    """Returns avg revenue per transaction, before and after a split date."""
    txn_value = df.groupby("transaction_id").agg(
        date=("date", "first"),
        value=("total_price", "sum")
    )
    before = txn_value[txn_value["date"] < split_date]["value"].mean()
    after = txn_value[txn_value["date"] >= split_date]["value"].mean()
    return pd.DataFrame({"avg_transaction_value": [before, after]}, index=["before", "after"])


def payment_method_before_after(df: pd.DataFrame, split_date: str) -> pd.DataFrame:
    """Returns share of each payment_method, before and after a split date."""
    before = df[df["date"] < split_date]["payment_method"].value_counts(normalize=True) * 100
    after = df[df["date"] >= split_date]["payment_method"].value_counts(normalize=True) * 100
    return pd.DataFrame({"before": before, "after": after})


def weekend_vs_weekday_revenue(df: pd.DataFrame) -> pd.DataFrame:
    """Returns avg daily revenue for weekends vs weekdays."""
    df = df.copy()
    df["is_weekend"] = df["date"].dt.weekday.isin([5, 6])
    daily_rev = df.groupby(["date", "is_weekend"])["total_price"].sum().reset_index()
    result = daily_rev.groupby("is_weekend")["total_price"].mean()
    result.index = result.index.map({True: "Weekend", False: "Weekday"})
    return result.to_frame(name="avg_daily_revenue")