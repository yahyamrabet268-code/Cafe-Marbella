import pandas as pd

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
    compare_before_after,
    category_trend,
    category_before_after,
    basket_size_before_after,
    hourly_trend_before_after,
    weekday_trend_before_after,
    order_type_before_after,
    refund_rate_before_after,
    generate_full_report,
    item_before_after,
    save_output,
    revenue_by_category_before_after,
    avg_transaction_value_before_after,
    payment_method_before_after,
    weekend_vs_weekday_revenue,
)

SPLIT_DATE = "2026-04-15"

MENU = """
Café Marbella — Analysis Menu
------------------------------
1. Full report
2. Daily transactions (plot)
3. Category change (before/after)
4. Daily revenue (plot)
5. Rolling 7-day transaction trend (plot)
6. Basket size (before/after)
7. Refund rate (before/after)
8. Hourly trend (before/after)
9. Weekday trend (before/after)
10. Order type shift (before/after)
11. Items (before/after)
12. Revenue by category (before/after)
13. Avg transaction value (before/after)
14. Payment method trend (before/after)
15. Weekend vs weekday revenue
0. Exit
------------------------------
Enter a number please: """


def load_and_clean() -> pd.DataFrame:
    df = load_data("data/cafe_pos_data.csv")
    df = clean_dates(df)
    df = clean_order_type(df)
    df = clean_item_name(df)
    df = clean_category(df)
    df = clean_quantity(df)
    df = clean_payment_method(df)
    df, _ = clean_unit_price(df)
    df = clean_total_price(df)
    df = clean_transaction_id(df)

    if df.empty:
        raise ValueError("No valid records remained after cleaning.")

    df = df.drop_duplicates()
    return df


def main() -> None:
    df = load_and_clean()
    pd.set_option("display.max_columns", None)

    while True:
        choice = input(MENU).strip()

        if choice == "1":
            report_text = generate_full_report(df, SPLIT_DATE)
            print(report_text)
            save_output(report_text, "full_report.md")
            break
        elif choice == "2":
            plot_daily_transactions(daily_transaction_count(df))
            break
        elif choice == "3":
            result = category_before_after(df, SPLIT_DATE)
            print(result)
            save_output(result, "category_change.txt")
            break
        elif choice == "4":
            plot_daily_revenue(daily_revenue(df))
            break
        elif choice == "5":
            plot_rolling_transactions(rolling_daily_transactions(df))
            break
        elif choice == "6":
            print(basket_size_before_after(df, SPLIT_DATE))
            break
        elif choice == "7":
            print(refund_rate_before_after(df, SPLIT_DATE))
            break
        elif choice == "8":
            print(hourly_trend_before_after(df, SPLIT_DATE))
            break
        elif choice == "9":
            print(weekday_trend_before_after(df, SPLIT_DATE))
            break
        elif choice == "10":
            print(order_type_before_after(df, SPLIT_DATE))
            break
        elif choice == "11":
            result = item_before_after(df, SPLIT_DATE)
            print(result)
            save_output(result, "item_change.md")
            break
        elif choice == "12":
            result = revenue_by_category_before_after(df, SPLIT_DATE)
            print(result)
            save_output(str(result), "revenue_by_category.md")
            break
        elif choice == "13":
            result = avg_transaction_value_before_after(df, SPLIT_DATE)
            print(result)
            save_output(str(result), "avg_transaction_value.md")
            break
        elif choice == "14":
            result = payment_method_before_after(df, SPLIT_DATE)
            print(result)
            save_output(str(result), "payment_method_trend.md")
            break
        elif choice == "15":
            result = weekend_vs_weekday_revenue(df)
            print(result)
            save_output(str(result), "weekend_vs_weekday.md")
            break
        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid option, try again.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)