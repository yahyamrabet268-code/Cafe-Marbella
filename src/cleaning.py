import pandas as pd


def clean_transaction_id(df: pd.DataFrame) -> pd.DataFrame:
    """Convert transaction_id column to proper form; error if any ID looks malformed."""
    df = df.copy()

    normalized = df["transaction_id"].str.strip().str.upper()
    if not normalized.str.startswith("TXN").all():
        bad_count = (~normalized.str.startswith("TXN")).sum()
        raise ValueError(f"Error: {bad_count} transaction_id value(s) don't start with 'TXN'")

    df["transaction_id"] = normalized
    return df
    
def clean_dates(df: pd.DataFrame) -> pd.DataFrame:
    """Convert date column to proper datetime, invalid ones become NaT."""
    parsed = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="coerce")
    still_missing = parsed.isna()
    parsed[still_missing] = pd.to_datetime(df["date"][still_missing], format="%d/%m/%Y", errors="coerce")
    df["date"] = parsed
    return df

def clean_order_type(df: pd.DataFrame) -> pd.DataFrame:
    """Converts order_type column to standardized options."""
    df = df.copy()

    normalized = df["order_type"].str.strip().str.lower()

    order_type_corrections = {
        "dine-in": "Dine-in",
        "dinein": "Dine-in",
        "takeaway": "Takeaway",
        "take away": "Takeaway",
        "delivery": "Delivery",
        "dilivery": "Delivery",
    }

    df["order_type"] = normalized.map(order_type_corrections).fillna(df["order_type"])
    df["order_type"] = df["order_type"].fillna("Unknown")
    return df

def clean_item_name(df: pd.DataFrame) -> pd.DataFrame:
    """Converts item_name column to standardized menu names."""
    df = df.copy()

    # collapse multiple spaces + strip leading/trailing, then title-case
    normalized = (
        df["item_name"]
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
        .str.title()
    )

    # true misspellings that title-casing alone can't fix
    item_name_corrections = {
        "Cappucino": "Cappuccino",
        "Capuccino": "Cappuccino",
        "Expresso": "Espresso",
        "Smoothy": "Smoothie",
        "Margarita Pizza Slice": "Margherita Pizza Slice",
        "Ice Coffee": "Iced Coffee",
        "Fries": "French Fries",
    }

    df["item_name"] = normalized.replace(item_name_corrections)
    return df

def clean_category(df: pd.DataFrame) -> pd.DataFrame:
    """Converts category column to standardized values and fills missing
    categories using item_name as a lookup."""
    df = df.copy()

    # fix formatting first, only on non-missing values
    df["category"] = df["category"].str.strip().str.title()

    # build item_name -> category lookup from rows that already have a category
    category_lookup = (
        df.dropna(subset=["category"])
          .groupby("item_name")["category"]
          .agg(lambda x: x.mode()[0])
    )

    # fill missing categories using the lookup
    missing = df["category"].isna()
    df.loc[missing, "category"] = df.loc[missing, "item_name"].map(category_lookup)

    return df

def clean_quantity(df: pd.DataFrame) -> pd.DataFrame:
    """Flags refunds and adds an absolute-value quantity column."""
    df = df.copy()
    df['is_refund'] = df['quantity'] < 0
    df['quantity_abs'] = df['quantity'].abs()
    return df

def clean_payment_method(df: pd.DataFrame) -> pd.DataFrame:
    """Converts payment_method column to standardized values."""
    df = df.copy()

    normalized = df["payment_method"].str.strip().str.lower()

    payment_method_corrections = {
        "credit card": "Card",
        "mobilepay": "Mobile Payment",
        "mobile": "Mobile Payment",
    }

    cleaned = normalized.map(payment_method_corrections)
    cleaned = cleaned.fillna(normalized.str.title()) 

    df["payment_method"] = cleaned
    return df

def clean_total_price(df: pd.DataFrame) -> pd.DataFrame:
    """Recalculates total_price as quantity x unit_price, flagging rows that were wrong."""
    df = df.copy()

    expected = df["quantity"] * df["unit_price"]
    df["total_price_mismatch"] = df["total_price"] != expected
    df["total_price"] = expected

    return df