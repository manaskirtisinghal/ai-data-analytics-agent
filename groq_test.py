
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY"),
    timeout=30.0
)

query = input("Enter your query: ")

try:
    response = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL"),
        messages=[
            {
                "role": "system",
                "content": "You are a helpful data analytics assistant."
            },
            {
                "role": "user",
                "content": query
            }
        ],
        temperature=0.2
    )

    print(response.choices[0].message.content)

except Exception as e:
    print(f"Request failed: {e}")
