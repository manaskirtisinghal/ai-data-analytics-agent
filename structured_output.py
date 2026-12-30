
import os
import json
from dotenv import load_dotenv
from groq import Groq
from pydantic import ValidationError
from schemas import AnalysisRequest

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY"),
    timeout=30.0
)

query = input("Enter your analytical query: ")

system_prompt = """
You are a data analytics assistant.

The dataset contains these columns:
name, salary, department, age, experience

Convert the user's question into a JSON object
with the following fields:

operation: mean, sum, count, min, max or unsupported
column: column to analyze
filter_column: column used for filtering
filter_value: value used for filtering

Use null if a field is not required.

Return only JSON.
Do not calculate the result.
"""

try:
    response = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL"),
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": query
            }
        ],
        temperature=0.2,
        response_format={"type": "json_object"}
    )

    answer = response.choices[0].message.content

    # Convert JSON string into Python dictionary
    result = json.loads(answer)

    # Validate using Pydantic
    validated_result = AnalysisRequest.model_validate(result)

    print("\nValidated Result:")
    print(validated_result.model_dump_json(indent=4))

    print("\nOperation:", validated_result.operation)
    print("Column:", validated_result.column)

except ValidationError as e:
    print("Validation failed:", e)

except Exception as e:
    print(f"Request failed: {e}")
