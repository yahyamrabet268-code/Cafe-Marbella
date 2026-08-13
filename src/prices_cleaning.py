import pandas as pd
from pandas import DataFrame, Series, Timestamp

SPLIT_DATE: Timestamp = pd.Timestamp('2026-05-01')  # set based on your Step 1 inspection


def _assign_period(df: DataFrame, split_date: Timestamp = SPLIT_DATE) -> DataFrame:
    """Tag each row as 'before' or 'after' the price-change cutoff."""
    df = df.copy()
    df['period'] = df['date'].apply(lambda d: 'before' if d < split_date else 'after')
    return df


def _build_price_lookup(df: DataFrame) -> Series:
    """Median unit_price per (item_name, period), built only from valid rows."""
    return (
        df.dropna(subset=['unit_price'])
          .groupby(['item_name', 'period'])['unit_price']
          .median()
    )


def _flag_price_outliers(df: DataFrame, price_lookup: Series, tolerance: float = 0.35) -> DataFrame:
    """
    Flag rows where unit_price is present but far off the expected
    price for that item/period (likely a misinput, not a real price).
    tolerance = allowed fractional deviation (0.35 = 35%).
    """
    df = df.copy()

    def is_outlier(row: Series) -> bool:
        if pd.isna(row['unit_price']):
            return False
        expected = price_lookup.get((row['item_name'], row['period']))
        if expected is None or pd.isna(expected):
            return False
        return abs(row['unit_price'] - expected) / expected > tolerance

    df['price_outlier'] = df.apply(is_outlier, axis=1)
    return df


def _fill_missing_prices(df: DataFrame, price_lookup: Series) -> DataFrame:
    """Fill missing unit_price using the (item_name, period) lookup."""
    df = df.copy()

    def fill(row: Series) -> float:
        if pd.notna(row['unit_price']):
            return row['unit_price']
        return price_lookup.get((row['item_name'], row['period']), pd.NA)

    df['unit_price'] = df.apply(fill, axis=1)
    return df


def _correct_outlier_prices(df: DataFrame, price_lookup: Series) -> DataFrame:
    """Replace flagged outlier prices with the expected lookup value."""
    df = df.copy()

    def correct(row: Series) -> float:
        if row.get('price_outlier', False):
            return price_lookup.get((row['item_name'], row['period']), row['unit_price'])
        return row['unit_price']

    df['unit_price'] = df.apply(correct, axis=1)
    return df


def clean_unit_price(
    df: DataFrame,
    split_date: Timestamp = SPLIT_DATE,
    tolerance: float = 0.35
) -> tuple[DataFrame, Series]:
    """Full pipeline: period tagging -> lookup -> flag outliers -> fill + correct."""
    df = _assign_period(df, split_date)
    price_lookup = _build_price_lookup(df)
    df = _flag_price_outliers(df, price_lookup, tolerance)
    df = _fill_missing_prices(df, price_lookup)
    df = _correct_outlier_prices(df, price_lookup)
    return df, price_lookup