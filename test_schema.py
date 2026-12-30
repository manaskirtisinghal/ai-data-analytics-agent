
from schemas import AnalysisRequest
from pydantic import ValidationError

data = {
    "operation": "mean",
    "column": "salary",
    "filter_column": "department",
    "filter_value": "IT"
}

try:
    result = AnalysisRequest.model_validate(data)

    print("Validation successful!")
    print(result)

    print("\nOperation:", result.operation)
    print("Column:", result.column)

except ValidationError as e:
    print("Validation failed:")
    print(e)
