from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("Set GEMINI_API_KEY in the environment or in a local .env file.")

client = genai.Client(
    api_key=api_key
)

# Send request to Gemini
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Explain artificial intelligence in simple terms."
)

# Display response
print(response.text)