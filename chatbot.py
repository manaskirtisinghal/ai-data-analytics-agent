
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY"),
    timeout=30.0
)

messages = [
    {
        "role": "system",
        "content": "You are a helpful data analytics assistant."
    }
]

while True:

    query = input("\nYou: ").strip()

    if query.lower() == "exit":
        break

    if not query:
        continue

    messages.append({
        "role": "user",
        "content": query
    })

    try:
        response = client.chat.completions.create(
            model=os.getenv("GROQ_MODEL"),
            messages=messages,
            temperature=0.2
        )

        answer = response.choices[0].message.content

        print("AI:", answer)

        messages.append({
            "role": "assistant",
            "content": answer
        })

        print("Total tokens:", response.usage.total_tokens)

    except Exception as e:
        messages.pop()
        print(f"Request failed: {e}")
