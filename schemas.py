
from pydantic import BaseModel, Field
from typing import Literal, Optional


class AnalysisRequest(BaseModel):

    operation: Literal[
        "mean", "sum", "count",
        "min", "max", "unsupported"
    ]

    column: Optional[str] = None
    filter_column: Optional[str] = None
    filter_value: Optional[str] = None


class QueryRequest(BaseModel):

    query: str = Field(min_length=1)
