
from uuid import uuid4

import pandas as pd


datasets: dict[str, pd.DataFrame] = {}


def save_dataset(df: pd.DataFrame) -> str:

    dataset_id = str(uuid4())

    datasets[dataset_id] = df

    return dataset_id


def get_dataset(dataset_id: str) -> pd.DataFrame:

    if dataset_id not in datasets:
        raise KeyError("Dataset not found")

    return datasets[dataset_id]
