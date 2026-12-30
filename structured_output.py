
import os
import json
from dotenv import load_dotenv
from groq import Groq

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

    result = json.loads(answer)

    print(json.dumps(result, indent=4))

    print("\nExtracted Instructions:")

    print("Operation:", result["operation"])
    print("Column:", result["column"])
    print("Filter Column:", result["filter_column"])
    print("Filter Value:", result["filter_value"])

    print("Data type:", type(result))

except Exception as e:
    print(f"Request failed: {e}")
