import pandas as pd
import matplotlib.pyplot as plt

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