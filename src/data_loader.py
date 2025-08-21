import pandas as pd
from pathlib import Path

DATA_PATH = Path(__file__).parent.parent / "data"

def load_data(filename: str) -> pd.DataFrame:
    """Load CSV file from data folder."""
    return pd.read_csv(DATA_PATH / filename)
