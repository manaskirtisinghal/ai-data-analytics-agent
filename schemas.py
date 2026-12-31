
from typing import Literal, Optional, Any

from pydantic import BaseModel, Field


class AnalysisRequest(BaseModel):

    operation: Literal[
        "mean", "sum", "count",
        "min", "max", "unsupported"
    ]

    column: Optional[str] = None
    filter_column: Optional[str] = None
    filter_value: Optional[str] = None


class QueryRequest(BaseModel):

    dataset_id: str = Field(min_length=1)

    query: str = Field(min_length=1)


class DatasetInfo(BaseModel):

    dataset_id: str
    filename: str

    rows: int
    columns_count: int

    columns: list[str]

    data_types: dict[str, str]

    missing_values: dict[str, int]

    total_missing_values: int

    duplicate_rows: int

    preview: list[dict[str, Any]]
