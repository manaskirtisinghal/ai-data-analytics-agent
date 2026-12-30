import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables
load_dotenv()

# Initialize Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options=types.HttpOptions(timeout=30000)  # 30 seconds, in milliseconds
)

# Get user input
query = input("Enter your query: ")
print("Thinking...")

# Send request to the LLM and print the generated response
try:
    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL"),
        contents=query
    )
    print(response.text)
except Exception as e:
    print(f"Request failed: {e}")
