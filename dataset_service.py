
from io import BytesIO

import pandas as pd


def read_csv_file(file_content: bytes) -> pd.DataFrame:

    df = pd.read_csv(BytesIO(file_content))

    if df.empty:
        raise ValueError("CSV dataset is empty")

    return df


def inspect_dataset(df: pd.DataFrame) -> dict:

    # Convert missing values to JSON-compatible None
    preview = (
        df.head(5)
        .astype(object)
        .where(pd.notna(df.head(5)), None)
        .to_dict(orient="records")
    )

    return {
        "rows": int(df.shape[0]),
        "columns_count": int(df.shape[1]),
        "columns": df.columns.tolist(),

        "data_types": {
            column: str(dtype)
            for column, dtype in df.dtypes.items()
        },

        "missing_values": {
            column: int(count)
            for column, count in df.isnull().sum().items()
        },

        "total_missing_values": int(
            df.isnull().sum().sum()
        ),

        "duplicate_rows": int(
            df.duplicated().sum()
        ),

        "preview": preview
    }
