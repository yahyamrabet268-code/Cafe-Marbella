from src.cleaning import (
    clean_dates,
    clean_order_type,
    clean_item_name,
    clean_category,
    clean_quantity,
    clean_payment_method,
    clean_total_price,
    clean_transaction_id,
)
from src.prices_cleaning import clean_unit_price
from src.ingestion import load_data
from src.eda import (
    daily_transaction_count, 
    plot_daily_transactions,
    daily_revenue,
    plot_daily_revenue,
    rolling_daily_transactions, 
    plot_rolling_transactions,
    transactions_around_date,
    compare_before_after,
    category_trend,
    category_before_after,
    item_price_over_time,
    find_price_change_date,
    price_change_summary,
)
import pandas as pd

if __name__ == "__main__":
    try:
        df = load_data("data/cafe_pos_data.csv")

        df = clean_dates(df)
        df = clean_order_type(df)
        df = clean_item_name(df)
        df = clean_category(df)
        df = clean_quantity(df)
        df = clean_payment_method(df)
        df, price_lookup = clean_unit_price(df)
        df = clean_total_price(df)
        df = clean_transaction_id(df)

        if df.empty:
            raise ValueError("No valid records remained after cleaning. Check the raw data file for major quality issues.")

        # 1. Fully identical rows (exact duplicate, same everything)
        exact_dupes = df.duplicated()
        # print("Exact duplicate rows:", exact_dupes.sum())

        # 2. Same transaction_id + same item_name (double-entered line item on the same receipt)
        line_item_dupes = df.duplicated(subset=["transaction_id", "item_name"])
        # print("Duplicate transaction_id + item_name combos:", line_item_dupes.sum())

        # rows involved in transaction_id+item_name duplication, but NOT exact duplicates
        exact_mask = df.duplicated(keep=False)
        partial_dupes = df[df.duplicated(subset=["transaction_id", "item_name"], keep=False)]
        suspicious = partial_dupes[~partial_dupes.index.isin(df[exact_mask].index)]

        pd.set_option("display.max_columns", None)
        # print(suspicious[["transaction_id", "item_name", "quantity", "unit_price", "total_price"]]
            #   .sort_values(["transaction_id", "item_name"]).head(20))

        # drop only exact duplicates
        df = df.drop_duplicates()
        # print("Rows after dropping exact duplicates:", len(df))

        # print(df[(df["transaction_id"] == "TXN100108") & (df["item_name"] == "Macchiato")])

        # daily_transactions = daily_transaction_count(df)
        # plot_daily_transactions(daily_transactions)

        # daily_rev = daily_revenue(df)
        # plot_daily_revenue(daily_rev)

        # rolling = rolling_daily_transactions(df)
        # plot_rolling_transactions(rolling)

        # print(transactions_around_date(df, "2026-04-01", "2026-04-30"))
        before, after = compare_before_after(df, "2026-04-15")
        # print("Before:", before, "After:", after)

        cat_trend = category_trend(df)
        items_to_check = ["Muffin", "Cheesecake"]
        summary = price_change_summary(df, items_to_check)
        for item, prices in summary.items():
            print(item)
            print(prices)
            print()
    except Exception as e:
        print("Error:", e)