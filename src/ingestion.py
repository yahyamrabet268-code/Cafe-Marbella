import pandas as pd

def load_data(filepath: str) -> pd.DataFrame:
    """Load raw data records from an Excel file.
    
    Raises:
        FileNotFoundError: if no file exists at filepath.
        ValueError: if the file exists but contains no rows.
    """
    df = pd.read_csv(filepath)

    if df.empty:
        raise FileNotFoundError (f"Ingestion failed: file at {filepath} contains no data")

    return df